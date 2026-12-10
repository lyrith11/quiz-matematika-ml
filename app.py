"""Antarmuka Quiz Matematika SMA berbasis machine learning lokal.

Jalankan dari folder proyek dengan: streamlit run app.py
"""
from __future__ import annotations

import json
import random

import pandas as pd
import streamlit as st

from mathquiz.answers import cek_jawaban, format_angka
from mathquiz.classifier import PengklasifikasiTopik
from mathquiz.config import LABEL_LUAR, METRICS_PATH, MODEL_PATH, TOPIK
from mathquiz.file_reader import baca_file
from mathquiz.quiz import buat_kuis

st.set_page_config(page_title="Quiz Matematika SMA", page_icon="🧮", layout="centered")

TINGKAT = {"Mudah": 1, "Sedang": 2, "Sulit": 3}
JENIS = {"Pilihan ganda": "pilihan_ganda", "Isian singkat": "isian", "Campuran": "campuran"}
CONTOH_MATERI = """Persamaan kuadrat berbentuk ax^2 + bx + c = 0. Akar-akarnya dapat dicari dengan pemfaktoran atau rumus abc. Diskriminan D = b^2 - 4ac menentukan banyaknya akar real.

Barisan aritmetika memiliki beda tetap. Suku ke-n dirumuskan Un = a + (n - 1)b dan jumlah n suku pertamanya Sn = n/2 (2a + (n - 1)b). Pada barisan geometri, suku ke-n adalah Un = a x r^(n-1).

Eksponen menyatakan perkalian berulang dengan bilangan pokok yang sama. Logaritma merupakan operasi kebalikan dari perpangkatan.

Trigonometri mempelajari hubungan sudut dan panjang sisi segitiga. Sinus adalah sisi depan dibagi sisi miring, sedangkan cosinus adalah sisi samping dibagi sisi miring.

Peluang kejadian A dihitung dengan P(A) = n(A)/n(S). Banyak cara memilih r objek dari n objek tanpa memperhatikan urutan disebut kombinasi.
"""


@st.cache_resource(show_spinner="Memuat model klasifikasi lokal...")
def muat_model():
    return PengklasifikasiTopik()


def baca_metrik():
    try:
        return json.loads(METRICS_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def init_state():
    defaults = {
        "tahap": "materi", "analisis": None, "bobot": None, "soal": None,
        "jawaban": None, "pengaturan": None,
    }
    for key, value in defaults.items():
        st.session_state.setdefault(key, value)


def reset_ke_materi():
    for key in list(st.session_state.keys()):
        if key.startswith("jawaban_") or key.startswith("pilihan_"):
            del st.session_state[key]
    st.session_state.update({
        "tahap": "materi", "analisis": None, "bobot": None, "soal": None,
        "jawaban": None, "pengaturan": None,
    })


def ringkasan_tabel(hasil):
    return pd.DataFrame({
        "Potongan materi": [h["teks"][:130] + ("…" if len(h["teks"]) > 130 else "") for h in hasil],
        "Topik terdeteksi": [TOPIK.get(h["label"], "Di luar cakupan / belum dikenali") for h in hasil],
        "Keyakinan model": [f"{h['keyakinan']:.0%}" for h in hasil],
    })


def sidebar():
    with st.sidebar:
        st.header("Tentang aplikasi")
        st.write("Aplikasi ini memakai model klasifikasi teks TF-IDF dengan Naive Bayes atau Logistic Regression yang dilatih secara lokal.")
        st.caption("Tidak menggunakan API AI. Koneksi internet tidak diperlukan saat aplikasi dijalankan setelah dependensi dan model tersedia.")
        metrics = baca_metrik()
        if metrics:
            st.divider()
            st.caption(f"Model aktif: {metrics.get('model_terpilih', 'tidak diketahui').replace('_', ' ')}")
            final = metrics.get("uji_final") or {}
            if final.get("akurasi") is not None:
                st.metric("Akurasi uji independen", f"{final['akurasi'] * 100:.1f}%")
            st.caption("Nilai ini berasal dari dataset prototipe, bukan jaminan hasil untuk seluruh dokumen.")
        st.divider()
        st.caption("Topik yang didukung")
        for nama in TOPIK.values():
            st.markdown(f"- {nama}")


def halaman_materi(model):
    st.title("🧮 Quiz Matematika SMA")
    st.write("Tempel materi atau unggah file. Model machine learning akan memperkirakan topik yang dibahas, lalu aplikasi menyusun latihan dari topik yang dikenali.")
    st.info("Versi ini membuat soal dari template matematika yang sudah disiapkan. Soal tidak diekstrak langsung dari kalimat materi yang diunggah.")
    st.text_area("Tempel teks materi di sini", key="teks_materi", height=230,
                 placeholder="Contoh: persamaan kuadrat, barisan dan deret, trigonometri, peluang...")
    berkas = st.file_uploader("Atau unggah file materi (.txt, .docx, .pdf)", type=["txt", "docx", "pdf"], accept_multiple_files=True)
    col1, col2 = st.columns(2)
    col1.button("Isi contoh materi", on_click=lambda: st.session_state.update(teks_materi=CONTOH_MATERI), width="stretch")
    proses = col2.button("Analisis materi", type="primary", width="stretch")
    if not proses:
        return

    bagian = []
    teks = st.session_state.get("teks_materi", "").strip()
    if teks:
        bagian.append(teks)
    for file in berkas or []:
        try:
            bagian.append(baca_file(file.name, file.getvalue()))
        except Exception as exc:  # tampilkan masalah file dengan pesan yang mudah dipahami
            st.error(f"Gagal membaca {file.name}: {exc}")
            return
    gabungan = "\n\n".join(bagian).strip()
    if not gabungan:
        st.warning("Masukkan teks atau unggah file materi terlebih dahulu.")
        return
    with st.spinner("Menganalisis materi..."):
        hasil, bobot = model.analisis_materi(gabungan)
    if not hasil:
        st.warning("Teks terlalu pendek atau tidak dapat dipisahkan menjadi potongan materi.")
        return
    if not bobot:
        st.error("Model belum menemukan topik yang didukung. Coba tambahkan penjelasan atau rumus yang lebih lengkap.")
        st.dataframe(ringkasan_tabel(hasil), hide_index=True, width="stretch")
        return
    st.session_state.analisis = hasil
    st.session_state.bobot = bobot
    st.session_state.tahap = "konfigurasi"
    st.rerun()


def halaman_konfigurasi():
    st.header("Hasil analisis materi")
    hasil = st.session_state.analisis or []
    bobot = st.session_state.bobot or {}
    ditolak = sum(1 for item in hasil if not item["dikenali"])
    st.write(f"Model menganalisis **{len(hasil)} potongan teks**. Berikut distribusi topik yang dikenali:")
    chart = pd.DataFrame({"Proporsi materi (%)": [round(v * 100, 1) for v in bobot.values()]},
                         index=[TOPIK[t] for t in bobot])
    st.bar_chart(chart)
    if ditolak:
        st.caption(f"{ditolak} potongan belum dikenali sebagai topik yang didukung dan tidak digunakan dalam pembagian soal.")
    with st.expander("Periksa hasil klasifikasi setiap potongan"):
        st.dataframe(ringkasan_tabel(hasil), hide_index=True, width="stretch")

    st.subheader("Pengaturan kuis")
    topik_dipilih = st.multiselect("Pilih topik kuis", options=list(bobot), default=list(bobot), format_func=lambda t: TOPIK[t])
    jumlah = st.slider("Jumlah soal", min_value=3, max_value=20, value=8)
    jenis = st.radio("Jenis soal", list(JENIS), index=2, horizontal=True)
    tingkat = st.select_slider("Tingkat kesulitan", options=list(TINGKAT), value="Sedang")
    c1, c2 = st.columns(2)
    c1.button("← Ganti materi", on_click=reset_ke_materi, width="stretch")
    if c2.button("Buat kuis", type="primary", disabled=not topik_dipilih, width="stretch"):
        bobot_pilih = {t: bobot[t] for t in topik_dipilih}
        pengaturan = {"topik": topik_dipilih, "jumlah": jumlah, "jenis": JENIS[jenis], "tingkat": TINGKAT[tingkat]}
        st.session_state.pengaturan = pengaturan
        st.session_state.soal = buat_kuis(bobot_pilih, jumlah, pengaturan["jenis"], pengaturan["tingkat"], seed=random.randrange(10**9))
        st.session_state.jawaban = None
        for key in list(st.session_state.keys()):
            if key.startswith("jawaban_") or key.startswith("pilihan_"):
                del st.session_state[key]
        st.session_state.tahap = "kuis"
        st.rerun()


def halaman_kuis():
    soal_list = st.session_state.soal or []
    st.header("Kerjakan kuis")
    st.caption("Untuk isian singkat, tulis bilangan bulat, pecahan (contoh 3/4), atau desimal (contoh 0,75).")
    with st.form("form_kuis"):
        for i, soal in enumerate(soal_list):
            st.markdown(f"**Soal {i + 1}** · {TOPIK[soal.topik]}")
            st.markdown(soal.teks)
            if soal.jenis == "pilihan_ganda":
                opsi = [f"{chr(65+j)}. {format_angka(value)}" for j, value in enumerate(soal.pilihan)]
                st.radio("Pilih jawaban", opsi, index=None, key=f"pilihan_{i}", label_visibility="collapsed")
            else:
                st.text_input("Jawaban singkat", key=f"jawaban_{i}", placeholder="contoh: 3/4", label_visibility="collapsed")
            st.divider()
        kirim = st.form_submit_button("Kumpulkan jawaban", type="primary", width="stretch")
    if kirim:
        jawaban = []
        for i, soal in enumerate(soal_list):
            jawaban.append(st.session_state.get(f"pilihan_{i}") if soal.jenis == "pilihan_ganda" else st.session_state.get(f"jawaban_{i}"))
        st.session_state.jawaban = jawaban
        st.session_state.tahap = "hasil"
        st.rerun()
    st.button("← Kembali ke pengaturan", on_click=lambda: st.session_state.update(tahap="konfigurasi"))


def _periksa(soal, jawaban):
    if jawaban is None or str(jawaban).strip() == "":
        return False, "Tidak dijawab"
    if soal.jenis == "pilihan_ganda":
        label = str(jawaban).split(".", 1)[0].strip()
        if len(label) != 1 or not label.isalpha():
            return False, str(jawaban)
        indeks = ord(label.upper()) - ord("A")
        if not (0 <= indeks < len(soal.pilihan)):
            return False, str(jawaban)
        nilai = soal.pilihan[indeks]
        return nilai == soal.kunci, format_angka(nilai)
    return cek_jawaban(jawaban, soal.kunci), str(jawaban)


def halaman_hasil():
    soal_list = st.session_state.soal or []
    jawaban = st.session_state.jawaban or []
    evaluasi = [_periksa(s, jawaban[i] if i < len(jawaban) else None) for i, s in enumerate(soal_list)]
    benar = sum(1 for ok, _ in evaluasi if ok)
    nilai = round(100 * benar / len(soal_list)) if soal_list else 0
    st.header("Hasil kuis")
    a, b, c = st.columns(3)
    a.metric("Nilai", f"{nilai}/100")
    b.metric("Jawaban benar", f"{benar}")
    c.metric("Jumlah soal", f"{len(soal_list)}")
    st.progress(nilai / 100 if soal_list else 0)
    st.subheader("Cara pengerjaan dan pembahasan")
    for i, (soal, (ok, tampilan)) in enumerate(zip(soal_list, evaluasi), start=1):
        with st.expander(f"{'Benar' if ok else 'Perlu diperiksa'} · Soal {i} · {TOPIK[soal.topik]}", expanded=(i == 1)):
            st.markdown(soal.teks)
            st.write(f"Jawaban kamu: **{tampilan}**")
            st.write(f"Kunci jawaban: **{format_angka(soal.kunci)}**")
            st.markdown("**Langkah pengerjaan**")
            for langkah in soal.langkah:
                st.markdown(f"- {langkah}")
            st.markdown("**Pembahasan konsep**")
            st.write(soal.pembahasan)
    c1, c2 = st.columns(2)
    if c1.button("Buat kuis baru", type="primary", width="stretch"):
        p = st.session_state.pengaturan
        bobot = {t: st.session_state.bobot[t] for t in p["topik"]}
        st.session_state.soal = buat_kuis(bobot, p["jumlah"], p["jenis"], p["tingkat"], seed=random.randrange(10**9))
        st.session_state.jawaban = None
        for key in list(st.session_state.keys()):
            if key.startswith("jawaban_") or key.startswith("pilihan_"):
                del st.session_state[key]
        st.session_state.tahap = "kuis"
        st.rerun()
    c2.button("Ganti materi", on_click=reset_ke_materi, width="stretch")


def main():
    init_state()
    sidebar()
    if not MODEL_PATH.exists():
        st.error("Model klasifikasi belum ditemukan.")
        st.code("python build_dataset.py\npython train.py\nstreamlit run app.py", language="powershell")
        st.stop()
    try:
        model = muat_model()
    except Exception as exc:
        st.error(f"Model tidak dapat dimuat: {exc}")
        st.stop()

    tahap = st.session_state.tahap
    if tahap == "materi":
        halaman_materi(model)
    elif tahap == "konfigurasi":
        halaman_konfigurasi()
    elif tahap == "kuis":
        halaman_kuis()
    elif tahap == "hasil":
        halaman_hasil()
    else:
        reset_ke_materi()
        st.rerun()


if __name__ == "__main__":
    main()
