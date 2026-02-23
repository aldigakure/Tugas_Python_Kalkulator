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


# === KONVERSI IP ===

def ip_ke_biner(ip_str):
    # konversi setiap oktet ke 8-bit biner secara manual
    oktet_list = ip_str.split('.')
    biner_list = []

    for oktet in oktet_list:
        nilai = int(oktet)
        biner = ''
        for i in range(7, -1, -1):
            if nilai >= 2 ** i:
                biner += '1'
                nilai -= 2 ** i
            else:
                biner += '0'
        biner_list.append(biner)

    return '.'.join(biner_list)


def biner_ke_ip(biner_str):
    oktet_list = biner_str.split('.')
    desimal_list = []

    for oktet in oktet_list:
        nilai = 0
        for i, bit in enumerate(oktet):
            nilai += int(bit) * (2 ** (7 - i))
        desimal_list.append(str(nilai))

    return '.'.join(desimal_list)


# === PERHITUNGAN SUBNET ===

def hitung_subnet(ip_str, prefix):
    # buat subnet mask: prefix bit '1' diikuti sisa bit '0'
    mask_biner = '1' * prefix + '0' * (32 - prefix)
    mask_oktet = [mask_biner[i:i+8] for i in range(0, 32, 8)]
    mask_str = '.'.join(mask_oktet)
    mask_desimal = biner_ke_ip(mask_str)

    ip_oktet = [int(x) for x in ip_str.split('.')]
    mask_oktet_int = [int(x, 2) for x in mask_oktet]

    # network address = IP AND subnet mask
    network = [ip_oktet[i] & mask_oktet_int[i] for i in range(4)]
    network_str = '.'.join(str(x) for x in network)

    # broadcast address = network OR (NOT subnet mask)
    broadcast = [network[i] | (255 - mask_oktet_int[i]) for i in range(4)]
    broadcast_str = '.'.join(str(x) for x in broadcast)

    # jumlah host = 2^(32-prefix) - 2 (dikurangi network & broadcast)
    jumlah_host = max((2 ** (32 - prefix)) - 2, 0)

    return {
        'ip': ip_str,
        'prefix': prefix,
        'subnet_mask': mask_desimal,
        'subnet_biner': mask_str,
        'network': network_str,
        'broadcast': broadcast_str,
        'jumlah_host': jumlah_host,
        'ip_biner': ip_ke_biner(ip_str),
        'network_biner': ip_ke_biner(network_str),
        'broadcast_biner': ip_ke_biner(broadcast_str)
    }


def validasi_ip(ip_str):
    # IP harus 4 oktet, masing-masing 0-255
    bagian = ip_str.split('.')
    if len(bagian) != 4:
        return False
    for b in bagian:
        try:
            n = int(b)
            if n < 0 or n > 255:
                return False
        except ValueError:
            return False
    return True


# === MENU UTAMA KALKULATOR IP ===

def kalkulator_ip(riwayat):
    while True:
        print("\n=== KALKULATOR IP ADDRESS (BONUS) ===")
        print("1. Hitung Subnet")
        print("2. Konversi IP ke Biner")
        print("0. Kembali ke Menu Utama")

        pilih = input("\nPilih: ").strip()

        if pilih == '1':
            ip = input("\nMasukkan IP Address (contoh: 192.168.1.10): ").strip()
            if not validasi_ip(ip):
                print("[ERROR] Format IP tidak valid!")
                tekan_enter()
                continue

            try:
                prefix = int(input("Masukkan Prefix Length (contoh: 24): ").strip())
                if prefix < 0 or prefix > 32:
                    print("[ERROR] Prefix harus antara 0-32!")
                    tekan_enter()
                    continue
            except ValueError:
                print("[ERROR] Prefix harus berupa angka!")
                tekan_enter()
                continue

            hasil = hitung_subnet(ip, prefix)

            print(f"\n{'='*50}")
            print(f"  Hasil Perhitungan Subnet")
            print(f"{'='*50}")
            print(f"  IP Address     : {hasil['ip']}")
            print(f"  IP (Biner)     : {hasil['ip_biner']}")
            print(f"  Prefix         : /{hasil['prefix']}")
            print(f"  Subnet Mask    : {hasil['subnet_mask']}")
            print(f"  Mask (Biner)   : {hasil['subnet_biner']}")
            print(f"  Network Addr   : {hasil['network']}")
            print(f"  Network (Bin)  : {hasil['network_biner']}")
            print(f"  Broadcast Addr : {hasil['broadcast']}")
            print(f"  Broadcast (Bin): {hasil['broadcast_biner']}")
            print(f"  Jumlah Host    : {hasil['jumlah_host']}")
            print(f"{'='*50}")

            detail = (f"IP: {ip}/{prefix} -> Net: {hasil['network']}, "
                      f"BC: {hasil['broadcast']}, Host: {hasil['jumlah_host']}")
            tambah_riwayat(riwayat, "IP Address", "Subnet", detail)

        elif pilih == '2':
            ip = input("\nMasukkan IP Address: ").strip()
            if not validasi_ip(ip):
                print("[ERROR] Format IP tidak valid!")
                tekan_enter()
                continue

            biner = ip_ke_biner(ip)
            print(f"\nIP Desimal : {ip}")
            print(f"IP Biner   : {biner}")

            detail = f"{ip} -> {biner}"
            tambah_riwayat(riwayat, "IP Address", "Konversi IP", detail)

        elif pilih == '0':
            break
        else:
            print("Pilihan tidak valid!")

        tekan_enter()
