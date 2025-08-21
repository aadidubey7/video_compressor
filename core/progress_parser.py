import re

# Regex to capture time=hh:mm:ss
time_pattern = re.compile(r"time=(\d+):(\d+):(\d+\.\d+)")

def parse_progress(line: str):
    """
    Parse FFmpeg stderr line and return progress percentage if possible.
    For now, just prints the timestamp.
    """
    match = time_pattern.search(line)
    if match:
        hours, minutes, seconds = match.groups()
        total_seconds = int(hours) * 3600 + int(minutes) * 60 + float(seconds)
        return total_seconds
    return None
