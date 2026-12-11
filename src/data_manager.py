import json
import os
import sys


def _get_save_path() -> str:
    if sys.platform == "linux":
        save_path = os.path.join(
            os.path.expanduser("~"), ".local", "share", "BloodySea"
        )
    elif "win" in sys.platform:
        if os.getenv("APPDATA") is not None:
            save_path = os.path.join(os.getenv("APPDATA"), "BloodySea")
        else:
            return ""
    else:
        return ""

    return save_path


def save_data(data: dict, filename: str = "bloody_sea.save"):
    save_path = _get_save_path()

    os.makedirs(save_path, exist_ok=True)

    with open(os.path.join(save_path, filename), "w", encoding="UTF-8") as f:
        json.dump(data, f)


def load_data(filename: str = "bloody_sea.save") -> dict:
    save_path = _get_save_path()

    os.makedirs(save_path, exist_ok=True)

    try:
        with open(os.path.join(save_path, filename), "r", encoding="UTF-8") as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
        return {}


if __name__ == "__main__":
    save_data({"text": "testing save system"})
    print("saved")

    data = load_data()
    data["status"] = "works"
    save_data(data)

    print(load_data())
