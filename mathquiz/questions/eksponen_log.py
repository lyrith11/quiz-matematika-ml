from __future__ import annotations

from fractions import Fraction

from ..answers import tex
from .base import Soal

TOPIK = "eksponen_log"


def sifat_pangkat(rng, tingkat):
    basis = rng.choice([2, 3, 5])
    maks = {1: 3, 2: 5, 3: 7}[tingkat]
    m, n = rng.randint(1, maks), rng.randint(1, maks)
    k = rng.randint(0, m + n)
    pangkat = m + n - k
    kunci = Fraction(basis ** pangkat) if pangkat >= 0 else Fraction(1, basis ** (-pangkat))
    langkah = [
        rf"Gunakan sifat $a^m\times a^n=a^{{m+n}}$ dan $a^m:a^n=a^{{m-n}}$.",
        rf"$ {basis}^{m}\times {basis}^{n}:{basis}^{k}={basis}^{{{m}+{n}-{k}}}={basis}^{pangkat}={tex(kunci)}$.",
    ]
    return Soal(TOPIK, "eksponen_log.sifat_pangkat",
                rf"Nilai dari ${basis}^{m}\times {basis}^{n}\div {basis}^{k}$ adalah ...",
                kunci, langkah,
                "Pada perkalian dengan basis sama, pangkat dijumlahkan. Pada pembagian, pangkat dikurangkan.",
                [Fraction(basis ** (m+n+k)), Fraction(basis ** max(0, m+n)), Fraction(basis ** max(0, m-n-k)), Fraction(-pangkat)],
                {"basis": basis, "m": m, "n": n, "k": k})


def nilai_logaritma(rng, tingkat):
    basis = rng.choice([2, 3, 5, 10])
    pangkat = rng.randint(1, {1: 3, 2: 4, 3: 5}[tingkat])
    numerus = basis ** pangkat
    langkah = [
        rf"Bentuk logaritma $^{{{basis}}}\log {numerus}$ menanyakan pangkat yang harus diberikan kepada ${basis}$ agar menghasilkan ${numerus}$.",
        rf"Karena ${basis}^{pangkat}={numerus}$, maka $^{{{basis}}}\log {numerus}={pangkat}$.",
    ]
    return Soal(TOPIK, "eksponen_log.nilai_logaritma",
                rf"Nilai dari $^{{{basis}}}\log {numerus}$ adalah ...",
                Fraction(pangkat), langkah,
                "Logaritma merupakan operasi kebalikan dari perpangkatan. Jika a^x = b, maka logaritma basis a dari b sama dengan x.",
                [Fraction(numerus), Fraction(basis), Fraction(pangkat + 1), Fraction(pangkat - 1)],
                {"basis": basis, "numerus": numerus, "pangkat": pangkat})


def persamaan_eksponen(rng, tingkat):
    basis = rng.choice([2, 3, 5])
    p = rng.choice([i for i in range(1, 5 if tingkat == 1 else 7) if i])
    q = rng.randint(-3, 4)
    r = rng.randint(-2, 7)
    x = Fraction(r - q, p)
    langkah = [
        rf"Persamaan memiliki basis sama, yaitu ${basis}$. Samakan pangkatnya: ${p}x+({q})={r}$.",
        rf"Pindahkan konstanta: ${p}x={r-q}$.",
        rf"Bagi kedua ruas dengan ${p}$: $x=\frac{{{r-q}}}{{{p}}}={tex(x)}$.",
    ]
    return Soal(TOPIK, "eksponen_log.persamaan_eksponen",
                rf"Jika ${basis}^{{{p}x+({q})}}={basis}^{{{r}}}$, nilai $x$ adalah ...",
                x, langkah,
                "Jika dua bilangan berpangkat memiliki basis sama (dan basis positif bukan 1), pangkatnya dapat disamakan.",
                [Fraction(r + q, p), Fraction(r-q), Fraction(q-r, p), x + 1],
                {"basis": basis, "p": p, "q": q, "r": r})


def sifat_logaritma(rng, tingkat):
    basis = rng.choice([2, 3, 5])
    p = rng.randint(1, 3 if tingkat == 1 else 5)
    q = rng.randint(1, 3 if tingkat == 1 else 5)
    op = rng.choice(["tambah", "kurang"])
    hasil = p + q if op == "tambah" else p - q
    simbol = "+" if op == "tambah" else "-"
    m, n = basis ** p, basis ** q
    langkah = [
        rf"Karena ${basis}^{p}={m}$, maka $^{{{basis}}}\log {m}={p}$.",
        rf"Karena ${basis}^{q}={n}$, maka $^{{{basis}}}\log {n}={q}$.",
        rf"Hasilnya adalah ${p}{simbol}{q}={hasil}$.",
    ]
    return Soal(TOPIK, "eksponen_log.sifat_logaritma",
                rf"Hitung $^{{{basis}}}\log {m} {simbol} ^{{{basis}}}\log {n}$.",
                Fraction(hasil), langkah,
                "Logaritma dapat diubah menjadi pangkat terlebih dahulu. Setelah nilainya diketahui, operasi penjumlahan atau pengurangan dilakukan seperti biasa.",
                [Fraction(p*q), Fraction(p+q if op == "kurang" else p-q), Fraction(-hasil), Fraction(hasil+1)],
                {"basis": basis, "p": p, "q": q, "m": m, "n": n, "op": op})


TEMPLATE = [sifat_pangkat, nilai_logaritma, persamaan_eksponen, sifat_logaritma]
