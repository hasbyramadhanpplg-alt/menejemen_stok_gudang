# Media Ajar — Sistem Manajemen Stok Gudang

**Mata pelajaran:** Pemrograman aplikasi desktop dan basis data  
**Teknologi:** Python 3, Tkinter/ttk, MySQL, XAMPP, `mysql-connector-python`  
**Durasi praktik:** 2–3 pertemuan

## Tujuan pembelajaran

Setelah praktik, peserta dapat:

1. Menjelaskan hubungan data barang, supplier, pengguna, dan transaksi gudang.
2. Menghubungkan aplikasi Python dengan MySQL.
3. Membuat tampilan form dan tabel data dengan Tkinter/`ttk.Treeview`.
4. Menerapkan CRUD, pencarian, validasi input, dan hak akses.
5. Menjaga konsistensi stok melalui transaksi database.
6. Menguji peringatan stok minimum serta mengekspor laporan.

## Konsep inti

- **Barang masuk:** jumlah stok bertambah dan supplier dicatat.
- **Barang keluar:** jumlah stok berkurang hanya jika stok mencukupi.
- **Stok minimum:** jika `stok <= stok minimum`, barang tampil dalam peringatan.
- **Foreign key:** menjaga agar setiap transaksi merujuk barang dan pengguna yang
  benar.
- **Transaksi SQL:** pencatatan transaksi dan perubahan stok disimpan bersama
  (commit) atau dibatalkan bersama (rollback).
- **Hak akses:** admin mengelola master data dan akun; operator mencatat transaksi.

## Praktik langkah demi langkah

1. Nyalakan MySQL dari XAMPP dan siapkan konfigurasi `.env`.
2. Pasang dependensi, lalu jalankan `python setup_db.py`.
3. Buat akun admin dan masuk melalui aplikasi.
4. Buat supplier dan barang dengan kode unik, satuan, serta stok minimum.
5. Catat barang masuk; cek bahwa stok bertambah.
6. Catat barang keluar; cek bahwa stok berkurang.
7. Coba jumlah keluar melebihi stok; pastikan aplikasi menolak transaksi.
8. Ubah stok agar sama dengan batas minimum; amati notifikasi dashboard.
9. Cari data dan ekspor laporan Excel/PDF.
10. Buat backup, pulihkan pada lingkungan latihan, lalu verifikasi data.

## Pertanyaan diskusi

- Mengapa stok keluar perlu dikunci dan diperiksa di dalam transaksi database?
- Mengapa transaksi lama tidak sebaiknya dihapus ketika barang dinonaktifkan?
- Apa perbedaan primary key dan foreign key dalam rancangan ini?
- Mengapa hash kata sandi lebih aman dibanding menyimpan kata sandi biasa?
- Bagaimana aplikasi sebaiknya mencatat alasan pembatalan transaksi?

## Rubrik penilaian (100 poin)

| Aspek | Poin |
|---|---:|
| Analisis kebutuhan | 10 |
| Rancangan database dan relasi | 15 |
| Koneksi MySQL | 10 |
| GUI dan navigasi | 10 |
| CRUD dan pencarian | 15 |
| Proses stok, laporan, dan dashboard | 20 |
| Validasi dan keamanan | 10 |
| Dokumentasi dan presentasi | 10 |

**Cetak:** buka berkas ini di VS Code atau browser Markdown, lalu gunakan
`Ctrl+P` dan pilih printer atau **Save as PDF**.
