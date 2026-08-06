"""Back-project depth maps into 3D point clouds."""
import numpy as np


def depth_to_points(depth, focal_length=500.0):
    height, width = depth.shape
    ys, xs = np.mgrid[0:height, 0:width]
    cx, cy = width / 2, height / 2
    z = depth.astype("float32")
    x = (xs - cx) * z / focal_length
    y = (ys - cy) * z / focal_length
    return np.stack([x, y, z], axis=-1).reshape(-1, 3)
