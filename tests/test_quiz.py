from mathquiz.quiz import alokasi_soal, buat_kuis


def test_alokasi_soal_menjaga_jumlah():
    bobot = {"kuadrat": 0.5, "peluang": 0.3, "barisan_deret": 0.2}
    hasil = alokasi_soal(bobot, 11)
    assert sum(hasil.values()) == 11
    assert all(v >= 1 for v in hasil.values())


def test_kuis_memuat_topik_dan_jenis_yang_valid():
    soal = buat_kuis({"kuadrat": 0.7, "peluang": 0.3}, 8, "campuran", 2, seed=7)
    assert len(soal) == 8
    assert {s.topik for s in soal} == {"kuadrat", "peluang"}
    assert {s.jenis for s in soal} == {"pilihan_ganda", "isian"}
