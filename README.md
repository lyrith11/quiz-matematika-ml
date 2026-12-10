# Quiz Matematika SMA - Machine Learning Lokal

Aplikasi kuis matematika SMA berbasis Python dan Streamlit. Pengguna memasukkan teks materi atau mengunggah file, model klasifikasi menentukan topik yang dikenali, lalu aplikasi menyusun kuis dari template soal yang sudah disiapkan.

## Fitur

- Input materi melalui teks, `.txt`, `.docx`, dan PDF yang memiliki teks yang dapat diekstrak.
- Klasifikasi topik dengan TF-IDF dan model lokal: Naive Bayes serta Logistic Regression dibandingkan menggunakan validasi silang.
- Lima topik: Persamaan & Fungsi Kuadrat; Eksponen & Logaritma; Barisan & Deret; Trigonometri Dasar; Peluang.
- Soal pilihan ganda, isian singkat, atau campuran.
- Tingkat kesulitan mudah, sedang, dan sulit.
- Penilaian otomatis, kunci jawaban, langkah pengerjaan, dan pembahasan konsep.
- Model yang sudah dilatih disertakan di folder `models/`, sehingga aplikasi tidak perlu melatih model setiap kali dijalankan.

## Cara menjalankan di Windows + VS Code

Disarankan menggunakan Python 3.11 atau 3.12. Buka folder proyek ini di VS Code, lalu buka Terminal.

1. Buat virtual environment:

   ```powershell
   py -3.12 -m venv .venv
   ```

2. Aktifkan virtual environment:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   Jika PowerShell menolak menjalankan skrip aktivasi, jalankan perintah berikut untuk sesi terminal saat ini, kemudian ulangi aktivasi:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   ```

3. Pasang dependensi:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. Jalankan aplikasi:

   ```powershell
   streamlit run app.py
   ```

   Browser akan membuka aplikasi Streamlit. Jika tidak terbuka otomatis, salin alamat lokal yang ditampilkan terminal (biasanya `http://localhost:8501`).

> Instalasi library Python biasanya memerlukan koneksi internet. Setelah dependensi terpasang dan file model tersedia, aplikasi berjalan di komputer lokal tanpa API AI dan tanpa koneksi internet.

## Melatih ulang model

Model terlatih sudah disertakan. Untuk membangun dataset kembali dan melatih ulang model:

```powershell
python build_dataset.py
python train.py
```

Hasil pelatihan tersimpan sebagai:

- `models/topic_classifier.joblib` - model klasifikasi terlatih.
- `models/metrics.json` - hasil perbandingan model dan evaluasi.
- `models/confusion_matrix.png` - confusion matrix data uji internal.

Algoritma dibandingkan berdasarkan F1-macro pada validasi silang. Setelah model terbaik dilatih, metrik dihitung pada data uji internal dan set uji independen.

## Menjalankan pengujian

```powershell
python -m pytest -q
```

Tes memeriksa parser jawaban, semua template soal, pilihan ganda, pembagian jumlah kuis, dan pemanggilan model klasifikasi.

## Struktur proyek

```text
quiz-matematika-ml/
├── app.py
├── build_dataset.py
├── train.py
├── requirements.txt
├── README.md
├── data/
│   ├── bank_kalimat.py
│   ├── bank_uji_independen.py
│   ├── dataset_materi.csv
│   └── uji_independen.csv
├── mathquiz/
│   ├── config.py
│   ├── answers.py
│   ├── preprocessing.py
│   ├── file_reader.py
│   ├── classifier.py
│   ├── train_model.py
│   ├── quiz.py
│   └── questions/
│       ├── base.py
│       ├── kuadrat.py
│       ├── eksponen_log.py
│       ├── barisan_deret.py
│       ├── trigonometri.py
│       └── peluang.py
├── models/
│   ├── topic_classifier.joblib
│   ├── metrics.json
│   └── confusion_matrix.png
└── tests/
    ├── test_answers.py
    ├── test_questions.py
    ├── test_quiz.py
    └── test_classifier.py
```

## Catatan batasan dan validitas

1. Model klasifikasi bukan model generatif. Model hanya memperkirakan topik materi; variasi soal dibuat dengan template dan perhitungan Python.
2. Karena itu, soal mengikuti topik yang dikenali, bukan mengambil atau menguji setiap kalimat dari dokumen pengguna.
3. Dataset contoh disusun khusus untuk prototipe karena belum tersedia dataset publik siap pakai yang sudah sesuai dengan kebutuhan klasifikasi paragraf matematika SMA berbahasa Indonesia. Saat ini terdapat 120 contoh untuk pelatihan/uji internal (20 per label) dan 30 contoh uji independen (5 per label). Dataset perlu ditambah dan diuji pada dokumen dari sumber lain sebelum hasil akurasi ditafsirkan secara luas.
4. PDF hasil scan/foto belum didukung karena membutuhkan OCR.
5. Isian singkat pada versi ini menerima bilangan bulat, desimal, dan pecahan. Jawaban bentuk aljabar atau bentuk akar belum didukung.
6. Langkah dan pembahasan tersedia untuk setiap template, tetapi cakupan konsepnya terbatas pada soal-soal yang dibuat oleh generator.

## Penggunaan melalui GitHub

Jangan mengunggah data pribadi atau kunci rahasia. Model dan dataset prototipe dapat disimpan dalam repositori; folder `.venv/` dan cache sudah diabaikan melalui `.gitignore`.
