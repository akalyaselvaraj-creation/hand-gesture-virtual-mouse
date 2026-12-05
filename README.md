# Hand Gesture Controlled Virtual Mouse

A Python computer-vision project that controls basic mouse actions using hand gestures captured through a webcam.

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

OpenCV captures webcam frames and converts them to RGB. MediaPipe Hands detects up to one hand and returns 21 landmarks. The program calculates selected finger angles and the distance between the thumb and index-finger base, then compares those values with fixed thresholds to choose a mouse action.

**Machine-learning clarification:** MediaPipe performs the hand-landmark detection. The gesture-to-action logic in this project is threshold/rule-based; this repository does not train a separate gesture-classification model.

## Gesture controls

| Action | Gesture condition in the source code |
|---|---|
| Pointer movement | Thumb-to-index-base distance below 50 and index-finger angle above 90° |
| Left click | Index angle below 50°, middle angle above 90°, distance above 50 |
| Right click | Middle angle below 50°, index angle above 90°, distance above 50 |
| Double click | Both angles below 50° and distance above 50 |
| Screenshot | Both angles below 50° and distance below 50 |

These are the original implementation's thresholds. Results can vary with camera position, lighting, hand size and distance from the camera.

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

## Run locally

Python 3.10–3.12 is recommended.

1. Clone the repository:

   ```bash
   git clone https://github.com/akalyaselvaraj-creation/hand-gesture-virtual-mouse.git
   cd hand-gesture-virtual-mouse
   ```

2. Create and activate a virtual environment (recommended).

   Windows:
   ```bash
   python -m venv .venv
   .venv\\Scripts\\activate
   ```

   macOS / Linux:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the application:

   ```bash
   python main.py
   ```

Allow webcam access if prompted. Press **q** while the OpenCV preview window is focused to stop the application.

## Jupyter Notebook

The notebook is available at [notebooks/hand_gesture_virtual_mouse.ipynb](notebooks/hand_gesture_virtual_mouse.ipynb).

[Open it in Google Colab](https://colab.research.google.com/github/akalyaselvaraj-creation/hand-gesture-virtual-mouse/blob/main/notebooks/hand_gesture_virtual_mouse.ipynb).

The notebook includes the helper functions and a small calculation test. The complete live webcam/mouse-control portion requires a local desktop session. A hosted Colab runtime generally cannot control your personal computer's mouse or directly access its local webcam.

To run locally:
1. Download or clone the repository.
2. Open the notebook from the repository's `notebooks` folder in Jupyter.
3. Run the cells from top to bottom.
4. Run the final webcam cell only when you are ready for the program to move/click the mouse.

## Notes and limitations

- A webcam and graphical desktop session are required for the live demo.
- This program can move and click the actual mouse. Keep your hand away from the camera or stop the program if movement becomes unexpected.
- Operating-system permissions may be required for accessibility/input control and screenshots.
- The current gesture logic uses fixed thresholds and may need calibration.
- This is an educational prototype, not an accessibility-certified input device.

## Future improvements

- Add gesture calibration and pointer smoothing.
- Add a pause/resume gesture and emergency stop.
- Separate webcam capture, gesture recognition and mouse control into modules.
- Evaluate accuracy across different lighting and camera conditions.
- Add automated tests for gesture decisions.

## License

MIT License. See [LICENSE](LICENSE).
