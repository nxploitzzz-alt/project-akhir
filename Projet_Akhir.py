
import os

# Konfigurasi aplikasi
NAMA_APP = "TERMINAL NOVEL READER"

# Data novel
novel = {
    "N01": {
        "judul": "Misteri di Balik Hujan",
        "penulis": "Nadia Putri",
        "genre": "Misteri",
        "favorit": False,
        "bookmark": 0,
        "bab": [
            ("Bab 1: Hujan Tengah Malam",
             "Hujan turun deras ketika Raka berjalan menuju rumahnya. "
             "Di depan sebuah rumah tua, ia melihat cahaya lampu "
             "yang tiba-tiba menyala meskipun rumah itu sudah lama kosong."),

            ("Bab 2: Rahasia Rumah Tua",
             "Raka mendekati rumah tersebut dan menemukan sebuah foto "
             "lama keluarganya. Ternyata rumah itu menyimpan rahasia "
             "masa lalu yang belum pernah diceritakan ayahnya.")
        ]
    },

    "N02": {
        "judul": "Petualangan Pulau Misterius",
        "penulis": "Dimas Pratama",
        "genre": "Petualangan",
        "favorit": False,
        "bookmark": 0,
        "bab": [
            ("Bab 1: Pulau yang Hilang",
             "Andi dan teman-temannya sedang berlayar ketika badai besar "
             "datang. Kapal mereka akhirnya terdampar di sebuah pulau "
             "yang tidak tercantum dalam peta."),

            ("Bab 2: Harta Karun",
             "Saat menjelajahi pulau, mereka menemukan sebuah gua "
             "berisi peti kayu tua. Di dalamnya terdapat harta karun "
             "dan peta untuk menemukan jalan pulang.")
        ]
    },

    "N03": {
        "judul": "Kenangan di Ujung Senja",
        "penulis": "Ayu Ramadhani",
        "genre": "Drama",
        "favorit": False,
        "bookmark": 0,
        "bab": [
            ("Bab 1: Pertemuan Kembali",
             "Sore itu, Dina duduk sendirian di taman kota. "
             "Tanpa diduga, seseorang dari masa lalunya datang "
             "menghampirinya setelah lima tahun tidak bertemu."),

            ("Bab 2: Janji di Bawah Senja",
             "Mereka berbincang tentang kenangan lama dan kesalahan "
             "masa lalu. Sebelum matahari terbenam, mereka sepakat "
             "untuk memulai kembali persahabatan.")
        ]
    }
}

# Riwayat membaca
riwayat = []

# Membersihkan layar
def bersihkan():
    os.system("cls" if os.name == "nt" else "clear")


# Menampilkan katalog
def katalog():
    bersihkan()
    print("=" * 50)
    print("             KATALOG NOVEL")
    print("=" * 50)

    for kode, data in novel.items():
        status = "★ Favorit" if data["favorit"] else ""
        print(f"\nKode    : {kode}")
        print(f"Judul   : {data['judul']}")
        print(f"Penulis : {data['penulis']}")
        print(f"Genre   : {data['genre']}")
        print(f"Jumlah  : {len(data['bab'])} Bab")
        print(f"Status  : {status}")

    print("\n" + "=" * 50)
    input("Tekan Enter untuk kembali...")


# Membaca novel
def baca_novel():
    katalog_singkat = False

    bersihkan()
    print("=== PILIH NOVEL ===")

    for kode, data in novel.items():
        print(f"{kode} - {data['judul']}")

    kode = input("\nMasukkan kode novel: ").strip().upper()

    if kode not in novel:
        print("Novel tidak ditemukan!")
        input("Tekan Enter...")
        return

    data = novel[kode]

    print(f"\nNovel: {data['judul']}")
    for i, bab in enumerate(data["bab"], 1):
        print(f"{i}. {bab[0]}")

    pilihan = input("\nPilih bab (1-2): ")

    if not pilihan.isdigit() or int(pilihan) not in (1, 2):
        print("Nomor bab tidak valid!")
        input("Tekan Enter...")
        return

    indeks = int(pilihan) - 1

    while True:
        bersihkan()

        judul, isi = data["bab"][indeks]

        print("=" * 50)
        print(data["judul"])
        print("=" * 50)
        print(f"\n{judul}\n")
        print(isi)

        print("\n" + "=" * 50)
        print(f"Bab {indeks + 1} dari 2")

        aktivitas = f"{data['judul']} - {judul}"
        if aktivitas not in riwayat:
            riwayat.append(aktivitas)

        print("\n[N] Bab berikutnya")
        print("[P] Bab sebelumnya")
        print("[B] Simpan bookmark")
        print("[Q] Keluar membaca")

        perintah = input("\nPilih: ").strip().upper()

        if perintah == "N":
            if indeks < 1:
                indeks += 1
            else:
                print("Ini bab terakhir!")
                input("Tekan Enter...")

        elif perintah == "P":
            if indeks > 0:
                indeks -= 1
            else:
                print("Ini bab pertama!")
                input("Tekan Enter...")

        elif perintah == "B":
            data["bookmark"] = indeks + 1
            print("Bookmark berhasil disimpan!")
            input("Tekan Enter...")

        elif perintah == "Q":
            break

        else:
            print("Perintah tidak valid!")
            input("Tekan Enter...")


# Mencari novel
def cari_novel():
    bersihkan()
    kata = input("Masukkan judul atau genre: ").lower().strip()

    if not kata:
        print("Kata kunci tidak boleh kosong!")
    else:
        ditemukan = False

        for kode, data in novel.items():
            if (kata in data["judul"].lower()
                    or kata in data["genre"].lower()):
                print(f"\nKode   : {kode}")
                print(f"Judul  : {data['judul']}")
                print(f"Genre  : {data['genre']}")
                ditemukan = True

        if not ditemukan:
            print("Novel tidak ditemukan!")

    input("\nTekan Enter untuk kembali...")


# Mengatur favorit
def favorit():
    bersihkan()
    print("=== DAFTAR NOVEL ===")

    for kode, data in novel.items():
        print(f"{kode} - {data['judul']}")

    kode = input("\nMasukkan kode novel: ").strip().upper()

    if kode in novel:
        novel[kode]["favorit"] = not novel[kode]["favorit"]

        if novel[kode]["favorit"]:
            print("Novel berhasil ditambahkan ke favorit!")
        else:
            print("Novel dihapus dari favorit!")
    else:
        print("Kode novel tidak ditemukan!")

    input("\nTekan Enter...")


# Menampilkan riwayat
def tampilkan_riwayat():
    bersihkan()
    print("=== RIWAYAT MEMBACA ===")

    if not riwayat:
        print("Belum ada riwayat membaca.")
    else:
        for nomor, item in enumerate(riwayat, 1):
            print(f"{nomor}. {item}")

    input("\nTekan Enter untuk kembali...")


# Menu utama
def main():
    while True:
        bersihkan()

        print("=" * 50)
        print(f"       {NAMA_APP}")
        print("=" * 50)

        print("1. Lihat katalog novel")
        print("2. Baca novel")
        print("3. Cari novel")
        print("4. Tambah / Hapus favorit")
        print("5. Riwayat membaca")
        print("6. Keluar")

        print("=" * 50)

        pilih = input("Pilih menu (1-6): ")

        if pilih == "1":
            katalog()
        elif pilih == "2":
            baca_novel()
        elif pilih == "3":
            cari_novel()
        elif pilih == "4":
            favorit()
        elif pilih == "5":
            tampilkan_riwayat()
        elif pilih == "6":
            bersihkan()
            print("Terima kasih telah menggunakan aplikasi!")
            break
        else:
            print("Pilihan tidak valid!")
            input("Tekan Enter...")


# Menjalankan aplikasi
if __name__ == "__main__":
    main()
