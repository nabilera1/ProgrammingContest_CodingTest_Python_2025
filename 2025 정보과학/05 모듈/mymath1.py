"""__name__으로 '직접 실행'과 '불러오기'를 구별하기

    python mymath1.py       → 이 파일의 __name__ 은 "__main__"
    import mymath1          → 이 파일의 __name__ 은 "mymath1"

불러오는 쪽에서는 함수만 필요한데 확인용 출력까지 나오면 곤란합니다. 그래서 확인용 코드는 if 안에 둡니다.
main_test1.py 를 실행해 보고, 아래 if 줄을 지운 다음 다시 실행해 차이를 살펴보세요.
"""


def add(a, b):
    return a + b


def sub(a, b):
    return a - b


if __name__ == "__main__":
    print("직접 실행했습니다:", add(1, 4), sub(4, 2))
