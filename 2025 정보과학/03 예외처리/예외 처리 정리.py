"""예외 처리: 문제가 생겨도 멈추지 않는 프로그램

    try:       문제가 생길 수 있는 일
      |
      +-- 문제 없음 --> else:    잘 끝났을 때만 할 일 --+
      |                                                +--> finally: 어떤 경우에도 할 일
      +-- 문제 생김 --> except:  생긴 문제에 맞는 대처 -+

자주 만나는 예외
    ValueError          int("열둘")           값이 알맞지 않다
    TypeError           "3" + 4               자료형이 맞지 않는다
    IndexError          [1, 2][5]             그런 번호가 없다
    KeyError            {"a": 1}["b"]         그런 키가 없다
    ZeroDivisionError   1 / 0                 0으로 나누었다
    FileNotFoundError   open("없는 파일")     파일이 없다
"""


# 1. 어떤 문제인지 골라서 대처하기
def per_person(candy, people):
    try:
        result = int(candy) // int(people)
    except ValueError:
        return "수를 넣어 주세요."
    except ZeroDivisionError:
        return "나눌 사람이 없습니다."
    else:                                           # 문제가 없었을 때만
        return f"한 사람에 {result}개"


for given in (("10", "3"), ("열", "3"), ("10", "0")):
    print(given, "→", per_person(*given))


# 2. 실행 순서 눈으로 보기
def order(n):
    steps = []
    try:
        steps.append("try 시작")
        10 / n
        steps.append("try 끝")
    except ZeroDivisionError:
        steps.append("except")
    else:
        steps.append("else")
    finally:
        steps.append("finally")
    return steps


print("잘 될 때:", order(2))
print("문제가 생길 때:", order(0))                  # 'try 끝'은 건너뛴다


# 3. 스스로 예외를 일으키기: 잘못된 상태로 계속 가지 않도록 바로 알린다
class NotEnoughMoney(Exception):
    """우리 프로그램만의 예외. 이름만 보아도 무슨 일인지 알 수 있다"""


def buy(money, price):
    if price > money:
        raise NotEnoughMoney(f"{price - money}원이 모자랍니다")
    return money - price


try:
    print("남은 돈:", buy(5000, 3000))
    print("남은 돈:", buy(1000, 3000))
except NotEnoughMoney as e:
    print("살 수 없습니다.", e)


# 4. 여러 건을 처리할 때는 한 건씩 감싼다. 하나가 잘못되어도 나머지는 계속한다
scores, bad = [], []
for text in ["90", "결석", "85", "", "100"]:
    try:
        scores.append(int(text))
    except ValueError:
        bad.append(text)
print("읽은 점수:", scores, " 읽지 못한 것:", bad)

# 자주 하는 실수: 모든 예외를 잡고 아무것도 하지 않기
#     try:
#         ...
#     except:          오타로 생긴 NameError까지 삼켜 버려서, 왜 안 되는지 영영 알 수 없다
#         pass
# 어떤 예외인지 적고, 무슨 일이 있었는지 남기세요.

# 연습
# 1) 정수가 들어올 때까지 다시 묻는 함수 ask_number()를 만들어 보세요.
# 2) 딕셔너리에서 점수를 찾되, 없는 이름이면 '명단에 없습니다'를 돌려주는 함수를 만들어 보세요.
