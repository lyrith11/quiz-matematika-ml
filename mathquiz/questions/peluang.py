from __future__ import annotations

import itertools
import math
from fractions import Fraction

from ..answers import tex
from .base import Soal

TOPIK = "peluang"


def peluang_bola(rng, tingkat):
    warna = ["merah", "biru", "kuning"]
    jumlah = [rng.randint(2, 7), rng.randint(2, 7), rng.randint(2, 7)]
    idx = rng.randrange(3)
    bukan = rng.choice([False, True])
    cocok = sum(jumlah) - jumlah[idx] if bukan else jumlah[idx]
    kunci = Fraction(cocok, sum(jumlah))
    rincian = ", ".join(f"{jumlah[i]} {warna[i]}" for i in range(3))
    kejadian = f"bukan {warna[idx]}" if bukan else warna[idx]
    langkah = [
        f"Jumlah seluruh bola adalah ${sum(jumlah)}$.",
        f"Banyak bola untuk kejadian '{kejadian}' adalah ${cocok}$.",
        rf"Peluang = $\frac{{{cocok}}}{{{sum(jumlah)}}}={tex(kunci)}$.",
    ]
    return Soal(TOPIK, "peluang.peluang_bola",
                f"Sebuah kotak berisi {rincian}. Satu bola diambil secara acak. Peluang terambil bola {kejadian} adalah ...",
                kunci, langkah,
                "Peluang kejadian adalah banyak hasil yang diinginkan dibagi banyak seluruh hasil yang mungkin. Pastikan pembilang sesuai dengan kejadian yang ditanyakan.",
                [Fraction(1)-kunci, Fraction(cocok+1, sum(jumlah)), Fraction(cocok, sum(jumlah)-1), Fraction(1, sum(jumlah))],
                {"jumlah": jumlah, "idx": idx, "bukan": bukan})


def dua_dadu(rng, tingkat):
    mode = rng.choice(["sama", "minimal"])
    k = rng.randint(5, 9) if mode == "sama" else rng.randint(5, 10)
    ruang = list(itertools.product(range(1, 7), repeat=2))
    cocok = [p for p in ruang if (sum(p) == k if mode == "sama" else sum(p) >= k)]
    kunci = Fraction(len(cocok), len(ruang))
    kata = f"berjumlah {k}" if mode == "sama" else f"berjumlah paling sedikit {k}"
    langkah = [
        "Dua dadu memiliki $6\\times 6=36$ kemungkinan hasil yang sama peluangnya.",
        f"Pasangan mata dadu yang memenuhi kejadian '{kata}' berjumlah {len(cocok)}.",
        rf"Peluang = $\frac{{{len(cocok)}}}{{36}}={tex(kunci)}$.",
    ]
    return Soal(TOPIK, "peluang.dua_dadu",
                f"Dua dadu dilempar bersamaan. Peluang jumlah kedua mata dadu {kata} adalah ...",
                kunci, langkah,
                "Ruang sampel dua dadu berjumlah 36 pasangan terurut. Daftarkan atau hitung pasangan yang memenuhi syarat, lalu bagi dengan 36.",
                [Fraction(1)-kunci, Fraction(len(cocok)+1, 36), Fraction(len(cocok), 6), Fraction(1, 6)],
                {"k": k, "mode": mode, "jumlah_cocok": len(cocok)})


def kombinasi_permutasi(rng, tingkat):
    n = rng.randint(5, {1: 8, 2: 10, 3: 12}[tingkat])
    r = rng.randint(2, min(4, n-1))
    jenis = rng.choice(["kombinasi", "permutasi"])
    kunci = math.comb(n, r) if jenis == "kombinasi" else math.perm(n, r)
    langkah = [
        "Perhatikan apakah urutan pemilihan diperhitungkan.",
        (rf"Karena urutan tidak diperhatikan, gunakan kombinasi: $C({n},{r})=\frac{{{n}!}}{{{r}!({n-r})!}}={kunci}$."
         if jenis == "kombinasi" else rf"Karena urutan diperhatikan, gunakan permutasi: $P({n},{r})=\frac{{{n}!}}{{({n-r})!}}={kunci}$.")
    ]
    return Soal(TOPIK, "peluang.kombinasi_permutasi",
                f"Dari ${n}$ objek berbeda akan dipilih dan disusun ${r}$ objek. Banyak cara yang mungkin jika {('urutan tidak diperhatikan (kombinasi)' if jenis == 'kombinasi' else 'urutan diperhatikan (permutasi)')} adalah ...",
                Fraction(kunci), langkah,
                "Kombinasi digunakan ketika urutan tidak penting. Permutasi digunakan ketika urutan atau posisi hasil pemilihan penting.",
                [Fraction(math.comb(n, r) if jenis == "permutasi" else math.perm(n, r)), Fraction(kunci + n), Fraction(kunci-r), Fraction(kunci*2)],
                {"n": n, "r": r, "jenis": jenis})


def frekuensi_harapan(rng, tingkat):
    N = rng.choice([40, 50, 60, 80, 100, 120])
    penyebut = rng.choice([2, 4, 5, 10])
    pembilang = rng.randint(1, penyebut-1)
    peluang = Fraction(pembilang, penyebut)
    kunci = N * peluang
    langkah = [
        f"Banyak percobaan $N={N}$ dan peluang kejadian $P(A)={tex(peluang)}$.",
        r"Frekuensi harapan dihitung dengan $F_h=N\times P(A)$.",
        rf"$F_h={N}\times {tex(peluang)}={tex(kunci)}$.",
    ]
    return Soal(TOPIK, "peluang.frekuensi_harapan",
                f"Sebuah kejadian memiliki peluang ${tex(peluang)}$. Jika percobaan dilakukan sebanyak ${N}$ kali, frekuensi harapan kejadian tersebut adalah ...",
                kunci, langkah,
                "Frekuensi harapan adalah hasil kali banyak percobaan dengan peluang kejadian pada satu percobaan.",
                [Fraction(N)-kunci, kunci+1, kunci-1, Fraction(N, penyebut)],
                {"N": N, "kejadian": pembilang, "ruang": penyebut})


TEMPLATE = [peluang_bola, dua_dadu, kombinasi_permutasi, frekuensi_harapan]
