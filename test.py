from config.config import Config, ConfigError
from storage.storage_manager import StorageManager
import threading
import time

def main():
    try:
        config = Config()
        cams = config.get_cameras_config()
        print("[INFO] Cameras loaded:", cams)
        managers = []
        threads = []
        for cam in cams:
            sm = StorageManager(cam, segment_time=60)
            t = threading.Thread(target=sm.start_recording, daemon=True)
            t.start()
            managers.append(sm)
            threads.append(t)
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n[INFO] Stopping all recordings...")
            for sm in managers:
                sm.stop_recording()
            for t in threads:
                t.join()

    except ConfigError as e:
        print("[ERROR]", e)
        exit(1)

if __name__ == "__main__":
    main()
