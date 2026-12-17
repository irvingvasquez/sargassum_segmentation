"""Score saved masks on the test split.

The folder must contain one prediction per test image, named out_{id}.png.
That file is the sargassum mask. Other classes use out_{id}_{name}.png when
those files are present. The manifest decides which images belong to the test
split and where the ground truth lives.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.data import load_class_ids, prediction_name
from src.metrics import METRIC_KEYS, mean_metrics, score_pair

# Raw ids stored in the mask's red channel. Names match the v28 manifest.
CLASSES = [
    {"id": 0, "name": "background"},
    {"id": 16, "name": "sand"},
    {"id": 21, "name": "vegetation"},
    {"id": 23, "name": "sky"},
    {"id": 24, "name": "person"},
    {"id": 30, "name": "sea"},
    {"id": 101, "name": "sargassum"},
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--folder", required=True, type=Path, help="Folder with out_{id}.png predictions")
    parser.add_argument("--manifest", required=True, type=Path, help="dataset_manifest json")
    parser.add_argument("--split", default="test")
    parser.add_argument("--output", default=None, help="Report json. Defaults to the folder.")
    return parser.parse_args()


def class_prediction_name(image_id: str, class_name: str) -> str:
    if class_name == "sargassum":
        return prediction_name(image_id)
    return f"out_{image_id}_{class_name}.png"


def load_binary(path: Path) -> np.ndarray:
    with Image.open(path) as image:
        array = np.array(image)
    if array.ndim == 3:
        array = array[..., 0]
    return array > 0


def test_items(manifest_path: Path, split: str) -> tuple[Path, list[dict]]:
    payload = json.loads(manifest_path.read_text())
    data_dir = manifest_path.parent
    items = [
        item
        for item in payload["items"]
        if item.get("status") == "include" and item.get("split") == split
    ]
    if not items:
        raise SystemExit(f"No included images for split {split} in {manifest_path}")
    return data_dir, items


def verify(folder: Path, data_dir: Path, items: list[dict]) -> list[str]:
    """Return the class names that have a prediction file for every test image."""
    missing_images = []
    missing_masks = []
    missing_sargassum = []
    for item in items:
        image_id = item["id"]
        if not (data_dir / item["image"]).is_file():
            missing_images.append(image_id)
        if not (data_dir / item["mask"]).is_file():
            missing_masks.append(image_id)
        if not (folder / prediction_name(image_id)).is_file():
            missing_sargassum.append(image_id)
    problems = []
    if missing_images:
        problems.append(f"missing images ({len(missing_images)}): {', '.join(missing_images[:8])}")
    if missing_masks:
        problems.append(f"missing masks ({len(missing_masks)}): {', '.join(missing_masks[:8])}")
    if missing_sargassum:
        problems.append(
            f"missing predictions ({len(missing_sargassum)}): {', '.join(missing_sargassum[:8])}"
        )
    if problems:
        raise SystemExit("Test files do not match the manifest.\n" + "\n".join(problems))

    available = []
    for item in CLASSES:
        names = [class_prediction_name(row["id"], item["name"]) for row in items]
        if all((folder / name).is_file() for name in names):
            available.append(item["name"])
    return available


def score_class(folder: Path, data_dir: Path, items: list[dict], class_id: int, class_name: str) -> dict:
    rows = []
    for item in items:
        class_ids = load_class_ids(data_dir / item["mask"])
        pred = load_binary(folder / class_prediction_name(item["id"], class_name))
        if pred.shape != class_ids.shape:
            raise SystemExit(
                f"{item['id']} prediction {pred.shape} does not match mask {class_ids.shape}"
            )
        scored = score_pair(class_ids == class_id, pred)
        rows.append({"id": item["id"], **scored})
    positive = [row for row in rows if row["gt_pixels"] > 0]
    return {
        "id": class_id,
        "name": class_name,
        "n_images": len(rows),
        "n_with_gt": len(positive),
        "global": mean_metrics(rows),
        "with_gt": mean_metrics(positive),
    }


def macro(blocks: list[dict]) -> dict[str, float | None]:
    if not blocks:
        return {key: None for key in METRIC_KEYS}
    return {key: float(np.mean([block[key] for block in blocks])) for key in METRIC_KEYS}


def fmt(value: float | None) -> str:
    return "n/a" if value is None else f"{value:.3f}"


def metric_row(name: str, n: int, scored: dict) -> str:
    return (
        f"| {name} | {n} | {fmt(scored['iou'])} | {fmt(scored['f1'])} | "
        f"{fmt(scored['precision'])} | {fmt(scored['recall'])} | {fmt(scored['accuracy'])} |"
    )


def write_md(path: Path, report: dict) -> None:
    lines = [
        f"# Evaluación {report['split']}",
        "",
        f"Manifiesto: `{report['manifest']}`",
        f"Carpeta: `{report['folder']}`",
        f"Imágenes comprobadas: {report['n_images']}",
        "",
        "Global es el promedio sobre todas las imágenes. Por clase es el promedio sobre las imágenes que contienen esa clase. El macro no pondera por tamaño de clase.",
        "",
        "## Global",
        "",
        "| clase | n | IoU | F1 | Precisión | Recall | Accuracy |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for item in report["per_class"]:
        lines.append(metric_row(item["name"], item["n_images"], item["global"]))
    lines.append(metric_row("macro", len(report["per_class"]), report["global_macro"]))
    lines.extend(
        [
            "",
            "## Por clase",
            "",
            "| clase | n | IoU | F1 | Precisión | Recall | Accuracy |",
            "|---|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for item in report["per_class"]:
        lines.append(metric_row(item["name"], item["n_with_gt"], item["with_gt"]))
    lines.append(metric_row("macro", len(report["per_class"]), report["per_class_macro"]))
    if report["classes_missing"]:
        lines.extend(["", "Sin predicción: " + ", ".join(report["classes_missing"]) + "."])
    lines.append("")
    path.write_text("\n".join(lines) + "\n")


def main() -> None:
    args = parse_args()
    folder = args.folder.expanduser().resolve()
    manifest_path = args.manifest.expanduser().resolve()
    if not folder.is_dir():
        raise SystemExit(f"Folder not found: {folder}")
    if not manifest_path.is_file():
        raise SystemExit(f"Manifest not found: {manifest_path}")
    data_dir, items = test_items(manifest_path, args.split)
    available = verify(folder, data_dir, items)
    per_class = [
        score_class(folder, data_dir, items, item["id"], item["name"])
        for item in CLASSES
        if item["name"] in available
    ]
    report = {
        "split": args.split,
        "folder": str(folder),
        "manifest": str(manifest_path),
        "n_images": len(items),
        "mask_name": "out_{id}.png",
        "classes_found": available,
        "classes_missing": [item["name"] for item in CLASSES if item["name"] not in available],
        "per_class": per_class,
        "global_macro": macro([item["global"] for item in per_class]),
        "per_class_macro": macro([item["with_gt"] for item in per_class]),
        "notes": "both-empty images score 1.0; binary F1 equals Dice; global means are unweighted over classes",
    }
    output = Path(args.output) if args.output else folder / "eval_report.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2) + "\n")
    md_path = output.with_suffix(".md")
    write_md(md_path, report)
    print(f"checked {len(items)} {args.split} images")

    def print_block(title: str, key: str, count_key: str, macro_key: str) -> None:
        print(title)
        print(f"{'class':<12} {'n':>4} {'iou':>7} {'f1':>7} {'P':>7} {'R':>7} {'acc':>7}")
        for item in per_class:
            scored = item[key]
            print(
                f"{item['name']:<12} {item[count_key]:>4} "
                f"{scored['iou']:7.3f} {scored['f1']:7.3f} {scored['precision']:7.3f} "
                f"{scored['recall']:7.3f} {scored['accuracy']:7.3f}"
            )
        macro_row = report[macro_key]
        print(
            f"{'macro':<12} {len(per_class):>4} "
            f"{macro_row['iou']:7.3f} {macro_row['f1']:7.3f} {macro_row['precision']:7.3f} "
            f"{macro_row['recall']:7.3f} {macro_row['accuracy']:7.3f}"
        )

    print_block("global", "global", "n_images", "global_macro")
    print_block("per class", "with_gt", "n_with_gt", "per_class_macro")
    if report["classes_missing"]:
        print("without predictions: " + ", ".join(report["classes_missing"]))
    print(f"wrote {output}")


if __name__ == "__main__":
    main()
