# 🖱️ AI Virtual Mouse (Gesture Control)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Hand%20Tracking-orange)
![PyAutoGUI](https://img.shields.io/badge/PyAutoGUI-Automation-yellow)

A contactless, gesture-controlled mouse interface built with Python. This project utilizes Computer Vision and Hand Tracking to perform cursor navigation, clicking, and drag-and-drop operations using natural hand movements.

## 🚀 Features
| Gesture | Action | Visual Indicator |
| :--- | :--- | :--- |
| **Index Finger Up** | **Move Cursor** | Purple Rectangle (Boundaries) |
| **Index + Thumb Pinch** | **Left Click** | 🟢 Green Circle |
| **Middle + Thumb Pinch** | **Right Click** | 🔴 Red Circle |
| **Index + Middle Up & Pinch** | **Drag & Drop** | 🟡 Yellow Circle |

## 🛠️ Tech Stack
* **Python 3.x**
* **OpenCV:** For video capture and image processing.
* **MediaPipe:** For real-time, low-latency hand landmark detection.
* **PyAutoGUI:** For programmatically controlling the OS mouse and keyboard.
* **NumPy:** For mathematical interpolation and coordinate mapping.

## 🧠 Engineering Logic

### 1. Coordinate Mapping (Frame Reduction)
To improve ergonomics, the script implements a **"Virtual Box"** (a smaller region inside the webcam feed). Movements inside this box are mapped to the full screen resolution using Linear Interpolation. This prevents the user from needing to stretch their arm to the extreme edges of the camera frame.

$$x_{screen} = \text{interp}(x_{finger}, [Frame_R, W_{cam}-Frame_R], [0, W_{screen}])$$

### 2. Signal Smoothing (Jitter Reduction)
Raw webcam data contains noise, causing the cursor to shake. A **Low Pass Filter** (Smoothing Factor) is applied to average the movement over time, creating a fluid, organic cursor feel.

### 3. State Management
The system tracks the state of specific fingers (Up/Down) to distinguish between:
* **Moving Mode:** Only Index finger is up.
* **Dragging Mode:** Both Index and Middle fingers are up.

## 📦 Installation & Setup

1.  **Clone the Repository**
    ```bash
    git clone [https://github.com/Kanishk2254/Gesture-Mouse-Control.git](https://github.com/Kanishk2254/Gesture-Mouse-Control.git)
    cd Gesture-Mouse-Control
    ```

2.  **Install Dependencies**
    ```bash
    pip install opencv-python mediapipe pyautogui numpy
    ```
    *(Note: If you are on Windows and face MediaPipe errors, try `pip install mediapipe==0.10.9 protobuf==3.20.3`)*

3.  **Run the Script**
    ```bash
    python main.py
    ```

## 🎮 How to Use
1.  Run the script.
2.  **Calibration:** Ensure your hand is visible within the **Purple Box**.
3.  **Moving:** Raise your **Index Finger** to move the cursor.
4.  **Clicking:** Bring your thumb close to your index finger (Pinch).
5.  **Dragging:** Raise both Index and Middle fingers (Peace Sign ✌️). Bring them together to "Grab" an object, move it, and separate them to "Drop" it.
6.  **Quit:** Press `q` to exit.

## 🔮 Future Improvements
* Add **Scrolling** functionality (using palm movement or pinky finger).
* Add a **Virtual Keyboard** integration (linking to previous project).
* Optimize for low-light conditions.

---
*Built by [Kanishk Mahajan](https://github.com/Kanishk2254)*