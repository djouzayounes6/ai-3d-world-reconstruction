"""End-to-end video to explorable 3D scene pipeline."""
import numpy as np

from src.depth import estimate_depth
from src.frames import sample_video
from src.mesh import fuse_clouds
from src.pointcloud import depth_to_points


def reconstruct(video_path, stride=10):
    clouds = []
    for _, frame in sample_video(video_path, stride=stride):
        clouds.append(depth_to_points(estimate_depth(frame)))
    return fuse_clouds(clouds)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("video")
    args = parser.parse_args()
    points = reconstruct(args.video)
    print(f"reconstructed {len(points)} points")
    np.save("scene_points.npy", points)
