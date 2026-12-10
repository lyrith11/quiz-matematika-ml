"""Pembersihan teks dan segmentasi materi yang diinput pengguna."""
from __future__ import annotations

import re

_PETA = {
    "²": " pangkat dua ", "³": " pangkat tiga ", "^": " pangkat ",
    "√": " akar ", "π": " pi ", "°": " derajat ", "−": " - ",
    "×": " kali ", "÷": " bagi ", "≤": " kurang dari sama dengan ",
    "≥": " lebih dari sama dengan ", "≠": " tidak sama dengan ",
}


def bersihkan_teks(teks: str) -> str:
    t = str(teks).lower()
    for simbol, kata in _PETA.items():
        t = t.replace(simbol, kata)
    t = re.sub(r"[^\w\s]", " ", t, flags=re.UNICODE)
    return re.sub(r"\s+", " ", t).strip()


def pecah_kalimat(teks: str) -> list[str]:
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", teks.strip()) if s.strip()]


def pecah_paragraf(teks: str, ukuran_jendela: int = 3, min_kata: int = 3) -> list[str]:
    teks = str(teks).replace("\r\n", "\n").replace("\r", "\n")
    hasil: list[str] = []
    for blok in re.split(r"\n\s*\n", teks):
        blok = re.sub(r"\s*\n\s*", " ", blok).strip()
        if not blok:
            continue
        kalimat = pecah_kalimat(blok)
        if len(kalimat) > ukuran_jendela + 1:
            for i in range(0, len(kalimat), ukuran_jendela):
                potongan = " ".join(kalimat[i:i + ukuran_jendela])
                if len(potongan.split()) >= min_kata:
                    hasil.append(potongan)
        elif len(blok.split()) >= min_kata:
            hasil.append(blok)
    return hasil
