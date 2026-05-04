# Resolution: 854 × 480
# Resolution: 1280 × 720
# Resolution: 1920 × 1080

import subprocess
import os

def convert_video(input_path):
    base, ext = os.path.splitext(input_path)

    output_480 = f"{base}_480p.mp4"
    output_720 = f"{base}_720p.mp4"
    output_360 = f"{base}_360p.mp4"

    try:
        # 480p
        subprocess.run([
            "ffmpeg", "-i", input_path,
            "-vf", "scale=854:480",
            "-c:v", "libx264",
            "-preset", "fast",
            "-crf", "23",
            "-c:a", "aac",
            output_480
        ], check=True)

        # 720p
        subprocess.run([
            "ffmpeg", "-i", input_path,
            "-vf", "scale=1280:720",
            "-c:v", "libx264",
            "-preset", "fast",
            "-crf", "23",
            "-c:a", "aac",
            output_720
        ], check=True)

        # 1080p
        subprocess.run([
            "ffmpeg", "-i", input_path,
            "-vf", "scale=640:360",
            "-c:v", "libx264",
            "-preset", "fast",
            "-crf", "23",
            "-c:a", "aac",
            output_360
        ], check=True)

    except subprocess.CalledProcessError as e:
        print("FFmpeg error:", e)
        return None, None, None

    return output_480, output_720, output_360