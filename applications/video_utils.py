import os
import subprocess
import sys
from pathlib import Path


def play_video(video_path: Path) -> None:
    absolute_path = str(video_path)

    if sys.platform == "win32":
        os.startfile(absolute_path)
    else:
        subprocess.Popen(["xdg-open", absolute_path])


def close_video() -> None:
    if sys.platform == "win32":
        subprocess.run(
            ["taskkill", "/IM", "Video.UI.exe", "/F"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False
        )