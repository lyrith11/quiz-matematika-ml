from __future__ import annotations

import random
from dataclasses import dataclass, field
from fractions import Fraction

from ..answers import tex


@dataclass
class Soal:
    topik: str
    template: str
    teks: str
    kunci: Fraction
    langkah: list[str]
    pembahasan: str
    salah_umum: list = field(default_factory=list)
    data: dict = field(default_factory=dict)
    jenis: str = "isian"
    pilihan: list = field(default_factory=list)


def suku_banyak(koef: list[tuple[int, str]]) -> str:
    bagian = []
    for koefisien, variabel in koef:
        k = Fraction(koefisien)
        if k == 0:
            continue
        besar = abs(k)
        term = variabel if variabel and besar == 1 else f"{tex(besar)}{variabel}"
        if not bagian:
            bagian.append(("-" if k < 0 else "") + term)
        else:
            bagian.append((" - " if k < 0 else " + ") + term)
    return "".join(bagian) if bagian else "0"


def buat_pilihan(soal: Soal, rng: random.Random, jumlah: int = 4) -> list[Fraction]:
    kunci = Fraction(soal.kunci)
    kandidat: list[Fraction] = []
    for nilai in soal.salah_umum:
        nilai = Fraction(nilai)
        if nilai != kunci and nilai not in kandidat:
            kandidat.append(nilai)
    batas = max(20 * abs(kunci), 50)
    wajar = [x for x in kandidat if abs(x) <= batas]
    aneh = [x for x in kandidat if abs(x) > batas]
    rng.shuffle(wajar)
    rng.shuffle(aneh)
    pengecoh = (wajar + aneh)[:jumlah - 1]
    cadangan = [kunci + 1, kunci - 1, kunci + 2, kunci - 2, -kunci,
                kunci * 2, kunci + 3, kunci - 3, kunci / 2, kunci + Fraction(1, 2), Fraction(0)]
    for nilai in cadangan:
        if len(pengecoh) >= jumlah - 1:
            break
        if nilai != kunci and nilai not in pengecoh:
            pengecoh.append(nilai)
    hasil = pengecoh + [kunci]
    rng.shuffle(hasil)
    return hasil
