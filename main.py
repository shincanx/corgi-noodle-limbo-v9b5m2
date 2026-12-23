#!/usr/bin/env python3
"""Noodle Limbo Over Earth - corgi astronaut entry.

Konsep gambar ini menempatkan seekor corgi astronaut
di dalam cupola stasiun luar angkasa, tepat di depan
jendela bundar raksasa yang dipenuhi Bumi biru.
Bukan sekadar melayang sambil makan ramen, corgi ini
melakukan limbo: tubuhnya melengkung ke belakang,
perut bulatnya terangkat, kaki pendeknya mendayung
di udara tanpa gravitasi.

Palang limbonya bukan bambu, melainkan sehelai mi
ramen panjang yang direntangkan horizontal, dipegang
dua pasang sumpit raksasa yang terpasang pada rel
stasiun di kiri dan kanan bingkai. Mi itu melintir
seperti tali tambang emas di atas kepala corgi.

Di dekat moncongnya melayang orb kuah keemasan,
bulat sempurna karena tegangan permukaan di orbit,
dengan uap tipis berputar di atasnya. Lidah corgi
terjulur, mata terpejam setengah, ekspresi ekstasi
murni - momen sebelum gigitan pertama.

Sebuah cup ramen miring melayang di sisi kanan,
toppingnya - telur separuh, narutomaki, nori,
daun bawang - mengorbit cup itu seperti cincin
kecil tata surya sarapan. Tetesan kuah beterbangan
berkilau kena cahaya matahari dari jendela.

Pilihan komposisi diagonal: mi membentang dari
kiri tengah ke kanan atas, tubuh corgi miring
melawan arah itu, sehingga mata penonton bergerak
zigzag antara palang mi, wajah corgi, dan cup.
Bumi yang memenuhi latar memberi skala sekaligus
warna biru kontras terhadap oranye bulu corgi dan
emas kuahnya.

Gaya visualnya 3D painterly lebar dan sinematik:
detail panel stasiun, kabel, lampu baca, dan
kantong makanan melayang mengisi tepi bingkai,
sementara pusat gambar tetap bersih untuk aksi
limbo sang corgi. Helm gelembung transparan
memperlihatkan telinga dan wajahnya tanpa halangan.

Teknis entry: gambar akhir disimpan sebagai
corgi-limbo.png 1024x1024 di repo ini, di bawah
batas 1 MiB. Skrip ini hanya memakai pustaka
standar Python: membaca PNG dari direktori yang
sama dengan berkas skrip lewat __file__, lalu
menyalinnya sebagai entry.png ke direktori
keluaran yang ditunjuk MAKEFUN_OUTPUT_DIR.
Tidak ada dependensi eksternal, tidak ada jaringan,
tidak ada berkas lain yang dibutuhkan grader.

Alur salin dibuat eksplisit dan dapat diverifikasi:
baca seluruh byte sumber, tulis ke tujuan, lalu
cetak ringkasan ukuran agar log menunjukkan
entry.png benar-benar tertulis. Nama berkas sumber
dan tujuan adalah konstanta di bawah docstring ini
supaya mudah diaudit manusia maupun mesin.
"""

import os
import pathlib
import shutil
import sys

SOURCE_NAME = "corgi-limbo.png"
OUTPUT_NAME = "entry.png"
TITLE = "Noodle Limbo Over Earth"


def main() -> int:
    here = pathlib.Path(__file__).resolve().parent
    source = here / SOURCE_NAME
    if not source.is_file():
        print(f"missing source image: {source}", file=sys.stderr)
        return 1
    output_dir = pathlib.Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / OUTPUT_NAME
    shutil.copyfile(source, destination)
    size = destination.stat().st_size
    if size != source.stat().st_size:
        print("copy size mismatch", file=sys.stderr)
        return 1
    print(f"{TITLE}: wrote {destination} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
