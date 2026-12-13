# 🏥 Klinik Maja Asih - Sistem Antrean Digital

Sistem manajemen antrean klinik berbasis web yang dirancang untuk efisiensi pelayanan pasien dengan fitur prioritas kategori darurat.

## 🚀 Fitur Utama
- **Dashboard Antrean**: Pantau daftar pasien aktif secara real-time.
- **Sistem Prioritas**: Pasien kategori **Darurat** otomatis mendapatkan prioritas di atas pasien Reguler.
- **Notifikasi Suara**: Suara denting (beep) saat memanggil pasien berikutnya.
- **Statistik Cepat**: Lihat jumlah antrean aktif, pasien terlayani, dan total estimasi waktu tunggu.
- **Manajemen Riwayat**: Catatan pasien yang sudah dilayani dengan fitur hapus riwayat.
- **Ekspor Data**: Download data antrean dalam format **CSV** atau **Excel**.
- **Jam Real-time**: Memudahkan pemantauan waktu operasional.

## 🛠️ Teknologi yang Digunakan
- **Backend**: Python 3.x, Flask
- **Frontend**: HTML5, CSS3, JavaScript (ES6)
- **Framework UI**: Bootstrap 5
- **Font**: Poppins (Google Fonts)
- **Penyimpanan**: JSON (File-based database)

## 📋 Prasyarat
Pastikan Anda sudah menginstal:
- Python 3.10 atau lebih baru
- Pip (Python package manager)

## ⚙️ Instalasi & Cara Menjalankan
1. **Clone repositori ini:**
   ```bash
   git clone https://github.com/faiz94574-dotcom/klinik-majaasih.git
   cd klinik-majaasih
   ```

2. **Instal dependensi:**
   ```bash
   pip install flask pandas openpyxl
   ```

3. **Jalankan aplikasi:**
   ```bash
   python web_app.py
   ```

4. **Buka di browser:**
   Akses `http://127.0.0.1:5000`

## 📁 Struktur Proyek
- `web_app.py`: Server Flask (Backend)
- `logic.py`: Logika sistem antrean dan prioritas
- `templates/`: Kumpulan file HTML (Frontend)
- `klinik_data.json`: Database lokal penyimpanan data
- `kesimpulan.txt`: Dokumentasi evaluasi pengembangan

---
Dibuat dengan ❤️ untuk efisiensi pelayanan kesehatan.
