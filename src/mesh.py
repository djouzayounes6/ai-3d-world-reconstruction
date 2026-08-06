"""Fuse point clouds and export a mesh-ready scene."""
import numpy as np


def fuse_clouds(clouds, voxel_size=0.05):
    points = np.concatenate(clouds, axis=0) if clouds else np.empty((0, 3))
    if len(points) == 0:
        return points
    voxels = np.floor(points / voxel_size).astype("int64")
    _, indices = np.unique(voxels, axis=0, return_index=True)
    return points[np.sort(indices)]
