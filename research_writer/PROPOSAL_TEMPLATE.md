# Template Proposal Proyek Akhir — P03

## Judul
Deteksi Penyakit Daun Padi dari Foto Menggunakan Transfer Learning MobileNetV2

## 1. Latar Belakang
Jelaskan pentingnya deteksi dini penyakit daun padi, kendala pemeriksaan manual, dan peluang computer vision sebagai alat bantu. Tambahkan data/rujukan ilmiah yang benar-benar diperoleh dari paper.

## 2. Rumusan Masalah
1. Bagaimana menerapkan MobileNetV2 transfer learning untuk mengklasifikasikan empat penyakit daun padi?
2. Bagaimana pengaruh augmentasi flip, rotasi, dan zoom terhadap accuracy dan F1-score?
3. Bagaimana kelayakan aplikasi Streamlit untuk diakses melalui browser smartphone dengan sumber daya terbatas?

## 3. Tujuan
1. Membangun model klasifikasi berbasis MobileNetV2.
2. Membandingkan performa training dengan dan tanpa augmentasi.
3. Mengintegrasikan model ke aplikasi Streamlit yang responsif.

## 4. Metode
- Dataset: Rice Leaf Disease dari Kaggle; tuliskan URL, pemilik, lisensi, tanggal akses, dan jumlah aktual setiap kelas.
- Pra-pemrosesan: resize 224×224 dan preprocessing MobileNetV2.
- Model: MobileNetV2 pretrained ImageNet, transfer learning dan fine-tuning.
- Augmentasi: horizontal flip, rotasi ringan, zoom.
- Evaluasi: accuracy, F1-score per kelas, classification report, confusion matrix.
- Aplikasi: Streamlit; input kamera/galeri; prediksi dan informasi penyakit.

## 5. Batasan
Empat kelas penyakit utama: Bacterial Blight, Blast, Brown Spot, Leaf Smut. Healthy dan Bukan Padi hanya kelas pendukung bila dataset tersedia. Skor softmax bukan probabilitas diagnosis terkalibrasi.

## 6. Rencana Kerja
Isi berdasarkan jadwal pertemuan P-09, P-13, P-14, dan H-3 sebelum UAS pada materi dosen.

## 7. Daftar Pustaka
Masukkan sumber yang benar-benar dibaca. Jangan mengisi nama penulis, judul, DOI, atau hasil penelitian berdasarkan perkiraan.
