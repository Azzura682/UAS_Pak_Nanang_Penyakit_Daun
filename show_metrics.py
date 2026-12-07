"""Tampilkan metrik evaluasi yang sudah tersimpan, tanpa training ulang."""
from pathlib import Path
import argparse
import json

ROOT = Path(__file__).resolve().parent
REPORT_DIR = ROOT / "reports"


def read_metrics(path):
    """Baca classification report asli; tidak menulis atau mengubah file."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    report = data["report"]
    classes = data["class_names"]
    rows = []
    for name in classes:
        item = report[name]
        rows.append({
            "class": name,
            "precision": float(item["precision"]),
            "recall": float(item["recall"]),
            "f1": float(item["f1-score"]),
            "support": int(item["support"]),
        })
    return {
        "augmentation": data.get("augmentation", "unknown"),
        "accuracy": float(data["accuracy"]),
        "macro_f1": float(report["macro avg"]["f1-score"]),
        "weighted_f1": float(report["weighted avg"]["f1-score"]),
        "support": sum(row["support"] for row in rows),
        "classes": rows,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path,
                        default=REPORT_DIR / "aug_on_classification_report.json")
    args = parser.parse_args()
    try:
        result = read_metrics(args.report)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f"Gagal membaca laporan: {exc}\n")
    print(f"Evaluasi tersimpan: {args.report.name}")
    print(f"Augmentation : {result['augmentation']}")
    print(f"Accuracy     : {result['accuracy']:.2%}")
    print(f"Macro F1     : {result['macro_f1']:.2%}")
    print(f"Weighted F1  : {result['weighted_f1']:.2%}")
    print(f"Jumlah sampel: {result['support']}")
    print()
    print(f"{'Kelas':<20} {'Precision':>10} {'Recall':>10} {'F1-score':>10} {'Support':>8}")
    for row in result["classes"]:
        print(f"{row['class']:<20} {row['precision']:>10.2%} "
              f"{row['recall']:>10.2%} {row['f1']:>10.2%} {row['support']:>8}")
    missing = [row["class"] for row in result["classes"] if row["support"] == 0]
    if missing:
        print("\nPERHATIAN: Tidak ada sampel aktual untuk: " + ", ".join(missing))
        print("Skor nol pada kelas tersebut bukan bukti performa pada data baru.")
    print("Ini hasil evaluasi tersimpan, bukan test set independen.")
    print("Model, dataset, dan laporan asli tidak diubah.")


if __name__ == "__main__":
    main()
