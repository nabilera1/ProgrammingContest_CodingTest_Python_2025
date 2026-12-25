r"""유클리드 호제법과 확장

[생각]
a를 b로 나눈 나머지를 r이라 하면, a와 b의 최대공약수는 b와 r의 최대공약수와 같습니다. 나머지가 0이 될 때까지 되풀이합니다.
거꾸로 올라오면서 계수를 맞추면 a·x + b·y = gcd(a, b)가 되는 x와 y도 얻습니다.

[그림]
  gcd(48, 18)                      48 = 18 * 2 + 12
     48 x 18 rectangle             18 = 12 * 1 + 6
     cut off the largest squares   12 =  6 * 2 + 0
     18 18 | 12 | 6 6              answer 6

[시간]
전체 | O(log(작은 수))

[언제]
분수 줄이기, 주기가 겹치는 때(최소공배수), 나머지 세계에서의 나눗셈에 씁니다.

[주의]
최소공배수는 a // gcd * b 로 구합니다. a·x + b·y = c 는 c가 gcd의 배수일 때만 정수 답이 있습니다. 실제로는 math.gcd와 math.lcm을 쓰면 됩니다.
"""


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    return a // gcd(a, b) * b


def extended(a, b):
    """(g, x, y): a*x + b*y = g = gcd(a, b)"""
    if b == 0:
        return a, 1, 0                          # a*1 + 0*0 = a
    g, x, y = extended(b, a % b)                # b*x + (a % b)*y = g
    return g, y, x - a // b * y                 # a % b = a - a//b*b 를 넣어 정리한 식


def solve(a, b, c):
    """a*x + b*y = c 의 정수 답 하나. 없으면 None"""
    g, x, y = extended(a, b)
    return None if c % g else (x * (c // g), y * (c // g))


def check():
    for a in range(1, 40):
        for b in range(1, 40):
            g = max(d for d in range(1, 41) if a % d == b % d == 0)
            assert gcd(a, b) == g and lcm(a, b) == next(m for m in range(a, a * b + 1, a) if m % b == 0)
            for c in range(1, 9):
                s = solve(a, b, c)
                assert (s is None) == (c % g > 0)
                assert s is None or a * s[0] + b * s[1] == c


if __name__ == "__main__":
    print("최대공약수:", gcd(48, 18), " 최소공배수:", lcm(48, 18))
    g, x, y = extended(48, 18)
    print(f"48×({x}) + 18×({y}) = {g}")
    print("3x + 5y = 1:", solve(3, 5, 1), "  4x + 6y = 5:", solve(4, 6, 5))
    check()
