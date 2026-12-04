# MAIN PROGRAM

import anggota_a
import anggota_b


while True:

    print("\n==============================")
    print("     APLIKASI DAFTAR TUGAS")
    print("==============================")

    print("1. Tambah tugas")
    print("2. Tampilkan tugas")
    print("3. Tandai tugas selesai")
    print("4. Keluar")

    pilihan = input("Pilih menu: ")

    # A.MENU 1: TAMBAH TUGAS
    if pilihan == "1":

        judul = input("Masukkan nama tugas: ")

        if anggota_b.validasi_tugas(judul):

            anggota_a.tambah_tugas(judul)

        else:
            print("Judul tugas tidak boleh kosong!")

    # A.MENU 2: TAMPILKAN TUGAS
    elif pilihan == "2":

        anggota_a.tampilkan_tugas()

    # B.MENU 3: TANDAI SELESAI
    elif pilihan == "3":

        anggota_b.tandai_selesai(
            anggota_a.daftar_tugas
        )

    # B.MENU 4: KELUAR
    elif pilihan == "4":

        print("Terima kasih telah menggunakan aplikasi!")
        break

    else:

        print("Pilihan tidak tersedia!")
