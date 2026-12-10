# Laporan Pengujian

Catat status setelah skenario dijalankan pada komputer dengan MySQL/XAMPP aktif.
Kolom status sengaja belum diisi; jangan menandai tes database lulus sebelum
menjalankannya pada lingkungan tersebut.

| ID | Skenario | Hasil yang diharapkan | Status / catatan |
|---|---|---|---|
| T01 | Login dengan kredensial benar | Dashboard tampil sesuai peran | Belum dijalankan |
| T02 | Login dengan kata sandi salah | Akses ditolak, data tidak berubah | Belum dijalankan |
| T03 | Tambahkan kode barang yang belum ada | Barang tersimpan dan terlihat pada tabel | Belum dijalankan |
| T04 | Tambahkan kode barang duplikat | Database menolak; pesan kesalahan tampil | Belum dijalankan |
| T05 | Tambah/ubah supplier | Perubahan tampil pada tabel supplier | Belum dijalankan |
| T06 | Catat barang masuk | Ledger tercatat dan stok bertambah sejumlah input | Belum dijalankan |
| T07 | Catat barang masuk tanpa supplier | Input ditolak dengan pesan validasi | Belum dijalankan |
| T08 | Catat barang keluar dengan stok cukup | Ledger tercatat dan stok berkurang | Belum dijalankan |
| T09 | Catat barang keluar melebihi stok | Transaksi dibatalkan; stok tidak berubah | Belum dijalankan |
| T10 | Masukkan jumlah kosong, nol, negatif, atau bukan angka | Tidak ada transaksi yang tersimpan | Belum dijalankan |
| T11 | Stok sama dengan batas minimum | Barang tampil dalam daftar peringatan | Belum dijalankan |
| T12 | Operator membuka menu master data | Menu pengelolaan tidak tersedia | Belum dijalankan |
| T13 | Ekspor Excel/CSV/PDF | File laporan terbentuk dan dapat dibuka | Belum dijalankan |
| T14 | Buat backup lalu pulihkan pada database uji | Data pulih sesuai isi backup | Belum dijalankan |
| T15 | Pulihkan file JSON yang tidak valid | Proses ditolak dan data aktif tetap terjaga | Belum dijalankan |

## Pemeriksaan awal otomatis

Tes unit keamanan kata sandi:

```powershell
py -m unittest discover -s tests -v
```

Pengujian GUI, transaksi MySQL, ekspor PDF, serta backup/restore membutuhkan
dependensi dan database lokal yang sudah dikonfigurasi.

## Bukti presentasi yang disarankan

Ambil tangkapan layar login, dashboard dengan peringatan stok, form barang,
supplier, transaksi masuk/keluar, riwayat, laporan, dan pengelolaan pengguna.
Untuk video 5–10 menit, demonstrasikan alur input master data → barang masuk →
barang keluar → validasi stok → peringatan minimum → ekspor/backup.
