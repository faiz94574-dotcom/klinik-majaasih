# Laporan Tugas Besar Dasar Pemrograman: Sistem Antrean Klinik Sehat

## 1. Latar Belakang
Dalam fasilitas kesehatan seperti klinik atau puskesmas, manajemen antrean adalah hal yang krusial. Seringkali terjadi kondisi di mana pasien dengan kondisi darurat harus didahulukan tanpa mengabaikan pasien reguler yang sudah datang lebih awal. Program ini dibuat untuk mendigitalisasi proses tersebut dengan menerapkan logika antrean prioritas.

## 2. Tujuan
1. Mengotomatisasi urutan pemanggilan pasien.
2. Menerapkan sistem prioritas untuk pasien kategori "Darurat".
3. Menyediakan estimasi waktu tunggu bagi pasien.
4. Menyimpan data secara permanen sehingga tidak hilang saat aplikasi ditutup.

## 3. Struktur Program & Logika
Program ini dibangun menggunakan bahasa **Python** dengan konsep **Object-Oriented Programming (OOP)**.

### a. Struktur Data (Class Diagram)
- **Class `Pasien`**: Menyimpan atribut `id_antrean`, `nama`, `kategori`, dan `waktu_daftar`.
- **Class `SistemAntrean`**: Mengelola daftar pasien menggunakan `List` sebagai *Priority Queue*.

### b. Logika Prioritas (Flowchart)
Logika utama terdapat pada fungsi `tambah_pasien`:
1. Jika pasien berkategori **Reguler**, maka ia dimasukkan ke posisi terakhir.
2. Jika pasien berkategori **Darurat**, program akan mencari indeks terakhir pasien darurat, lalu menyisipkannya setelah itu.

### c. Estimasi Waktu
Rumus: `Posisi Antrean * 15 Menit`.

## 4. Fitur Utama
1. **Tambah Pasien**: Input data dengan kategori prioritas.
2. **Panggil Pasien**: Sistem FIFO (First In First Out) dengan *priority injection*.
3. **Lihat Antrean**: Tabel status antrean dan estimasi waktu.
4. **Cari Pasien**: Filter berdasarkan nama atau ID.
5. **Riwayat**: Catatan pasien yang sudah dilayani.
6. **Persistence**: Auto-save ke `klinik_data.json`.

## 5. Dokumentasi (Screenshots)
*(Silakan ambil screenshot dari terminal saat menjalankan fitur 1, 2, dan 3, lalu lampirkan di sini)*

## 6. Cara Penggunaan
1. Pastikan Python terinstal.
2. Jalankan perintah: `python antrean_klinik.py`.
3. Gunakan menu interaktif (1-6).

## 7. Penutup
Sistem ini memenuhi kriteria efisiensi dan persistensi data untuk tugas tingkat menengah.

---
**Catatan untuk Dosen**: Laporan ini disusun dalam format Markdown untuk fleksibilitas. Untuk mengonversi ke **.docx**, Anda dapat membuka file ini di editor seperti *VS Code* (dengan ekstensi Markdown PDF/Docx) atau cukup copy-paste konten ini ke *Microsoft Word*.
