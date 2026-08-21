"""
Installer Setup & Configuration Script (ISS)
Manages build flags and installer creation metadata for Memory Match Game.
"""

import json
import os

def load_installer_config():
    config_path = os.path.join(os.path.dirname(__file__), "Additional Files", "config.json")
    if os.path.exists(config_path):
        with open(config_path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

if __name__ == "__main__":
    cfg = load_installer_config()
    print(f"Installer setup configuration loaded for {cfg.get('app_name', 'Memory Match Game')} v{cfg.get('version', '1.0.0')}")
