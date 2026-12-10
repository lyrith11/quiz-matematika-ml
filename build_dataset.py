"""Membuat dataset lokal dari bank kalimat yang disusun untuk proyek.

Jalankan: python build_dataset.py
Dataset diacak dan dipisahkan per kelas sebelum pelatihan.
"""
from __future__ import annotations

import random
import pandas as pd

from data.bank_kalimat import BANK
from data.bank_uji_independen import UJI
from mathquiz.config import DATA_DIR, DATASET_PATH, UJI_INDEPENDEN_PATH


def main():
    rng = random.Random(20261210)
    rows = []
    idx = 1
    for label, texts in BANK.items():
        shuffled = list(texts)
        rng.shuffle(shuffled)
        for teks in shuffled:
            rows.append({
                "id": f"M{idx:04d}",
                "teks": teks,
                "topik": label,
                "sumber_url": "disusun_sendiri",
                "catatan_lisensi": "Teks orisinal/kompilasi tim; tidak menyalin sumber berhak cipta.",
            })
            idx += 1
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(DATASET_PATH, index=False, encoding="utf-8-sig")

    rows_uji = []
    idx = 1
    for label, texts in UJI.items():
        for teks in texts:
            rows_uji.append({
                "id": f"I{idx:03d}",
                "teks": teks,
                "topik": label,
                "sumber_url": "ditulis_terpisah_untuk_uji_independen",
                "catatan_lisensi": "Teks uji independen; tidak dimasukkan ke data pelatihan.",
            })
            idx += 1
    pd.DataFrame(rows_uji).to_csv(UJI_INDEPENDEN_PATH, index=False, encoding="utf-8-sig")
    print(f"Dataset pelatihan/validasi tersimpan: {DATASET_PATH} ({len(rows)} baris)")
    print(f"Dataset uji independen tersimpan: {UJI_INDEPENDEN_PATH} ({len(rows_uji)} baris)")
    print("Catatan: dataset ini disusun untuk prototipe dan perlu diperluas untuk pemakaian nyata.")


if __name__ == "__main__":
    main()
