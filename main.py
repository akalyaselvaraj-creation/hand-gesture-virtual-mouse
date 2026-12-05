"""Hand-gesture controlled virtual mouse.

Run from a local desktop session with webcam and accessibility permissions.
Press q in the OpenCV preview window to stop.
"""

import time
from pathlib import Path

import cv2
import mediapipe as mp
import pyautogui
from pynput.mouse import Button, Controller

import util

mouse = Controller()
screen_width, screen_height = pyautogui.size()
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    model_complexity=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7,
    max_num_hands=1,
)


def find_finger_tip(processed):
    """Return the index-finger tip landmark, or None if no hand is detected."""
    if not processed or not processed.multi_hand_landmarks:
        return None
    return processed.multi_hand_landmarks[0].landmark[
        mp_hands.HandLandmark.INDEX_FINGER_TIP
    ]


def move_mouse(index_finger_tip):
    """Map the normalized index-finger tip to the desktop screen."""
    if index_finger_tip is None:
        return
    x = max(0, min(screen_width - 1, int(index_finger_tip.x * screen_width)))
    y = max(0, min(screen_height - 1, int(index_finger_tip.y * screen_height)))
    pyautogui.moveTo(x, y)


def _finger_angles(landmark_list):
    index_angle = util.get_angle(landmark_list[5], landmark_list[6], landmark_list[8])
    middle_angle = util.get_angle(landmark_list[9], landmark_list[10], landmark_list[12])
    return index_angle, middle_angle


def is_left_click(landmark_list, thumb_index_dist):
    index_angle, middle_angle = _finger_angles(landmark_list)
    return index_angle < 50 and middle_angle > 90 and thumb_index_dist > 50


def is_right_click(landmark_list, thumb_index_dist):
    index_angle, middle_angle = _finger_angles(landmark_list)
    return middle_angle < 50 and index_angle > 90 and thumb_index_dist > 50


def is_double_click(landmark_list, thumb_index_dist):
    index_angle, middle_angle = _finger_angles(landmark_list)
    return index_angle < 50 and middle_angle < 50 and thumb_index_dist > 50


def is_screenshot(landmark_list, thumb_index_dist):
    index_angle, middle_angle = _finger_angles(landmark_list)
    return index_angle < 50 and middle_angle < 50 and thumb_index_dist < 50


def detect_gesture(frame, landmark_list, processed):
    """Execute one gesture action using the original threshold-based rules."""
    if len(landmark_list) < 21:
        return
    index_tip = find_finger_tip(processed)
    thumb_index_dist = util.get_distance([landmark_list[4], landmark_list[5]])
    if thumb_index_dist is None:
        return

    if (
        thumb_index_dist < 50
        and util.get_angle(landmark_list[5], landmark_list[6], landmark_list[8]) > 90
    ):
        move_mouse(index_tip)
    elif is_left_click(landmark_list, thumb_index_dist):
        mouse.click(Button.left)
        cv2.putText(frame, "Left Click", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    elif is_right_click(landmark_list, thumb_index_dist):
        mouse.click(Button.right)
        cv2.putText(frame, "Right Click", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    elif is_double_click(landmark_list, thumb_index_dist):
        pyautogui.doubleClick()
        cv2.putText(frame, "Double Click", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)
    elif is_screenshot(landmark_list, thumb_index_dist):
        output_dir = Path("outputs")
        output_dir.mkdir(exist_ok=True)
        screenshot_path = output_dir / f"gesture_screenshot_{int(time.time())}.png"
        pyautogui.screenshot().save(screenshot_path)
        cv2.putText(frame, "Screenshot Taken", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)


def main():
    """Start webcam tracking. This controls the real desktop mouse."""
    draw = mp.solutions.drawing_utils
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        cap.release()
        raise RuntimeError("Could not open webcam. Check camera connection/permissions.")

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Warning: webcam frame could not be read; stopping.")
                break
            frame = cv2.flip(frame, 1)
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            processed = hands.process(rgb_frame)

            landmark_list = []
            if processed.multi_hand_landmarks:
                hand_landmarks = processed.multi_hand_landmarks[0]
                draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                landmark_list = [(lm.x, lm.y) for lm in hand_landmarks.landmark]

            detect_gesture(frame, landmark_list, processed)
            cv2.imshow("Hand Gesture Virtual Mouse - press q to quit", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()
        hands.close()


if __name__ == "__main__":
    main()
