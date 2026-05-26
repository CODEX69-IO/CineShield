import vlc
import time
import threading

# Load blocked scenes from file
blocked_scenes = []

with open("merged_scenes.txt", "r") as file:

    for line in file:

        start, end = map(float, line.strip().split())

        blocked_scenes.append((start, end))

print("Loaded scenes:")
print(blocked_scenes)

# Create VLC player
player = vlc.MediaPlayer("movie.mp4")

# Start video
player.play()

time.sleep(2)

# Background skip checker
def monitor_video():

    while True:

        current_time = player.get_time() / 1000

        for start, end in blocked_scenes:

            # Small buffer added
            if start <= current_time <= end:

                print(f"\nSkipping {start}s → {end}s")

                player.set_time(int((end + 0.5) * 1000))

        time.sleep(0.5)

# Run monitoring in separate thread
monitor_thread = threading.Thread(target=monitor_video)

monitor_thread.daemon = True

monitor_thread.start()

# Keep player alive
while True:
    time.sleep(1)