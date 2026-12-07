Bab III - Metodologi / Bab IV - Ekperimen (hasil)
keterangan mobilenetv2
layer confolusi, fuliconnected, bedanya feature extraction dan fentuning
keunggulannya dari modelnya 
augmentasi nya daun cocok dan tidaknya 
softmax kategorical 
confusion matrix dari hasil untuk lolos klasifikasi recall dll 

# P03 — Rice Leaf Care
Aplikasi deteksi penyakit daun padi berbasis **MobileNetV2 transfer learning** dan Streamlit. Struktur kode dipisah menurut empat peran: Data Engineer, ML Engineer, App Developer, dan Research Writer. Semua bagian terhubung dalam satu repository dan dijalankan dari root proyek.

## Fitur aplikasi
- Input foto melalui kamera atau unggah galeri.
- Prediksi kelas dan skor model.
- Informasi pengertian, gejala, penyebab, dan penanganan awal.
- Penolakan gambar non-padi melalui kelas pendukung `Bukan Padi` dan penyaring confidence sederhana.
- Halaman Tentang Proyek yang merangkum deskripsi, stack, dataset, scope, dan kontribusi.
- Riwayat prediksi tersimpan di SQLite.
- Tampilan Streamlit responsif untuk browser smartphone.

## Scope penelitian
Empat kelas penyakit utama: `Bacterial Blight`, `Blast`, `Brown Spot`, `Leaf Smut`. `Healthy` dan `Bukan Padi` adalah kelas pendukung, bukan penyakit tambahan. Satu arsitektur yang dievaluasi adalah MobileNetV2 pretrained ImageNet dan fine-tuning. Augmentasi: horizontal flip, rotasi ringan, zoom. Evaluasi: accuracy, F1-score per kelas, classification report, confusion matrix.

## Struktur folder
```text
P03_Rice_Leaf_Care_Tim/
├── app.py
├── train.py
├── data_engineer.py
├── requirements.txt
├── roles/
│   ├── data_engineer.py
│   ├── ml_engineer.py
│   └── app_developer.py
├── dataset/
├── models/
├── reports/
├── database/
│   ├── rice_leaf.db
│   └── schema.sql
└── research_writer/
    ├── PROPOSAL_TEMPLATE.md
    └── literature_matrix.csv
```

## 1. Persiapan Windows / VS Code
Buka terminal di folder proyek:

```powershell
py -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 2. Masukkan dataset Kaggle
Unduh dataset Rice Leaf Disease dari Kaggle sesuai sumber dan lisensi yang dipilih kelompok. Ekstrak ke folder `dataset/` dengan struktur:

```text
dataset/
  Bacterial Blight/
  Blast/
  Brown Spot/
  Leaf Smut/
  Healthy/       # opsional
  Bukan Padi/    # disarankan untuk menolak input asing
```

Nama folder harus sama persis. Jangan menambahkan folder pembungkus ekstra seperti `dataset/RiceLeafDisease/Bacterial Blight`; folder kelas harus langsung berada di dalam `dataset/`.

## 3. Jalankan pekerjaan Data Engineer
```powershell
python data_engineer.py
```
Perintah membuat/memperbarui `database/rice_leaf.db` dan `database/dataset_manifest.csv`, lalu menampilkan jumlah gambar per kelas serta gambar yang bermasalah.

## 4. Training oleh ML Engineer
Training dengan augmentasi:
```powershell
python train.py --data_dir dataset --augmentation on
```
Eksperimen pembanding tanpa augmentasi:
```powershell
python train.py --data_dir dataset --augmentation off
```
Keduanya memakai seed dan validation split yang sama. Training pertama membutuhkan internet untuk mengunduh bobot ImageNet. Model dan laporan tersimpan di `models/` dan `reports/`.

Setelah memilih model final, salin model hasil training ke nama standar:
```powershell
copy models\rice_leaf_mobilenetv2_aug_on.keras models\rice_leaf_mobilenetv2.keras
```

## 5. Jalankan aplikasi oleh App Developer
```powershell
streamlit run app.py
```
Untuk membuka dari smartphone yang terhubung ke Wi-Fi yang sama:
```powershell
streamlit run app.py --server.address 0.0.0.0
```
Buka `http://IP-KOMPUTER:8501` di browser smartphone. Jangan membuka server lokal ke internet publik tanpa pengamanan.

## 6. Catatan penting tentang gambar di luar kelas
Model softmax selalu membagikan skor ke kelas yang dipelajari. Ambang confidence bukan jaminan deteksi out-of-distribution. Agar penolakan gambar asing lebih baik, sediakan kelas `Bukan Padi` yang beragam dan uji menggunakan gambar non-padi yang tidak dipakai saat training. Jangan mengklaim sistem mampu mengenali semua gambar asing tanpa pengujian khusus.

## 7. Database
SQLite digunakan agar tidak perlu server database eksternal. Database menyimpan metadata dataset, riwayat prediksi, dan metrik eksperimen. File foto tetap berada di folder dataset; database tidak menggandakan file gambar.

## 8. Pembagian peran
Lihat `TEAM_ROLES.md`. Pembagian awal: Ody — Data Engineer; Aldo — ML Engineer; Alex — App Developer; Celvin — Research Writer.

## 9. Jadwal
Lihat `PROGRESS_SCHEDULE.md`. PDF P-09 mencantumkan milestone P-09, P-13, P-14, H-3 sebelum UAS, dan format presentasi UAS. Tanggal kalender tidak dicantumkan di PDF tersebut.

## Status awal
Kode dan kerangka proyek sudah dipisah per peran. Model terlatih dan dataset Kaggle tidak disertakan karena harus dibuat/diunduh dari sumber dataset kelompok. Aplikasi akan menampilkan halaman awal tetapi prediksi baru aktif setelah training berhasil.


## Evaluasi F1-score
Aplikasi menyediakan menu **Evaluasi Model** yang membaca classification report JSON
yang sudah tersimpan. Jalankan `python show_metrics.py` untuk menampilkan accuracy,
macro F1, weighted F1, dan metrik per kelas tanpa menjalankan training ulang.

## Paket GitHub
Source code, model terlatih, dan dataset yang sudah diproses dibagikan dalam paket
terpisah. Ekstrak seluruh paket ke satu folder sehingga struktur `p03/` tergabung.
Lihat `GITHUB_UPLOAD_GUIDE.txt` untuk langkah lengkap. Folder `.git` lama dan
`dataset_raw/` tidak diperlukan dan sengaja tidak disertakan.
