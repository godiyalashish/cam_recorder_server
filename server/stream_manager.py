import cv2

class streamManager:
    __init__(self, camera_config):
        self.name = camera_config["name"]
        self.url = f"rtsp://{cam_cfg['user']}:{cam_cfg['password']}@{cam_cfg['ip']}:{cam_cfg['port']}{cam_cfg['path']}"
        self.capture = cv2.VideoCapture(self.url)
    
    def get_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            return None
        _, jpeg = cv2.imencode(".jpg", frame)
        return jpeg.tobytes()

stream_manager = streamManager()