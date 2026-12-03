# Nama Lengkap : IRENE SEKADA SIREGAR
# NIM          : 4332601017
# Kelas        : RKS 1A PAGI
# RKS101 - Praktikum Pekan X - Program CLI & Git

import hashlib      # alat untuk membuat hash (sidik jari data)
import os.path      # alat untuk urusan berkas dan folder


# Soal 1 (fungsi hash berkas, diambil dari tugas Pekan IX)
def hash_berkas(nama):
    with open(nama, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


# Soal 3: memuat data dari ports.txt; berkas yang tidak ada ditangani try/except
def muat(nama):
    ports = []
    try:
        with open(nama) as f:
            for baris in f:
                baris = baris.strip()
                if baris == "":
                    continue
                try:
                    port = int(baris)
                except ValueError:
                    print("Dilewati:", baris)
                    continue
                if 1 <= port <= 65535:
                    ports.append(port)
                else:
                    print("Dilewati:", baris)
    except FileNotFoundError:
        print(nama, "tidak ada, mulai dengan data kosong.")
    return ports


def menu_cek_port(ports):
    if len(ports) == 0:
        print("Belum ada port untuk dicek.")
        return
    for p in ports:
        if p in [21, 23, 3389]:
            print("Port", p, "berisiko")
        else:
            print("Port", p, "aman")


def menu_hash_teks():
    t = input("Teks: ")
    print(hashlib.sha256(t.encode()).hexdigest()[:16])


# Soal 1: pilihan "3. Cek integritas berkas" (satu fungsi baru + satu elif)
def menu_cek_integritas():
    nama = input("Nama berkas: ").strip()
    try:
        sekarang = hash_berkas(nama)
    except FileNotFoundError:
        print("Berkas", nama, "tidak ditemukan.")
        return
    baseline = "baseline-" + nama
    if not os.path.exists(baseline):
        with open(baseline, "w") as f:
            f.write(sekarang)
        print("Baseline disimpan ke", baseline)
    else:
        with open(baseline) as f:
            tersimpan = f.read().strip()
        if sekarang == tersimpan:
            print("AMAN:", nama, "tidak berubah.")
        else:
            print("PERINGATAN:", nama, "berubah!")


def main():
    ports = muat("ports.txt")   # Soal 3: dipanggil saat program mulai
    print("== TOOLKIT RKS ==")
    print("1. Cek port  2. Hash teks  3. Cek integritas berkas  0. Keluar")
    while True:
        pilih = input("Pilih [1/2/3/0]: ").strip()
        if pilih == "1":
            menu_cek_port(ports)
        elif pilih == "2":
            menu_hash_teks()
        elif pilih == "3":      # Soal 1
            menu_cek_integritas()
        elif pilih == "0":
            print("Sampai jumpa")
            break
        else:
            print("Pilihan", pilih, "tidak dikenal.")


if __name__ == "__main__":
    main()
