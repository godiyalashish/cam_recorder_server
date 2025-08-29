import json

class CameraManager:
    def __init__(self, config_path="config/config.json"):
        with open(config_path) as f:
            self.data = json.load(f)

    def get_cameras(self):
        return self.data["cameras"]

    def get_camera_by_name(self, name):
        for cam in self.data["cameras"]:
            if cam["name"] == name:
                return cam
        return None

camera_manager = CameraManager()