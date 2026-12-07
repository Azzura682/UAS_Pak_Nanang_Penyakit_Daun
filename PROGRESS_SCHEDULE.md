# Jadwal Progres Kelompok — P03

**Catatan penting:** PDF P-09 memberikan milestone berdasarkan nomor pertemuan dan jarak menuju UAS, bukan tanggal kalender. Karena tanggal P-13, P-14, dan UAS tidak tercantum pada file yang diberikan, jadwal di bawah mengikuti urutan resmi PDF dan tidak mengarang tanggal.

| Tahap resmi dari PDF | Target | Pekerjaan kelompok | Hasil yang harus tersedia |
|---|---|---|---|
| P-09 — Checkpoint 1 (sekarang pada materi) | Persiapan | Bentuk kelompok 4 orang, bagi peran, buat repo, sepakati jadwal/kanal komunikasi, mulai dataset, baseline, kerangka aplikasi, kumpulkan literatur | Repo GitHub; dataset awal/EDA; baseline awal; kerangka Streamlit; pustaka awal |
| Sebelum P-13 | Selesaikan seluruh item Checkpoint 1 | Ody audit dataset dan lisensi; Aldo baseline + skema evaluasi; Alex Streamlit lokal + requirements + wireframe; Celvin minimal 8 paper + draf Bab 1 + matriks kajian | 15 item checkpoint diperbarui; kendala dan rencana berikutnya |
| P-13 — Workshop 1 | Kickoff & proposal | Siapkan presentasi proposal 5 menit dan terima umpan balik dosen | Proposal 1 halaman + rencana kerja |
| Antara P-13 dan P-14 | Implementasi dan pengujian | Selesaikan pipeline data, training dua eksperimen augmentasi, integrasi model ke Streamlit, uji input target/non-target, tulis laporan | Aplikasi terintegrasi; hasil metrik; draf bab laporan |
| P-14 — Workshop 2 | Dry-run presentasi | Presentasi 10 menit per kelompok, terima umpan balik teknis, finalisasi laporan | Draf laporan 80% selesai |
| H-3 sebelum UAS | Pengumpulan | Audit PDF, repo, model, requirements, dan tautan demo | PDF laporan + link GitHub + link demo (Streamlit Cloud/HF Spaces) |
| Jadwal UAS | Presentasi & demo | Presentasi 25 menit, demo 5 menit, tanya jawab individual 10 menit per kelompok | Demo berjalan dan seluruh anggota siap menjelaskan kontribusinya |

## Rencana kerja internal yang disarankan

Urutan kerja mingguan ini adalah usulan kelompok, bukan tanggal resmi yang tertulis di PDF. Cocokkan tanggalnya dengan kalender kuliah setelah dosen mengumumkan P-13/P-14/UAS.

### Minggu 1 — Fondasi
- Ody: download dataset, cek lisensi, struktur folder, hitung jumlah gambar per kelas, buat database.
- Aldo: cek label kelas, siapkan training pipeline, jalankan baseline pertama.
- Alex: jalankan kerangka Streamlit, buat halaman Deteksi/Tentang/Riwayat.
- Celvin: kumpulkan 8 paper, mulai Bab 1 dan tabel kajian terdahulu.
- Semua: buat repository, README, dan kanal komunikasi.

### Minggu 2 — Model dan integrasi
- Ody: bersihkan gambar rusak, dokumentasikan distribusi kelas, cek potensi duplikasi.
- Aldo: eksperimen augmentation ON dan OFF; simpan accuracy, F1, confusion matrix.
- Alex: integrasikan model hasil training dan uji di laptop serta smartphone satu jaringan.
- Celvin: tulis metode penelitian dan lengkapi kajian terdahulu.

### Minggu 3 — Validasi dan laporan
- Ody: siapkan contoh foto uji yang tidak dipakai training/validation.
- Aldo: analisis kelas yang tertukar dan keterbatasan hasil validation split.
- Alex: uji alur 3–5 langkah, tampilan responsif, error upload, dan riwayat.
- Celvin: susun hasil, pembahasan, keterbatasan, kesimpulan awal.

### Minggu 4 — Finalisasi
- Semua: dry-run presentasi, cek demo, cek tautan GitHub, finalisasi laporan.
- Celvin menggabungkan naskah; Alex memastikan aplikasi dapat dijalankan; Aldo memeriksa angka; Ody memeriksa sumber dataset dan metadata.
- Serahkan paling lambat H-3 sebelum UAS sesuai instruksi PDF.

## Checkpoint 1 — 15 item sesuai PDF

### Tim
1. Kelompok 4 orang terbentuk dan peran dibagi.
2. Repository GitHub dibuat dan semua anggota memiliki akses.
3. Jadwal kerja mingguan dan kanal komunikasi disepakati.

### Data Engineer
4. Sumber dataset dipastikan tersedia dan lisensi akademik dicek.
5. Dataset diunduh dan EDA awal dilakukan (jumlah data, distribusi kelas).
6. Rencana pelabelan/pengumpulan data tambahan disusun bila diperlukan.

### ML Engineer
7. Baseline model pertama berjalan dengan metrik awal tercatat.
8. Skema evaluasi ditetapkan (metrik dan pembagian data).
9. Item API key hanya berlaku untuk topik Generative AI; tidak diperlukan untuk proyek klasifikasi computer vision ini.

### App Developer
10. Kerangka Streamlit berjalan lokal (input dan output sementara).
11. `requirements.txt` dan README awal dibuat.
12. Wireframe alur pengguna 3–5 langkah dibuat.

### Research Writer
13. Minimal 8 paper relevan terkumpul di Mendeley/Zotero.
14. Draf Bab 1 mulai ditulis.
15. Tabel kajian terdahulu mulai diisi.

Sumber milestone: materi PDF P-09, bagian “Checkpoint Progres Proyek Akhir” dan “Papan progres kelompok”.
