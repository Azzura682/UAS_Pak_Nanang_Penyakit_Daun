"""DATA ENGINEER
Pemeriksaan dataset Kaggle, pembuatan manifest, EDA sederhana, dan database SQLite.
"""
from pathlib import Path
import csv
import sqlite3
from datetime import datetime, timezone
from PIL import Image

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATASET = PROJECT_ROOT / "dataset"
DB_PATH = PROJECT_ROOT / "database" / "rice_leaf.db"
MANIFEST_PATH = PROJECT_ROOT / "database" / "dataset_manifest.csv"

REQUIRED_DISEASES = [
    "Bacterial Blight", "Blast", "Brown Spot", "Leaf Smut"
]
OPTIONAL_CLASSES = ["Healthy", "Bukan Padi"]
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

SCHEMA = """
CREATE TABLE IF NOT EXISTS dataset_images (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    relative_path TEXT NOT NULL UNIQUE,
    class_name TEXT NOT NULL,
    width INTEGER,
    height INTEGER,
    file_size_bytes INTEGER,
    is_valid INTEGER NOT NULL DEFAULT 1,
    indexed_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS prediction_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    image_name TEXT NOT NULL,
    predicted_class TEXT NOT NULL,
    confidence REAL NOT NULL,
    second_class TEXT,
    second_confidence REAL,
    accepted INTEGER NOT NULL,
    created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS experiment_metrics (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    experiment_name TEXT NOT NULL,
    augmentation TEXT NOT NULL,
    accuracy REAL,
    macro_f1 REAL,
    model_path TEXT,
    report_path TEXT,
    created_at TEXT NOT NULL
);
"""

def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.executescript(SCHEMA)
    conn.commit()
    return conn

def scan_dataset(dataset_dir=DEFAULT_DATASET):
    """Memeriksa folder kelas dan gambar; menghasilkan daftar metadata."""
    dataset_dir = Path(dataset_dir)
    records, errors = [], []
    if not dataset_dir.exists():
        return records, [f"Folder dataset tidak ditemukan: {dataset_dir}"]

    class_folders = sorted(p for p in dataset_dir.iterdir() if p.is_dir())
    found = {p.name for p in class_folders}
    missing = sorted(set(REQUIRED_DISEASES) - found)
    if missing:
        errors.append("Folder kelas penyakit wajib belum ada: " + ", ".join(missing))

    for class_dir in class_folders:
        for image_path in sorted(class_dir.rglob("*")):
            if not image_path.is_file() or image_path.suffix.lower() not in IMAGE_EXTENSIONS:
                continue
            valid, width, height = 0, None, None
            try:
                with Image.open(image_path) as img:
                    width, height = img.size
                    img.verify()
                valid = 1
            except Exception as exc:
                errors.append(f"Gambar rusak: {image_path.relative_to(dataset_dir)} ({exc})")
            records.append({
                "relative_path": str(image_path.relative_to(dataset_dir)).replace("\\", "/"),
                "class_name": class_dir.name,
                "width": width,
                "height": height,
                "file_size_bytes": image_path.stat().st_size,
                "is_valid": valid,
                "indexed_at": datetime.now(timezone.utc).isoformat()
            })
    return records, errors

def build_dataset_database(dataset_dir=DEFAULT_DATASET):
    records, errors = scan_dataset(dataset_dir)
    conn = get_connection()
    with conn:
        conn.execute("DELETE FROM dataset_images")
        conn.executemany(
            """INSERT OR REPLACE INTO dataset_images
            (relative_path, class_name, width, height, file_size_bytes, is_valid, indexed_at)
            VALUES (:relative_path, :class_name, :width, :height, :file_size_bytes, :is_valid, :indexed_at)""",
            records
        )
    conn.close()

    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    with MANIFEST_PATH.open("w", newline="", encoding="utf-8-sig") as f:
        fields = ["relative_path", "class_name", "width", "height", "file_size_bytes", "is_valid", "indexed_at"]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)

    summary = {}
    for row in records:
        summary[row["class_name"]] = summary.get(row["class_name"], 0) + 1
    return {"total": len(records), "valid": sum(r["is_valid"] for r in records),
            "classes": summary, "errors": errors, "manifest": str(MANIFEST_PATH),
            "database": str(DB_PATH)}

def save_prediction(image_name, predicted_class, confidence, second_class,
                    second_confidence, accepted):
    conn = get_connection()
    with conn:
        conn.execute(
            """INSERT INTO prediction_history
            (image_name, predicted_class, confidence, second_class, second_confidence, accepted, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (image_name, predicted_class, float(confidence), second_class,
             float(second_confidence), int(bool(accepted)), datetime.now(timezone.utc).isoformat())
        )
    conn.close()

def save_experiment(experiment_name, augmentation, accuracy, macro_f1, model_path, report_path):
    conn = get_connection()
    with conn:
        conn.execute(
            """INSERT INTO experiment_metrics
            (experiment_name, augmentation, accuracy, macro_f1, model_path, report_path, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (experiment_name, augmentation, float(accuracy), float(macro_f1),
             str(model_path), str(report_path), datetime.now(timezone.utc).isoformat())
        )
    conn.close()
