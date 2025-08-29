import subprocess
import os

# Config
RTSP_URL = "rtsp://innover_office:innover_office@192.168.1.34:554/stream1"
OUTPUT_DIR = "recordings"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# ffmpeg command as list
cmd = [
    "ffmpeg",
    "-hide_banner",
    "-y",
    "-loglevel", "error",
    "-rtsp_transport", "tcp",
    "-use_wallclock_as_timestamps", "1",
    "-i", RTSP_URL,
    "-vcodec", "copy",
    "-acodec", "copy",
    "-f", "segment",
    "-reset_timestamps", "1",
    "-segment_time", "60",          # 900 sec = 15 min
    "-segment_format", "mkv",
    "-segment_atclocktime", "1",
    "-strftime", "1",
    os.path.join(OUTPUT_DIR, "%Y%m%dT%H%M%S.mkv")
]

print("[INFO] Starting recording... Press CTRL+C to stop.")
subprocess.run(cmd)
