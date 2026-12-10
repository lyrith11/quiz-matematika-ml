from mathquiz.classifier import PengklasifikasiTopik


def test_model_mengenali_contoh_materi():
    model = PengklasifikasiTopik()
    hasil, bobot = model.analisis_materi(
        "Persamaan kuadrat berbentuk ax^2 + bx + c = 0. Diskriminan dihitung dengan rumus b^2 - 4ac.\n\n"
        "Barisan aritmetika mempunyai beda tetap. Suku ke-n dihitung dengan rumus Un = a + (n-1)b."
    )
    assert hasil
    assert bobot
    assert set(bobot).issubset({"kuadrat", "eksponen_log", "barisan_deret", "trigonometri", "peluang"})
    di_luar = model.prediksi_paragraf(["Fotosintesis adalah proses tumbuhan mengubah cahaya menjadi energi kimia."])[0]
    assert not di_luar["dikenali"]
