from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
MODEL_DIR = ROOT / "models"
DATASET_PATH = DATA_DIR / "dataset_materi.csv"
UJI_INDEPENDEN_PATH = DATA_DIR / "uji_independen.csv"
MODEL_PATH = MODEL_DIR / "topic_classifier.joblib"
METRICS_PATH = MODEL_DIR / "metrics.json"
CONFUSION_PATH = MODEL_DIR / "confusion_matrix.png"

TOPIK = {
    "kuadrat": "Persamaan & Fungsi Kuadrat",
    "eksponen_log": "Eksponen & Logaritma",
    "barisan_deret": "Barisan & Deret",
    "trigonometri": "Trigonometri Dasar",
    "peluang": "Peluang",
}
LABEL_LUAR = "di_luar_cakupan"
SEMUA_LABEL = list(TOPIK) + [LABEL_LUAR]
AMBANG_KEYAKINAN = 0.35
