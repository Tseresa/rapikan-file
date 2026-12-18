#!/usr/bin/env python3
"""Merapikan file di sebuah folder berdasarkan jenis file.

Pemakaian:
    python3 rapikan_file.py [FOLDER]                # pratinjau saja (aman, tidak mengubah apa pun)
    python3 rapikan_file.py [FOLDER] --apply        # benar-benar memindahkan file
    python3 rapikan_file.py [FOLDER] --apply --copy # menyalin file, bukan memindahkan
    python3 rapikan_file.py [FOLDER] --apply --sertakan-tersembunyi # ikutkan dotfile
"""

import argparse
import shutil
import sys
from collections import defaultdict
from pathlib import Path

KATEGORI = {
    "Gambar": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".heic", ".tiff", ".ico"},
    "Dokumen": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt", ".md", ".tex", ".epub"},
    "Spreadsheet": {".xls", ".xlsx", ".csv", ".ods", ".tsv"},
    "Presentasi": {".ppt", ".pptx", ".odp", ".key"},
    "Video": {".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm", ".m4v", ".mpg", ".mpeg"},
    "Audio": {".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a", ".wma", ".opus"},
    "Arsip": {".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz", ".zst", ".iso"},
    "Kode": {
        ".py", ".js", ".ts", ".html", ".css", ".json", ".xml", ".yaml", ".yml", ".sh",
        ".c", ".cpp", ".h", ".java", ".go", ".rs", ".rb", ".php", ".sql", ".ipynb",
    },
    "Eksekutabel": {".exe", ".msi", ".deb", ".rpm", ".appimage", ".bin", ".apk"},
    "Font": {".ttf", ".otf", ".woff", ".woff2"},
    "Database": {".db", ".sqlite", ".sqlite3", ".mdb"},
}


def kategori_untuk(path: Path) -> str:
    ext = path.suffix.lower()
    for nama, ekstensi in KATEGORI.items():
        if ext in ekstensi:
            return nama
    return "Lainnya"


def nama_unik(tujuan: Path) -> Path:
    """Hindari menimpa file: beri akhiran (1), (2), ... jika nama sudah dipakai."""
    if not tujuan.exists():
        return tujuan
    i = 1
    while True:
        kandidat = tujuan.with_name(f"{tujuan.stem} ({i}){tujuan.suffix}")
        if not kandidat.exists():
            return kandidat
        i += 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Merapikan file berdasarkan jenisnya.")
    parser.add_argument("folder", nargs="?", default=".",
                        help="Folder yang akan dirapikan (default: folder saat ini)")
    parser.add_argument("--apply", action="store_true",
                        help="Benar-benar pindahkan file (tanpa ini hanya pratinjau)")
    parser.add_argument("--copy", action="store_true",
                        help="Salin file alih-alih memindahkan")
    parser.add_argument("--sertakan-tersembunyi", action="store_true",
                        help="Ikutkan file tersembunyi (dotfile)")
    args = parser.parse_args()

    akar = Path(args.folder).expanduser().resolve()
    if not akar.is_dir():
        print(f"Error: {akar} bukan folder yang valid.", file=sys.stderr)
        return 1

    skrip_ini = Path(__file__).resolve()
    rencana: dict[str, list[Path]] = defaultdict(list)
    dilewati = 0

    for item in sorted(akar.iterdir()):
        if not item.is_file() or item.resolve() == skrip_ini:
            continue
        if item.name.startswith(".") and not args.sertakan_tersembunyi:
            dilewati += 1
            continue
        rencana[kategori_untuk(item)].append(item)

    if not rencana:
        print("Tidak ada file untuk dirapikan.")
        return 0

    mode = "MENERAPKAN" if args.apply else "PRATINJAU (tambahkan --apply untuk menerapkan)"
    print(f"Folder : {akar}")
    print(f"Mode   : {mode}\n")

    total = 0
    for kategori in sorted(rencana):
        print(f"[{kategori}]")
        tujuan_dir = akar / kategori
        for file in rencana[kategori]:
            tujuan = nama_unik(tujuan_dir / file.name)
            print(f"  {file.name}  ->  {kategori}/{tujuan.name}")
            if args.apply:
                tujuan_dir.mkdir(exist_ok=True)
                if args.copy:
                    shutil.copy2(file, tujuan)
                else:
                    shutil.move(str(file), str(tujuan))
            total += 1
        print()

    status = "diproses" if args.apply else "akan diproses"
    print(f"{total} file {status}" + (f", {dilewati} file tersembunyi dilewati" if dilewati else "") + ".")
    if not args.apply:
        print("Belum ada yang dipindah. Jalankan ulang dengan --apply untuk menerapkan.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
