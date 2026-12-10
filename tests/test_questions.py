"""Verifikasi keluaran semua template dengan perhitungan independen."""
import itertools
import math
import random
from fractions import Fraction

import pytest
import sympy as sp

from mathquiz.questions import REGISTRY
from mathquiz.questions.base import buat_pilihan


def expected(soal):
    d = soal.data
    t = soal.template
    if t.startswith("kuadrat."):
        x = sp.symbols("x")
        polinom = d["a"] * x**2 + d["b"] * x + d["c"]
        # all_roots mempertahankan multiplicity akar (misalnya akar kembar),
        # sehingga jumlah akar sesuai rumus Vieta.
        akar = sp.Poly(polinom, x).all_roots()
        if t == "kuadrat.akar_terbesar":
            nilai = max(akar)
        elif t == "kuadrat.jumlah_akar":
            nilai = sum(akar)
        elif t == "kuadrat.diskriminan":
            nilai = sp.discriminant(polinom, x)
        elif t == "kuadrat.sumbu_simetri":
            nilai = sp.solve(sp.diff(polinom, x), x)[0]
        else:
            xp = sp.solve(sp.diff(polinom, x), x)[0]
            nilai = polinom.subs(x, xp)
        nilai = sp.nsimplify(nilai)
        assert nilai.is_Rational
        return Fraction(int(nilai.p), int(nilai.q))
    if t == "eksponen_log.sifat_pangkat":
        power = d["m"] + d["n"] - d["k"]
        return Fraction(d["basis"]**power) if power >= 0 else Fraction(1, d["basis"]**(-power))
    if t == "eksponen_log.nilai_logaritma":
        value, base = d["numerus"], d["basis"]
        count = 0
        while value > 1:
            value //= base
            count += 1
        return Fraction(count)
    if t == "eksponen_log.persamaan_eksponen":
        return Fraction(d["r"] - d["q"], d["p"])
    if t == "eksponen_log.sifat_logaritma":
        return Fraction(d["p"] + d["q"] if d["op"] == "tambah" else d["p"] - d["q"])
    if t == "barisan_deret.suku_aritmetika":
        return Fraction(d["a"] + (d["n"]-1)*d["b"])
    if t == "barisan_deret.jumlah_aritmetika":
        return Fraction(d["n"], 2) * (2*d["a"] + (d["n"]-1)*d["b"])
    if t == "barisan_deret.suku_geometri":
        return Fraction(d["a"] * d["r"]**(d["n"]-1))
    if t == "barisan_deret.deret_tak_hingga":
        return Fraction(d["a"]) / (1-Fraction(d["r"]))
    if t == "trigonometri.nilai_sudut_istimewa":
        from mathquiz.questions.trigonometri import NILAI_SUDUT
        return sum((Fraction(c) * NILAI_SUDUT[(f, sudut)] for c, f, sudut in d["suku"]), Fraction(0))
    if t == "trigonometri.perbandingan_segitiga":
        depan, samping, hip = d["s2"], d["s1"], d["hip"]
        return {"sin": Fraction(depan, hip), "cos": Fraction(samping, hip), "tan": Fraction(depan, samping)}[d["fungsi"]]
    if t == "trigonometri.rasio_diketahui":
        depan, samping, hip = d["depan"], d["samping"], d["hip"]
        return {"sin": Fraction(depan, hip), "cos": Fraction(samping, hip), "tan": Fraction(depan, samping)}[d["tanya"]]
    if t == "trigonometri.soal_cerita_30":
        return Fraction(d["panjang"], 2)
    if t == "peluang.peluang_bola":
        total = sum(d["jumlah"])
        cocok = total-d["jumlah"][d["idx"]] if d["bukan"] else d["jumlah"][d["idx"]]
        return Fraction(cocok, total)
    if t == "peluang.dua_dadu":
        ruang = list(itertools.product(range(1, 7), repeat=2))
        cocok = [p for p in ruang if (sum(p) == d["k"] if d["mode"] == "sama" else sum(p) >= d["k"])]
        return Fraction(len(cocok), 36)
    if t == "peluang.kombinasi_permutasi":
        return Fraction(math.comb(d["n"], d["r"]) if d["jenis"] == "kombinasi" else math.perm(d["n"], d["r"]))
    if t == "peluang.frekuensi_harapan":
        return Fraction(d["N"] * d["kejadian"], d["ruang"])
    raise AssertionError(f"Template belum diverifikasi: {t}")


@pytest.mark.parametrize("topik,templates", list(REGISTRY.items()))
def test_semua_template_menghasilkan_kunci_benar(topik, templates):
    for nomor, fungsi in enumerate(templates):
        for seed in range(20):
            soal = fungsi(random.Random(seed + nomor*100), 1 + seed % 3)
            assert Fraction(soal.kunci) == expected(soal), soal.template
            assert soal.topik == topik
            assert soal.teks and soal.langkah and soal.pembahasan
            pilihan = buat_pilihan(soal, random.Random(seed))
            assert len(pilihan) == 4
            assert len(set(pilihan)) == 4
            assert soal.kunci in pilihan
