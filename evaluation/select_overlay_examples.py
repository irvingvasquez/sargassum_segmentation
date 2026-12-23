"""Keep the overlay examples where the models disagree the most.

Each model folder under evaluation/ is expected to contain overlays/overlay_{id}.png.
The sargassum paint is recovered by comparing each overlay with the original image.
An image scores higher when a larger fraction of its pixels is painted by some
models and left unpainted by others. The top matches are kept in every model
folder so the same scenes can be compared side by side.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from PIL import Image

REDNESS_GAIN = 40


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--evaluation",
        type=Path,
        default=Path(__file__).resolve().parent,
        help="Folder that contains one subdirectory per model",
    )
    parser.add_argument(
        "--images",
        type=Path,
        required=True,
        help="Folder with the original images, named {id}.jpg",
    )
    parser.add_argument("--keep", type=int, default=30)
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Delete overlays that are not among the selected images",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Selection json. Defaults to evaluation/overlay_selection.json",
    )
    return parser.parse_args()


def model_dirs(evaluation: Path) -> list[Path]:
    found = []
    for path in sorted(evaluation.iterdir()):
        if path.is_dir() and (path / "overlays").is_dir():
            found.append(path)
    if len(found) < 2:
        raise SystemExit(f"Need overlays from at least two models in {evaluation}")
    return found


def overlay_ids(model_dir: Path) -> set[str]:
    return {path.name[len("overlay_") : -4] for path in (model_dir / "overlays").glob("overlay_*.png")}


def load_rgb(path: Path) -> np.ndarray:
    with Image.open(path) as image:
        return np.array(image.convert("RGB"))


def original_path(images: Path, image_id: str) -> Path:
    for suffix in (".jpg", ".jpeg", ".png"):
        candidate = images / f"{image_id}{suffix}"
        if candidate.is_file():
            return candidate
    raise SystemExit(f"Original image not found for {image_id} in {images}")


def sargassum_mask(overlay: np.ndarray, original: np.ndarray) -> np.ndarray:
    if overlay.shape != original.shape:
        raise SystemExit(f"Overlay shape {overlay.shape} does not match image {original.shape}")
    painted = overlay.astype(np.int16)
    base = original.astype(np.int16)
    gain = (painted[..., 0] - painted[..., 1]) - (base[..., 0] - base[..., 1])
    return gain > REDNESS_GAIN


def score_image(masks: list[np.ndarray]) -> dict[str, float]:
    stacked = np.stack(masks, axis=0)
    votes = stacked.sum(axis=0)
    disagreed = (votes > 0) & (votes < len(masks))
    union = votes > 0
    intersection = votes == len(masks)
    union_count = int(union.sum())
    return {
        "disagree_fraction": float(disagreed.mean()),
        "disagree_pixels": int(disagreed.sum()),
        "union_pixels": union_count,
        "intersection_pixels": int(intersection.sum()),
        "disagree_of_union": float(disagreed.sum() / union_count) if union_count else 0.0,
    }


def rank_images(evaluation: Path, images: Path) -> tuple[list[str], list[dict]]:
    models = model_dirs(evaluation)
    common = set.intersection(*(overlay_ids(model) for model in models))
    if not common:
        raise SystemExit("No overlay ids are shared by every model")

    rows = []
    for image_id in sorted(common):
        original = load_rgb(original_path(images, image_id))
        masks = []
        for model in models:
            overlay = load_rgb(model / "overlays" / f"overlay_{image_id}.png")
            masks.append(sargassum_mask(overlay, original))
        scored = score_image(masks)
        rows.append({"id": image_id, **scored})

    rows.sort(key=lambda row: (-row["disagree_fraction"], -row["disagree_pixels"], row["id"]))
    return [model.name for model in models], rows


def image_digest(images: Path, image_id: str) -> str:
    return hashlib.sha256(original_path(images, image_id).read_bytes()).hexdigest()


def unique_selection(rows: list[dict], images: Path, keep: int) -> list[dict]:
    selected = []
    seen = set()
    for row in rows:
        digest = image_digest(images, row["id"])
        if digest in seen:
            continue
        seen.add(digest)
        selected.append(row)
        if len(selected) == keep:
            break
    if len(selected) < keep:
        raise SystemExit(f"Only {len(selected)} distinct images are available")
    return selected


def apply_selection(evaluation: Path, model_names: list[str], keep_ids: set[str]) -> int:
    removed = 0
    for name in model_names:
        overlay_dir = evaluation / name / "overlays"
        for path in overlay_dir.glob("overlay_*.png"):
            image_id = path.name[len("overlay_") : -4]
            if image_id not in keep_ids:
                path.unlink()
                removed += 1
    return removed


def main() -> None:
    args = parse_args()
    evaluation = args.evaluation.expanduser().resolve()
    images = args.images.expanduser().resolve()
    if args.keep < 1:
        raise SystemExit("--keep must be at least 1")
    if not images.is_dir():
        raise SystemExit(f"Images folder not found: {images}")

    model_names, rows = rank_images(evaluation, images)
    selected = unique_selection(rows, images, args.keep)
    keep_ids = {row["id"] for row in selected}
    report = {
        "models": model_names,
        "keep": args.keep,
        "n_compared": len(rows),
        "score": "disagree_fraction: pixels painted by some models and not by others, divided by image size",
        "selected": selected,
        "ranking": rows,
    }
    output = args.output.expanduser().resolve() if args.output else evaluation / "overlay_selection.json"
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    print(f"compared {len(rows)} images across {', '.join(model_names)}")
    print(f"{'rank':>4} {'id':<8} {'disagree':>10} {'pixels':>8}")
    for index, row in enumerate(selected, start=1):
        print(f"{index:4} {row['id']:<8} {row['disagree_fraction']:10.4f} {row['disagree_pixels']:8}")

    if args.apply:
        removed = apply_selection(evaluation, model_names, keep_ids)
        print(f"kept {len(keep_ids)} overlays per model; removed {removed} files")
    else:
        print("dry run: overlays were not deleted; pass --apply to keep only the selection")
    print(f"wrote {output}")


if __name__ == "__main__":
    main()
