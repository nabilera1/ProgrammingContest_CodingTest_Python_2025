"""C언어와 파이썬 견주어 보기

왼쪽 생각을 오른쪽으로 옮길 때 달라지는 점

    C언어                                  파이썬
    ------------------------------------   ------------------------------------
    int n;  자료형을 먼저 정한다           n = 3  값을 넣으면 자료형이 정해진다
    { } 로 묶는다                          들여쓰기로 묶는다
    문장 끝에 ;                            줄이 끝나면 문장도 끝
    int a[5]  크기가 정해진 배열           a = []  늘었다 줄었다 하는 리스트
    5 / 2 는 2                             5 / 2 는 2.5,  5 // 2 가 2
    && || !                                and or not
    i++                                    i += 1
    int의 범위가 정해져 있다               정수의 크기에 제한이 없다
    main에서 시작한다                      맨 윗줄부터 차례로 실행한다

아래의 C 코드는 주석으로, 같은 일을 하는 파이썬 코드는 실행할 수 있게 적었습니다.
"""

# ---------------------------------------------------------------- 1. 함수
# void hello(char s[]) {
#     printf("%s\n", s);
# }
# int plus(int a, int b) {
#     return a + b;
# }


def hello(s):
    print(s)


def plus(a, b):                                     # 어떤 자료형이든 더할 수 있으면 된다
    return a + b


hello("안녕하세요")
print(plus(3, 4), plus("파이", "썬"))

# ---------------------------------------------------------------- 2. 배열과 반복
# int a[5] = {1, 2, 3, 4, 5};
# int sum = 0;
# for (int i = 0; i < 5; i++) {
#     printf("%d ", a[i]);
#     sum += a[i];
# }
# printf("\n합: %d\n평균: %.2f\n", sum, (double)sum / 5);

a = [1, 2, 3, 4, 5]
total = 0                                           # sum이라는 이름을 쓰면 파이썬의 sum()을 못 쓰게 된다
for x in a:                                         # 번호 대신 값을 바로 꺼낸다
    print(x, end=" ")
    total += x
print(f"\n합: {total}\n평균: {total / len(a):.2f}")
print("더 짧게:", sum(a), sum(a) / len(a))

# ---------------------------------------------------------------- 3. 조건
# if (n >= 90)      printf("A\n");
# else if (n >= 80) printf("B\n");
# else if (n >= 70) printf("C\n");
# else if (n >= 60) printf("D\n");
# else              printf("F\n");


def grade(n):
    if n >= 90:
        return "A"
    elif n >= 80:                                   # else if 가 아니라 elif
        return "B"
    elif n >= 70:
        return "C"
    elif n >= 60:
        return "D"
    else:
        return "F"


print([grade(n) for n in (95, 83, 71, 60, 12)])

# ---------------------------------------------------------------- 4. 음수가 나올 때까지 읽기
# while (1) {
#     scanf("%d", &n);
#     if (n < 0) break;
#     sum += n;
#     count++;
# }

given = iter([10, 20, 30, -1])                      # 바로 실행해 볼 수 있게 키보드 대신 준비한 값
total = count = 0
while True:
    n = next(given)                                 # 실제로는 n = int(input())
    if n < 0:
        break
    total += n
    count += 1
print(f"{count}개의 합 {total}")

# ---------------------------------------------------------------- 5. 큰 수
# C의 int는 보통 약 21억을 넘으면 잘못된 값이 된다. 파이썬은 그대로 계산한다.
print(2 ** 31, 2 ** 100)
