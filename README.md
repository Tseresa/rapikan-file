# rapikan-file

Script Python untuk merapikan file di sebuah folder dengan mengelompokkannya ke subfolder sesuai jenis file.

Contoh: semua `.jpg`, `.png`, `.gif` masuk ke `Gambar/`, `.pdf`, `.docx`, `.txt` masuk ke `Dokumen/`, dst.

## Jenis file yang dikenali

| Folder tujuan | Contoh ekstensi |
|---|---|
| Gambar | jpg, jpeg, png, gif, bmp, svg, webp, heic, tiff, ico |
| Dokumen | pdf, doc, docx, txt, rtf, odt, md, tex, epub |
| Spreadsheet | xls, xlsx, csv, ods, tsv |
| Presentasi | ppt, pptx, odp, key |
| Video | mp4, mkv, avi, mov, wmv, flv, webm, m4v, mpg, mpeg |
| Audio | mp3, wav, flac, aac, ogg, m4a, wma, opus |
| Arsip | zip, rar, 7z, tar, gz, bz2, xz, zst, iso |
| Kode | py, js, ts, html, css, json, xml, yaml, yml, sh, c, cpp, h, java, go, rs, rb, php, sql, ipynb |
| Eksekutabel | exe, msi, deb, rpm, appimage, bin, apk |
| Font | ttf, otf, woff, woff2 |
| Database | db, sqlite, sqlite3, mdb |
| Lainnya | semua ekstensi yang tidak dikenali |

## Kebutuhan

- Python 3.6 atau lebih baru
- Tidak ada dependensi tambahan (hanya library bawaan Python)

## Penggunaan

Secara default script hanya **menampilkan pratinjau** dan tidak memindahkan apa pun. Tambahkan `--apply` untuk benar-benar menerapkan.

```bash
python3 rapikan_file.py [FOLDER] [opsi]
```

| Opsi | Keterangan |
|---|---|
| `FOLDER` | Folder yang akan dirapikan (default: folder saat ini) |
| `--apply` | Benar-benar memindahkan file (tanpa ini hanya pratinjau) |
| `--copy` | Menyalin file alih-alih memindahkan |
| `--sertakan-tersembunyi` | Ikutkan file tersembunyi (dotfile) |

### Linux

```bash
# Pratinjau dulu (aman, tidak mengubah apa pun)
python3 rapikan_file.py ~/Downloads

# Terapkan
python3 rapikan_file.py ~/Downloads --apply

# Salin alih-alih pindah
python3 rapikan_file.py ~/Downloads --apply --copy

# Termasuk file tersembunyi
python3 rapikan_file.py ~/Downloads --apply --sertakan-tersembunyi
```

Catatan: jika sistem memakai nama folder Bahasa Indonesia, foldernya bisa `~/Unduhan`.

### Windows

Jalankan di PowerShell atau CMD:

```powershell
# Pratinjau dulu
python rapikan_file.py C:\Users\NamaAnda\Downloads

# Terapkan
python rapikan_file.py C:\Users\NamaAnda\Downloads --apply

# Salin alih-alih pindah
python rapikan_file.py C:\Users\NamaAnda\Downloads --apply --copy
```

Catatan:
- Pastikan Python sudah terpasang (`python --version`).
- File yang sedang dibuka aplikasi lain bisa gagal dipindahkan di Windows; tutup aplikasinya dulu.

## Keamanan

- Selalu jalankan pratinjau dulu sebelum `--apply`.
- File dengan nama yang sama tidak akan ditimpa: menjadi `nama (1).ext`, `nama (2).ext`, dst.
- Subfolder kategori tidak diikutkan dalam pemrosesan; hanya file di level folder yang dirapikan.
- Script itu sendiri dilewati jika berada di folder yang sama.

## Lisensi

MIT
