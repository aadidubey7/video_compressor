import subprocess
import json

def get_video_duration(input_file: str) -> float:
    """
    Uses ffprobe to get the video duration in seconds.
    """
    try:
        cmd = [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "json", input_file
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        data = json.loads(result.stdout)
        return float(data["format"]["duration"])
    except Exception:
        return 0.0


def build_ffmpeg_command(input_file: str, settings):
    """
    Builds the FFmpeg command for compression.
    """
    cmd = ["ffmpeg", "-y", "-i", input_file]

    # Resolution
    if settings.resolution == "1080p":
        cmd += ["-vf", "scale=-1:1080"]
    elif settings.resolution == "720p":
        cmd += ["-vf", "scale=-1:720"]
    elif settings.resolution == "480p":
        cmd += ["-vf", "scale=-1:480"]

    # CRF
    cmd += ["-c:v", "libx264", "-crf", str(settings.crf), "-preset", "medium"]

    # Audio
    cmd += ["-c:a", "aac", "-b:a", "128k"]

    cmd += [settings.output_path]
    return cmd


def run_ffmpeg(command, on_progress=None):
    """
    Runs FFmpeg as a subprocess and captures progress.
    """
    process = subprocess.Popen(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        universal_newlines=True,
        bufsize=1
    )

    for line in process.stderr:
        if "time=" in line and on_progress:
            on_progress(line)

    process.wait()
    return process.returncode == 0
