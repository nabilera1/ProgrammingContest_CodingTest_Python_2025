"""주문 계산"""

from ..menu import drinks                           # 점 두 개(..)는 한 단계 위(cafe). 거기에서 menu로 내려간다


def total(names):
    return sum(drinks.price_of(n) for n in names)

# 이 파일은 직접 실행하면 오류가 납니다. '..'가 가리킬 패키지를 알 수 없기 때문입니다.
# 바깥 폴더에서 `python -m cafe.counter.order`처럼 실행하면 됩니다.
