# Pembagian Tugas Kelompok P03

Pembagian awal berdasarkan urutan nama anggota yang diberikan:

| Anggota | Peran | File utama |
|---|---|---|
| Ody | Data Engineer | `roles/data_engineer.py`, `data_engineer.py`, `database/` |
| Aldo | ML Engineer | `roles/ml_engineer.py`, `train.py`, `models/`, `reports/` |
| Alex | App Developer | `roles/app_developer.py`, `app.py`, `requirements.txt`, `README.md` |
| Celvin | Research Writer | `research_writer/`, `reports/`, proposal dan laporan |

## Rincian pekerjaan

### Ody — Data Engineer
- Memastikan sumber dataset Kaggle dan lisensinya.
- Mengunduh, menata folder, memeriksa gambar rusak/duplikat.
- Menjalankan EDA jumlah gambar per kelas.
- Membuat manifest CSV dan database SQLite.

### Aldo — ML Engineer
- Menjalankan baseline MobileNetV2.
- Melatih eksperimen augmentasi ON dan OFF dengan split/seed sama.
- Melaporkan accuracy, F1-score per kelas, classification report, dan confusion matrix.
- Menyerahkan model `.keras` dan `class_names.txt` kepada App Developer.

### Alex — App Developer
- Menjaga aplikasi Streamlit dapat berjalan lokal.
- Menghubungkan upload/kamera, model, hasil prediksi, dan database.
- Menjaga tampilan mobile-friendly dan alur pengguna 3–5 langkah.
- Menyiapkan requirements dan README serta uji akses smartphone.

### Celvin — Research Writer
- Mengumpulkan minimal 8 paper relevan di Mendeley/Zotero.
- Menulis Bab 1: latar belakang, rumusan masalah, tujuan.
- Mengisi tabel kajian terdahulu: penulis, metode, dataset, hasil, gap.
- Menulis metode, hasil, pembahasan, keterbatasan, dan kesimpulan berdasarkan eksperimen nyata.

## Kerja terintegrasi
Semua anggota menggunakan satu repository GitHub. Data Engineer menyediakan folder dataset dan database; ML Engineer membaca dataset yang sama dan menghasilkan model; App Developer memuat model dari folder `models/`; Research Writer menggunakan laporan evaluasi dan hasil EDA. Aplikasi dijalankan dari root proyek dengan `streamlit run app.py`.
