"""람다 1: 이름 없는 짧은 함수

    lambda x: x * 2      ==      def f(x):
           |    |                    return x * 2
         받는 값  돌려줄 값

return을 쓰지 않아도 콜론 뒤의 식이 결과가 됩니다. 식은 하나만 쓸 수 있습니다.
"""

double = lambda x: x * 2                            # 뜻을 보려고 이름을 붙였다. 실제로 이름이 필요하면 def가 낫다
print(double(7))
print((lambda a, b: a + b)(3, 4))                   # 만들자마자 부를 수도 있다
print((lambda: "받는 값이 없어도 된다")())
print((lambda n: "짝수" if n % 2 == 0 else "홀수")(9))      # 조건은 '참일 때 if 조건 else 거짓일 때'로

# 람다가 빛나는 곳: 함수를 넘겨 달라는 함수들. 그중에서도 정렬 기준
words = ["banana", "fig", "kiwi", "apple"]
print("길이순:", sorted(words, key=lambda w: len(w)))
print("마지막 글자순:", sorted(words, key=lambda w: w[-1]))

# 기준이 여러 개면 튜플로. 점수는 높은 순서, 같으면 이름은 가나다순
students = [("하윤", 90), ("도윤", 85), ("가온", 90)]
print(sorted(students, key=lambda s: (-s[1], s[0])))

# max, min에도 key를 쓸 수 있다
print("가장 긴 낱말:", max(words, key=lambda w: len(w)))

# 연습
# 1) [(3, 'c'), (1, 'z'), (2, 'a')]를 글자 순서로 정렬해 보세요.
# 2) 정수 리스트를 10으로 나눈 나머지 순서로 정렬해 보세요.
