from fractions import Fraction

from mathquiz.answers import cek_jawaban, format_angka, parse_jawaban, tex


def test_parse_angka_dan_pecahan():
    assert parse_jawaban("3") == 3
    assert parse_jawaban(" -2 ") == -2
    assert parse_jawaban("3/4") == Fraction(3, 4)
    assert parse_jawaban("0,75") == Fraction(3, 4)
    assert parse_jawaban("0.75") == Fraction(3, 4)
    assert parse_jawaban("−5") == -5


def test_parser_menolak_input_tidak_valid():
    for teks in ["", "abc", "1/0", "2+3", "__import__('os')", "3//4", None]:
        assert parse_jawaban(teks) is None


def test_pemeriksaan_jawaban_dengan_toleransi_terbatas():
    assert cek_jawaban("0,5", Fraction(1, 2))
    assert cek_jawaban("1/2", Fraction(1, 2))
    assert not cek_jawaban("0,6", Fraction(1, 2))
    assert cek_jawaban("0,33", Fraction(1, 3))
    assert not cek_jawaban("0,3", Fraction(1, 3))


def test_format_angka_dan_latex():
    assert format_angka(Fraction(6, 3)) == "2"
    assert format_angka(Fraction(-3, 4)) == "-3/4"
    assert tex(Fraction(-3, 4)) == r"-\frac{3}{4}"
    assert tex(5) == "5"
