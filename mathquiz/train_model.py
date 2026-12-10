"""Pelatihan, perbandingan, dan evaluasi model klasifikasi topik."""
from __future__ import annotations

import json
import warnings

import joblib
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score
from sklearn.model_selection import cross_val_score, train_test_split

from .classifier import buat_pipeline
from .config import (
    CONFUSION_PATH, DATASET_PATH, LABEL_LUAR, METRICS_PATH,
    MODEL_DIR, MODEL_PATH, SEMUA_LABEL, UJI_INDEPENDEN_PATH,
)


AMBANG = 0.35


def _evaluasi(model, x, y):
    pred = model.predict(x)
    return {
        "akurasi": float(accuracy_score(y, pred)),
        "f1_macro": float(f1_score(y, pred, average="macro", zero_division=0)),
        "laporan": classification_report(y, pred, output_dict=True, zero_division=0),
        "y_asli": list(y),
        "y_prediksi": list(pred),
    }


def main():
    if not DATASET_PATH.exists():
        raise FileNotFoundError("Dataset belum ada. Jalankan `python build_dataset.py` terlebih dahulu.")
    df = pd.read_csv(DATASET_PATH).dropna(subset=["teks", "topik"])
    if df["topik"].nunique() < 2:
        raise ValueError("Dataset harus memiliki minimal dua label topik.")
    x_train, x_test, y_train, y_test = train_test_split(
        df["teks"].astype(str), df["topik"].astype(str),
        test_size=0.25, random_state=42, stratify=df["topik"],
    )

    jumlah_kelas_terkecil = int(y_train.value_counts().min())
    folds = min(3, jumlah_kelas_terkecil)
    if folds < 2:
        raise ValueError("Setiap kelas membutuhkan minimal dua contoh untuk validasi silang.")

    kandidat = {}
    for nama in ("naive_bayes", "logistic_regression"):
        pipeline = buat_pipeline(nama)
        skor = cross_val_score(pipeline, x_train, y_train, cv=folds, scoring="f1_macro", n_jobs=None)
        kandidat[nama] = {"pipeline": pipeline, "cv_f1_macro": float(skor.mean()), "cv_std": float(skor.std())}
        print(f"{nama}: F1-macro CV = {skor.mean():.3f} ± {skor.std():.3f}")

    terpilih = max(kandidat, key=lambda k: kandidat[k]["cv_f1_macro"])
    model = kandidat[terpilih]["pipeline"]
    model.fit(x_train, y_train)
    hasil_uji = _evaluasi(model, x_test, y_test)

    hasil_independen = None
    if UJI_INDEPENDEN_PATH.exists():
        uji = pd.read_csv(UJI_INDEPENDEN_PATH).dropna(subset=["teks", "topik"])
        if not uji.empty:
            hasil_independen = _evaluasi(model, uji["teks"].astype(str), uji["topik"].astype(str))

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    labels = sorted(set(y_test) | set(hasil_uji["y_prediksi"]))
    cm = confusion_matrix(y_test, hasil_uji["y_prediksi"], labels=labels)
    fig, ax = plt.subplots(figsize=(9, 7))
    im = ax.imshow(cm, interpolation="nearest")
    ax.figure.colorbar(im, ax=ax)
    ax.set(xticks=range(len(labels)), yticks=range(len(labels)),
           xticklabels=labels, yticklabels=labels,
           ylabel="Label sebenarnya", xlabel="Prediksi model",
           title="Confusion Matrix - Data Uji")
    plt.setp(ax.get_xticklabels(), rotation=35, ha="right", rotation_mode="anchor")
    for i in range(cm.shape[0]):
        for j in range(cm.shape[1]):
            ax.text(j, i, str(cm[i, j]), ha="center", va="center")
    fig.tight_layout()
    fig.savefig(CONFUSION_PATH, dpi=150)
    plt.close(fig)

    def ringkas(h):
        if h is None:
            return None
        return {"akurasi": h["akurasi"], "f1_macro": h["f1_macro"], "laporan": h["laporan"]}

    metrics = {
        "model_terpilih": terpilih,
        "cv_f1_macro": {k: v["cv_f1_macro"] for k, v in kandidat.items()},
        "cv_std": {k: v["cv_std"] for k, v in kandidat.items()},
        "uji_internal": ringkas(hasil_uji),
        "uji_final": ringkas(hasil_independen),
        "ambang_keyakinan": AMBANG,
        "jumlah_data": int(len(df)),
        "jumlah_data_uji_independen": int(0 if hasil_independen is None else len(hasil_independen["y_asli"])),
        "catatan": "Dataset lokal disusun untuk prototipe. Angka evaluasi bukan jaminan akurasi pada semua materi.",
    }
    METRICS_PATH.write_text(json.dumps(metrics, indent=2, ensure_ascii=False), encoding="utf-8")

    print("\nModel terpilih:", terpilih)
    print(f"Akurasi uji internal: {hasil_uji['akurasi']:.3f}")
    print(f"F1-macro uji internal: {hasil_uji['f1_macro']:.3f}")
    if hasil_independen:
        print(f"Akurasi uji independen: {hasil_independen['akurasi']:.3f}")
        print(f"F1-macro uji independen: {hasil_independen['f1_macro']:.3f}")
    print("Model tersimpan:", MODEL_PATH)
    print("Metrik tersimpan:", METRICS_PATH)
    print("Confusion matrix:", CONFUSION_PATH)


if __name__ == "__main__":
    main()
