import cv2
import mediapipe as mp
import pygame
import random
import numpy as np

# --- 1. INITIALIZE ---
cap = cv2.VideoCapture(0)
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7, model_complexity=0)

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AR Fruit Ninja - Pro Edition")
clock = pygame.time.Clock()

# --- 2. ASSETS ---
fruit_images = []
for i in range(1, 6):
    try:
        img = pygame.image.load(f"fruit{i}.png").convert_alpha()
        img = pygame.transform.scale(img, (90, 90))
        fruit_images.append(img)
    except:
        pass

# --- 3. CLASSES ---
class Item:
    def __init__(self, is_bomb=False):
        self.x = random.randint(100, 700)
        self.y = HEIGHT
        self.is_bomb = is_bomb
        self.velocity_y = random.uniform(-18, -22)
        self.velocity_x = random.uniform(-3, 3)
        self.gravity = 0.45
        self.radius = 45
        if not self.is_bomb:
            self.image = random.choice(fruit_images) if fruit_images else None
            self.color = (random.randint(150, 255), 200, 0)
        else:
            self.color = (30, 30, 30)

    def move(self):
        self.velocity_y += self.gravity
        self.x += self.velocity_x
        self.y += self.velocity_y

    def draw(self, offset=(0,0)):
        if not self.is_bomb and self.image:
            screen.blit(self.image, (int(self.x - 45 + offset[0]), int(self.y - 45 + offset[1])))
        else:
            pygame.draw.circle(screen, self.color, (int(self.x + offset[0]), int(self.y + offset[1])), self.radius)
            if self.is_bomb:
                pygame.draw.rect(screen, (255, 165, 0), (self.x-5+offset[0], self.y-60+offset[1], 10, 20))

# --- 4. GAME VARIABLES ---
fruits = []
particles = []
trail_points = []
score = 0
time_left = 60 # 60 Seconds
start_ticks = pygame.time.get_ticks() 
shake_duration = 0 # Frames of screen shake remaining
flash_alpha = 0   # Intensity of white explosion flash
font = pygame.font.SysFont("Impact", 45)

running = True
cx, cy = 0, 0

while running:
    # A. TIMER LOGIC
    seconds_passed = (pygame.time.get_ticks() - start_ticks) // 1000
    current_timer = max(0, time_left - seconds_passed)
    
    if current_timer <= 0:
        # Game Over logic could go here
        print(f"Final Score: {score}")
        running = False

    # B. SCREEN SHAKE & FLASH CALCULATION
    offset_x, offset_y = 0, 0
    if shake_duration > 0:
        offset_x = random.randint(-10, 10)
        offset_y = random.randint(-10, 10)
        shake_duration -= 1
    
    # C. CAMERA BACKGROUND
    success, frame = cap.read()
    if not success: break
    frame = cv2.flip(cv2.resize(frame, (WIDTH, HEIGHT)), 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb_frame)
    
    bg_surface = pygame.surfarray.make_surface(np.transpose(rgb_frame, (1, 0, 2)))
    screen.blit(bg_surface, (offset_x, offset_y))

    # D. HAND TRACKING
    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:
            lm8 = hand.landmark[8]
            cx, cy = int(lm8.x * WIDTH), int(lm8.y * HEIGHT)
            trail_points.append((cx, cy))
    else:
        trail_points = []
    if len(trail_points) > 10: trail_points.pop(0)

    # E. DRAW SLASH
    if len(trail_points) > 2:
        pygame.draw.lines(screen, (255, 255, 255), False, trail_points, 10)

    # F. SPAWNING & SLICING
    if random.random() < 0.035:
        fruits.append(Item(random.random() < 0.15))

    for f in fruits[:]:
        f.move()
        f.draw(offset=(offset_x, offset_y))
        
        dist = ((f.x - cx)**2 + (f.y - cy)**2)**0.5
        if dist < 60:
            if f.is_bomb:
                score = max(0, score - 10)
                shake_duration = 15 # Shake for 15 frames
                flash_alpha = 180   # Start white flash
            else:
                score += 1
                for _ in range(12):
                    particles.append({"pos": [f.x, f.y], "vel": [random.uniform(-7, 7), random.uniform(-7, 7)], "life": 15, "color": f.color})
            fruits.remove(f)
        elif f.y > HEIGHT + 100:
            fruits.remove(f)

    # G. PARTICLES & EXPLOSION FLASH
    for p in particles[:]:
        p["pos"][0] += p["vel"][0]
        p["pos"][1] += p["vel"][1]
        p["life"] -= 1
        pygame.draw.circle(screen, p["color"], (int(p["pos"][0]), int(p["pos"][1])), 4)
        if p["life"] <= 0: particles.remove(p)

    if flash_alpha > 0:
        flash_surf = pygame.Surface((WIDTH, HEIGHT))
        flash_surf.set_alpha(flash_alpha)
        flash_surf.fill((255, 255, 255))
        screen.blit(flash_surf, (0,0))
        flash_alpha -= 15 # Fade out flash

    # H. UI (TIMER & SCORE)
    timer_txt = font.render(f"TIME: {current_timer}", True, (255, 50, 50) if current_timer < 10 else (255, 255, 255))
    score_txt = font.render(f"SCORE: {score}", True, (255, 255, 0))
    screen.blit(timer_txt, (WIDTH - 200, 20))
    screen.blit(score_txt, (20, 20))

    for event in pygame.event.get():
        if event.type == pygame.QUIT: running = False

    pygame.display.update()
    clock.tick(60)

cap.release()
pygame.quit()