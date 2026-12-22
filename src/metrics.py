"""Binary mask metrics required by evaluation/eval_test.py."""

from __future__ import annotations

import numpy as np

METRIC_KEYS = ("iou", "f1", "precision", "recall", "accuracy")


def score_pair(gt: np.ndarray, pred: np.ndarray) -> dict[str, float | int]:
    gt_b = np.asarray(gt).astype(bool)
    pred_b = np.asarray(pred).astype(bool)
    tp = int(np.logical_and(gt_b, pred_b).sum())
    fp = int(np.logical_and(~gt_b, pred_b).sum())
    fn = int(np.logical_and(gt_b, ~pred_b).sum())
    tn = int(np.logical_and(~gt_b, ~pred_b).sum())
    gt_pixels = int(gt_b.sum())
    pred_pixels = int(pred_b.sum())
    total = tp + fp + fn + tn

    if gt_pixels == 0 and pred_pixels == 0:
        scores = {key: 1.0 for key in METRIC_KEYS}
        scores["gt_pixels"] = 0
        return scores

    union = tp + fp + fn
    iou = tp / union if union else 1.0
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = (2 * tp) / (2 * tp + fp + fn) if (2 * tp + fp + fn) else 1.0
    accuracy = (tp + tn) / total if total else 1.0
    return {
        "iou": float(iou),
        "f1": float(f1),
        "precision": float(precision),
        "recall": float(recall),
        "accuracy": float(accuracy),
        "gt_pixels": gt_pixels,
    }


def mean_metrics(rows: list[dict]) -> dict[str, float | None]:
    if not rows:
        return {key: None for key in METRIC_KEYS}
    return {key: float(np.mean([row[key] for row in rows])) for key in METRIC_KEYS}
