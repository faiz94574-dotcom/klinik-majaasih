import json
import os
from datetime import datetime

class Pasien:
    def __init__(self, id_antrean, nama, kategori, waktu_daftar=None):
        self.id_antrean = id_antrean
        self.nama = nama
        self.kategori = kategori  # "Darurat" atau "Reguler"
        self.waktu_daftar = waktu_daftar if waktu_daftar else datetime.now().strftime("%H:%M:%S")

    def to_dict(self):
        return {
            "id_antrean": self.id_antrean,
            "nama": self.nama,
            "kategori": self.kategori,
            "waktu_daftar": self.waktu_daftar
        }

class SistemAntrean:
    def __init__(self, filename="klinik_data.json"):
        self.filename = filename
        self.antrean = []
        self.riwayat = []
        self.counter = 1
        self.load_data()

    def load_data(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    data = json.load(f)
                    self.antrean = [Pasien(**p) for p in data.get("antrean", [])]
                    self.riwayat = data.get("riwayat", [])
                    self.counter = data.get("counter", 1)
            except:
                self.antrean = []
                self.riwayat = []
                self.counter = 1

    def save_data(self):
        data = {
            "antrean": [p.to_dict() for p in self.antrean],
            "riwayat": self.riwayat,
            "counter": self.counter
        }
        with open(self.filename, 'w') as f:
            json.dump(data, f, indent=4)

    def tambah_pasien(self, nama, kategori):
        id_baru = f"K-{self.counter:03d}"
        pasien_baru = Pasien(id_baru, nama, kategori)
        
        if kategori == "Darurat":
            index_insert = 0
            for i, p in enumerate(self.antrean):
                if p.kategori == "Darurat":
                    index_insert = i + 1
                else:
                    break
            self.antrean.insert(index_insert, pasien_baru)
        else:
            self.antrean.append(pasien_baru)
        
        self.counter += 1
        self.save_data()
        return id_baru

    def panggil_pasien(self):
        if not self.antrean:
            return None
        
        pasien = self.antrean.pop(0)
        data_selesai = pasien.to_dict()
        data_selesai["waktu_selesai"] = datetime.now().strftime("%H:%M:%S")
        self.riwayat.append(data_selesai)
        self.save_data()
        return pasien

    def get_estimasi(self, index):
        return index * 15

    def cari_pasien(self, keyword):
        hasil = []
        for i, p in enumerate(self.antrean):
            if keyword.lower() in p.nama.lower() or keyword.upper() in p.id_antrean:
                hasil.append((i + 1, p))
        return hasil

    def hapus_riwayat(self):
        self.riwayat = []
        self.save_data()
