from datetime import datetime


def tekan_enter():
    input("\nTekan Enter untuk melanjutkan...")


def tambah_riwayat(riwayat, kategori, operasi, detail):
    entri = {
        'waktu': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'kategori': kategori,
        'operasi': operasi,
        'detail': detail
    }
    riwayat.append(entri)
    if len(riwayat) > 10:
        riwayat.pop(0)


# === RUMUS KONVERSI SUHU ===

def celsius_ke_fahrenheit(c):
    return (c * 9 / 5) + 32    # rumus: (C × 9/5) + 32

def celsius_ke_kelvin(c):
    return c + 273.15           # rumus: C + 273.15

def celsius_ke_reaumur(c):
    return c * 4 / 5            # rumus: C × 4/5

def fahrenheit_ke_celsius(f):
    return (f - 32) * 5 / 9    # rumus: (F - 32) × 5/9

def kelvin_ke_celsius(k):
    return k - 273.15           # rumus: K - 273.15

def reaumur_ke_celsius(r):
    return r * 5 / 4            # rumus: R × 5/4


def konversi_suhu(nilai, dari, ke):
    # strategi: konversi ke Celsius dulu, lalu ke skala tujuan
    if dari == ke:
        return nilai

    if dari == 'C':
        celsius = nilai
    elif dari == 'F':
        celsius = fahrenheit_ke_celsius(nilai)
    elif dari == 'K':
        celsius = kelvin_ke_celsius(nilai)
    elif dari == 'R':
        celsius = reaumur_ke_celsius(nilai)
    else:
        raise ValueError(f"Skala '{dari}' tidak dikenal!")

    if ke == 'C':
        return celsius
    elif ke == 'F':
        return celsius_ke_fahrenheit(celsius)
    elif ke == 'K':
        return celsius_ke_kelvin(celsius)
    elif ke == 'R':
        return celsius_ke_reaumur(celsius)
    else:
        raise ValueError(f"Skala '{ke}' tidak dikenal!")


def klasifikasi_suhu(celsius):
    # klasifikasi berdasarkan rentang suhu Celsius
    if celsius <= 0:
        return "Beku"
    elif celsius <= 15:
        return "Dingin"
    elif celsius <= 25:
        return "Normal"
    elif celsius <= 35:
        return "Panas"
    else:
        return "Sangat Panas"


def simbol_suhu(skala):
    simbol = {'C': '°C', 'F': '°F', 'K': 'K', 'R': '°R'}
    return simbol.get(skala, '')


# === SUBMENU ===

def menu_konversi_suhu(riwayat):
    skala_list = {'1': 'C', '2': 'F', '3': 'K', '4': 'R'}
    nama_skala = {'C': 'Celsius', 'F': 'Fahrenheit', 'K': 'Kelvin', 'R': 'Reaumur'}

    print("\nSkala Suhu:")
    print("1. Celsius (°C)")
    print("2. Fahrenheit (°F)")
    print("3. Kelvin (K)")
    print("4. Reaumur (°R)")

    dari_input = input("\nDari (1-4): ").strip()
    ke_input = input("Ke (1-4): ").strip()

    if dari_input not in skala_list or ke_input not in skala_list:
        print("[ERROR] Pilihan skala tidak valid!")
        return

    dari = skala_list[dari_input]
    ke = skala_list[ke_input]

    try:
        nilai = float(input(f"Nilai ({nama_skala[dari]}): "))
        hasil = konversi_suhu(nilai, dari, ke)

        # hitung celsius untuk klasifikasi
        celsius = nilai if dari == 'C' else konversi_suhu(nilai, dari, 'C')
        klas = klasifikasi_suhu(celsius)

        detail = f"{nilai}{simbol_suhu(dari)} = {hasil:.2f}{simbol_suhu(ke)} [{klas}]"
        print(f"\nHasil        : {hasil:.2f}{simbol_suhu(ke)}")
        print(f"Klasifikasi  : {klas}")
        tambah_riwayat(riwayat, "Suhu", "Konversi", detail)

    except ValueError as e:
        print(f"\n[ERROR] {e}")


def menu_tabel_konversi(riwayat):
    try:
        awal = int(input("Suhu awal (°C) : "))
        akhir = int(input("Suhu akhir (°C): "))
        step = int(input("Step           : "))

        if step <= 0:
            print("[ERROR] Step harus lebih dari 0!")
            return

        print(f"\n{'°C':>8} | {'°F':>10} | {'K':>10} | {'°R':>10} | {'Klasifikasi':>14}")
        print("-" * 62)

        c = awal
        while c <= akhir:
            f = celsius_ke_fahrenheit(c)
            k = celsius_ke_kelvin(c)
            r = celsius_ke_reaumur(c)
            klas = klasifikasi_suhu(c)
            print(f"{c:>8.1f} | {f:>10.2f} | {k:>10.2f} | {r:>10.2f} | {klas:>14}")
            c += step

        tambah_riwayat(riwayat, "Suhu", "Tabel Konversi", f"Tabel {awal}°C - {akhir}°C (step {step})")

    except ValueError:
        print("\n[ERROR] Input harus berupa angka!")


def menu_klasifikasi_suhu(riwayat):
    try:
        nilai = float(input("Masukkan suhu (°C): "))
        klas = klasifikasi_suhu(nilai)
        detail = f"{nilai}°C -> {klas}"
        print(f"\nSuhu         : {nilai}°C")
        print(f"Klasifikasi  : {klas}")
        tambah_riwayat(riwayat, "Suhu", "Klasifikasi", detail)
    except ValueError:
        print("\n[ERROR] Input harus berupa angka!")


# === MENU UTAMA KALKULATOR SUHU ===

def kalkulator_suhu(riwayat):
    while True:
        print("\n=== KALKULATOR SUHU ===")
        print("1. Konversi Satuan")
        print("2. Tabel Konversi")
        print("3. Klasifikasi Suhu")
        print("0. Kembali ke Menu Utama")

        pilih = input("\nPilih: ").strip()

        if pilih == '1':
            menu_konversi_suhu(riwayat)
        elif pilih == '2':
            menu_tabel_konversi(riwayat)
        elif pilih == '3':
            menu_klasifikasi_suhu(riwayat)
        elif pilih == '0':
            break
        else:
            print("Pilihan tidak valid!")

        tekan_enter()
