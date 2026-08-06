"""Tests for depth-to-point-cloud back-projection."""
from src.pointcloud import depth_to_points


def test_shape():
    points = depth_to_points([[1.0, 2.0], [3.0, 4.0]])
    assert points.shape == (4, 3)
