# Dataset Kaggle

Unduh dataset Rice Leaf Disease yang digunakan kelompok melalui Kaggle, lalu ekstrak sehingga struktur foldernya seperti berikut:

```text
dataset/
  Bacterial Blight/
  Blast/
  Brown Spot/
  Leaf Smut/
  Healthy/       # opsional, disarankan
  Bukan Padi/    # opsional, disarankan untuk input di luar target
```

Empat folder penyakit wajib tersedia. Nama folder harus sama persis karena akan menjadi label kelas model.

`Healthy` dan `Bukan Padi` adalah kelas pendukung, bukan penyakit tambahan. Untuk menolak foto non-padi, kelas `Bukan Padi` perlu berisi variasi foto non-padi, hewan, manusia, benda, pemandangan, tanah, gambar buram, dan gambar yang tidak relevan. Tanpa contoh tersebut, model tidak dapat dijamin mengenali semua gambar asing.

Pastikan dataset digunakan sesuai lisensi Kaggle/pemiliknya. Hindari duplikasi foto yang sama antara data training dan validation.
