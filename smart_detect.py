from nudenet import NudeDetector
import os
import cv2

# Load AI detector
detector = NudeDetector()

# Load video to get FPS
video = cv2.VideoCapture("movie.mp4")

fps = video.get(cv2.CAP_PROP_FPS)

print("FPS:", fps)

frames_folder = "frames"

frames = os.listdir(frames_folder)

for frame_name in frames:

    frame_path = os.path.join(frames_folder, frame_name)

    result = detector.detect(frame_path)

    # If AI detects something
    if len(result) > 0:

        # Extract frame number
        frame_number = int(
            frame_name.split("_")[1].split(".")[0]
        )

        # Convert to seconds
        timestamp = frame_number / fps

        print("\n===================================")
        print("Sensitive content detected!")
        print("Frame:", frame_name)
        print("Timestamp:", round(timestamp, 2), "seconds")
        print("Detection:", result)
     
        with open("timestamps.txt", "a") as file:
                file.write(str(timestamp) + "\n")