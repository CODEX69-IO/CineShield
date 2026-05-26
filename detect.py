from nudenet import NudeDetector
import os

# Load AI model
detector = NudeDetector()

# Folder containing frames
frames_folder = "frames"

# Read all frame images
frames = os.listdir(frames_folder)

for frame_name in frames:

    frame_path = os.path.join(frames_folder, frame_name)

    # AI checks image
    result = detector.detect(frame_path)

    print(f"\nFrame: {frame_name}")

    print(result)