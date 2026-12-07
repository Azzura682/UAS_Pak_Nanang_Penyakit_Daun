# Database proyek

Database yang digunakan adalah SQLite (`database/rice_leaf.db`), sehingga tidak perlu memasang MySQL/server tambahan.

Tabel:
- `dataset_images`: metadata foto dataset (nama file, kelas, ukuran, validitas).
- `prediction_history`: riwayat prediksi dari aplikasi.
- `experiment_metrics`: hasil eksperimen training dengan augmentasi on/off.

Database kosong dengan skema tabel sudah disertakan. Setelah dataset Kaggle diekstrak, jalankan:

```powershell
python data_engineer.py
```

Perintah tersebut memindai folder dataset, mengisi tabel `dataset_images`, dan membuat `database/dataset_manifest.csv`.

Catatan: database ini menyimpan metadata, bukan menyimpan salinan seluruh foto. File gambar tetap berada di folder `dataset/`.
