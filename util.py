import numpy as np


def get_angle(a, b, c):
    """Calculate the angle (in degrees) formed by three 2D points."""
    radians = (
        np.arctan2(c[1] - b[1], c[0] - b[0])
        - np.arctan2(a[1] - b[1], a[0] - b[0])
    )
    angle = np.abs(np.degrees(radians))
    return angle


def get_distance(landmark_list):
    """Return the normalized distance between two landmark points."""
    if len(landmark_list) < 2:
        return None

    (x1, y1), (x2, y2) = landmark_list[0], landmark_list[1]
    distance = np.hypot(x2 - x1, y2 - y1)
    return np.interp(distance, [0, 1], [0, 1000])
