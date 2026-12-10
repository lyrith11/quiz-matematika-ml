"""Mengalokasikan jumlah soal menurut proporsi topik yang dikenali model."""
from __future__ import annotations

import random

from .questions import REGISTRY
from .questions.base import buat_pilihan


def alokasi_soal(bobot: dict, jumlah: int) -> dict:
    topik = [t for t, w in bobot.items() if w > 0 and t in REGISTRY]
    if not topik or jumlah <= 0:
        return {}
    urut = sorted(topik, key=lambda t: (-bobot[t], t))
    if jumlah < len(urut):
        return {t: 1 for t in urut[:jumlah]}
    total = sum(bobot[t] for t in urut)
    target = {t: bobot[t] / total * jumlah for t in urut}
    hasil = {t: 1 for t in urut}
    sisa = jumlah - len(urut)
    # Bagikan terlebih dahulu bagian bulat setelah jatah minimum satu soal.
    for t in urut:
        tambah = max(0, int(target[t]) - 1)
        tambah = min(tambah, sisa)
        hasil[t] += tambah
        sisa -= tambah
    pecahan = sorted(urut, key=lambda t: (-(target[t] - int(target[t])), t))
    i = 0
    while sisa:
        hasil[pecahan[i % len(pecahan)]] += 1
        sisa -= 1
        i += 1
    return hasil


def buat_kuis(bobot: dict, jumlah: int, jenis: str = "campuran", tingkat: int = 2, seed=None) -> list:
    if jenis not in {"pilihan_ganda", "isian", "campuran"}:
        raise ValueError("Jenis soal tidak dikenal.")
    if tingkat not in {1, 2, 3}:
        raise ValueError("Tingkat kesulitan harus 1, 2, atau 3.")
    rng = random.Random(seed)
    soal_list = []
    terpakai = set()
    for topik, n in alokasi_soal(bobot, jumlah).items():
        templates = list(REGISTRY[topik])
        for i in range(n):
            fungsi = templates[i % len(templates)]
            soal = fungsi(rng, tingkat)
            percobaan = 0
            while soal.teks in terpakai and percobaan < 25:
                soal = fungsi(rng, tingkat)
                percobaan += 1
            terpakai.add(soal.teks)
            soal_list.append(soal)
    rng.shuffle(soal_list)
    for i, soal in enumerate(soal_list):
        soal.jenis = ("pilihan_ganda" if i % 2 == 0 else "isian") if jenis == "campuran" else jenis
        if soal.jenis == "pilihan_ganda":
            soal.pilihan = buat_pilihan(soal, rng)
    return soal_list
