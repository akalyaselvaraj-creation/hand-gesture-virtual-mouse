"""Geometry helpers for the hand-gesture virtual mouse."""

import numpy as np


def get_angle(a, b, c):
    """Return the angle ABC in degrees, in the range [0, 180]."""
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    c = np.asarray(c, dtype=float)
    radians = (
        np.arctan2(c[1] - b[1], c[0] - b[0])
        - np.arctan2(a[1] - b[1], a[0] - b[0])
    )
    angle = abs(float(np.degrees(radians)))
    return 360.0 - angle if angle > 180.0 else angle


def get_distance(landmark_list):
    """Return the original project distance scale (0..1000) for two points.

    The landmarks are normalized image coordinates, so a unit distance maps
    to 1000. Returns None when fewer than two points are supplied.
    """
    if landmark_list is None or len(landmark_list) < 2:
        return None
    (x1, y1), (x2, y2) = landmark_list[0], landmark_list[1]
    length = float(np.hypot(x2 - x1, y2 - y1))
    return float(np.interp(length, [0.0, 1.0], [0.0, 1000.0]))
