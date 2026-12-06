import os
import json
import textwrap
import webbrowser

try:
    from library import search_all_sources
except ImportError:
    search_all_sources = None
# =========================================================
# KONFIGURASI
# =========================================================
NAMA_APP = "TERMINAL PERPUSTAKAAN NOVEL"
FILE_DATA = "novel_data.json"
GENRE_LIST = [
    "Romance",
    "Fantasi",
    "Misteri",
    "Horor",
    "Petualangan",
    "Drama",
    "Komedi",
    "Thriller",
    "Sci-Fi",
    "Action"
]
data_aplikasi = {
    "novel": {},
    "riwayat": [],
    "wattpad": [],
    "online_saved": []
}
# =========================================================
# PENYIMPANAN DATA JSON
# =========================================================
def simpan_data():
    """Menyimpan seluruh data aplikasi ke file JSON."""
    try:
        with open(FILE_DATA, "w", encoding="utf-8") as file:
            json.dump(data_aplikasi, file, indent=4, ensure_ascii=False)
    except OSError as error:
        print(f"Gagal menyimpan data: {error}")
def muat_data():
    """Memuat data JSON. Jika file belum ada atau masih kosong,
    aplikasi akan membuat database kosong secara otomatis."""
    global data_aplikasi
    if not os.path.exists(FILE_DATA):
        simpan_data()
        return
    try:
        with open(FILE_DATA, "r", encoding="utf-8") as file:
            isi_file = file.read().strip()
        if not isi_file:
            data_aplikasi = {"novel": {}, "riwayat": [], "wattpad": [], "online_saved": []}
            simpan_data()
            return
        data = json.loads(isi_file)
        if not isinstance(data, dict):
            raise ValueError("Format data utama tidak valid.")
        data_aplikasi = {
            "novel": data.get("novel", {}),
            "riwayat": data.get("riwayat", []),
            "wattpad": data.get("wattpad", []),
            "online_saved": data.get("online_saved", [])
        }
# Memastikan struktur setiap novel sesuai format aplikasi.
        for item in data_aplikasi["novel"].values():
            item.setdefault("judul", "Tanpa Judul")
            item.setdefault("penulis", "Tidak diketahui")
            item.setdefault("genre", "Drama")
            item.setdefault("favorit", False)
            item.setdefault("bookmark", 0)
            item.setdefault("bab", [])
# Mendukung format bab lama berbentuk tuple/list:
# ("Judul Bab", "Isi cerita")
            bab_baru = []
            for bab in item["bab"]:
                if isinstance(bab, (list, tuple)) and len(bab) >= 2:
                    bab_baru.append({"judul": bab[0], "isi": bab[1]})
                elif isinstance(bab, dict):
                    bab.setdefault("judul", "Tanpa Judul")
                    bab.setdefault("isi", "")
                    bab_baru.append(bab)
            item["bab"] = bab_baru
        simpan_data()
    except (json.JSONDecodeError, OSError, ValueError, TypeError) as error:
        print(f"Data JSON tidak dapat dibaca: {error}")
        print("Database kosong akan dibuat. Periksa atau cadangkan file JSON lama.")
        data_aplikasi = {"novel": {}, "riwayat": [], "wattpad": [], "online_saved": []}
        simpan_data()
        input("Tekan Enter untuk melanjutkan...")
# =========================================================
# FUNGSI DASAR
# =========================================================
def bersihkan():
    os.system("cls" if os.name == "nt" else "clear")
def jeda():
    input("\nTekan Enter untuk melanjutkan...")
def novel():
    return data_aplikasi["novel"]
def buat_kode():
    nomor = 1
    while f"N{nomor:03d}" in novel():
        nomor += 1
    return f"N{nomor:03d}"
def pilih_novel():
    if not novel():
        print("\nBelum ada novel yang tersedia.")
        return None
    print("\n=== DAFTAR NOVEL ===")
    for kode, item in novel().items():
        print(f"{kode} - {item['judul']}")
    kode = input("\nMasukkan kode novel: ").strip().upper()
    if kode not in novel():
        print("Novel tidak ditemukan!")
        return None
    return kode
def pilih_genre(genre_sekarang=None):
    """Menampilkan daftar genre dan mengembalikan genre yang dipilih."""
    print("\n=== PILIH GENRE ===")
    for nomor, genre in enumerate(GENRE_LIST, 1):
        penanda = " (sekarang)" if genre == genre_sekarang else ""
        print(f"{nomor}. {genre}{penanda}")
    print("0. Batal")
    pilihan = input("\nPilih genre: ").strip()
    if pilihan == "0":
        return None
    if not pilihan.isdigit():
        print("Pilihan harus berupa angka!")
        return None
    nomor = int(pilihan)
    if not 1 <= nomor <= len(GENRE_LIST):
        print("Nomor genre tidak tersedia!")
        return None
    return GENRE_LIST[nomor - 1]
def input_teks(pesan, teks_lama=None):
    """Menerima teks cerita beberapa baris sampai pengguna mengetik SELESAI."""
    print(f"\n{pesan}")
    if teks_lama is not None:
        print("\nTeks sebelumnya:")
        print("-" * 50)
        print(teks_lama)
        print("-" * 50)
        print("Masukkan teks baru untuk menggantinya.")
    print("Ketik SELESAI pada baris baru untuk mengakhiri.")
    print("-" * 50)
    baris = []
    while True:
        teks = input()
        if teks.strip().upper() == "SELESAI":
            break
        baris.append(teks)
    return "\n".join(baris).strip()
# =========================================================
# KATALOG
# =========================================================
def katalog():
    bersihkan()
    print("=" * 55)
    print("KATALOG NOVEL".center(55))
    print("=" * 55)
    if not novel():
        print("\nBelum ada novel.")
        print("Gunakan menu 'Buat novel sendiri' untuk menambahkan novel.")
    else:
        for kode, item in novel().items():
            status = "★ Favorit" if item["favorit"] else "-"
            print(f"\nKode    : {kode}")
            print(f"Judul   : {item['judul']}")
            print(f"Penulis : {item['penulis']}")
            print(f"Genre   : {item['genre']}")
            print(f"Jumlah  : {len(item['bab'])} Bab")
            print(f"Status  : {status}")
    print("\n" + "=" * 55)
    jeda()
# =========================================================
# MEMBUAT NOVEL
# =========================================================
def buat_novel():
    bersihkan()
    print("=" * 55)
    print("BUAT NOVEL SENDIRI".center(55))
    print("=" * 55)
    judul = input("\nMasukkan judul novel: ").strip()
    if not judul:
        print("Judul tidak boleh kosong!")
        jeda()
        return
    penulis = input("Masukkan nama penulis: ").strip()
    if not penulis:
        print("Nama penulis tidak boleh kosong!")
        jeda()
        return
    genre = pilih_genre()
    if genre is None:
        print("Pembuatan novel dibatalkan karena genre belum dipilih.")
        jeda()
        return
    print("\n=== PEMBUATAN BAB PERTAMA ===")
    judul_bab = input("Masukkan judul bab: ").strip()
    if not judul_bab:
        judul_bab = "Bab 1"
    isi = input_teks("Masukkan isi cerita:")
    if not isi:
        print("Isi cerita tidak boleh kosong. Novel tidak dibuat.")
        jeda()
        return
    kode = buat_kode()
    data_aplikasi["novel"][kode] = {
        "judul": judul,
        "penulis": penulis,
        "genre": genre,
        "favorit": False,
        "bookmark": 0,
        "bab": [{"judul": judul_bab, "isi": isi}]
    }
    simpan_data()
    print("\nNovel berhasil dibuat!")
    print(f"Kode novel : {kode}")
    print(f"Judul      : {judul}")
    print(f"Penulis    : {penulis}")
    print(f"Genre      : {genre}")
    while True:
        tambah = input("\nTambahkan bab berikutnya? (y/n): ").strip().lower()
        if tambah == "y":
            tambah_bab(kode)
        elif tambah == "n":
            break
        else:
            print("Masukkan y atau n.")
    simpan_data()
    print("\nNovel berhasil disimpan!")
    jeda()
def tambah_bab(kode):
    if kode not in novel():
        print("Novel tidak ditemukan!")
        return
    item = novel()[kode]
    nomor = len(item["bab"]) + 1
    print(f"\n=== MENAMBAHKAN BAB {nomor} ===")
    judul_bab = input("Judul bab: ").strip()
    if not judul_bab:
        judul_bab = f"Bab {nomor}"
    isi = input_teks("Masukkan isi cerita:")
    if not isi:
        print("Isi bab tidak boleh kosong!")
        return
    item["bab"].append({"judul": judul_bab, "isi": isi})
    simpan_data()
    print("Bab berhasil ditambahkan!")
# =========================================================
# MEMBACA NOVEL
# =========================================================
def baca_novel():
    bersihkan()
    print("=== PILIH NOVEL ===")
    kode = pilih_novel()
    if kode is None:
        jeda()
        return
    item = novel()[kode]
    if not item["bab"]:
        print("Novel ini belum memiliki bab!")
        jeda()
        return
    print("\n=== DAFTAR BAB ===")
    for nomor, bab in enumerate(item["bab"], 1):
        print(f"{nomor}. {bab['judul']}")
    print("\n0. Mulai dari bab pertama")
    print("B. Lanjutkan dari bookmark")
    pilihan = input("\nPilih bab: ").strip().upper()
    if pilihan == "B":
        indeks = item["bookmark"]
    elif pilihan.isdigit():
        indeks = int(pilihan) - 1
        if indeks == -1:
            indeks = 0
    else:
        print("Pilihan tidak valid!")
        jeda()
        return
    if not 0 <= indeks < len(item["bab"]):
        indeks = 0
    while True:
        bersihkan()
        bab = item["bab"][indeks]
        print("=" * 60)
        print(item["judul"].center(60))
        print("=" * 60)
        print(f"\nPenulis : {item['penulis']}")
        print(f"Genre   : {item['genre']}")
        print("\n" + "-" * 60)
        print(bab["judul"].center(60))
        print("-" * 60 + "\n")
        isi = bab["isi"]
        for paragraf in isi.splitlines():
            if paragraf.strip():
                print(textwrap.fill(paragraf, width=65))
            else:
                print()
        print("\n" + "=" * 60)
        print(f"Bab {indeks + 1} dari {len(item['bab'])}")
        aktivitas = f"{kode} - {item['judul']} - {bab['judul']}"
        if aktivitas not in data_aplikasi["riwayat"]:
            data_aplikasi["riwayat"].append(aktivitas)
            simpan_data()
        print("\n[N] Bab berikutnya")
        print("[P] Bab sebelumnya")
        print("[B] Simpan bookmark")
        print("[Q] Keluar membaca")
        perintah = input("\nPilih: ").strip().upper()
        if perintah == "N":
            if indeks < len(item["bab"]) - 1:
                indeks += 1
            else:
                print("Ini bab terakhir!")
                jeda()
        elif perintah == "P":
            if indeks > 0:
                indeks -= 1
            else:
                print("Ini bab pertama!")
                jeda()
        elif perintah == "B":
            item["bookmark"] = indeks
            simpan_data()
            print("Bookmark berhasil disimpan!")
            jeda()
        elif perintah == "Q":
            break
        else:
            print("Perintah tidak valid!")
            jeda()
# =========================================================
# EDIT NOVEL
# =========================================================
def edit_novel():
    bersihkan()
    print("=== EDIT NOVEL ===")
    kode = pilih_novel()
    if kode is None:
        jeda()
        return
    item = novel()[kode]
    while True:
        bersihkan()
        print("=" * 50)
        print("PENGEDITAN NOVEL".center(50))
        print("=" * 50)
        print(f"\nJudul   : {item['judul']}")
        print(f"Penulis : {item['penulis']}")
        print(f"Genre   : {item['genre']}")
        print(f"Jumlah  : {len(item['bab'])} Bab")
        print("\n1. Edit judul novel")
        print("2. Edit nama penulis")
        print("3. Edit genre")
        print("4. Edit bab")
        print("5. Tambahkan bab")
        print("6. Hapus bab")
        print("7. Kembali")
        pilih = input("\nPilih menu: ").strip()
        if pilih == "1":
            baru = input("Judul baru: ").strip()
            if baru:
                item["judul"] = baru
                print("Judul berhasil diubah!")
            else:
                print("Judul tidak boleh kosong!")
        elif pilih == "2":
            baru = input("Nama penulis baru: ").strip()
            if baru:
                item["penulis"] = baru
                print("Nama penulis berhasil diubah!")
            else:
                print("Nama penulis tidak boleh kosong!")
        elif pilih == "3":
            baru = pilih_genre(item["genre"])
            if baru:
                item["genre"] = baru
                print(f"Genre berhasil diubah menjadi {baru}!")
        elif pilih == "4":
            if not item["bab"]:
                print("Belum ada bab untuk diedit!")
            else:
                for nomor, bab in enumerate(item["bab"], 1):
                    print(f"{nomor}. {bab['judul']}")
                nomor = input("\nPilih nomor bab: ").strip()
                if nomor.isdigit() and 1 <= int(nomor) <= len(item["bab"]):
                    bab = item["bab"][int(nomor) - 1]
                    print("\n1. Edit judul bab")
                    print("2. Edit isi cerita")
                    edit = input("Pilih: ").strip()
                    if edit == "1":
                        baru = input("Judul bab baru: ").strip()
                        if baru:
                            bab["judul"] = baru
                            print("Judul bab berhasil diubah!")
                        else:
                            print("Judul bab tidak boleh kosong!")
                    elif edit == "2":
                        baru = input_teks("Masukkan isi cerita baru:", bab["isi"])
                        if baru:
                            bab["isi"] = baru
                            print("Isi cerita berhasil diubah!")
                        else:
                            print("Isi cerita tidak boleh kosong!")
                    else:
                        print("Pilihan tidak valid!")
                else:
                    print("Nomor bab tidak valid!")
        elif pilih == "5":
            tambah_bab(kode)
        elif pilih == "6":
            if len(item["bab"]) <= 1:
                print("Novel harus memiliki minimal satu bab!")
            else:
                for nomor, bab in enumerate(item["bab"], 1):
                    print(f"{nomor}. {bab['judul']}")
                nomor = input("\nBab yang ingin dihapus: ").strip()
                if nomor.isdigit() and 1 <= int(nomor) <= len(item["bab"]):
                    indeks = int(nomor) - 1
                    konfirmasi = input(
                        "Yakin ingin menghapus bab ini? (y/n): "
                    ).strip().lower()
                    if konfirmasi == "y":
                        del item["bab"][indeks]
                        item["bookmark"] = min(
                            item["bookmark"], len(item["bab"]) - 1
                        )
                        print("Bab berhasil dihapus!")
                else:
                    print("Nomor bab tidak valid!")
        elif pilih == "7":
            simpan_data()
            break
        else:
            print("Pilihan tidak valid!")
        simpan_data()
        jeda()
# =========================================================
# CARI NOVEL BERDASARKAN GENRE
# =========================================================
def cari_novel():
    bersihkan()
    print("=" * 50)
    print("CARI NOVEL BERDASARKAN GENRE".center(50))
    print("=" * 50)
    genre_pilihan = pilih_genre()
    if genre_pilihan is None:
        return
    bersihkan()
    print("=" * 55)
    print(f"HASIL PENCARIAN: {genre_pilihan.upper()}".center(55))
    print("=" * 55)
    ditemukan = False
    for kode, item in novel().items():
        if item["genre"].casefold() == genre_pilihan.casefold():
            print(f"\nKode    : {kode}")
            print(f"Judul   : {item['judul']}")
            print(f"Penulis : {item['penulis']}")
            print(f"Genre   : {item['genre']}")
            print(f"Jumlah  : {len(item['bab'])} Bab")
            ditemukan = True
    if not ditemukan:
        print("\nBelum ada novel dalam genre ini.")
        print("Buat novel baru dan pilih genre tersebut.")
    jeda()
# =========================================================
# FAVORIT
# =========================================================
def favorit():
    bersihkan()
    print("=== TAMBAH / HAPUS FAVORIT ===")
    kode = pilih_novel()
    if kode is None:
        jeda()
        return
    item = novel()[kode]
    item["favorit"] = not item["favorit"]
    if item["favorit"]:
        print("Novel berhasil ditambahkan ke favorit!")
    else:
        print("Novel dihapus dari favorit!")
    simpan_data()
    jeda()
def daftar_favorit():
    bersihkan()
    print("=" * 50)
    print("DAFTAR NOVEL FAVORIT".center(50))
    print("=" * 50)
    ditemukan = False
    for kode, item in novel().items():
        if item["favorit"]:
            print(f"\n{kode} - {item['judul']}")
            print(f"Penulis: {item['penulis']}")
            print(f"Genre  : {item['genre']}")
            ditemukan = True
    if not ditemukan:
        print("\nBelum ada novel favorit.")
    jeda()

# =========================================================
# HAPUS NOVEL LOKAL
# =========================================================
def hapus_novel():
    bersihkan()
    print("=" * 55)
    print("HAPUS NOVEL".center(55))
    print("=" * 55)
    kode = pilih_novel()
    if kode is None:
        jeda()
        return
    item = novel()[kode]
    konfirmasi = input(
        f"\nYakin ingin menghapus '{item['judul']}' ({kode})? (y/n): "
    ).strip().lower()
    if konfirmasi == "y":
        del novel()[kode]
        # Hapus entri riwayat yang terkait dengan kode novel ini.
        data_aplikasi["riwayat"] = [
            riwayat for riwayat in data_aplikasi["riwayat"]
            if not str(riwayat).startswith(f"{kode} - ")
        ]
        simpan_data()
        print("Novel berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")
    jeda()


# =========================================================
# KELOLA FAVORIT
# =========================================================
def kelola_favorit():
    while True:
        bersihkan()
        print("=" * 55)
        print("KELOLA FAVORIT".center(55))
        print("=" * 55)
        print("\n[1] Tambahkan novel ke favorit")
        print("[2] Hapus novel dari favorit")
        print("[3] Lihat daftar favorit")
        print("[4] Kembali")
        pilihan = input("\nPilih menu: ").strip()

        if pilihan in ("1", "2"):
            daftar = [
                (kode, item) for kode, item in novel().items()
                if (not item.get("favorit", False) if pilihan == "1"
                    else item.get("favorit", False))
            ]
            if not daftar:
                print("\nTidak ada novel yang bisa dipilih pada kategori ini.")
                jeda()
                continue
            print("\n=== DAFTAR NOVEL ===")
            for kode, item in daftar:
                print(f"{kode} - {item['judul']}")
            kode = input("\nMasukkan kode novel (0 untuk batal): ").strip().upper()
            if kode == "0":
                continue
            if kode not in dict(daftar):
                print("Kode novel tidak valid.")
            else:
                novel()[kode]["favorit"] = pilihan == "1"
                simpan_data()
                print("Status favorit berhasil diperbarui.")
            jeda()
        elif pilihan == "3":
            daftar_favorit()
        elif pilihan == "4":
            break
        else:
            print("Pilihan tidak valid.")
            jeda()


# =========================================================
# RIWAYAT MEMBACA
# =========================================================
def tampilkan_riwayat():
    bersihkan()
    print("=" * 50)
    print("RIWAYAT MEMBACA".center(50))
    print("=" * 50)
    riwayat = data_aplikasi["riwayat"]
    if not riwayat:
        print("\nBelum ada riwayat membaca.")
    else:
        for nomor, item in enumerate(riwayat, 1):
            print(f"{nomor}. {item}")
    jeda()
# =========================================================
# PERPUSTAKAAN ONLINE: 3 API PUBLIK
# =========================================================
def cari_novel_online():
    """Cari metadata novel dari Buku Indonesia, Google Books, dan Open Library."""
    if search_all_sources is None:
        print("Modul requests belum terpasang atau folder library belum tersedia.")
        print("Jalankan: python -m pip install -r requirements.txt")
        jeda()
        return

    query = input("\nMasukkan judul / penulis / kata kunci: ").strip()
    if not query:
        print("Kata kunci tidak boleh kosong.")
        jeda()
        return

    print("\nMenghubungi ketiga sumber secara paralel...")
    hasil, errors = search_all_sources(query, per_source=15)
    bersihkan()
    print("=" * 70)
    print(f"HASIL PENCARIAN: {query}".center(70))
    print("=" * 70)

    if not hasil:
        print("Belum ada hasil yang cocok dari sumber yang merespons.")
    else:
        for nomor, item in enumerate(hasil, 1):
            print(f"\n[{nomor}] {item['judul']}")
            print(f"    Penulis : {item['penulis']}")
            print(f"    Tahun   : {item['tahun']}")
            print(f"    Genre   : {item['genre']}")
            print(f"    Sumber  : {item['source']}")
            if item.get("sumber_lain"):
                print("    Juga ada: " + ", ".join(item["sumber_lain"]))
            if item.get("isbn"):
                print(f"    ISBN    : {item['isbn']}")

        print("\n[0] Kembali")
        nomor = input("\nNomor untuk detail / simpan / buka: ").strip()
        if nomor.isdigit() and 1 <= int(nomor) <= len(hasil):
            item = hasil[int(nomor) - 1]
            print("\n" + "-" * 60)
            print("DETAIL NOVEL")
            print("-" * 60)
            print(f"Judul      : {item['judul']}")
            print(f"Penulis    : {item['penulis']}")
            print(f"Tahun      : {item['tahun']}")
            print(f"Genre      : {item['genre']}")
            print(f"Sumber     : {item['source']}")
            print(f"ISBN       : {item.get('isbn') or '-'}")
            print(f"Sampul     : {item.get('sampul') or '-'}")
            print(f"Tautan     : {item.get('url') or '-'}")
            if item.get("deskripsi"):
                print("\nDeskripsi:")
                print(textwrap.fill(item["deskripsi"][:900], width=68))
            print("\n[1] Simpan ke koleksi online")
            print("[2] Buka halaman sumber di browser")
            print("[3] Kembali")
            aksi = input("Pilih: ").strip()
            if aksi == "1":
                identitas = (item["judul"].casefold(), item["penulis"].casefold())
                tersimpan = data_aplikasi.setdefault("online_saved", [])
                sudah_ada = any(
                    (x.get("judul", "").casefold(), x.get("penulis", "").casefold()) == identitas
                    for x in tersimpan
                )
                if sudah_ada:
                    print("Novel tersebut sudah ada di koleksi online.")
                else:
                    tersimpan.append(item)
                    simpan_data()
                    print("Metadata novel berhasil disimpan!")
            elif aksi == "2":
                if item.get("url"):
                    webbrowser.open(item["url"])
                    print("Membuka halaman sumber di browser...")
                else:
                    print("Tautan sumber tidak tersedia.")
            jeda()

    if errors:
        print("\nCatatan sumber yang gagal diakses:")
        for error in errors:
            print(f"- {error}")
        print("Hasil dari sumber lain tetap ditampilkan jika tersedia.")
        jeda()


def koleksi_novel_online():
    """Menampilkan, membuka, dan menghapus metadata yang tersimpan."""
    while True:
        bersihkan()
        tersimpan = data_aplikasi.setdefault("online_saved", [])
        print("=" * 60)
        print("KOLEKSI NOVEL ONLINE TERSIMPAN".center(60))
        print("=" * 60)
        print(f"Total novel tersimpan: {len(tersimpan)}")
        if not tersimpan:
            print("\nBelum ada novel online yang disimpan.")
            jeda()
            return

        for nomor, item in enumerate(tersimpan, 1):
            print(
                f"{nomor}. {item.get('judul', 'Tanpa Judul')} - "
                f"{item.get('penulis', 'Tidak diketahui')} "
                f"[{item.get('source', '-')}]"
            )
        print("\n[1] Buka tautan novel")
        print("[2] Hapus dari koleksi online")
        print("[3] Kembali")
        pilihan = input("\nPilih menu: ").strip()

        if pilihan in ("1", "2"):
            nomor = input("Nomor novel (0 untuk batal): ").strip()
            if nomor == "0":
                continue
            if not nomor.isdigit() or not 1 <= int(nomor) <= len(tersimpan):
                print("Nomor tidak valid.")
                jeda()
                continue
            indeks = int(nomor) - 1
            item = tersimpan[indeks]
            if pilihan == "1":
                if item.get("url"):
                    webbrowser.open(item["url"])
                    print("Membuka halaman sumber di browser...")
                else:
                    print("Tautan sumber tidak tersedia.")
            else:
                konfirmasi = input(
                    f"Yakin menghapus '{item.get('judul', 'Novel')}'? (y/n): "
                ).strip().lower()
                if konfirmasi == "y":
                    tersimpan.pop(indeks)
                    simpan_data()
                    print("Novel dihapus dari koleksi online.")
                else:
                    print("Penghapusan dibatalkan.")
            jeda()
        elif pilihan == "3":
            return
        else:
            print("Pilihan tidak valid.")
            jeda()


# =========================================================
# PERPUSTAKAAN NOVEL (MENU GABUNGAN)
# =========================================================
def perpustakaan_novel():
    while True:
        bersihkan()
        total_favorit = sum(
            1 for item in novel().values() if item.get("favorit", False)
        )
        total_online = len(data_aplikasi.setdefault("online_saved", []))
        print("=" * 60)
        print("PERPUSTAKAAN NOVEL".center(60))
        print("=" * 60)
        print(f"Novel pribadi : {len(novel())}")
        print(f"Novel favorit : {total_favorit}")
        print(f"Novel online  : {total_online}")
        print("\n[1] Cari Novel Online (3 API)")
        print("[2] Koleksi Novel Online Tersimpan")
        print("[3] Buat Novel Baru")
        print("[4] Edit Novel")
        print("[5] Kelola Favorit")
        print("[6] Hapus Novel")
        print("[7] Kembali")
        print("\n" + "=" * 60)
        pilihan = input("Pilih menu (1-7): ").strip()

        if pilihan == "1":
            bersihkan()
            cari_novel_online()
        elif pilihan == "2":
            koleksi_novel_online()
        elif pilihan == "3":
            buat_novel()
        elif pilihan == "4":
            edit_novel()
        elif pilihan == "5":
            kelola_favorit()
        elif pilihan == "6":
            hapus_novel()
        elif pilihan == "7":
            return
        else:
            print("Pilihan tidak valid.")
            jeda()


# =========================================================
# STATISTIK PERPUSTAKAAN
# =========================================================
def statistik_perpustakaan():
    bersihkan()
    total_novel = len(novel())
    total_bab = sum(len(item.get("bab", [])) for item in novel().values())
    total_favorit = sum(
        1 for item in novel().values() if item.get("favorit", False)
    )
    total_online = len(data_aplikasi.setdefault("online_saved", []))
    print("=" * 60)
    print("STATISTIK PERPUSTAKAAN".center(60))
    print("=" * 60)
    print(f"Total novel pribadi       : {total_novel}")
    print(f"Total bab                 : {total_bab}")
    print(f"Total novel favorit       : {total_favorit}")
    print(f"Total novel online        : {total_online}")
    print(f"Total aktivitas membaca   : {len(data_aplikasi.get('riwayat', []))}")
    jeda()


# =========================================================
# MENU UTAMA
# =========================================================
def main():
    muat_data()
    while True:
        bersihkan()
        total_favorit = sum(
            1 for item in novel().values() if item.get("favorit", False)
        )
        print("=" * 60)
        print(NAMA_APP.center(60))
        print("=" * 60)
        print(f"Total Novel   : {len(novel())}")
        print(f"Total Favorit : {total_favorit}")
        print(f"Novel Online  : {len(data_aplikasi.setdefault('online_saved', []))}")
        print("\n[1] Perpustakaan Novel")
        print("[2] Riwayat Membaca")
        print("[3] Statistik Perpustakaan")
        print("[4] Keluar")
        print("\n" + "=" * 60)
        pilih = input("Pilih menu (1-4): ").strip()

        if pilih == "1":
            perpustakaan_novel()
        elif pilih == "2":
            tampilkan_riwayat()
        elif pilih == "3":
            statistik_perpustakaan()
        elif pilih == "4":
            simpan_data()
            bersihkan()
            print("Terima kasih telah menggunakan NOVEL READER!")
            break
        else:
            print("Pilihan tidak valid!")
            jeda()


# =========================================================
# MENJALANKAN APLIKASI
# =========================================================
if __name__ == "__main__":
    main()
