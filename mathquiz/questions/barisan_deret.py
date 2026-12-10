from __future__ import annotations

from fractions import Fraction

from ..answers import tex
from .base import Soal

TOPIK = "barisan_deret"


def _daftar(daftar):
    return ", ".join(tex(x) for x in daftar)


def _deret(daftar):
    return " + ".join(tex(x) for x in daftar)


def suku_aritmetika(rng, tingkat):
    a = rng.randint(-8, 12)
    b = rng.randint(-5, 8)
    if b == 0:
        b = 3
    n = rng.randint(5, {1: 8, 2: 14, 3: 20}[tingkat])
    kunci = a + (n - 1) * b
    awal = [a + i*b for i in range(4)]
    langkah = [
        f"Barisan memiliki suku pertama $a={a}$ dan beda $b={b}$.",
        r"Gunakan rumus suku ke-n barisan aritmetika: $U_n=a+(n-1)b$.",
        rf"$U_{{{n}}}={a}+({n}-1)({b})={a}+{n-1}({b})={kunci}$.",
    ]
    return Soal(TOPIK, "barisan_deret.suku_aritmetika",
                f"Diketahui barisan aritmetika ${_daftar(awal)},\\ldots$. Nilai suku ke-${n}$ adalah ...",
                Fraction(kunci), langkah,
                "Barisan aritmetika memiliki selisih (beda) tetap antara dua suku berurutan.",
                [Fraction(a+n*b), Fraction(a+(n-1)+b), Fraction(a*n+b), Fraction(kunci+b)],
                {"a": a, "b": b, "n": n})


def jumlah_aritmetika(rng, tingkat):
    a = rng.randint(1, 12)
    b = rng.randint(1, 7)
    n = rng.randint(5, {1: 10, 2: 16, 3: 24}[tingkat])
    suku = [a + i*b for i in range(4)]
    kunci = Fraction(n, 2) * (2*a + (n-1)*b)
    langkah = [
        f"Suku pertama $a={a}$, beda $b={b}$, dan banyak suku $n={n}$.",
        r"Rumus jumlah n suku pertama: $S_n=\frac{n}{2}(2a+(n-1)b)$.",
        rf"$S_{{{n}}}=\frac{{{n}}}{{2}}(2({a})+({n}-1)({b}))={tex(kunci)}$.",
    ]
    return Soal(TOPIK, "barisan_deret.jumlah_aritmetika",
                rf"Jumlah ${n}$ suku pertama deret aritmetika ${_deret(suku)}+\ldots$ adalah ...",
                kunci, langkah,
                "Jumlah deret aritmetika dapat dihitung dengan n/2 dikalikan jumlah suku pertama dan suku terakhir.",
                [kunci + b, kunci - b, Fraction(n)*(a+(n-1)*b), Fraction(n, 2)*(a+(n-1)*b)],
                {"a": a, "b": b, "n": n})


def suku_geometri(rng, tingkat):
    a = rng.randint(1, 6)
    r = rng.choice([2, 3, -2] if tingkat == 3 else [2, 3])
    n = rng.randint(4, {1: 6, 2: 8, 3: 10}[tingkat])
    kunci = Fraction(a * (r ** (n-1)))
    awal = [a * (r ** i) for i in range(4)]
    langkah = [
        f"Suku pertama $a={a}$ dan rasio $r={r}$.",
        r"Gunakan rumus suku ke-n barisan geometri: $U_n=ar^{n-1}$.",
        rf"$U_{{{n}}}={a}({r})^{{{n}-1}}={tex(kunci)}$.",
    ]
    return Soal(TOPIK, "barisan_deret.suku_geometri",
                f"Diketahui barisan geometri ${_daftar(awal)},\\ldots$. Nilai suku ke-${n}$ adalah ...",
                kunci, langkah,
                "Barisan geometri memiliki rasio tetap. Setiap suku diperoleh dengan mengalikan suku sebelumnya dengan rasio.",
                [Fraction(a * r**n), Fraction(a * r**(n-2)), Fraction(a+n*r), Fraction(-kunci)],
                {"a": a, "r": r, "n": n})


def deret_tak_hingga(rng, tingkat):
    a = rng.randint(2, 24)
    r = rng.choice([Fraction(1, 2), Fraction(1, 3), Fraction(1, 4), Fraction(-1, 2)])
    kunci = Fraction(a) / (1-r)
    awal = [Fraction(a), Fraction(a)*r, Fraction(a)*r*r]
    langkah = [
        f"Suku pertama deret adalah $a={tex(a)}$ dan rasio $r={tex(r)}$.",
        r"Karena nilai mutlak rasio kurang dari 1, jumlah deret geometri tak hingga dapat dihitung dengan $S_\infty=\frac{a}{1-r}$.",
        rf"$S_\infty=\frac{{{a}}}{{1-({tex(r)})}}={tex(kunci)}$.",
    ]
    return Soal(TOPIK, "barisan_deret.deret_tak_hingga",
                rf"Jumlah deret geometri tak hingga ${_deret(awal)}+\ldots$ adalah ...",
                kunci, langkah,
                "Rumus jumlah geometri tak hingga hanya berlaku jika rasio memenuhi |r| < 1.",
                [Fraction(a)/(1+r), Fraction(a)*r, kunci+1, kunci-1],
                {"a": a, "r": r})


TEMPLATE = [suku_aritmetika, jumlah_aritmetika, suku_geometri, deret_tak_hingga]
