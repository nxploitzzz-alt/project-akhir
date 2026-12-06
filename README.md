# Terminal Perpustakaan Novel

Aplikasi perpustakaan novel berbasis terminal menggunakan Python.

## Fitur

- Perpustakaan Novel sebagai satu menu gabungan.
- Pencarian metadata dari tiga sumber: Buku Indonesia, Google Books, dan Open Library.
- Menyimpan, membuka tautan, dan menghapus koleksi novel online.
- Membuat dan mengedit novel pribadi beserta babnya.
- Mengelola daftar favorit.
- Menghapus novel pribadi.
- Riwayat membaca dan statistik perpustakaan.
- Penyimpanan data lokal melalui `novel_data.json`.

> Catatan: API menyediakan metadata dan tautan sumber. Tidak semua buku menyediakan teks lengkap yang dapat dibaca langsung di terminal. Aplikasi membuka halaman sumber melalui browser.

## Persyaratan

- Python 3.10 atau lebih baru
- Koneksi internet untuk pencarian online
- Paket `requests`

## Instalasi di Linux

```bash
cd project_new
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python novel_reader.py
```

Jika menggunakan Fish shell:

```fish
source .venv/bin/activate.fish
```

## Instalasi di Windows

```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
python novel_reader.py
```

## Struktur folder

```text
project_new/
├── novel_reader.py
├── novel_data.json
├── requirements.txt
├── README.md
└── library/
    ├── __init__.py
    ├── aggregator.py
    └── providers.py
```

## Menu

Menu utama:
1. Perpustakaan Novel
2. Riwayat Membaca
3. Statistik Perpustakaan
4. Keluar

Di dalam Perpustakaan Novel:
1. Cari Novel Online (3 API)
2. Koleksi Novel Online Tersimpan
3. Buat Novel Baru
4. Edit Novel
5. Kelola Favorit
6. Hapus Novel
7. Kembali
