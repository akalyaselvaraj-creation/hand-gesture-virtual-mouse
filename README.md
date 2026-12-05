# Hand Gesture Controlled Virtual Mouse

A Python computer-vision project that uses webcam-based hand tracking to perform basic desktop mouse actions through hand gestures.

## Features

- Move the mouse pointer using the index-finger tip.
- Trigger left-click and right-click actions.
- Trigger a double-click.
- Capture a screenshot with a hand gesture.
- Display detected hand landmarks in the webcam preview.

## How it works

1. OpenCV captures frames from the computer's webcam and prepares them for processing.
2. MediaPipe Hands detects one hand and provides its 21 landmark coordinates.
3. NumPy-based helper functions calculate finger angles and distances.
4. The notebook compares these measurements with fixed thresholds to select a mouse action.
5. PyAutoGUI and pynput perform desktop actions such as pointer movement, clicking and screenshots.

**AI/ML note:** MediaPipe provides the hand-landmark detection model. The gesture-to-action decisions in this project are rule-based and use angle/distance thresholds; this project does not train a separate gesture-classification model.

## Gesture actions

| Action | Condition used in the notebook |
|---|---|
| Pointer movement | Thumb-to-index-base distance below 50 and index-finger angle above 90° |
| Left click | Index-finger angle below 50°, middle-finger angle above 90°, and distance above 50 |
| Right click | Middle-finger angle below 50°, index-finger angle above 90°, and distance above 50 |
| Double click | Both finger angles below 50° and distance above 50 |
| Screenshot | Both finger angles below 50° and distance below 50 |

These are the thresholds currently written in the notebook. Gesture recognition can vary with lighting, camera placement and hand position.

## Repository structure

```text
hand-gesture-virtual-mouse/
├── notebooks/
│   ├── main.ipynb
│   └── util.ipynb
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## Tech stack

- Python
- OpenCV
- MediaPipe
- NumPy
- PyAutoGUI
- pynput
- Jupyter Notebook

## Setup

Python 3.10–3.12 is a suggested starting point. MediaPipe version compatibility can depend on the Python version and operating system.

1. Clone this repository:

   ```bash
   git clone https://github.com/akalyaselvaraj-creation/hand-gesture-virtual-mouse.git
   cd hand-gesture-virtual-mouse
   ```

2. (Recommended) Create and activate a virtual environment:

   **Windows**
   ```bash
   python -m venv .venv
   .venv\\Scripts\\activate
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Launch Jupyter:

   ```bash
   jupyter notebook
   ```

5. Open `notebooks/main.ipynb` and run its cells in order. Review the code before running the live webcam section.

## Notebooks

- [main.ipynb — hand tracking and virtual mouse](notebooks/main.ipynb)
- [util.ipynb — angle and distance helper functions](notebooks/util.ipynb)

The main notebook currently contains `import util`. A Jupyter notebook named `util.ipynb` is not automatically importable as a Python module named `util`. Before running `main.ipynb`, make the helper functions available as `util.py` in the notebook's working directory, or adapt the main notebook to define/use those helpers directly. The repository intentionally documents the files as they currently exist rather than claiming this import step is already resolved.

## Important notes

- A webcam and a local graphical desktop session are required for live mouse control.
- The program can move and click your real mouse and save screenshots. Close other work and test carefully.
- Stop the webcam loop with **q** when the preview window is focused.
- Operating-system permissions may be needed for camera, accessibility/input control and screenshots.
- Hosted notebook services such as Google Colab generally cannot control your personal computer's mouse directly.

## Future improvements

- Make the notebook self-contained by removing the external `util` module dependency.
- Add pointer smoothing, gesture calibration and a pause/emergency-stop gesture.
- Add tests for gesture conditions and evaluate performance in different lighting conditions.

## License

This project is released under the MIT License. See [LICENSE](LICENSE).
