"""Helpers required by evaluation/eval_test.py."""

from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image


def prediction_name(image_id: str) -> str:
    return f"out_{image_id}.png"


def load_class_ids(path: Path) -> np.ndarray:
    with Image.open(path) as image:
        array = np.array(image)
    if array.ndim == 3:
        array = array[..., 0]
    return array
