"""패키지를 만들고 불러오는 연습. 이 파일이 있는 폴더에서 실행하세요.

    05 패키지 실습/
    ├── main.py              지금 이 파일
    └── cafe/                패키지: 모듈을 모아 둔 폴더
        ├── __init__.py      cafe를 불러올 때 가장 먼저 실행된다
        ├── menu/
        │   ├── __init__.py
        │   └── drinks.py    모듈: 파이썬 파일 하나
        └── counter/
            ├── __init__.py
            ├── order.py     옆 폴더의 drinks를 가져다 쓴다
            └── receipt.py
"""

# 방법 1: 끝까지 다 적기. 어디에 있는 것인지 분명하지만 길다
import cafe.menu.drinks
print(cafe.menu.drinks.price_of("코코아"))

# 방법 2: 모듈까지 가져오기. 가장 많이 쓴다
from cafe.counter import order
print(order.total(["코코아", "레모네이드"]))

# 방법 3: 함수를 바로 가져오기. 짧지만 같은 이름이 있으면 나중 것이 앞의 것을 가린다
from cafe.counter.receipt import make_receipt
print(make_receipt(["코코아", "레모네이드", "코코아"]))

# 방법 4: 패키지가 대표로 내놓은 것 쓰기. cafe/__init__.py 가 미리 가져다 두었다
import cafe
print(cafe.VERSION, cafe.total(["레모네이드"]))

# 되지 않는 것: import의 맨 끝에는 모듈이나 패키지만 올 수 있다. 함수는 올 수 없다
try:
    import cafe.counter.order.total                 # total은 함수라서 안 된다
except ModuleNotFoundError as e:
    print("오류:", e)
