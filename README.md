# 🍉 Not-Fruit-Ninja

A gesture-controlled, Augmented Reality (AR) "Fruit Ninja" style game using your webcam and Python. This project utilizes **Computer Vision** to track your hand movements, allowing you to slice flying fruits in real-time directly on your camera feed.

---

## 🚀 Features

* **AI Hand Tracking:** Real-time fingertip detection and coordinate mapping using MediaPipe.
* **AR Background:** Seamless integration of your live webcam feed as the game environment.
* **Physics Engine:** Gravity-based fruit trajectories and realistic movement.
* **Game Mechanics:** 60-second countdown timer and scoring system.
* **Visual FX:** * Dynamic particle "juice" splashes upon slicing.
    * Screen-shake and white-flash effects for bomb explosions.
    * Neon "Blade" trail following your finger.

---

## 🛠️ Tech Stack

* **Python:** Core programming language.
* **OpenCV:** Camera access and real-time image processing.
* **MediaPipe:** High-performance AI hand landmark detection.
* **Pygame:** Game loop, physics, UI rendering, and asset management.
* **NumPy:** High-speed array manipulation for video frames.

---

## ⚙️ Requirements

* **Python 3.10 / 3.11 (64-bit)**
* ⚠️ **Note:** MediaPipe stability varies on newer versions; **Python 3.13** is currently *not* supported for this specific build.

---

## 📦 Installation

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-link>
    cd Not-Fruit-Ninja
    ```

2.  **Create a Virtual Environment:**
    ```bash
    py -3.11 -m venv venv
    venv\Scripts\activate
    ```

3.  **Install Dependencies:**
    ```bash
    pip install mediapipe==0.10.8 opencv-python numpy pygame
    ```

4.  **Add Assets:**
    Place your fruit images (`fruit1.png` through `fruit5.png`) in the root directory.

---

## ▶️ Run the Project

Launch the main game loop:
```bash
python game.py
