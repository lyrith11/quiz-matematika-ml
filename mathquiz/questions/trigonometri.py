from __future__ import annotations

import math
from fractions import Fraction

from ..answers import tex
from .base import Soal

TOPIK = "trigonometri"
TRIPEL = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)]
NILAI_SUDUT = {
    ("sin", 0): Fraction(0), ("sin", 30): Fraction(1, 2), ("sin", 90): Fraction(1),
    ("cos", 0): Fraction(1), ("cos", 60): Fraction(1, 2), ("cos", 90): Fraction(0),
    ("tan", 0): Fraction(0), ("tan", 45): Fraction(1),
}


def nilai_sudut_istimewa(rng, tingkat):
    opsi = list(NILAI_SUDUT)
    banyak = 2 if tingkat == 1 else 3
    terpilih = [rng.choice(opsi) for _ in range(banyak)]
    koef = [rng.choice([-2, -1, 1, 2]) for _ in terpilih]
    suku = [(c, f, sudut) for c, (f, sudut) in zip(koef, terpilih)]
    kunci = sum((Fraction(c) * NILAI_SUDUT[(f, sudut)] for c, f, sudut in suku), Fraction(0))
    bagian = []
    for c, f, sudut in suku:
        tanda = " + " if c > 0 and bagian else " - " if c < 0 and bagian else "-" if c < 0 else ""
        besar = abs(c)
        bagian.append(f"{tanda}{'' if besar == 1 else besar}\\{f} {sudut}^\\circ")
    ekspresi = "".join(bagian)
    langkah = [
        "Gunakan nilai sudut istimewa yang diperlukan: $\\sin 30^\\circ=1/2$, $\\cos 60^\\circ=1/2$, $\\tan 45^\\circ=1$, $\\sin 0^\\circ=0$, dan $\\cos 90^\\circ=0$.",
        f"Substitusikan nilai-nilai tersebut ke ekspresi: ${ekspresi}={tex(kunci)}$.",
    ]
    return Soal(TOPIK, "trigonometri.nilai_sudut_istimewa",
                f"Hitung nilai dari ${ekspresi}$.", kunci, langkah,
                "Gunakan tabel nilai sudut istimewa secara tepat. Perhatikan fungsi yang digunakan (sin, cos, atau tan) dan besar sudutnya.",
                [kunci+1, kunci-1, -kunci, kunci*2, kunci+Fraction(1,2)],
                {"suku": suku})


def perbandingan_segitiga(rng, tingkat):
    s1, s2, hip = rng.choice(TRIPEL)
    # Tukar orientasi sisi agar soal bervariasi.
    if rng.choice([True, False]):
        s1, s2 = s2, s1
    fungsi = rng.choice(["sin", "cos", "tan"])
    theta_opposite = s2
    theta_adjacent = s1
    kunci = {"sin": Fraction(theta_opposite, hip),
             "cos": Fraction(theta_adjacent, hip),
             "tan": Fraction(theta_opposite, theta_adjacent)}[fungsi]
    langkah = [
        f"Segitiga siku-siku memiliki sisi depan terhadap sudut A sebesar ${theta_opposite}$, sisi samping ${theta_adjacent}$, dan sisi miring ${hip}$.",
        rf"Gunakan definisi rasio: $\{fungsi} A={tex(kunci)}$.",
    ]
    return Soal(TOPIK, "trigonometri.perbandingan_segitiga",
                f"Pada segitiga siku-siku, sisi di depan sudut A = ${theta_opposite}$, sisi samping = ${theta_adjacent}$, dan sisi miring = ${hip}$. Nilai ${fungsi} A$ adalah ...",
                kunci, langkah,
                "Sinus adalah sisi depan dibagi sisi miring, cosinus adalah sisi samping dibagi sisi miring, sedangkan tangen adalah sisi depan dibagi sisi samping.",
                [Fraction(theta_adjacent, hip), Fraction(theta_opposite, theta_adjacent), Fraction(hip, theta_opposite), Fraction(1,1)-kunci],
                {"s1": theta_adjacent, "s2": theta_opposite, "hip": hip, "fungsi": fungsi})


def rasio_diketahui(rng, tingkat):
    depan, samping, hip = rng.choice(TRIPEL)
    diberi = rng.choice(["sin", "cos", "tan"])
    tanya = rng.choice([f for f in ["sin", "cos", "tan"] if f != diberi])
    nilai = {"sin": Fraction(depan, hip), "cos": Fraction(samping, hip), "tan": Fraction(depan, samping)}
    kunci = nilai[tanya]
    langkah = [
        f"Diketahui rasio ${diberi} A={tex(nilai[diberi])}$.",
        f"Dari segitiga dengan sisi depan {depan}, sisi samping {samping}, dan sisi miring {hip}, rasio ${tanya} A$ bernilai $ {tex(kunci)}$.",
    ]
    return Soal(TOPIK, "trigonometri.rasio_diketahui",
                f"Sudut A lancip dan diketahui $\\{diberi} A={tex(nilai[diberi])}$. Nilai $\\{tanya} A$ adalah ...",
                kunci, langkah,
                "Sin, cos, dan tan saling berhubungan melalui perbandingan sisi segitiga siku-siku. Gunakan sisi yang sesuai untuk setiap rasio.",
                [nilai[diberi], 1-kunci, Fraction(hip, depan), Fraction(samping, hip)],
                {"depan": depan, "samping": samping, "hip": hip, "diberi": diberi, "tanya": tanya, "nilai_diberi": str(nilai[diberi])})


def soal_cerita_30(rng, tingkat):
    panjang = rng.choice([10, 12, 14, 16, 20, 24, 30, 40, 50])
    kunci = Fraction(panjang, 2)
    langkah = [
        "Sudut elevasi benang terhadap tanah adalah $30^\\circ$.",
        r"Gunakan $\sin 30^\circ=\frac{1}{2}$ dan hubungan $\sin \theta=\frac{tinggi}{panjang\ benang}$.",
        rf"$tinggi={panjang}\times\frac{{1}}{{2}}={tex(kunci)}$ meter.",
    ]
    return Soal(TOPIK, "trigonometri.soal_cerita_30",
                f"Sebuah layang-layang ditahan dengan benang sepanjang ${panjang}$ meter. Benang membentuk sudut elevasi $30^\\circ$ terhadap tanah. Berapa tinggi layang-layang dari tangan pemegang jika tinggi tangan diabaikan?",
                kunci, langkah,
                "Pada segitiga siku-siku, sinus sudut adalah sisi depan dibagi sisi miring. Karena sin 30 derajat = 1/2, tinggi sama dengan setengah panjang benang.",
                [Fraction(panjang), Fraction(panjang, 3), Fraction(panjang*2), Fraction(panjang, 4)],
                {"varian": "layangan", "panjang": panjang})


TEMPLATE = [nilai_sudut_istimewa, perbandingan_segitiga, rasio_diketahui, soal_cerita_30]
