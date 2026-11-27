
# ==========================================
# PROGRAM INVENTARIS TOKO ELEKTRONIK MAJU JAYA
# TUGAS PRAKTIKUM WEEK 10
# ==========================================

# 1. STRUKTUR DATA

# Tuple untuk kategori barang
KATEGORI_BARANG = ("Laptop", "Smartphone", "Aksesoris", "Komponen")

# List of Dictionaries untuk menyimpan data barang
daftar_barang = []

# Set untuk menyimpan ID barang yang unik
set_id_terdaftar = set()


# ==========================================
# 2. FUNGSI TAMBAH BARANG (CREATE)
# ==========================================

def tambah_barang():
    print("\n===== TAMBAH BARANG =====")

    # Input ID dan validasi ID duplikat
    while True:
        id_barang = input("Masukkan ID Barang: ").strip().upper()

        if id_barang == "":
            print("ID Barang tidak boleh kosong!")
        elif id_barang in set_id_terdaftar:
            print("Error! ID Barang sudah terdaftar.")
        else:
            break

    # Input nama barang
    nama = input("Masukkan Nama Barang: ").strip()

    while nama == "":
        print("Nama Barang tidak boleh kosong!")
        nama = input("Masukkan Nama Barang: ").strip()

    # Input harga dengan error handling
    while True:
        try:
            harga = int(input("Masukkan Harga Barang: Rp"))
            if harga < 0:
                print("Harga tidak boleh negatif!")
            else:
                break
        except ValueError:
            print("Error! Harga harus berupa angka. Silakan coba lagi.")

    # Input stok dengan error handling
    while True:
        try:
            stok = int(input("Masukkan Stok Barang: "))
            if stok < 0:
                print("Stok tidak boleh negatif!")
            else:
                break
        except ValueError:
            print("Error! Stok harus berupa angka. Silakan coba lagi.")

    # Menampilkan pilihan kategori
    print("\nPilih Kategori Barang:")
    for i, kategori in enumerate(KATEGORI_BARANG, start=1):
        print(f"{i}. {kategori}")

    while True:
        try:
            pilihan = int(input("Pilih kategori (1-4): "))

            if 1 <= pilihan <= len(KATEGORI_BARANG):
                kategori = KATEGORI_BARANG[pilihan - 1]
                break
            else:
                print("Pilihan kategori tidak tersedia!")

        except ValueError:
            print("Error! Masukkan angka 1 sampai 4.")

    # Membuat dictionary barang
    barang = {
        "id_barang": id_barang,
        "nama": nama,
        "harga": harga,
        "stok": stok,
        "kategori": kategori
    }

    # Menambahkan data ke List dan Set
    daftar_barang.append(barang)
    set_id_terdaftar.add(id_barang)

    print("\nBarang berhasil ditambahkan!")
    print(f"ID Barang : {id_barang}")
    print(f"Nama      : {nama}")
    print(f"Harga     : Rp{harga:,}")
    print(f"Stok      : {stok}")
    print(f"Kategori  : {kategori}")


# ==========================================
# 3. FUNGSI LIHAT SEMUA BARANG (READ)
# ==========================================

def lihat_barang():
    print("\n===== DAFTAR INVENTARIS BARANG =====")

    if len(daftar_barang) == 0:
        print("Belum ada barang yang tersimpan.")
        return

    # Menampilkan judul tabel
    print("-" * 100)
    print(
        f"{'ID BARANG':<12}"
        f"{'NAMA BARANG':<20}"
        f"{'HARGA':<18}"
        f"{'STOK':<10}"
        f"{'KATEGORI':<15}"
        f"{'KETERANGAN':<20}"
    )
    print("-" * 100)

    # Looping untuk menampilkan setiap barang
    for barang in daftar_barang:

        if barang["stok"] < 3:
            keterangan = "Stok Menipis"
        else:
            keterangan = "Stok Aman"

        print(
            f"{barang['id_barang']:<12}"
            f"{barang['nama']:<20}"
            f"{'Rp' + format(barang['harga'], ','):<18}"
            f"{barang['stok']:<10}"
            f"{barang['kategori']:<15}"
            f"{keterangan:<20}"
        )

    print("-" * 100)
    print(f"Total barang: {len(daftar_barang)}")


# ==========================================
# 4. FUNGSI HAPUS BARANG (DELETE)
# ==========================================

def hapus_barang():
    print("\n===== HAPUS BARANG =====")

    if len(daftar_barang) == 0:
        print("Belum ada barang yang dapat dihapus.")
        return

    id_barang = input("Masukkan ID Barang yang ingin dihapus: ").strip().upper()

    # Mencari barang berdasarkan ID menggunakan get
    barang_ditemukan = next(
        (barang for barang in daftar_barang
         if barang.get("id_barang") == id_barang),
        None
    )

    # Memeriksa apakah barang ditemukan
    if barang_ditemukan is None:
        print("Barang tidak ditemukan.")
    else:
        daftar_barang.remove(barang_ditemukan)
        set_id_terdaftar.discard(id_barang)

        print("Barang berhasil dihapus!")
        print(f"Barang dengan ID {id_barang} telah dihapus.")


# ==========================================
# 5. FUNGSI MENU UTAMA
# ==========================================

def menu_utama():
    while True:
        print("\n======================================")
        print("   INVENTARIS TOKO ELEKTRONIK")
        print("          MAJU JAYA")
        print("======================================")
        print("1. Tambah Barang")
        print("2. Lihat Semua Barang")
        print("3. Hapus Barang")
        print("4. Keluar")
        print("======================================")

        pilihan = input("Pilih Menu (1-4): ")

        if pilihan == "1":
            tambah_barang()

        elif pilihan == "2":
            lihat_barang()

        elif pilihan == "3":
            hapus_barang()

        elif pilihan == "4":
            print("\nTerima kasih telah menggunakan")
            print("Program Inventaris Toko Maju Jaya!")
            print("Program selesai. Sampai jumpa!")
            break

        else:
            print("Pilihan tidak valid! Silakan pilih menu 1-4.")


# ==========================================
# 6. MENJALANKAN PROGRAM
# ==========================================

if __name__ == "__main__":
    menu_utama()
