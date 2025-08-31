import kamus

kamusnya = kamus.kamus


# Fungsi untuk menambah kata baru
def tambah_kata(kamus_e, kata):
    """# Fungsi untuk menambah kata baru"""
    if kata not in kamus_e:
        arti = str(input("Masukkan arti kata: "))
        kamus_e[kata] = arti.lower()
        print(f"\nKata '{kata}' berhasil ditambahkan.")
    else:
        print(f"\nKata '{kata}' sudah ada dalam kamus.")
    print("====================================")


# Fungsi untuk menampilkan semua kata dalam kamus
def tampilkan_kata(kamus_e):
    """# Fungsi untuk menampilkan semua kata dalam kamus"""
    print("\nKata dalam Kamus")
    print("===================================")
    if not kamus_e:
        print("Kamus masih kosong.")
    for kata in kamus_e.keys():
        print(kata.title())
    print("===================================")


# Fungsi untuk mencari arti kata
def cari_kata(kamus_e, kata):
    """# Fungsi untuk mencari arti kata"""
    print(" ")
    if kata in kamus_e:
        artinya = kamus_e[kata]
        print(f"Arti dari '{kata}' adalah: \n'{artinya.capitalize()}'")
    else:
        print(f"Kata '{kata}' tidak ditemukan dalam kamus.")
        print("====================================")
        tambah = str(input("Tambahkan kata ke dalam kamus? (y/n): "))
        if tambah == "y":
            tambah_kata(kamus_e, kata)
        else:
            print("okkee~")
    print("====================================")


# Fungsi untuk menghapus kata
def hapus_kata(kamus_e, kata):
    """# Fungsi untuk menghapus kata"""
    if kata in kamus_e:
        del kamus_e[kata]
        print(f"\nKata '{kata}' berhasil dihapus.")
    else:
        print(f"\nKata '{kata}' tidak ditemukan dalam kamus.")
    print("====================================")


# Fungsi untuk merevisi arti kata
def revisi_kata(kamus_e):
    """# Fungsi untuk merevisi arti kata"""
    print("====================================")

    kata = str(input("Masukkan kata yang ingin direvisi: "))
    if kata in kamus_e:
        print(f"arti '{kata}' sebelumnya adalah: {kamusnya[kata]}")
        arti_baru = str(input("Masukkan arti baru: "))
        kamus_e[kata] = arti_baru
        print(f"\nArti dari '{kata}' berhasil direvisi.")
    else:
        print(f"Kata '{kata}' tidak ditemukan dalam kamus.")
    print("====================================")


# Fungsi untuk menyimpan kamus ke file
def simpan_kamus(kamus_e):
    """# Fungsi untuk menyimpan kamus ke file"""
    print("====================================")
    print("Menyimpan kamus ke file 'kamus.py'")
    with open("kamus.py", "w") as file:
        file.write("kamus = {\n")
        for kata, arti in kamus_e.items():
            file.write(f"   '{kata}': '{arti}',\n")
        file.write("}\n")
    print(f"\nKamus berhasil disimpan. Total kata: {len(kamus_e)}")
    print("====================================")


# User memilih menu
while True:
    # Menampilkan menu
    print("\n================== KAMUS INFORMATIKA ====================")
    print("1. Menampilkan Kata dalam Kamus")
    print("2. Cari Kata")
    print("3. Tambah Kata")
    print("4. Hapus Kata")
    print("5. Revisi Arti Kata")
    print("6. Simpan dan Keluar")
    print("=========================================================")

    # Menentukan Pilihan User
    pilihan = int(input("Masukkan Pilihan Anda: (1 - 6) ?"))

    # mengeksekusi pilihan user
    if pilihan == 1:
        tampilkan_kata(kamusnya)
    elif pilihan == 2:
        print("\nFitur Mencari Kata")
        print("=============================")
        kata = str(input("Masukkan kata yang ingin dicari: "))
        cari_kata(kamusnya, kata.lower())
    elif pilihan == 3:
        print("\nFitur Menambah Kata Baru")
        print("=============================")
        kata = str(input("Masukkan kata yang ingin ditambahkan: "))
        tambah_kata(kamusnya, kata.lower())
    elif pilihan == 4:
        print("\nFitur Menghapus Kata")
        print("=============================")
        kata = str(input("Masukkan kata yang ingin dihapus: "))
        hapus_kata(kamusnya, kata.lower())
    elif pilihan == 5:
        print("\n Fitur Revisi Arti Kata")
        revisi_kata(kamusnya)
    elif pilihan == 6:
        print("\nFitur Simpan dan Keluar")
        simpan_kamus(kamusnya)
        print("\nDibuild oleh kelompok 01 ")
        print("1. Muhammad Shohih Arrifa'i (241111038)")
        print("2. Ahmad Rozaqi (241111056)")
        break
    else:
        print("\n[ ⚠️ Pilihanmu tidak ditemukan ]")
