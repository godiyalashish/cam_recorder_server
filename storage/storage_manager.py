import subprocess
import time
from pathlib import Path

class StorageManager:
    def __init__(self, camera_config, base_output_dir="recordings", segment_time=60):

        self.camera = camera_config
        self.rtsp_url = self.build_rtsp_url()
        self.base_output_dir = Path(base_output_dir)
        self.cam_name = camera_config["name"]
        self.segment_time = segment_time

        self.cam_dir = self.base_output_dir/self.cam_name
        self.cam_dir.mkdir(parents=True, exist_ok=True)

        self.running = False

    def build_rtsp_url(self):
        return f'rtsp://{self.camera["user"]}:{self.camera["password"]}@{self.camera["ip"]}:{self.camera["port"]}{self.camera["path"]}'
    
    def _build_ffmpeg_cmd(self):
        return [
            "ffmpeg",
            "-hide_banner",
            "-y",
            "-loglevel", "error",
            "-rtsp_transport", "tcp",
            "-use_wallclock_as_timestamps", "1",
            "-i", self.rtsp_url,
            "-vcodec", "copy",
            "-acodec", "copy",
            "-f", "segment",
            "-reset_timestamps", "1",
            "-segment_time", str(self.segment_time),
            "-segment_format", "mkv",
            "-segment_atclocktime", "1",
            "-strftime", "1",
            str(self.cam_dir / "%Y%m%dT%H%M%S.mkv"),
        ]
    
    def start_recording(self):
        self.running = True

        while self.running:
            cmd = self._build_ffmpeg_cmd()
            process = subprocess.Popen(cmd)
            process.wait()
            print('File completed or error occurred, restarting in 5 seconds...')
            if not self.running:
                break
            time.sleep(5)
    
    def stop_recording(self):
        self.running = False