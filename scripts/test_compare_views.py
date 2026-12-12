import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageOps
from compare_views import prepare


class CompareViews(unittest.TestCase):
    def test_orientation_mapping_and_crop(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            files = [root / "가.png", root / "나.png"]
            exif = Image.Exif()
            exif[274] = 6
            exif[315] = "private"
            img = Image.new("RGB", (8, 4), "red")
            img.putpixel((1, 3), (0, 0, 0))
            img.save(files[0], exif=exif)
            Image.new("RGBA", (12, 8), (1, 2, 3, 64)).save(files[1])
            out = root / "test"
            prepare(files, out, 10, (0, 0, .5, .5))
            key = json.loads((out / "key.json").read_text(encoding="utf-8"))
            self.assertEqual({v["file"] for v in key.values()}, {p.name for p in files})
            for label in "AB":
                with Image.open(root / key[label]["file"]) as src:
                    expected = ImageOps.exif_transpose(src).convert("RGBA")
                with Image.open(out / f"{label}.png") as view:
                    self.assertFalse(view.getexif())
                    self.assertEqual(view.size, (4, round(4*expected.height/expected.width)))
                with Image.open(out / f"{label}-crop.png") as crop:
                    box = (0, 0, expected.width//2, expected.height//2)
                    self.assertEqual(crop.tobytes(), expected.crop(box).tobytes())
            with self.assertRaises(FileExistsError):
                prepare(files, out, 4)
            with self.assertRaises(ValueError):
                prepare(files, root / "invalid", 4, (.5, 0, .4, 1))


if __name__ == "__main__":
    unittest.main()
