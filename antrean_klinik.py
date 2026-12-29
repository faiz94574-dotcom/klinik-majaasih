import os
from logic import SistemAntrean

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_file = os.path.join(base_dir, "klinik_data.json")
    sistem = SistemAntrean(data_file)
    
    while True:
        clear_screen()
        print("=== SISTEM ANTREAN KLINIK MAJA ASIH (CLI) ===")
        print(f"Total Antrean: {len(sistem.antrean)} pasien")
        print("-" * 35)
        print("1. Tambah Pasien")
        print("2. Panggil Pasien Selanjutnya")
        print("3. Lihat Daftar Antrean")
        print("4. Cari Pasien")
        print("5. Lihat Riwayat")
        print("6. Keluar")
        print("-" * 35)
        
        pilihan = input("Pilih menu (1-6): ")
        
        if pilihan == '1':
            nama = input("Nama Pasien: ").strip()
            while not nama:
                nama = input("Nama tidak boleh kosong: ").strip()
            print("Kategori:")
            print("1. Reguler")
            print("2. Darurat")
            kat_pilih = input("Pilih (1/2): ")
            kategori = "Darurat" if kat_pilih == '2' else "Reguler"
            
            id_antrean = sistem.tambah_pasien(nama, kategori)
            print(f"\nBerhasil! ID Antrean: {id_antrean}")
            input("\nTekan Enter untuk kembali...")

        elif pilihan == '2':
            pasien = sistem.panggil_pasien()
            if pasien:
                print(f"\nMemanggil Pasien: [{pasien.id_antrean}] {pasien.nama}")
                print(f"Kategori: {pasien.kategori}")
                print("Silahkan menuju ruang periksa.")
            else:
                print("\nAntrean kosong.")
            input("\nTekan Enter untuk kembali...")

        elif pilihan == '3':
            print("\n--- DAFTAR ANTREAN SAAT INI ---")
            if not sistem.antrean:
                print("Tidak ada antrean.")
            else:
                print(f"{'No':<3} | {'ID':<7} | {'Nama':<15} | {'Kategori':<10} | {'Estimasi Wait':<10}")
                print("-" * 55)
                for i, p in enumerate(sistem.antrean):
                    est = sistem.get_estimasi(i)
                    print(f"{i+1:<3} | {p.id_antrean:<7} | {p.nama[:15]:<15} | {p.kategori:<10} | {est} menit")
            input("\nTekan Enter untuk kembali...")

        elif pilihan == '4':
            keyword = input("\nMasukkan Nama atau ID: ")
            hasil = sistem.cari_pasien(keyword)
            if hasil:
                print(f"\nFound {len(hasil)} matching patients:")
                for pos, p in hasil:
                    print(f"Posisi: {pos} | ID: {p.id_antrean} | Nama: {p.nama} | Kat: {p.kategori}")
            else:
                print("\nPasien tidak ditemukan.")
            input("\nTekan Enter untuk kembali...")

        elif pilihan == '5':
            print("\n--- RIWAYAT PASIEN HARI INI ---")
            if not sistem.riwayat:
                print("Belum ada pasien yang dilayani.")
            else:
                for r in sistem.riwayat:
                    print(f"[{r['waktu_selesai']}] {r['id_antrean']} - {r['nama']} ({r['kategori']})")
            input("\nTekan Enter untuk kembali...")

        elif pilihan == '6':
            print("\nTerima kasih! Data telah disimpan.")
            break
        
        else:
            print("\nPilihan tidak valid.")
            input("\nTekan Enter untuk kembali...")

if __name__ == "__main__":
    main()
