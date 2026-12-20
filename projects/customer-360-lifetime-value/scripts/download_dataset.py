"""Download and extract the public UCI Online Retail dataset."""
from pathlib import Path
from urllib.request import urlretrieve
from zipfile import ZipFile

URL = "https://archive.ics.uci.edu/static/public/352/online+retail.zip"
DATA_DIR = Path("data")
ZIP_PATH = DATA_DIR / "online-retail.zip"
OUTPUT_PATH = DATA_DIR / "Online Retail.xlsx"


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if OUTPUT_PATH.exists():
        print(f"Dataset already exists: {OUTPUT_PATH}")
        return
    print("Downloading UCI Online Retail dataset...")
    urlretrieve(URL, ZIP_PATH)
    with ZipFile(ZIP_PATH) as archive:
        workbook = next(name for name in archive.namelist() if name.lower().endswith(".xlsx"))
        archive.extract(workbook, DATA_DIR)
        extracted = DATA_DIR / workbook
        if extracted != OUTPUT_PATH:
            extracted.replace(OUTPUT_PATH)
    ZIP_PATH.unlink(missing_ok=True)
    print(f"Dataset ready: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
