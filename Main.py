import cv2
import os

# Open video
video = cv2.VideoCapture("movie.mp4")

# Create folder called frames
os.makedirs("frames", exist_ok=True)

frame_count = 0

while True:

    # Read one frame
    success, frame = video.read()

    # Stop if video ends
    if not success:
        break

    # Save every 30th frame
    if frame_count % 30 == 0:

        filename = f"frames/frame_{frame_count}.jpg"

        cv2.imwrite(filename, frame)

        print(f"Saved {filename}")

    frame_count += 1

video.release()

print("Done!")
