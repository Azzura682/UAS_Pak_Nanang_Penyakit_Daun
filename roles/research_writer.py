"""RESEARCH WRITER
Membuat kerangka laporan dan memeriksa kelengkapan matriks literatur.
Tidak mengarang referensi atau hasil eksperimen.
"""
from pathlib import Path
import csv
from datetime import date

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "research_writer" / "PROPOSAL_TEMPLATE.md"
MATRIX = ROOT / "research_writer" / "literature_matrix.csv"
REPORT = ROOT / "reports" / "DRAFT_LAPORAN.md"

def check_literature_matrix():
    if not MATRIX.exists():
        raise FileNotFoundError(f"Matriks literatur tidak ditemukan: {MATRIX}")
    with MATRIX.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    completed = [r for r in rows if r.get("Judul", "").strip() and r.get("Penulis", "").strip()]
    return {"jumlah_baris": len(rows), "referensi_terisi": len(completed),
            "target_minimal_pdf": 8, "target_terpenuhi": len(completed) >= 8}

def create_report_skeleton():
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    content = f"""# Draf Laporan Proyek Akhir P03
Tanggal pembaruan: {date.today().isoformat()}

> Isi bagian hasil hanya menggunakan angka eksperimen aktual. Jangan mengarang metrik atau referensi.

## Abstrak
[Tulis ringkasan masalah, metode MobileNetV2, dataset, hasil aktual, dan kesimpulan.]

## Bab 1 — Pendahuluan
### 1.1 Latar Belakang
[Isi berdasarkan literatur yang sudah dibaca.]
### 1.2 Rumusan Masalah
[Gunakan rumusan pada proposal.]
### 1.3 Tujuan
[Gunakan tujuan pada proposal.]
### 1.4 Batasan Penelitian
Empat kelas penyakit utama: Bacterial Blight, Blast, Brown Spot, dan Leaf Smut.
Healthy dan Bukan Padi adalah kelas pendukung jika tersedia.

## Bab 2 — Tinjauan Pustaka
[Ringkas minimal 8 paper dan jelaskan research gap.]
## Bab 3 — Metodologi
[Jelaskan dataset, lisensi, EDA, split, preprocessing, MobileNetV2, augmentasi, training, dan evaluasi.]
## Bab 4 — Hasil dan Pembahasan
### 4.1 EDA Dataset
[Masukkan jumlah foto aktual tiap kelas.]
### 4.2 Hasil Eksperimen
[Masukkan accuracy, F1-score per kelas, classification report, confusion matrix.]
### 4.3 Perbandingan Augmentasi
[Bandingkan ON dan OFF berdasarkan hasil run.]
### 4.4 Integrasi Aplikasi
[Jelaskan alur Streamlit, pengujian smartphone, waktu inferensi, ukuran model.]
### 4.5 Keterbatasan
[Contoh: validation split bukan test set independen; softmax bukan probabilitas terkalibrasi.]
## Bab 5 — Kesimpulan dan Saran
[Isi berdasarkan hasil yang benar-benar diperoleh.]
## Daftar Pustaka
[Masukkan referensi terverifikasi dari Mendeley/Zotero.]
"""
    REPORT.write_text(content, encoding="utf-8")
    return REPORT

if __name__ == "__main__":
    print("Status matriks:", check_literature_matrix())
    print("Template laporan dibuat:", create_report_skeleton())
