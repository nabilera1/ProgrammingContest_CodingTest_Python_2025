"""함수의 return: 결과를 돌려주고 끝내기

      인자            return
    ------> [ 함수 ] ------> 부른 자리에 값이 들어간다

print는 화면에 보여 줄 뿐이고, return은 값을 돌려줍니다. 둘은 전혀 다른 일입니다.
"""


def show_double(x):
    print("화면에 보여 줌:", x * 2)                 # 돌려주는 것이 없다


def give_double(x):
    return x * 2


a = show_double(5)
b = give_double(5)
print("a =", a, " b =", b)                          # return이 없는 함수는 None을 돌려준다
print("돌려받은 값은 계속 계산할 수 있다:", give_double(5) + 1)


# return을 만나면 그 자리에서 함수가 끝난다
def grade(score):
    if not 0 <= score <= 100:
        return "잘못된 점수"                        # 이상한 값을 먼저 걸러 내면 아래가 간단해진다
    if score >= 90:
        return "A"
    if score >= 80:                                 # 여기까지 왔다면 이미 90보다 작다
        return "B"
    return "C"


print([grade(s) for s in (95, 80, 42, 120)])


# 값을 여러 개 돌려주기: 사실은 튜플 하나를 돌려주고, 받는 쪽에서 나누어 담는다
def split_time(minutes):
    return minutes // 60, minutes % 60


hours, rest = split_time(135)
print(f"135분은 {hours}시간 {rest}분", type(split_time(135)))


# 자주 하는 실수: 반복문 안에서 너무 일찍 return 하기
def has_even_wrong(numbers):
    for n in numbers:
        if n % 2 == 0:
            return True
        else:
            return False                            # 첫 번째 수만 보고 끝나 버린다


def has_even(numbers):
    for n in numbers:
        if n % 2 == 0:
            return True                             # 찾았으면 더 볼 필요가 없다
    return False                                    # 끝까지 보고 나서야 없다고 말할 수 있다


print("잘못된 방법:", has_even_wrong([1, 3, 4]), " 바른 방법:", has_even([1, 3, 4]))

# 연습
# 1) 리스트에서 처음 나오는 음수를 돌려주고, 없으면 None을 돌려주는 함수를 만들어 보세요.
# 2) 합계와 평균을 한 번에 돌려주는 함수를 만들고 두 변수로 받아 보세요.
