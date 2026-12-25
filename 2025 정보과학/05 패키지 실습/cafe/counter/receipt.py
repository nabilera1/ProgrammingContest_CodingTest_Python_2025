"""영수증 만들기"""

from collections import Counter

from ..menu.drinks import price_of
from .order import total                            # 점 하나(.)는 같은 폴더


def make_receipt(names):
    lines = [f"{name} x{count}  {price_of(name) * count:,}원" for name, count in Counter(names).items()]
    return "\n".join([*lines, f"합계  {total(names):,}원"])
