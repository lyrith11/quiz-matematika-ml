from .kuadrat import TEMPLATE as KUADRAT
from .eksponen_log import TEMPLATE as EKSPONEN_LOG
from .barisan_deret import TEMPLATE as BARISAN_DERET
from .trigonometri import TEMPLATE as TRIGONOMETRI
from .peluang import TEMPLATE as PELUANG

REGISTRY = {
    "kuadrat": KUADRAT,
    "eksponen_log": EKSPONEN_LOG,
    "barisan_deret": BARISAN_DERET,
    "trigonometri": TRIGONOMETRI,
    "peluang": PELUANG,
}
