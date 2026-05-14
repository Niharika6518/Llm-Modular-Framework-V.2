import json
import os
from datetime import datetime

LOG_DIR = "logs"

os.makedirs(LOG_DIR, exist_ok=True)


def log_experiment(prompt: str, output: str, expected: str, model: str):
    """
    Save experiment details as JSON
    """

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    file_path = os.path.join(LOG_DIR, f"log_{timestamp}.json")

    data = {
        "timestamp": datetime.now().isoformat(),
        "model": model,
        "prompt": prompt,
        "output": output,
        "expected": expected
    }

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    return file_path