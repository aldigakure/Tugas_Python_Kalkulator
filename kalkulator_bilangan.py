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


# === VALIDASI INPUT ===

def validasi_biner(nilai_str):
    return all(c in '01' for c in nilai_str)

def validasi_oktal(nilai_str):
    return all(c in '01234567' for c in nilai_str)

def validasi_heksadesimal(nilai_str):
    return all(c in '0123456789ABCDEFabcdef' for c in nilai_str)


# === KONVERSI BASIS (ALGORITMA MANUAL) ===

def desimal_ke_basis(desimal, basis):
    # algoritma pembagian beruntun: bagi terus sampai 0, baca sisa dari bawah
    digit_map = '0123456789ABCDEF'

    if desimal == 0:
        return '0', ['0 / {} = 0 sisa 0'.format(basis)]

    langkah = []
    sisa_list = []
    n = desimal

    while n > 0:
        sisa = n % basis
        bagi = n // basis
        digit_sisa = digit_map[sisa]
        langkah.append(f"{n:>5} / {basis} = {bagi:<5} sisa {digit_sisa} ↑")
        sisa_list.append(digit_sisa)
        n = bagi

    sisa_list.reverse()  # hasil dibaca dari bawah ke atas
    hasil_str = ''.join(sisa_list)
    return hasil_str, langkah


def basis_ke_desimal(nilai_str, basis):
    # algoritma perpangkatan: setiap digit × basis^posisi, lalu dijumlahkan
    digit_map = '0123456789ABCDEF'
    panjang = len(nilai_str)
    hasil = 0
    bagian = []
    detail = []

    for i, c in enumerate(nilai_str.upper()):
        digit_val = digit_map.index(c)
        pangkat_val = panjang - 1 - i
        kontribusi = digit_val * (basis ** pangkat_val)
        bagian.append(f"{digit_val}×{basis}^{pangkat_val}")
        detail.append(str(kontribusi))
        hasil += kontribusi

    langkah_str = ' + '.join(bagian)
    detail_str = ' + '.join(detail)
    return hasil, langkah_str, detail_str


def konversi_antar_basis(nilai_str, dari_basis, ke_basis):
    # strategi: konversi ke desimal dulu, lalu dari desimal ke tujuan
    nama_basis = {2: 'Biner', 8: 'Oktal', 10: 'Desimal', 16: 'Heksadesimal'}
    semua_langkah = []

    # langkah 1: ke desimal
    if dari_basis == 10:
        desimal = int(nilai_str)
        semua_langkah.append(f"Nilai desimal: {desimal}")
    else:
        desimal, langkah_str, detail_str = basis_ke_desimal(nilai_str, dari_basis)
        semua_langkah.append(f"Konversi {nama_basis[dari_basis]} -> Desimal:")
        semua_langkah.append(f"  {nilai_str} = {langkah_str}")
        semua_langkah.append(f"       = {detail_str}")
        semua_langkah.append(f"       = {desimal}")

    # langkah 2: dari desimal ke tujuan
    if ke_basis == 10:
        hasil = str(desimal)
        semua_langkah.append(f"\nHasil: {desimal}")
    else:
        hasil, langkah_div = desimal_ke_basis(desimal, ke_basis)
        semua_langkah.append(f"\nKonversi Desimal -> {nama_basis[ke_basis]}:")
        for lg in langkah_div:
            semua_langkah.append(f"  {lg}")
        semua_langkah.append(f"\nHasil: {hasil}")

    # verifikasi
    if ke_basis != 10:
        verif_desimal, _, _ = basis_ke_desimal(hasil, ke_basis)
    else:
        verif_desimal = desimal
    semua_langkah.append(f"Verifikasi: {hasil} (basis {ke_basis}) = {verif_desimal} (desimal) ✓")

    return hasil, semua_langkah


# === OPERASI ARITMATIKA NON-DESIMAL ===

def operasi_non_desimal(val1_str, val2_str, basis, operasi):
    # konversi ke desimal, hitung, lalu konversi balik
    des1, _, _ = basis_ke_desimal(val1_str.upper(), basis)
    des2, _, _ = basis_ke_desimal(val2_str.upper(), basis)

    if operasi == '+':
        hasil_des = des1 + des2
    elif operasi == '-':
        hasil_des = des1 - des2
        if hasil_des < 0:
            raise ValueError("Hasil pengurangan negatif tidak didukung!")
    else:
        raise ValueError("Operasi tidak valid!")

    hasil_str, _ = desimal_ke_basis(hasil_des, basis)

    # tampilan column-wise (seperti hitung manual di kertas)
    lebar = max(len(val1_str), len(val2_str), len(hasil_str)) + 2
    langkah = []
    langkah.append(f"  {val1_str.upper():>{lebar}}")
    langkah.append(f"{operasi} {val2_str.upper():>{lebar}}")
    langkah.append(f"  {'-' * lebar}")
    langkah.append(f"  {hasil_str:>{lebar}}")
    langkah.append(f"\nVerifikasi: {des1} {operasi} {des2} = {hasil_des} (desimal)")

    return hasil_str, langkah


# === SUBMENU ===

def menu_konversi_basis(riwayat):
    basis_map = {'1': 10, '2': 2, '3': 8, '4': 16}
    nama = {'1': 'Desimal', '2': 'Biner', '3': 'Oktal', '4': 'Heksadesimal'}

    print("\nBasis Bilangan:")
    print("1. Desimal (10)")
    print("2. Biner (2)")
    print("3. Oktal (8)")
    print("4. Heksadesimal (16)")

    dari_input = input("\nDari (1-4): ").strip()
    ke_input = input("Ke (1-4): ").strip()

    if dari_input not in basis_map or ke_input not in basis_map:
        print("[ERROR] Pilihan tidak valid!")
        return

    dari_basis = basis_map[dari_input]
    ke_basis = basis_map[ke_input]
    nilai = input(f"Nilai ({nama[dari_input]}): ").strip().upper()

    try:
        if dari_basis == 10:
            int(nilai)
        elif dari_basis == 2 and not validasi_biner(nilai):
            print("[ERROR] Bilangan biner hanya boleh mengandung 0 dan 1!")
            return
        elif dari_basis == 8 and not validasi_oktal(nilai):
            print("[ERROR] Bilangan oktal hanya boleh mengandung digit 0-7!")
            return
        elif dari_basis == 16 and not validasi_heksadesimal(nilai):
            print("[ERROR] Bilangan heksadesimal hanya boleh mengandung 0-9 dan A-F!")
            return
    except ValueError:
        print("[ERROR] Input bukan bilangan yang valid!")
        return

    hasil, langkah = konversi_antar_basis(nilai, dari_basis, ke_basis)

    print(f"\nLangkah Konversi:")
    for lg in langkah:
        print(lg)

    detail = f"{nilai} (basis {dari_basis}) = {hasil} (basis {ke_basis})"
    tambah_riwayat(riwayat, "Bilangan", "Konversi Basis", detail)


def menu_operasi_non_desimal(riwayat):
    print("\nBasis:")
    print("1. Biner (2)")
    print("2. Oktal (8)")
    print("3. Heksadesimal (16)")

    basis_map = {'1': 2, '2': 8, '3': 16}
    nama = {'1': 'Biner', '2': 'Oktal', '3': 'Heksadesimal'}

    basis_input = input("\nPilih basis (1-3): ").strip()
    if basis_input not in basis_map:
        print("[ERROR] Pilihan tidak valid!")
        return

    basis = basis_map[basis_input]

    print("\nOperasi:")
    print("1. Penjumlahan (+)")
    print("2. Pengurangan (-)")

    op_input = input("Pilih operasi (1-2): ").strip()
    op_map = {'1': '+', '2': '-'}
    if op_input not in op_map:
        print("[ERROR] Pilihan tidak valid!")
        return

    operasi = op_map[op_input]
    val1 = input(f"Bilangan pertama ({nama[basis_input]}): ").strip().upper()
    val2 = input(f"Bilangan kedua ({nama[basis_input]}): ").strip().upper()

    if basis == 2 and (not validasi_biner(val1) or not validasi_biner(val2)):
        print("[ERROR] Input bukan bilangan biner yang valid!")
        return
    elif basis == 8 and (not validasi_oktal(val1) or not validasi_oktal(val2)):
        print("[ERROR] Input bukan bilangan oktal yang valid!")
        return
    elif basis == 16 and (not validasi_heksadesimal(val1) or not validasi_heksadesimal(val2)):
        print("[ERROR] Input bukan bilangan heksadesimal yang valid!")
        return

    try:
        hasil, langkah = operasi_non_desimal(val1, val2, basis, operasi)

        print(f"\nProses Perhitungan:")
        for lg in langkah:
            print(lg)

        detail = f"{val1} {operasi} {val2} = {hasil} (basis {basis})"
        tambah_riwayat(riwayat, "Bilangan", f"Aritmatika {nama[basis_input]}", detail)

    except ValueError as e:
        print(f"\n[ERROR] {e}")


# === MENU UTAMA KALKULATOR BILANGAN ===

def kalkulator_bilangan(riwayat):
    while True:
        print("\n=== KALKULATOR BILANGAN ===")
        print("1. Konversi Basis")
        print("2. Operasi Aritmatika Biner/Oktal/Heks")
        print("0. Kembali ke Menu Utama")

        pilih = input("\nPilih: ").strip()

        if pilih == '1':
            menu_konversi_basis(riwayat)
        elif pilih == '2':
            menu_operasi_non_desimal(riwayat)
        elif pilih == '0':
            break
        else:
            print("Pilihan tidak valid!")

        tekan_enter()
