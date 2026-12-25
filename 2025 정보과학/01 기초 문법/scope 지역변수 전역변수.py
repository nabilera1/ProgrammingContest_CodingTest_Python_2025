"""변수가 보이는 범위(scope)

    +-- 전역: 파일 전체에서 보인다 ----------------+
    |  score = 0                                  |
    |  +-- 바깥 함수 ---------------------------+ |
    |  |  count = 0                             | |
    |  |  +-- 안쪽 함수 ----------------------+ | |
    |  |  |  x = 1   여기에서만 보인다        | | |
    |  |  +-----------------------------------+ | |
    |  +----------------------------------------+ |
    +---------------------------------------------+

이름을 찾을 때는 안쪽에서 바깥쪽으로 갑니다: 지역 → 바깥 함수 → 전역 → 파이썬이 준비한 이름(len, sum 등)
"""

score = 10                                          # 전역 변수


def read_only():
    print("전역 변수 읽기:", score)                  # 읽기만 하는 것은 그냥 된다


def make_local():
    score = 99                                      # 같은 이름의 새 지역 변수가 생긴다
    print("함수 안:", score)


read_only()
make_local()
print("함수 밖:", score)                            # 10 그대로다


def broken():
    print(score)                                    # 아래에서 score에 값을 넣으므로, 이 함수 안의 score는 모두 지역 변수다
    score = 5


try:
    broken()
except UnboundLocalError as e:
    print("오류:", type(e).__name__)


def add_global():
    global score                                    # 전역 변수를 고치겠다고 알린다
    score += 1


add_global()
print("global로 고친 뒤:", score)


# global보다 좋은 방법: 받아서 계산하고 돌려준다. 어디에서 바뀌는지 바로 보인다
def add(value):
    return value + 1


score = add(score)
print("돌려받아 고친 뒤:", score)


# 바깥 함수의 변수를 고칠 때는 nonlocal
def make_counter():
    count = 0

    def tick():
        nonlocal count
        count += 1
        return count
    return tick


a, b = make_counter(), make_counter()
print("따로 세는 두 계수기:", a(), a(), a(), b())

# 리스트의 내용을 바꾸는 것은 global이 없어도 된다. 이름에 새 값을 넣는 것이 아니기 때문이다
history = []


def record(x):
    history.append(x)


record("시작"), record("끝")
print(history)

# 연습
# 1) broken() 함수를 오류가 나지 않게 두 가지 방법으로 고쳐 보세요.
# 2) make_counter가 시작 값을 받도록 바꾸어 보세요.
