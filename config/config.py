import json
import os


class ConfigError(Exception):
    """Custom exception for config validation errors"""
    pass


class Config:
    def __init__(self, config_path="config/config.json"):
        print('config.py called')
        self.CONFIG_PATH = config_path
        self.CAMERAS_CONFIG = []
        self.read_config()
        self.validate_config()

    def read_config(self):
        if not os.path.exists(self.CONFIG_PATH):
            raise ConfigError(f"Config file not found at {self.CONFIG_PATH}")
        with open(self.CONFIG_PATH, "r") as f:
            data = json.load(f)
        self.CAMERAS_CONFIG = data.get("cameras", [])

    def validate_config(self):
        if not self.CAMERAS_CONFIG:
            raise ConfigError("No cameras found in config.json")

        for cam in self.CAMERAS_CONFIG:
            for field, value in cam.items():
                if isinstance(value, str) and value.strip().startswith("<"):
                    raise ConfigError(
                        f"Camera '{cam.get('name','UNKNOWN')}' has placeholder value for '{field}'. "
                        f"Please update config.json."
                    )
                if field in ["name", "ip", "path", "port"] and not value:
                    raise ConfigError(
                        f"Camera config missing required field '{field}' for camera {cam}"
                    )

    def get_cameras_config(self):
        return self.CAMERAS_CONFIG

    def get_camera_by_name(self, name):
        for cam in self.CAMERAS_CONFIG:
            if cam["name"] == name:
                return cam
        return None
