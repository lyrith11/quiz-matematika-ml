from __future__ import annotations

from fractions import Fraction

from ..answers import tex, tex_kurung
from .base import Soal, suku_banyak

TOPIK = "kuadrat"


def _polinom(a, b, c):
    return suku_banyak([(a, "x^{2}"), (b, "x"), (c, "")])


def akar_terbesar(rng, tingkat):
    batas = {1: (1, 5), 2: (-7, 8), 3: (-10, 12)}[tingkat]
    p = rng.randint(*batas)
    q = rng.randint(*batas)
    while q == p:
        q = rng.randint(*batas)
    a = rng.choice({1: [1], 2: [1, 2], 3: [1, 2, 3]}[tingkat])
    jumlah, hasil_kali = p + q, p * q
    b, c = -a * jumlah, a * hasil_kali
    f1 = f"(x - {p})" if p > 0 else f"(x + {-p})"
    f2 = f"(x - {q})" if q > 0 else f"(x + {-q})"
    langkah = []
    if a != 1:
        langkah.append(f"Bagi kedua ruas dengan ${a}$ sehingga diperoleh ${_polinom(1, -jumlah, hasil_kali)} = 0$.")
    langkah.extend([
        f"Cari dua bilangan yang jumlahnya ${jumlah}$ dan hasil kalinya ${hasil_kali}$. Bilangan tersebut adalah ${p}$ dan ${q}$.",
        f"Faktorkan persamaan menjadi ${f1}{f2} = 0$.",
        f"Maka akar-akarnya adalah $x = {p}$ atau $x = {q}$.",
        f"Akar terbesar adalah ${max(p, q)}$.",
    ])
    return Soal(TOPIK, "kuadrat.akar_terbesar",
                f"Akar terbesar dari persamaan kuadrat ${_polinom(a, b, c)} = 0$ adalah ...",
                Fraction(max(p, q)), langkah,
                "Akar persamaan dapat diperoleh melalui faktorisasi. Perhatikan tanda pada faktor: akar dari $(x+3)$ adalah $-3$, bukan $3$.",
                [min(p, q), -max(p, q), jumlah, hasil_kali, -min(p, q)],
                {"a": a, "b": b, "c": c, "p": p, "q": q})


def jumlah_akar(rng, tingkat):
    lim = {1: 4, 2: 8, 3: 12}[tingkat]
    maks_a = {1: 2, 2: 3, 3: 5}[tingkat]
    while True:
        a = rng.randint(1, maks_a)
        b, c = rng.randint(-lim, lim), rng.randint(-lim, lim)
        if b != 0 and c != 0 and b * b - 4 * a * c >= 0:
            break
    kunci = Fraction(-b, a)
    langkah = [
        f"Dari persamaan ${_polinom(a, b, c)}=0$, diperoleh $a={a}$ dan $b={b}$.",
        r"Gunakan rumus jumlah akar persamaan kuadrat: $x_1+x_2=-\frac{b}{a}$.",
        rf"Substitusi: $x_1+x_2=-\frac{{{tex_kurung(b)}}}{{{a}}}={tex(kunci)}$.",
    ]
    return Soal(TOPIK, "kuadrat.jumlah_akar",
                f"Jumlah akar-akar persamaan kuadrat ${_polinom(a, b, c)}=0$ adalah ...",
                kunci, langkah,
                r"Menurut rumus Vieta, jumlah akar adalah $-b/a$, sedangkan hasil kali akar adalah $c/a$. Kesalahan umum adalah menghilangkan tanda minus.",
                [Fraction(b, a), Fraction(c, a), Fraction(-c, a), Fraction(-a, b)],
                {"a": a, "b": b, "c": c})


def diskriminan(rng, tingkat):
    maks_a = {1: 2, 2: 3, 3: 5}[tingkat]
    a = rng.randint(1, maks_a) if tingkat < 3 else rng.choice([i for i in range(-maks_a, maks_a + 1) if i])
    b = rng.randint(-9, 9)
    c = rng.randint(-8, 8)
    d = b * b - 4 * a * c
    keterangan = "dua akar real berbeda" if d > 0 else "akar real kembar" if d == 0 else "tidak memiliki akar real"
    langkah = [
        f"Dari ${_polinom(a, b, c)}=0$, diperoleh $a={a}$, $b={b}$, dan $c={c}$.",
        r"Rumus diskriminan adalah $D=b^2-4ac$.",
        rf"$D=({b})^2-4({a})({c})={b*b}-{4*a*c}={d}$.",
        f"Karena $D={d}$, persamaan mempunyai {keterangan}.",
    ]
    return Soal(TOPIK, "kuadrat.diskriminan",
                f"Nilai diskriminan dari persamaan kuadrat ${_polinom(a, b, c)}=0$ adalah ...",
                Fraction(d), langkah,
                r"Diskriminan dihitung dengan $D=b^2-4ac$. Nilai positif menunjukkan dua akar real berbeda, nol menunjukkan akar kembar, dan negatif berarti tidak ada akar real.",
                [b*b + 4*a*c, 4*a*c - b*b, b*b - 2*a*c, -b*b - 4*a*c, b - 4*a*c],
                {"a": a, "b": b, "c": c})


def sumbu_simetri(rng, tingkat):
    maks = {1: 2, 2: 4, 3: 6}[tingkat]
    a = rng.randint(1, maks) if tingkat < 3 else rng.choice([i for i in range(-maks, maks + 1) if i])
    b = rng.choice([i for i in range(-10, 11) if i])
    c = rng.randint(-8, 8)
    kunci = Fraction(-b, 2*a)
    langkah = [
        f"Pada fungsi $f(x)={_polinom(a, b, c)}$, koefisiennya adalah $a={a}$ dan $b={b}$.",
        r"Sumbu simetri parabola adalah $x=-\frac{b}{2a}$.",
        rf"$x=-\frac{{{tex_kurung(b)}}}{{2({a})}}={tex(kunci)}$.",
    ]
    return Soal(TOPIK, "kuadrat.sumbu_simetri",
                f"Sumbu simetri grafik $f(x)={_polinom(a, b, c)}$ berbentuk $x=k$. Nilai $k$ adalah ...",
                kunci, langkah,
                r"Sumbu simetri melewati titik puncak parabola dan absisnya dihitung dengan $-b/(2a)$. Jangan tertukar dengan rumus jumlah akar $-b/a$.",
                [Fraction(-b, a), Fraction(b, 2*a), Fraction(-b, 4*a), Fraction(-2*b, a)],
                {"a": a, "b": b, "c": c})


def nilai_ekstrem(rng, tingkat):
    a = rng.choice({1: [1, 2], 2: [1, 2, 3, -1, -2], 3: [1, 2, 3, 4, -1, -2, -3]}[tingkat])
    b = rng.randint(-9, 9)
    c = rng.randint(-10, 10)
    while b == 0:
        b = rng.randint(-9, 9)
    xp = Fraction(-b, 2*a)
    kunci = Fraction(c) - Fraction(b*b, 4*a)
    nama = "minimum" if a > 0 else "maksimum"
    langkah = [
        rf"Absis titik puncak: $x_p=-\frac{{b}}{{2a}}=-\frac{{{tex_kurung(b)}}}{{2({a})}}={tex(xp)}$.",
        rf"Substitusikan ke fungsi: $f(x_p)={a}({tex_kurung(xp)})^2+({b})({tex_kurung(xp)})+({c})={tex(kunci)}$.",
        f"Karena $a={a}$ {'positif' if a > 0 else 'negatif'}, nilai tersebut merupakan nilai {nama}.",
    ]
    return Soal(TOPIK, "kuadrat.nilai_ekstrem",
                f"Nilai {nama} fungsi $f(x)={_polinom(a, b, c)}$ adalah ...",
                kunci, langkah,
                "Jika a positif, parabola terbuka ke atas dan memiliki nilai minimum. Jika a negatif, parabola terbuka ke bawah dan memiliki nilai maksimum. Yang ditanyakan adalah nilai fungsi, bukan absis puncak.",
                [xp, Fraction(b*b - 4*a*c, 4*a), Fraction(c), Fraction(c) + Fraction(b*b, 4*a)],
                {"a": a, "b": b, "c": c})


TEMPLATE = [akar_terbesar, jumlah_akar, diskriminan, sumbu_simetri, nilai_ekstrem]
