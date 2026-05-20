# ============================================================
# PEMBAGIAN FUNGSI
# Anggota 1 - Nama Lengkap (NIM) :
#     input_mahasiswa(), hitung_nilai_akhir()
#
# Anggota 2 - Nama Lengkap (NIM) :
#     cari_nilai_tertinggi_rekursif(), tampilkan_statistik()
#
# Anggota 3 - Nama Lengkap (NIM) :
#     simpan_ke_file(), muat_dari_file(), filter_lulus()
# ============================================================

import json

# ================== STRUKTUR DATA ==================
# Dictionary utama
data_mahasiswa = {}

# List multidimensi untuk tabel nilai
tabel_nilai = []


# ================== FUNGSI 1 ==================
def input_mahasiswa():
    try:
        nim = input("Masukkan NIM: ")
        nama = input("Masukkan Nama: ")
        kelas = input("Masukkan Kelas: ")

        # Tuple (data tetap mahasiswa)
        identitas = (nama, nim, kelas)

        tugas = float(input("Nilai Tugas: "))
        uts = float(input("Nilai UTS: "))
        uas = float(input("Nilai UAS: "))

        nilai = [tugas, uts, uas]

        nilai_akhir = hitung_nilai_akhir(nilai)

        data_mahasiswa[nim] = {
            "identitas": identitas,
            "nilai": nilai,
            "akhir": nilai_akhir
        }

        tabel_nilai.append([nim, nama, nilai_akhir])

        print("Data berhasil ditambahkan!\n")

    except ValueError:
        print("Input harus berupa angka untuk nilai!\n")


# ================== FUNGSI 2 ==================
def hitung_nilai_akhir(komponen):
    bobot = [0.3, 0.3, 0.4]
    total = 0
    for i in range(len(komponen)):
        total += komponen[i] * bobot[i]
    return round(total, 2)


# ================== FUNGSI 3 (REKURSIF) ==================
def cari_nilai_tertinggi_rekursif(data_list, index=0, maks=0):
    if index >= len(data_list):
        return maks

    if data_list[index][2] > maks:
        maks = data_list[index][2]

    return cari_nilai_tertinggi_rekursif(data_list, index + 1, maks)


# ================== FUNGSI 4 ==================
def tampilkan_statistik():
    if not tabel_nilai:
        print("Belum ada data.\n")
        return

    total = sum([row[2] for row in tabel_nilai])
    rata = total / len(tabel_nilai)

    tertinggi = cari_nilai_tertinggi_rekursif(tabel_nilai)

    print("===== STATISTIK KELAS =====")
    print(f"Jumlah Mahasiswa : {len(tabel_nilai)}")
    print(f"Rata-rata Nilai  : {round(rata,2)}")
    print(f"Nilai Tertinggi  : {tertinggi}\n")


# ================== FUNGSI 5 ==================
def filter_lulus(batas=60):
    print("===== MAHASISWA LULUS =====")
    for nim, data in data_mahasiswa.items():
        if data["akhir"] >= batas:
            print(data["identitas"][0], "-", data["akhir"])
    print()


# ================== FUNGSI 6 ==================
def simpan_ke_file():
    try:
        with open("data_nilai.json", "w") as file:
            json.dump(data_mahasiswa, file)
        print("Data berhasil disimpan!\n")
    except Exception as e:
        print("Terjadi kesalahan saat menyimpan:", e)


# ================== FUNGSI 7 ==================
def muat_dari_file():
    global data_mahasiswa, tabel_nilai
    try:
        with open("data_nilai.json", "r") as file:
            data_mahasiswa = json.load(file)

        tabel_nilai = []
        for nim, data in data_mahasiswa.items():
            nama = data["identitas"][0]
            akhir = data["akhir"]
            tabel_nilai.append([nim, nama, akhir])

        print("Data berhasil dimuat!\n")

    except FileNotFoundError:
        print("File tidak ditemukan!\n")
    except Exception as e:
        print("Terjadi kesalahan:", e)


# ================== FUNGSI TAMBAHAN ==================
def tampilkan_semua():
    print("===== DAFTAR NILAI =====")
    for row in tabel_nilai:
        print(f"NIM: {row[0]} | Nama: {row[1]} | Nilai Akhir: {row[2]}")
    print()


def menu():
    while True:
        print("===== SISTEM MANAJEMEN NILAI =====")
        print("1. Input Data Mahasiswa")
        print("2. Tampilkan Semua Nilai")
        print("3. Statistik Kelas")
        print("4. Filter Mahasiswa Lulus")
        print("5. Simpan ke File")
        print("6. Muat dari File")
        print("0. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            input_mahasiswa()
        elif pilihan == "2":
            tampilkan_semua()
        elif pilihan == "3":
            tampilkan_statistik()
        elif pilihan == "4":
            filter_lulus()
        elif pilihan == "5":
            simpan_ke_file()
        elif pilihan == "6":
            muat_dari_file()
        elif pilihan == "0":
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak valid!\n")


# ================== PROGRAM UTAMA ==================
if __name__ == "__main__":
    menu()