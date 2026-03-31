import json
import os

CONFIG_PATH = "data/config.json"

DEFAULT_CONFIG = {
    "topics": [
        "artificial intelligence",
        "machine learning",
        "deep learning",
        "generative artificial intelligence",
        "computer vision", 
        "natural language processing",
        "reinforcement learning"
    ],
    "papers_per_day": 3,
    "start_hour": 4,
    "end_hour": 23
}


def load_config():
    if not os.path.exists(CONFIG_PATH):
        save_config(DEFAULT_CONFIG)
        return DEFAULT_CONFIG

    with open(CONFIG_PATH, "r") as f:
        return json.load(f)


def save_config(config):
    with open(CONFIG_PATH, "w") as f:
        json.dump(config, f, indent=4)