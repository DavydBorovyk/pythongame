from typing import List
from utils.exceptions import LevelLoadError

def load_level(filename: str) -> List[List[int]]:
    try:
        with open(filename, "r") as f:
            return [[int(c) for c in line.strip()] for line in f]
    except Exception as e:
        raise LevelLoadError("Level loading failed") from e

