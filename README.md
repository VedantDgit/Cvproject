# Hand Gesture Virtual Mouse

A computer vision project that allows you to control your laptop's cursor using hand gestures captured by your built-in webcam.

## 🚀 Features

- **Real-time Hand Tracking**: Powered by MediaPipe for high-performance and low-latency landmark detection.
- **Smooth Cursor Movement**: Implements linear interpolation (lerp) to reduce jitter and ensure precise navigation.
- **Gesture-based Clicking**: Perform a left click by bringing your index and middle fingers together (pinch gesture).
- **Resolution Scaling**: Automatically maps your camera frame to your screen's resolution.

## 🛠️ Requirements

- Python 3.7+
- OpenCV (`opencv-python`)
- MediaPipe (`mediapipe`)
- PyAutoGUI (`pyautogui`)
- NumPy (`numpy`)

## 📦 Installation

Clone the repository and install the dependencies:

```bash
pip install opencv-python mediapipe pyautogui numpy
```

## 🎮 How to Use

1.  Navigate to the project directory.
2.  Run the main controller:
    ```bash
    python virtual_mouse.py
    ```
3.  **Gestures**:
    -   **Move Cursor**: Raise your **index finger** only.
    -   **Left Click**: Raise **both index and middle fingers** and move them close together until they "pinch".
    -   **Quit**: Press **'q'** on your keyboard to exit the application.

## 🏗️ Project Structure

- `hand_tracking.py`: A reusable module containing the `HandDetector` class.
- `virtual_mouse.py`: The main script that integrates hand tracking with mouse control.

## ⚠️ Notes

- Ensure you are in a well-lit environment for optimal tracking performance.
- The `frame_r` (Frame Reduction) variable in `virtual_mouse.py` defines the "active area" on your camera frame to make it easier to reach screen corners.

---
Built with ❤️ using MediaPipe and OpenCV.
