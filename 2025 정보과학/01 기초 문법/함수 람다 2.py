"""람다 2: map, filter와 함께 쓰기, 그리고 조심할 점

    [1, 2, 3, 4]  --filter(짝수만)-->  [2, 4]  --map(제곱)-->  [4, 16]

map은 모두 바꾸고, filter는 골라냅니다. 결과는 하나씩 꺼내 쓰는 물건이라 list()로 감싸야 한눈에 보입니다.
"""

numbers = [1, 2, 3, 4, 5, 6]

squares = map(lambda n: n * n, numbers)
print(squares)                                      # <map object ...> : 아직 계산하지 않았다
print(list(squares))
print("한 번 더:", list(squares))                   # 한 번 꺼내면 비어 버린다

evens = list(filter(lambda n: n % 2 == 0, numbers))
print("짝수:", evens)

# 같은 일을 리스트 컴프리헨션으로 쓰면 더 읽기 쉬운 경우가 많다
print([n * n for n in numbers if n % 2 == 0])

# 이미 있는 함수라면 람다로 감싸지 않아도 된다
print(list(map(int, ["10", "20", "30"])))           # map(lambda s: int(s), ...) 와 같다

# 함수를 돌려주는 함수: 바깥 함수의 값을 기억한다
def times(k):
    return lambda n: n * k


triple = times(3)
print(triple(5), times(10)(5))

# 자주 하는 실수: 반복문 안의 람다는 값이 아니라 변수를 기억한다
wrong = [lambda: i for i in range(3)]
right = [lambda i=i: i for i in range(3)]           # 기본값은 만들 때 정해지므로 그때의 값을 붙잡아 둔다
print("잘못된 방법:", [f() for f in wrong], " 바른 방법:", [f() for f in right])

# 연습
# 1) ["3", "x", "7"]에서 숫자로 된 것만 골라 정수로 바꾸어 보세요. (힌트: str.isdigit)
# 2) 위의 1번을 리스트 컴프리헨션으로도 써 보고 어느 쪽이 읽기 쉬운지 이야기해 보세요.
