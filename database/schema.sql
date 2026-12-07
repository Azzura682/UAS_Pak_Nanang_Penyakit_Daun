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
