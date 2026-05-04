import subprocess
import json
import os

def has_audio(input_path):
    command = [
        "ffprobe",
        "-v", "error",
        "-select_streams", "a",
        "-show_entries", "stream=index",
        "-of", "json",
        input_path
    ]

    result = subprocess.run(command, capture_output=True, text=True)
    data = json.loads(result.stdout)

    return len(data.get("streams", [])) > 0





def convert_to_hls(input_path, output_dir):
    os.makedirs(output_dir, exist_ok=True)

    for i in range(3):
        os.makedirs(f"{output_dir}/v{i}", exist_ok=True)

    audio_exists = has_audio(input_path)

    command = [
        "ffmpeg", "-y", "-i", input_path,

        "-filter_complex",
        "[0:v]split=3[v1][v2][v3];"
        "[v1]scale=640:360[v1out];"
        "[v2]scale=854:480[v2out];"
        "[v3]scale=1280:720[v3out]",

        # VIDEO STREAMS
        "-map", "[v1out]", "-c:v:0", "libx264", "-b:v:0", "800k",
        "-map", "[v2out]", "-c:v:1", "libx264", "-b:v:1", "1400k",
        "-map", "[v3out]", "-c:v:2", "libx264", "-b:v:2", "2800k",
    ]

    if audio_exists:
        
        command += [
            "-map", "0:a:0",
            "-map", "0:a:0",
            "-map", "0:a:0",

            "-c:a:0", "aac", "-b:a:0", "128k",
            "-c:a:1", "aac", "-b:a:1", "128k",
            "-c:a:2", "aac", "-b:a:2", "128k",
        ]

    command += [
        "-f", "hls",
        "-hls_time", "4",
        "-hls_playlist_type", "vod",

        "-g", "48",
        "-keyint_min", "48",
        "-sc_threshold", "0",

        "-hls_segment_filename", f"{output_dir}/v%v/segment_%03d.ts",
        "-master_pl_name", "master.m3u8",
    ]

   
    if audio_exists:
        command += [
            "-var_stream_map",
            "v:0,a:0 v:1,a:1 v:2,a:2"
        ]
    else:
        command += [
            "-var_stream_map",
            "v:0 v:1 v:2"
        ]

    command += [
        f"{output_dir}/v%v/index.m3u8"
    ]

    result = subprocess.run(command, capture_output=True, text=True)

    print("STDERR:\n", result.stderr)

    if result.returncode != 0:
        raise Exception("FFmpeg failed")