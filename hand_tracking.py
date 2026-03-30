import cv2
import mediapipe as mp

cap = cv2.VideoCapture(0)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

# store previous finger position
prev_x, prev_y = 0, 0

while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    # if hand detected
    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:
            h, w, c = frame.shape

            for id, lm in enumerate(hand.landmark):
                cx, cy = int(lm.x * w), int(lm.y * h)

                # fingertip (index finger)
                if id == 8:
                    # draw fingertip
                    cv2.circle(frame, (cx, cy), 10, (0, 255, 0), -1)

                    # draw slicing trail
                    if prev_x != 0 and prev_y != 0:
                        cv2.line(frame, (prev_x, prev_y), (cx, cy), (255, 0, 0), 5)

                    # update previous position
                    prev_x, prev_y = cx, cy

            mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

    else:
        # reset when no hand
        prev_x, prev_y = 0, 0

    cv2.imshow("Hand Tracking - Slice", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()