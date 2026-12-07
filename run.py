"""Satu perintah: siapkan dataset, audit, training (jika belum ada model), lalu buka aplikasi.

  python run.py            # otomatis
  python run.py --retrain  # paksa training ulang
"""
from pathlib import Path
import subprocess
import sys

from roles.data_engineer import IMAGE_EXTENSIONS, REQUIRED_DISEASES

ROOT = Path(__file__).resolve().parent
MODELS = ROOT / "models"

def run(*cmd):
    print("\n>", " ".join(cmd))
    subprocess.run(cmd, cwd=ROOT, check=True)

def has_required_dataset():
    dataset = ROOT / "dataset"
    return all(
        (dataset / class_name).is_dir()
        and any(
            path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
            for path in (dataset / class_name).rglob("*")
        )
        for class_name in REQUIRED_DISEASES
    )

def has_model():
    return any(MODELS.glob("*.keras"))

def main():
    retrain = "--retrain" in sys.argv
    if not has_required_dataset():
        run(sys.executable, "prepare_dataset.py")
    if retrain or not has_model():
        run(sys.executable, "data_engineer.py")
        run(sys.executable, "train.py", "--data_dir", "dataset", "--augmentation", "on")
    run(sys.executable, "-m", "streamlit", "run", "app.py")

if __name__ == "__main__":
    main()
