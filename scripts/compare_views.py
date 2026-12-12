"""Prepare two anonymized still previews and optional native-pixel crops."""
import argparse
import hashlib
import json
import math
import random
from pathlib import Path

from PIL import Image, ImageOps


def prepare(files, out, width, region=None):
    if width < 1:
        raise ValueError("width must be positive")
    if region is not None:
        l, t, r, b = region
        if not (0 <= l < r <= 1 and 0 <= t < b <= 1):
            raise ValueError("expected normalized left top right bottom")
    files = list(files)
    if len(files) != 2:
        raise ValueError("expected two stills")
    random.SystemRandom().shuffle(files)
    images = {}
    key = {}
    for label, path in zip("AB", files):
        with Image.open(path) as src:
            if getattr(src, "n_frames", 1) != 1:
                raise ValueError("use single-frame files")
            img = ImageOps.exif_transpose(src).convert("RGBA")
        img.info.clear()
        images[label] = img
        key[label] = dict(file=path.name, size=img.size,
                          sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    width = min(width, *(img.width for img in images.values()))
    out.mkdir(exist_ok=False)
    for label, img in images.items():
        w, h = img.size
        size = (width, max(1, round(h * width / w)))
        img.resize(size, Image.Resampling.LANCZOS).save(out / f"{label}.png")
        key[label]["preview"] = size
        if region is not None:
            box = (math.floor(l*w), math.floor(t*h), math.ceil(r*w), math.ceil(b*h))
            img.crop(box).save(out / f"{label}-crop.png")
            key[label]["crop"] = box
    (out / "key.json").write_text(json.dumps(key, ensure_ascii=False, indent=2),
                                  encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path, nargs=2)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--width", type=int, default=360)
    parser.add_argument("--region", type=float, nargs=4, metavar=("L", "T", "R", "B"))
    args = parser.parse_args()
    try:
        prepare(args.files, args.out, args.width, args.region)
    except (OSError, ValueError) as err:
        parser.error(str(err))
