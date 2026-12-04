"""Versi pytest dari penguji.

    pytest                      # uji latihan/ (soal yang belum dikerjakan dilewati)
    PENGUJI_SOLUSI=1 pytest     # uji solusi upstream (dipakai di CI)
"""
import os

import pytest

import penguji

SOLUSI = os.environ.get("PENGUJI_SOLUSI") == "1"

PARAM = [
    pytest.param(soal, program, id=f"{soal}:{program.name}")
    for soal in penguji.daftar_soal()
    for program in penguji.program_untuk(soal, SOLUSI)
]


@pytest.mark.parametrize("soal,program", PARAM)
def test_soal(soal, program):
    if not program.exists():
        pytest.skip(f"belum dikerjakan: {program.relative_to(penguji.AKAR)}")
    gagal = [f"kasus {i}: {h.pesan}" for i, h in penguji.uji_program(soal, program) if not h.lulus]
    assert not gagal, "\n".join(gagal)
