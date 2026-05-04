from moviepy.video.io.VideoFileClip import VideoFileClip
from moviepy.video.fx.Resize import Resize
import os

def converting_for_download(file_path, height=720):
    clip = VideoFileClip(file_path)

    # Apply resize effect
    new_clip = Resize(height=height).apply(clip)

    base_name = os.path.splitext(file_path)[0]
    output_path = f"{base_name}_{height}p.mp4"

    new_clip.write_videofile(
        output_path,
        bitrate="5000k",
        codec="libx264",
        audio_codec="aac"
    )

    clip.close()
    new_clip.close()

    return output_path