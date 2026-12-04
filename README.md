# Terminal Novel Reader

**Terminal Novel Reader** adalah aplikasi pembaca novel interaktif berbasis terminal (*Command-Line Interface* / CLI) yang dibuat menggunakan **Python murni** tanpa *library* eksternal. Aplikasi ini menyediakan 3 novel pendek (`N01`–`N03`), masing-masing terdiri dari 2 bab, lengkap dengan navigasi antarbab, penyimpanan *bookmark*, pencarian berdasarkan judul atau genre, penanda favorit, serta riwayat membaca selama sesi berjalan.

Project ini cocok untuk tugas atau latihan dasar pemrograman Python dengan cakupan materi: **tipe data**, **input/output**, **operator**, **kondisi**, **perulangan**, **list**, **tuple**, **dictionary**, dan **function**.

---

## Daftar Isi

1. [Fitur Utama](#fitur-utama)
2. [Daftar Koleksi Novel (`N01` – `N03`)](#daftar-koleksi-novel-n01--n03)
3. [Pemetaan Materi Pemrograman Python](#pemetaan-materi-pemrograman-python)
4. [Struktur & Daftar Fungsi (`def`)](#struktur--daftar-fungsi-def)
5. [Persyaratan & Cara Menjalankan](#persyaratan--cara-menjalankan)
6. [Catatan Teknis & Batasan Program](#catatan-teknis--batasan-program)

---

## Fitur Utama

- **Lihat Katalog Novel (`[1]`)**: Menampilkan seluruh koleksi novel (`N01`–`N03`) berisi kode, judul, penulis, genre, jumlah bab, dan status favorit (`★ Favorit`).
- **Baca Novel (`[2]`)**: Memilih kode novel (`N01`–`N03`) dan nomor bab (`1`–`2`), lalu masuk ke mode baca interaktif dengan perintah:
  - `[N]`: Pindah ke bab berikutnya
  - `[P]`: Kembali ke bab sebelumnya
  - `[B]`: Menyimpan nomor bab aktif ke field `bookmark` novel (`indeks + 1`)
  - `[Q]`: Keluar dari mode baca kembali ke menu utama
- **Cari Novel (`[3]`)**: Mencari novel berdasarkan kata kunci pada **judul** atau **genre** (tidak peka huruf besar/kecil) dan menampilkan kode, judul, serta genre novel yang cocok.
- **Tambah / Hapus Favorit (`[4]`)**: Mengubah status `favorit` (`True` / `False`) pada novel yang dipilih menggunakan operator `not`.
- **Riwayat Membaca (`[5]`)**: Menampilkan daftar judul novel dan bab yang telah dibuka pada sesi berjalan tanpa duplikasi item yang sama.
- **Keluar (`[6]`)**: Membersihkan layar terminal, menampilkan pesan penutup, dan menghentikan program.

---

## Daftar Koleksi Novel (`N01` – `N03`)

| Kode | Judul Novel | Penulis | Genre | Jumlah Bab |
| :--- | :--- | :--- | :--- | :--- |
| `N01` | Misteri di Balik Hujan | Nadia Putri | Misteri | 2 Bab |
| `N02` | Petualangan Pulau Misterius | Dimas Pratama | Petualangan | 2 Bab |
| `N03` | Kenangan di Ujung Senja | Ayu Ramadhani | Drama | 2 Bab |

---

## Pemetaan Materi Pemrograman Python

1. **Tipe Data**
   - `str`: `NAMA_APP`, kode novel, judul, penulis, genre, judul bab, isi cerita, dan input pengguna.
   - `int`: indeks bab, nomor bab, pilihan menu, dan nomor urut riwayat.
   - `bool`: status `"favorit"` (`False` secara *default*).
2. **Input / Output**
   - `input()` untuk menerima pilihan menu, kode novel, nomor bab, perintah navigasi (`N`/`P`/`B`/`Q`), kata kunci pencarian, dan jeda `Enter`.
   - `print()` dengan *f-string* dan pemisah garis `=` untuk menampilkan menu, katalog, dan teks cerita.
3. **Operator**
   - *Aritmatika*: `indeks + 1`, `indeks - 1`, `int(pilihan) - 1`.
   - *Perbandingan & Keanggotaan*: `==`, `!=`, `not in`, `in` (`(1, 2)`).
   - *Logika*: `not`, `or`, `and` pada validasi input dan pencarian kata kunci.
4. **Kondisi (`if / elif / else`)**
   - Memeriksa keberadaan kode novel di `novel`, validitas nomor bab, batas bab pertama (`indeks > 0`) dan bab terakhir (`indeks < 1`), kata kunci kosong, status riwayat, dan pilihan menu `1`–`6`.
5. **Perulangan (`for / while`)**
   - `while True`: mempertahankan menu utama dan mode baca hingga pengguna memilih keluar (`6` atau `Q`).
   - `for`: menelusuri item pada `novel.items()`, daftar bab dengan `enumerate(..., 1)`, dan daftar `riwayat`.
6. **List, Tuple, dan Dictionary**
   - **Tuple**: pasangan `(judul_bab, isi_bab)` di dalam `"bab"` serta tupel `(1, 2)` saat mengecek nomor bab.
   - **List**: `riwayat` untuk menyimpan catatan bab yang sudah dibaca selama sesi berjalan, serta `"bab"` yang berisi tupel bab.
   - **Dictionary**: `novel` sebagai struktur data utama yang memetakan kode novel (`"N01"`–`"N03"`) ke metadata dan daftar bab masing-masing novel.
7. **Function (`def`)**
   - Setiap fitur utama dipisahkan ke dalam fungsi tersendiri agar alur program terstruktur dan mudah dipelihara.

---

## Struktur & Daftar Fungsi (`def`)

| Nama Fungsi | Tugas Utama |
| :--- | :--- |
| `bersihkan()` | Membersihkan layar terminal (`cls` untuk Windows, `clear` untuk sistem lain). |
| `katalog()` | Menampilkan seluruh data novel beserta status favoritnya. |
| `baca_novel()` | Memilih novel dan bab awal, lalu menjalankan loop baca interaktif (`N`, `P`, `B`, `Q`) dan mencatat riwayat. |
| `cari_novel()` | Mencari novel berdasarkan kata kunci pada judul atau genre. |
| `favorit()` | Mengubah status favorit (`True`/`False`) pada novel yang dipilih. |
| `tampilkan_riwayat()` | Menampilkan riwayat novel dan bab yang telah dibaca pada sesi ini. |
| `main()` | Menampilkan menu utama (`1`–`6`) dan mengarahkan pilihan pengguna ke fungsi terkait. |

---

## Persyaratan & Cara Menjalankan

- **Bahasa**: Python 3.x (hanya menggunakan modul bawaan `os`).
- **Instalasi *library* tambahan**: Tidak diperlukan.

Langkah menjalankan:

1. Simpan kode program ke file bernama `main.py`.
2. Buka terminal di folder tempat `main.py` disimpan.
3. Jalankan perintah:

```bash
python main.py
