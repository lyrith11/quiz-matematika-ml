"""Parser jawaban numerik aman; tidak menggunakan eval()."""
from __future__ import annotations

import re
from fractions import Fraction
from typing import Optional

_POLA = re.compile(r"^[+-]?(?:\d+(?:[.,]\d*)?|[.,]\d+)(?:/[+-]?(?:\d+(?:[.,]\d*)?|[.,]\d+))?$")


def format_angka(x) -> str:
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def tex(x) -> str:
    x = Fraction(x)
    if x.denominator == 1:
        return str(x.numerator)
    tanda = "-" if x < 0 else ""
    return f"{tanda}\\frac{{{abs(x.numerator)}}}{{{x.denominator}}}"


def tex_kurung(x) -> str:
    s = tex(x)
    return f"({s})" if Fraction(x) < 0 else s


def parse_jawaban(teks: object) -> Optional[Fraction]:
    if teks is None:
        return None
    t = str(teks).strip().replace("−", "-").replace(" ", "")
    if not t or not _POLA.fullmatch(t):
        return None
    t = t.replace(",", ".")
    try:
        if "/" in t:
            atas, bawah = t.split("/", 1)
            pembagi = Fraction(bawah)
            if pembagi == 0:
                return None
            return Fraction(atas) / pembagi
        return Fraction(t)
    except (ValueError, ZeroDivisionError):
        return None


def _desimal_berhingga(x: Fraction) -> bool:
    d = x.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    return d == 1


def cek_jawaban(teks: object, kunci) -> bool:
    kunci = Fraction(kunci)
    jawab = parse_jawaban(teks)
    if jawab is None:
        return False
    if jawab == kunci:
        return True
    # Toleransi 0,01 hanya untuk kunci pecahan berulang seperti 1/3.
    return not _desimal_berhingga(kunci) and abs(float(jawab) - float(kunci)) <= 0.01
