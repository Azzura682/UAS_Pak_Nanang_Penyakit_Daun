"""Menyusun folder dataset/ dari arsip Kaggle mentah.

Cara pakai:
  1. Unduh dataset Rice Leaf Disease dari Kaggle (tombol Download).
  2. Taruh file .zip di folder dataset_raw/ (atau di root proyek), atau ekstrak
     isinya ke dataset_raw/.
  3. Jalankan: python prepare_dataset.py

Skrip memetakan nama folder sumber ke empat kelas wajib, membuang duplikat
(hash isi file), membatasi jumlah gambar per kelas, lalu menyalin ke dataset/.
Opsional: --non_rice FOLDER untuk mengisi kelas "Bukan Padi".
"""
from pathlib import Path
import argparse
import hashlib
import random
import shutil
import zipfile

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "dataset_raw"
DST = ROOT / "dataset"
EXTS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

# kunci = nama folder sumber setelah dinormalisasi (huruf kecil, tanpa spasi/_/-)
MAP = {
    "bacterialleafblight": "Bacterial Blight",
    "bacterialblight": "Bacterial Blight",
    "bacterialleafblightbb": "Bacterial Blight",
    "leafblast": "Blast",
    "riceblast": "Blast",
    "blast": "Blast",
    "brownspot": "Brown Spot",
    "leafsmut": "Leaf Smut",
    "smut": "Leaf Smut",
    "healthy": "Healthy",
    "healthyriceleaf": "Healthy",
}

def normalize(name):
    key = name.lower()
    for ch in " _-.":
        key = key.replace(ch, "")
    return key[4:] if key.startswith("rice") and key[4:] in MAP else key

def extract_zips():
    RAW.mkdir(exist_ok=True)
    zips = list(RAW.glob("*.zip")) + [
        z for z in ROOT.glob("*.zip") if "rice_leaf_care" not in z.name.lower()
    ]
    for z in zips:
        target = RAW / z.stem
        target.mkdir(parents=True, exist_ok=True)
        print(f"Ekstrak {z.name} ...")
        with zipfile.ZipFile(z) as zf:
            zf.extractall(target)

def file_hash(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def collect():
    """Kembalikan {kelas: [path gambar]} dari semua folder sumber yang cocok."""
    found = {}
    for d in sorted(RAW.rglob("*")):
        if not d.is_dir():
            continue
        cls = MAP.get(normalize(d.name))
        if not cls:
            continue
        for p in d.rglob("*"):
            if p.is_file() and p.suffix.lower() in EXTS:
                found.setdefault(cls, set()).add(p)
    return {k: sorted(v) for k, v in found.items()}

def copy_class(cls, images, limit, seed):
    out = DST / cls
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    rng = random.Random(seed)
    rng.shuffle(images)
    seen, kept = set(), 0
    for p in images:
        if kept >= limit:
            break
        digest = file_hash(p)
        if digest in seen:
            continue
        seen.add(digest)
        shutil.copy2(p, out / f"{cls.replace(' ', '_').lower()}_{kept:05d}{p.suffix.lower()}")
        kept += 1
    return kept

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max_per_class", type=int, default=600)
    ap.add_argument("--non_rice", help="Folder foto non-padi untuk kelas Bukan Padi")
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    extract_zips()
    found = collect()
    required = {"Bacterial Blight", "Blast", "Brown Spot", "Leaf Smut"}
    missing = required - set(found)
    if missing:
        print("GAGAL: kelas berikut tidak ditemukan di dataset_raw/: " + ", ".join(sorted(missing)))
        print("Folder kelas yang terbaca:", ", ".join(sorted(found)) or "(kosong)")
        print("Pastikan zip Kaggle ada di dataset_raw/ dan berisi folder penyakit tersebut.")
        raise SystemExit(1)

    DST.mkdir(exist_ok=True)
    print("\nRingkasan dataset/:")
    for cls in sorted(found):
        n = copy_class(cls, list(found[cls]), args.max_per_class, args.seed)
        print(f"  {cls:18s} {n:5d} gambar (sumber: {len(found[cls])})")

    if args.non_rice:
        src = Path(args.non_rice)
        imgs = [p for p in src.rglob("*") if p.suffix.lower() in EXTS]
        n = copy_class("Bukan Padi", imgs, args.max_per_class, args.seed)
        print(f"  {'Bukan Padi':18s} {n:5d} gambar")
    else:
        print("\nKelas 'Bukan Padi' dilewati (opsional). Tambahkan dengan --non_rice FOLDER.")

if __name__ == "__main__":
    main()
