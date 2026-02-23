
import os
from datetime import datetime

# import modul-modul kalkulator
from kalkulator_aritmatika import kalkulator_aritmatika
from kalkulator_suhu import kalkulator_suhu
from kalkulator_bilangan import kalkulator_bilangan
from kalkulator_ip import kalkulator_ip

riwayat = []  # nyimpen riwayat, max 10


def bersihkan_layar():
    os.system('cls' if os.name == 'nt' else 'clear')  # biar layar ga penuh bro


def tekan_enter():
    input("\nTekan Enter untuk melanjutkan...")


def tampilkan_menu_utama():
    print("\n╔══════════════════════════════════════╗")
    print("║     SISTEM KALKULATOR MULTI-FUNGSI   ║")
    print("╠══════════════════════════════════════╣")
    print("║  1. Kalkulator Aritmatika            ║")
    print("║  2. Kalkulator Suhu                  ║")
    print("║  3. Kalkulator Konversi Bilangan     ║")
    print("║  4. Kalkulator IP Address (Bonus)    ║")
    print("║  5. Riwayat Perhitungan              ║")
    print("║  6. Export Hasil ke File             ║")
    print("║  0. Keluar                           ║")
    print("╚══════════════════════════════════════╝")


def tampilkan_riwayat():
    print("\n=== RIWAYAT PERHITUNGAN ===")

    if not riwayat:
        print("Belum ada riwayat perhitungan.")
        return

    # tampilin format tabel biar rapi
    print(f"\n{'No':<4} {'Waktu':<20} {'Kategori':<14} {'Operasi':<20} {'Detail'}")
    print("-" * 90)

    for i, r in enumerate(reversed(riwayat), 1):  # urutannya dibalik, yg terbaru duluan
        print(f"{i:<4} {r['waktu']:<20} {r['kategori']:<14} {r['operasi']:<20} {r['detail']}")


def export_ke_file():
    if not riwayat:
        print("\nBelum ada riwayat untuk di-export!")
        return

    # nama file pake timestamp biar ga nabrak file lama
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    nama_file = f"riwayat_kalkulator_{timestamp}.txt"
    direktori = os.path.dirname(os.path.abspath(__file__))
    path_file = os.path.join(direktori, nama_file)

    try:
        with open(path_file, 'w', encoding='utf-8') as f:
            f.write("=" * 70 + "\n")
            f.write("       RIWAYAT PERHITUNGAN - KALKULATOR MULTI-FUNGSI\n")
            f.write(f"       Diekspor pada: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 70 + "\n\n")

            for i, r in enumerate(riwayat, 1):
                f.write(f"[{i}] {r['waktu']} | {r['kategori']} | {r['operasi']}\n")
                f.write(f"    Detail: {r['detail']}\n")
                f.write("-" * 50 + "\n")

            f.write(f"\nTotal: {len(riwayat)} perhitungan\n")

        print(f"\nRiwayat berhasil diekspor ke: {path_file}")

    except IOError as e:
        print(f"\n[ERROR] Gagal menulis file: {e}")


def main():
    # loop utama program
    while True:
        bersihkan_layar()
        tampilkan_menu_utama()

        pilih = input("\nPilih menu (0-6): ").strip()

        if pilih == '1':
            kalkulator_aritmatika(riwayat)
        elif pilih == '2':
            kalkulator_suhu(riwayat)
        elif pilih == '3':
            kalkulator_bilangan(riwayat)
        elif pilih == '4':
            kalkulator_ip(riwayat)
        elif pilih == '5':
            tampilkan_riwayat()
            tekan_enter()
        elif pilih == '6':
            export_ke_file()
            tekan_enter()
        elif pilih == '0':
            print("\nTerima kasih telah menggunakan Kalkulator Multi-Fungsi!")
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid! Silakan pilih 0-6.")
            tekan_enter()


# jalanin program
if __name__ == "__main__":
    main()
