"""Klasifikasi topik materi menggunakan TF-IDF + model scikit-learn lokal."""
from __future__ import annotations

import json
from collections import Counter

import joblib
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import FeatureUnion, Pipeline
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression

from .config import AMBANG_KEYAKINAN, LABEL_LUAR, MODEL_PATH, METRICS_PATH
from .preprocessing import bersihkan_teks, pecah_paragraf


def buat_pipeline(nama_model: str) -> Pipeline:
    fitur = FeatureUnion([
        ("kata", TfidfVectorizer(preprocessor=bersihkan_teks, token_pattern=r"(?u)\b\w+\b", ngram_range=(1, 2), sublinear_tf=True, min_df=1)),
        ("karakter", TfidfVectorizer(preprocessor=bersihkan_teks, analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True, min_df=1)),
    ])
    if nama_model == "naive_bayes":
        model = MultinomialNB(alpha=0.15)
    elif nama_model == "logistic_regression":
        model = LogisticRegression(C=4.0, max_iter=3000, class_weight="balanced", random_state=42)
    else:
        raise ValueError(f"Model tidak dikenal: {nama_model}")
    return Pipeline([("fitur", fitur), ("model", model)])


def _ambang_tersimpan() -> float:
    try:
        return float(json.loads(METRICS_PATH.read_text(encoding="utf-8")).get("ambang_keyakinan", AMBANG_KEYAKINAN))
    except (OSError, ValueError, TypeError):
        return AMBANG_KEYAKINAN


class PengklasifikasiTopik:
    def __init__(self, path=MODEL_PATH, ambang: float | None = None):
        if not path.exists():
            raise FileNotFoundError("Model belum tersedia. Jalankan `python train.py` terlebih dahulu.")
        self.pipeline = joblib.load(path)
        self.ambang = _ambang_tersimpan() if ambang is None else float(ambang)

    def prediksi_paragraf(self, daftar_teks: list[str]) -> list[dict]:
        if not daftar_teks:
            return []
        probabilities = self.pipeline.predict_proba(daftar_teks)
        labels = self.pipeline.classes_
        hasil = []
        for teks, probs in zip(daftar_teks, probabilities):
            idx = int(np.argmax(probs))
            label_asli = str(labels[idx])
            confidence = float(probs[idx])
            label = label_asli if confidence >= self.ambang else LABEL_LUAR
            # Kelas eksplisit di luar cakupan tetap ditampilkan sebagai kelas tersebut.
            hasil.append({"teks": teks, "label": label, "label_model": label_asli,
                          "keyakinan": confidence, "dikenali": label != LABEL_LUAR})
        return hasil

    def analisis_materi(self, teks: str):
        paragraf = pecah_paragraf(teks)
        if not paragraf:
            return [], {}
        hasil = self.prediksi_paragraf(paragraf)
        hitung = Counter(h["label"] for h in hasil if h["dikenali"])
        total = sum(hitung.values())
        bobot = {topik: jumlah / total for topik, jumlah in hitung.items()} if total else {}
        return hasil, bobot
