# Hand Gesture Controlled Virtual Mouse

A Python computer-vision project that lets you control basic mouse actions using hand gestures captured through a webcam.

## Features

- Move the mouse pointer using the index finger
- Perform left-click and right-click gestures
- Perform a double-click gesture
- Capture a screenshot using a hand gesture
- Visualize detected hand landmarks in the webcam window

## Technology stack

- Python
- OpenCV — webcam capture and image processing
- MediaPipe Hands — hand landmark detection
- NumPy — angle and distance calculations
- PyAutoGUI and pynput — desktop mouse and screenshot actions

## How it works

The webcam captures frames and OpenCV converts them to RGB before passing them to MediaPipe Hands. MediaPipe returns 21 hand landmarks. The program uses selected landmark coordinates to calculate finger angles and the distance between the thumb and index-finger region. Fixed thresholds map those measurements to mouse actions.

**Machine-learning clarification:** MediaPipe performs the hand-landmark detection. The gesture-to-action logic in this project is threshold/rule-based; this repository does not train a separate gesture-classification model.

## Gesture controls

| Action | Gesture condition in the source code |
|---|---|
| Pointer movement | Thumb-to-index-base distance below 50 and index-finger angle above 90° |
| Left click | Index angle below 50°, middle angle above 90°, distance above 50 |
| Right click | Middle angle below 50°, index angle above 90°, distance above 50 |
| Double click | Both angles below 50° and distance above 50 |
| Screenshot | Both angles below 50° and distance below 50 |

The values are the thresholds used by the current implementation. Gesture reliability can vary with camera position, lighting, hand size, and distance from the camera.

## Project structure

```text
hand-gesture-virtual-mouse/
├── main.py
├── util.py
├── requirements.txt
├── notebooks/
│   └── hand_gesture_virtual_mouse.ipynb
├── .gitignore
└── README.md
```

## Setup and run

### 1. Clone the repository

```bash
git clone https://github.com/akalyaselvaraj-creation/hand-gesture-virtual-mouse.git
cd hand-gesture-virtual-mouse
```

### 2. Create and activate a virtual environment (recommended)

Windows:
```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run

```bash
python main.py
```

Allow webcam access if prompted. Press **q** while the webcam window is focused to quit.

## Notebook

Open the original Jupyter notebook in Google Colab:

[Open hand_gesture_virtual_mouse.ipynb in Google Colab](https://colab.research.google.com/github/akalyaselvaraj-creation/hand-gesture-virtual-mouse/blob/main/notebooks/hand_gesture_virtual_mouse.ipynb)

**Important:** Colab is useful for viewing and studying the notebook, but a hosted Colab runtime generally cannot control your personal computer's local mouse or directly access its webcam like a local desktop process. For the full live mouse-control experience, run the project locally.

## Notes and limitations

- A webcam and a graphical desktop session are required.
- The project controls the computer's mouse. Keep your hand away from the camera or stop the program if pointer movement becomes unexpected.
- Operating-system permissions may be required for accessibility/input control and screenshots.
- The current implementation uses fixed thresholds and may need calibration for different users and environments.
- This is an educational prototype, not an accessibility-certified input device.

## Future improvements

- Add gesture calibration and smoothing to reduce pointer jitter.
- Add a pause/resume gesture and an emergency stop.
- Separate gesture detection, input control, and webcam handling into modules.
- Evaluate gesture accuracy across different lighting and camera conditions.
- Add automated tests for angle, distance, and gesture decision logic.

## License

This project is shared under the MIT License. See [LICENSE](LICENSE).
