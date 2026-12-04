"""Penguji otomatis untuk latihan TarungLab DDP 1.

Program latihan dijalankan sebagai proses terpisah dengan masukan dari
berkas kasus di ``uji/kasus/``, lalu keluarannya dibandingkan dengan contoh
di soal.

Pemakaian:
    python uji/penguji.py --daftar                 # daftar soal yang bisa diuji
    python uji/penguji.py --mulai lab03_b_d        # buat berkas latihan baru
    python uji/penguji.py lab03_b_d                # uji latihan/lab03_b_d.py
    python uji/penguji.py lab03_b_d --berkas x.py  # uji berkas lain
    python uji/penguji.py --semua                  # uji semua latihan yang ada
    python uji/penguji.py --progres                # tabel progres semua soal
    python uji/penguji.py --progres --simpan       # tulis tabel ke PROGRES.md
    python uji/penguji.py --solusi --semua         # uji solusi upstream
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent
FOLDER_KASUS = AKAR / "uji" / "kasus"
FOLDER_LATIHAN = AKAR / "latihan"
BATAS_WAKTU = 10  # detik per kasus

# Dijalankan di proses anak sebelum program latihan. input() diganti supaya:
# - mode "transkrip": teks yang "diketik" ikut dicetak, sehingga stdout sama
#   persis dengan tampilan di terminal pada contoh soal;
# - mode lain: prompt dikirim ke stderr, jadi stdout hanya berisi keluaran.
PEMBUKA = r"""
import builtins, runpy, sys
GEMA = sys.argv[1] == "1"
TARGET = sys.argv[2]
def _input(prompt=""):
    baris = sys.stdin.readline()
    if not baris:
        raise EOFError("masukan habis")
    baris = baris.rstrip("\n")
    if GEMA:
        sys.stdout.write(str(prompt) + baris + "\n")
    else:
        sys.stderr.write(str(prompt) + "\n")
    return baris
builtins.input = _input
sys.argv = [TARGET]
try:
    runpy.run_path(TARGET, run_name="__main__")
except EOFError as e:
    # Program yang berulang terus (while True) selesai saat masukan habis.
    if str(e) != "masukan habis":
        raise
"""


@dataclass
class Hasil:
    lulus: bool
    pesan: str = ""


def muat_kasus(soal: str) -> dict:
    with open(FOLDER_KASUS / f"{soal}.json", encoding="utf-8") as f:
        return json.load(f)


def daftar_soal() -> list[str]:
    return sorted(p.stem for p in FOLDER_KASUS.glob("*.json"))


def jalankan(program: Path, masukan: list[str], gema: bool) -> tuple[str, str, int]:
    teks_masuk = "".join(m + "\n" for m in masukan)
    with tempfile.TemporaryDirectory() as tmp:
        proses = subprocess.run(
            [sys.executable, "-I", "-c", PEMBUKA, "1" if gema else "0", str(program)],
            input=teks_masuk,
            capture_output=True,
            text=True,
            encoding="utf-8",
            cwd=tmp,
            timeout=BATAS_WAKTU,
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        )
    return proses.stdout, proses.stderr, proses.returncode


def _baris(teks: str, buang_kosong: bool) -> list[str]:
    hasil = [b.rstrip() for b in teks.replace("\r\n", "\n").split("\n")]
    if buang_kosong:
        return [b for b in hasil if b]
    while hasil and not hasil[-1]:
        hasil.pop()
    while hasil and not hasil[0]:
        hasil.pop(0)
    return hasil


def _beda(harapan: list[str], hasil: list[str]) -> str:
    for i in range(max(len(harapan), len(hasil))):
        h = harapan[i] if i < len(harapan) else "<tidak ada>"
        a = hasil[i] if i < len(hasil) else "<tidak ada>"
        if h != a:
            return f"baris {i + 1}:\n  diharapkan: {h!r}\n  didapat   : {a!r}"
    return ""


def _himpunan(teks: str) -> set[str] | None:
    cocok = re.findall(r"\{([^{}]*)\}", teks)
    if not cocok:
        return None
    isi = cocok[-1].strip()
    return {x.strip().strip("'\"") for x in isi.split(",")} if isi else set()


def bandingkan(mode: str, harapan: str, stdout: str) -> Hasil:
    if mode == "transkrip":
        h, a = _baris(harapan, False), _baris(stdout, False)
        return Hasil(h == a, _beda(h, a))
    if mode == "keluaran":
        # Baris yang diharapkan harus muncul berurutan dan bersambung.
        # Baris kosong dan pesan pembuka program diabaikan.
        h, a = _baris(harapan, True), _baris(stdout, True)
        for mulai in range(len(a) - len(h) + 1):
            if a[mulai:mulai + len(h)] == h:
                return Hasil(True)
        return Hasil(False, "keluaran tidak memuat baris yang diharapkan.\n"
                            + "diharapkan:\n  " + "\n  ".join(h)
                            + "\ndidapat:\n  " + "\n  ".join(a))
    if mode == "himpunan":
        h, a = _himpunan(harapan), _himpunan(stdout)
        return Hasil(a is not None and h == a, f"diharapkan {h}, didapat {a}")
    raise ValueError(f"mode tidak dikenal: {mode}")


def uji_program(soal: str, program: Path) -> list[tuple[int, Hasil]]:
    data = muat_kasus(soal)
    mode = data["mode"]
    hasil = []
    for i, kasus in enumerate(data["kasus"], 1):
        try:
            out, err, kode = jalankan(program, kasus["input"], mode == "transkrip")
        except subprocess.TimeoutExpired:
            hasil.append((i, Hasil(False, f"melebihi batas waktu {BATAS_WAKTU} detik")))
            continue
        if kode != 0:
            ekor = err.strip().splitlines()[-1:] or ["(tanpa pesan)"]
            hasil.append((i, Hasil(False, f"program berhenti dengan error: {ekor[0]}")))
            continue
        hasil.append((i, bandingkan(mode, kasus["output"], out)))
    return hasil


TEMPLAT_LATIHAN = '''"""
Latihan: {judul} ({topik})
Soal   : {soal}
Uji    : python uji/penguji.py {nama}

Kerjakan sendiri dulu, tanpa membuka solusi dan tanpa asisten AI.
"""

'''


def mulai(soal: str) -> int:
    data = muat_kasus(soal)
    tujuan = FOLDER_LATIHAN / f"{soal}.py"
    if tujuan.exists():
        print(f"{tujuan.relative_to(AKAR)} sudah ada, tidak ditimpa.")
        return 1
    tujuan.write_text(TEMPLAT_LATIHAN.format(nama=soal, **data), encoding="utf-8")
    print(f"Dibuat {tujuan.relative_to(AKAR)}. Baca soalnya di {data['soal']}.")
    return 0


def status_soal(soal: str) -> tuple[str, int, int]:
    """Mengembalikan (status, lulus, total) untuk latihan sebuah soal."""
    total = len(muat_kasus(soal)["kasus"])
    program = FOLDER_LATIHAN / f"{soal}.py"
    if not program.exists():
        return "belum", 0, total
    lulus = sum(h.lulus for _, h in uji_program(soal, program))
    return ("lulus" if lulus == total else "gagal"), lulus, total


def tabel_progres() -> str:
    ikon = {"lulus": "✅ lulus", "gagal": "❌ gagal", "belum": "⬜ belum"}
    baris = ["| Soal | Judul | Topik | Status | Kasus |", "| --- | --- | --- | --- | --- |"]
    jumlah = {"lulus": 0, "gagal": 0, "belum": 0}
    for soal in daftar_soal():
        data = muat_kasus(soal)
        status, lulus, total = status_soal(soal)
        jumlah[status] += 1
        baris.append(f"| `{soal}` | [{data['judul']}]({data['soal']}) | {data['topik']} "
                     f"| {ikon[status]} | {lulus}/{total} |")
    n = sum(jumlah.values())
    ringkas = f"**{jumlah['lulus']} dari {n} soal lulus**, {jumlah['gagal']} gagal, {jumlah['belum']} belum dikerjakan."
    return "\n".join(["# Progres latihan", "", ringkas, "", *baris, ""])


def program_untuk(soal: str, solusi: bool) -> list[Path]:
    if solusi:
        return [AKAR / p for p in muat_kasus(soal)["solusi"]]
    return [FOLDER_LATIHAN / f"{soal}.py"]


def _nama(program: Path) -> str:
    try:
        return str(program.relative_to(AKAR))
    except ValueError:
        return str(program)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("soal", nargs="*", help="nama soal, misal lab03_b_d")
    parser.add_argument("--semua", action="store_true", help="uji semua soal")
    parser.add_argument("--solusi", action="store_true", help="uji solusi upstream")
    parser.add_argument("--berkas", type=Path, help="uji berkas ini, bukan latihan/<soal>.py")
    parser.add_argument("--mulai", metavar="SOAL", help="buat latihan/<SOAL>.py dari templat")
    parser.add_argument("--daftar", action="store_true", help="tampilkan daftar soal")
    parser.add_argument("--progres", action="store_true", help="tampilkan tabel progres")
    parser.add_argument("--simpan", action="store_true", help="dengan --progres: tulis ke PROGRES.md")
    args = parser.parse_args()

    tersedia = daftar_soal()
    for soal in args.soal + ([args.mulai] if args.mulai else []):
        if soal not in tersedia:
            print(f"Soal '{soal}' tidak ada. Lihat daftarnya: python uji/penguji.py --daftar")
            return 2

    if args.daftar:
        for soal in tersedia:
            data = muat_kasus(soal)
            print(f"{soal:<17} {data['judul']} ({data['topik']}) - {data['soal']}")
        return 0
    if args.mulai:
        return mulai(args.mulai)
    if args.progres:
        tabel = tabel_progres()
        if args.simpan:
            (AKAR / "PROGRES.md").write_text(tabel, encoding="utf-8")
            print("Progres disimpan ke PROGRES.md")
        print(tabel)
        return 0
    if args.berkas and len(args.soal) != 1:
        print("--berkas butuh tepat satu nama soal.")
        return 2

    soal_list = tersedia if args.semua or not args.soal else args.soal
    gagal = 0
    for soal in soal_list:
        programs = [args.berkas.resolve()] if args.berkas else program_untuk(soal, args.solusi)
        for program in programs:
            if not program.exists():
                print(f"-  {soal}: belum dikerjakan ({_nama(program)})")
                continue
            hasil = uji_program(soal, program)
            lulus = sum(h.lulus for _, h in hasil)
            tanda = "OK" if lulus == len(hasil) else "XX"
            print(f"{tanda} {soal}: {lulus}/{len(hasil)} kasus lulus ({_nama(program)})")
            for i, h in hasil:
                if not h.lulus:
                    gagal += 1
                    print(f"   kasus {i}: {h.pesan}")
    return 1 if gagal else 0


if __name__ == "__main__":
    sys.exit(main())
