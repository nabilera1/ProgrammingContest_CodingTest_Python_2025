"""음료와 값"""

DRINKS = {"코코아": 3500, "레모네이드": 4000, "보리차": 0}


def price_of(name):
    if name not in DRINKS:
        raise ValueError(f"없는 메뉴입니다: {name}")
    return DRINKS[name]


# 이 파일을 직접 실행하면 __name__이 "__main__"이고, 다른 곳에서 불러오면 "cafe.menu.drinks"입니다.
# 그래서 아래 확인용 코드는 직접 실행할 때만 돌아갑니다.
if __name__ == "__main__":
    print(price_of("보리차"))
