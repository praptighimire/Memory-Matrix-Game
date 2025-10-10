# pattern.py
import random
from config import GRID_SIZE

def generate_pattern(length):
    pattern = set()
    while len(pattern) < length:
        tile = (random.randint(0, GRID_SIZE - 1), random.randint(0, GRID_SIZE - 1))
        pattern.add(tile)
    return list(pattern)
