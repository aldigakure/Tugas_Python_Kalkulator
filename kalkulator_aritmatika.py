import math
import re
from datetime import datetime


def tekan_enter():
    input("\nTekan Enter untuk melanjutkan...")


def tambah_riwayat(riwayat, kategori, operasi, detail):
    # simpan maksimal 10 entri terakhir
    entri = {
        'waktu': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'kategori': kategori,
        'operasi': operasi,
        'detail': detail
    }
    riwayat.append(entri)
    if len(riwayat) > 10:
        riwayat.pop(0)


# === OPERASI DASAR ===

def penjumlahan(a, b):
    return a + b

def pengurangan(a, b):
    return a - b

def perkalian(a, b):
    return a * b

def pembagian(a, b):
    if b == 0:
        raise ValueError("Pembagian dengan nol tidak diperbolehkan!")
    return a / b

def pangkat(a, b):
    return a ** b

def modulo(a, b):
    if b == 0:
        raise ValueError("Modulo dengan nol tidak diperbolehkan!")
    return a % b

def akar_kuadrat(a):
    if a < 0:
        raise ValueError("Akar kuadrat bilangan negatif tidak terdefinisi!")
    return math.sqrt(a)


# === OPERASI ILMIAH (input sudut dalam derajat) ===

def hitung_sin(sudut):
    return math.sin(math.radians(sudut))

def hitung_cos(sudut):
    return math.cos(math.radians(sudut))

def hitung_tan(sudut):
    return math.tan(math.radians(sudut))

def hitung_log(nilai):
    if nilai <= 0:
        raise ValueError("Logaritma hanya untuk bilangan positif!")
    return math.log10(nilai)

def hitung_ln(nilai):
    if nilai <= 0:
        raise ValueError("Logaritma natural hanya untuk bilangan positif!")
    return math.log(nilai)


# === PARSER EKSPRESI BERANTAI ===

def tokenisasi(ekspresi):
    # pecah ekspresi jadi list angka dan operator
    pola = r'(\d+\.?\d*|[+\-*/^%])'
    token_mentah = re.findall(pola, ekspresi.replace(' ', ''))
    tokens = []
    for t in token_mentah:
        try:
            tokens.append(float(t))
        except ValueError:
            tokens.append(t)
    return tokens


def evaluasi_ekspresi(ekspresi):
    # evaluasi dengan precedence: * / ^ % duluan, baru + -
    tokens = tokenisasi(ekspresi)
    if not tokens:
        raise ValueError("Ekspresi kosong!")

    # fase 1: hitung operator prioritas tinggi (* / ^ %)
    langkah_antara = list(tokens)
    i = 0
    while i < len(langkah_antara):
        if isinstance(langkah_antara[i], str) and langkah_antara[i] in ('*', '/', '^', '%'):
            op = langkah_antara[i]
            a = langkah_antara[i - 1]
            b = langkah_antara[i + 1]
            if op == '*':
                hasil_op = perkalian(a, b)
            elif op == '/':
                hasil_op = pembagian(a, b)
            elif op == '^':
                hasil_op = pangkat(a, b)
            elif op == '%':
                hasil_op = modulo(a, b)
            langkah_antara[i - 1:i + 2] = [hasil_op]
        else:
            i += 1

    # fase 2: hitung operator prioritas rendah (+ -)
    i = 0
    while i < len(langkah_antara):
        if isinstance(langkah_antara[i], str) and langkah_antara[i] in ('+', '-'):
            op = langkah_antara[i]
            a = langkah_antara[i - 1]
            b = langkah_antara[i + 1]
            if op == '+':
                hasil_op = penjumlahan(a, b)
            elif op == '-':
                hasil_op = pengurangan(a, b)
            langkah_antara[i - 1:i + 2] = [hasil_op]
        else:
            i += 1

    tokens_str = ' '.join(str(t) for t in tokens)
    hasil_akhir = langkah_antara[0]
    langkah_str = f"{tokens_str} = {hasil_akhir}"
    return hasil_akhir, langkah_str


# === SUBMENU ===

def menu_operasi_dasar(riwayat):
    print("\n--- Operasi Dasar ---")
    print("1. Penjumlahan (+)")
    print("2. Pengurangan (-)")
    print("3. Perkalian (*)")
    print("4. Pembagian (/)")
    print("5. Pangkat (^)")
    print("6. Modulo (%)")
    print("7. Akar Kuadrat (√)")
    print("0. Kembali")

    pilih = input("\nPilih operasi: ").strip()

    try:
        if pilih == '0':
            return

        if pilih == '7':
            a = float(input("Masukkan bilangan: "))
            hasil = akar_kuadrat(a)
            detail = f"√{a} = {hasil}"
            print(f"\nHasil: {detail}")
            tambah_riwayat(riwayat, "Aritmatika", "Akar Kuadrat", detail)
            return

        a = float(input("Masukkan bilangan pertama: "))
        b = float(input("Masukkan bilangan kedua: "))

        if pilih == '1':
            hasil = penjumlahan(a, b)
            detail = f"{a} + {b} = {hasil}"
        elif pilih == '2':
            hasil = pengurangan(a, b)
            detail = f"{a} - {b} = {hasil}"
        elif pilih == '3':
            hasil = perkalian(a, b)
            detail = f"{a} * {b} = {hasil}"
        elif pilih == '4':
            hasil = pembagian(a, b)
            detail = f"{a} / {b} = {hasil}"
        elif pilih == '5':
            hasil = pangkat(a, b)
            detail = f"{a} ^ {b} = {hasil}"
        elif pilih == '6':
            hasil = modulo(a, b)
            detail = f"{a} % {b} = {hasil}"
        else:
            print("Pilihan tidak valid!")
            return

        print(f"\nHasil: {detail}")
        tambah_riwayat(riwayat, "Aritmatika", "Operasi Dasar", detail)

    except ValueError as e:
        print(f"\n[ERROR] {e}")


def menu_operasi_ilmiah(riwayat):
    print("\n--- Operasi Ilmiah ---")
    print("1. Sinus (sin)")
    print("2. Cosinus (cos)")
    print("3. Tangen (tan)")
    print("4. Logaritma basis 10 (log)")
    print("5. Logaritma natural (ln)")
    print("0. Kembali")

    pilih = input("\nPilih operasi: ").strip()

    try:
        if pilih == '0':
            return

        nilai = float(input("Masukkan nilai: "))

        if pilih == '1':
            hasil = hitung_sin(nilai)
            detail = f"sin({nilai}°) = {hasil:.6f}"
        elif pilih == '2':
            hasil = hitung_cos(nilai)
            detail = f"cos({nilai}°) = {hasil:.6f}"
        elif pilih == '3':
            hasil = hitung_tan(nilai)
            detail = f"tan({nilai}°) = {hasil:.6f}"
        elif pilih == '4':
            hasil = hitung_log(nilai)
            detail = f"log({nilai}) = {hasil:.6f}"
        elif pilih == '5':
            hasil = hitung_ln(nilai)
            detail = f"ln({nilai}) = {hasil:.6f}"
        else:
            print("Pilihan tidak valid!")
            return

        print(f"\nHasil: {detail}")
        tambah_riwayat(riwayat, "Aritmatika", "Operasi Ilmiah", detail)

    except ValueError as e:
        print(f"\n[ERROR] {e}")


def menu_ekspresi_berantai(riwayat):
    print("\n--- Ekspresi Berantai ---")
    print("Operator yang didukung: + - * / ^ %")
    print("Contoh: 5 + 3 * 2 - 4 / 2")

    ekspresi = input("\nMasukkan ekspresi: ").strip()

    try:
        hasil, langkah = evaluasi_ekspresi(ekspresi)
        print(f"\nHasil  : {hasil}")
        print(f"Langkah: {langkah}")
        tambah_riwayat(riwayat, "Aritmatika", "Ekspresi Berantai", langkah)
    except (ValueError, IndexError, ZeroDivisionError) as e:
        print(f"\n[ERROR] Ekspresi tidak valid! {e}")


# === MENU UTAMA KALKULATOR ARITMATIKA ===

def kalkulator_aritmatika(riwayat):
    while True:
        print("\n=== KALKULATOR ARITMATIKA ===")
        print("1. Operasi Dasar")
        print("2. Operasi Ilmiah")
        print("3. Ekspresi Berantai")
        print("0. Kembali ke Menu Utama")

        pilih = input("\nPilih: ").strip()

        if pilih == '1':
            menu_operasi_dasar(riwayat)
        elif pilih == '2':
            menu_operasi_ilmiah(riwayat)
        elif pilih == '3':
            menu_ekspresi_berantai(riwayat)
        elif pilih == '0':
            break
        else:
            print("Pilihan tidak valid!")

        tekan_enter()
