# GudangKu — Manajemen Stok Gudang

Aplikasi desktop Python 3.10+ + Tkinter/ttk untuk mencatat barang, pemasok, transaksi
barang masuk/keluar, dan memantau stok minimum menggunakan MySQL (XAMPP).

## Fitur

- Login dengan kata sandi PBKDF2; peran `admin` dan `operator`.
- CRUD supplier serta barang (barang yang sudah dipakai dapat dinonaktifkan).
- Transaksi masuk dan keluar dengan pembaruan stok otomatis dan transaksi database.
- Mencegah stok menjadi negatif; transaksi masuk mewajibkan supplier.
- Dashboard total barang/unit dan daftar peringatan stok minimum.
- Pencarian data barang, supplier, dan riwayat.
- Ekspor laporan ke Excel `.xlsx`, CSV yang kompatibel dengan Excel, dan PDF.
- Backup serta restore data JSON; restore hanya tersedia bagi admin dan mengganti
  seluruh isi database.
- Antarmuka tabel memakai `ttk.Treeview`.

## Persiapan di Windows

1. Pasang Python 3 dan XAMPP. Buka XAMPP Control Panel lalu jalankan **MySQL**.
2. Salin `.env.example` menjadi `.env`. Sesuaikan `DB_HOST`, `DB_PORT`, `DB_USER`,
   `DB_PASSWORD`, dan `DB_NAME` dengan konfigurasi MySQL setempat.
3. Buka terminal VS Code pada folder proyek, lalu jalankan:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   python setup_db.py
   ```

4. Saat diminta, buat username, nama lengkap, dan kata sandi administrator
   (minimal 10 karakter). Kata sandi tidak disimpan dalam bentuk teks biasa.
5. Jalankan aplikasi:

   ```powershell
   python main.py
   ```

Jika PowerShell menolak aktivasi environment, pilih interpreter Python proyek di
VS Code lalu gunakan interpreter tersebut untuk memasang dependensi dan menjalankan
skrip. XAMPP MySQL bawaan
sering memakai `root` tanpa kata sandi; konfigurasi Anda mungkin berbeda.

### Jika muncul error koneksi MySQL 2003 / 10061

Error `Can't connect to MySQL server` atau `actively refused` berarti server MySQL
belum berjalan atau port pada `.env` tidak sesuai. Buka XAMPP Control Panel, klik
**Start** pada baris **MySQL**, pastikan statusnya **Running**, lalu coba lagi
`python setup_db.py`. Jika XAMPP menggunakan port lain, ubah `DB_PORT` di `.env`
agar sesuai dengan port yang ditampilkan XAMPP.

## Hak akses

- **Admin:** seluruh menu, tambah/nonaktifkan pengguna, data master, laporan,
  backup, dan restore.
- **Operator:** mencatat transaksi, melihat dashboard dan laporan. Menu pengelolaan
  data master dan pengguna dibatasi.

Admin membuat akun operator dari tab **Pengguna**. Untuk mengubah kata sandi,
nonaktifkan akun lama lalu buat akun pengganti.

## Alur kerja yang disarankan

1. Tambahkan supplier.
2. Tambahkan barang dan tentukan stok minimum.
3. Catat transaksi barang masuk (supplier wajib).
4. Catat transaksi barang keluar.
5. Pantau tab Ringkasan untuk peringatan stok minimum.
6. Ekspor laporan atau buat backup secara berkala.

## Struktur berkas

- `main.py` — titik masuk aplikasi.
- `warehouse\` — konfigurasi, autentikasi, akses data, backup, dan GUI.
- `schema.sql` — definisi tabel dan relasi MySQL.
- `setup_db.py` — membuat database/tabel dan akun admin pertama.
- `ERD.md` — diagram dan uraian relasi.
- `media_ajar.md` — materi ajar ringkas siap dicetak.
- `laporan_pengujian.md` — skenario pengujian manual.

## Pengujian

Tes unit hashing kata sandi tersedia di `tests\test_security.py` dan dapat
dijalankan dengan:

```powershell
python -m unittest discover -s tests -v
```

Uji alur database memerlukan MySQL XAMPP yang aktif dan konfigurasi `.env` valid.
Skenario dan hasil yang harus dicatat tersedia di `laporan_pengujian.md`.

## Build executable

Setelah aplikasi stabil, executable Windows dapat dibuat dengan PyInstaller:

```powershell
python -m pip install pyinstaller
python -m PyInstaller --onefile --windowed --name GudangKu main.py
```

Hasil berada di `dist\GudangKu.exe`. Uji executable pada komputer target dan
sediakan MySQL serta file `.env` yang sesuai; database tidak disertakan di dalam
file executable.

## Batasan operasional

File backup JSON berisi data pengguna termasuk hash kata sandi. Simpan backup
secara terbatas dan aman. Restore menimpa data aktif; buat backup terbaru sebelum
menjalankannya. Jangan gunakan akun `root` tanpa kata sandi di jaringan produksi.
