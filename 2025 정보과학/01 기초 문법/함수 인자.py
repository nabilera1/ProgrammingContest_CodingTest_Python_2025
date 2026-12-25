"""함수의 인자: 값을 넘기는 다섯 가지 방법

    def order(menu, count=1, *toppings, **note):
              |     |        |          |
              |     |        |          +-- 이름을 붙여 더 넘긴 값들 (딕셔너리)
              |     |        +------------- 남은 값들 (튜플)
              |     +---------------------- 안 넘기면 쓰는 기본값
              +---------------------------- 꼭 넘겨야 하는 값

용어: def 줄에 적은 이름은 매개변수, 부를 때 넘기는 값은 인자라고 합니다.
"""


# 1. 위치로 넘기기: 적은 순서대로 들어간다
def introduce(name, club):
    return f"{name}은(는) {club} 동아리입니다."


print(introduce("민지", "로봇"))
print(introduce("로봇", "민지"))                    # 순서를 바꾸면 뜻도 바뀐다. 오류는 나지 않는다!

# 2. 이름으로 넘기기: 순서가 상관없고 읽기 쉽다
print(introduce(club="로봇", name="민지"))


# 3. 기본값: 자주 쓰는 값을 미리 정해 둔다. 기본값이 있는 것은 뒤쪽에 적어야 한다
def price(count, each=1500):
    return count * each


print(price(3), price(3, 2000), price(3, each=1000))


# 4. *이름: 몇 개를 넘길지 모를 때. 함수 안에서는 튜플이 된다
def average(*scores):
    if not scores:                                  # 하나도 안 넘기면 0으로 나누게 되므로 먼저 막는다
        return 0
    return sum(scores) / len(scores)


print(average(80, 90, 100), average())
numbers = [70, 80]
print(average(*numbers))                            # 부를 때의 *는 리스트를 풀어서 하나씩 넘긴다


# 5. **이름: 이름을 붙인 값을 여러 개. 함수 안에서는 딕셔너리가 된다
def profile(**info):
    return ", ".join(f"{key}={value}" for key, value in info.items())


print(profile(이름="서준", 학년=2, 취미="퍼즐"))


# 자주 하는 실수: 기본값으로 리스트를 쓰면 부를 때마다 같은 리스트를 함께 쓴다
def add_wrong(item, box=[]):
    box.append(item)
    return box


def add_right(item, box=None):
    box = [] if box is None else box                # 부를 때마다 새 리스트를 만든다
    box.append(item)
    return box


print("잘못된 방법:", add_wrong("사과"), add_wrong("배"))     # 두 번째에 사과가 남아 있다
print("바른 방법:", add_right("사과"), add_right("배"))

# 연습
# 1) 가장 큰 값과 가장 작은 값의 차이를 돌려주는 gap(*numbers)를 만들어 보세요.
# 2) 인사말을 바꿀 수 있는 hello(name, word="안녕")를 만들고 세 가지 방법으로 불러 보세요.
