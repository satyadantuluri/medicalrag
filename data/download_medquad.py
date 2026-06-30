import shutil
from pathlib import Path
import kagglehub

from config import RAW_DATA_DIR, KAGGLE_DATASET_ID


def download_medquad():
    print("Downloading MedQuAD dataset...")

    path = Path(kagglehub.dataset_download(KAGGLE_DATASET_ID))

    print(f"Dataset downloaded from: {path}")

    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

    for file in path.iterdir():
        if file.is_file():
            shutil.copy(file, RAW_DATA_DIR / file.name)

    print(f"Dataset copied to {RAW_DATA_DIR}")


if __name__ == "__main__":
    download_medquad()