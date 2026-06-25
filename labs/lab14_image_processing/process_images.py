"""Lab 14: Resize and rename image files with a processing log."""

from pathlib import Path
import csv
from PIL import Image

RAW = Path("raw_images")
OUT = Path("resized_images")
LOG = Path("image_processing_log.csv")
MAX_SIZE = (1200, 1200)
SUPPORTED = {".jpg", ".jpeg", ".png", ".tif", ".tiff"}


def main() -> None:
    RAW.mkdir(exist_ok=True)
    OUT.mkdir(exist_ok=True)
    rows = []

    for i, img_path in enumerate(sorted(RAW.iterdir()), start=1):
        if img_path.suffix.lower() not in SUPPORTED or not img_path.is_file():
            continue
        try:
            with Image.open(img_path) as im:
                original_width, original_height = im.size
                im.thumbnail(MAX_SIZE)
                new_name = f"AIRCAC_IMAGE_{i:04d}{img_path.suffix.lower()}"
                out_path = OUT / new_name
                im.save(out_path)
                rows.append({
                    "source": img_path.name,
                    "output": new_name,
                    "original_width": original_width,
                    "original_height": original_height,
                    "new_width": im.size[0],
                    "new_height": im.size[1],
                    "status": "OK",
                })
        except Exception as exc:
            rows.append({
                "source": img_path.name,
                "output": "",
                "original_width": "",
                "original_height": "",
                "new_width": "",
                "new_height": "",
                "status": str(exc),
            })

    with open(LOG, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["source", "output", "original_width", "original_height", "new_width", "new_height", "status"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"Processed {len(rows)} image records. Log saved to {LOG}")


if __name__ == "__main__":
    main()
