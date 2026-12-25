r"""방향과 넓이 (CCW)

[생각]
세 점 A, B, C를 차례로 갈 때 왼쪽으로 꺾는지 오른쪽으로 꺾는지를 외적 하나로 압니다. 값의 부호가 방향이고, 크기는 삼각형 넓이의 두 배입니다.
이 식 하나로 선분이 만나는지, 다각형의 넓이가 얼마인지, 바깥 점들을 감싸는 모양(볼록 껍질)이 무엇인지 모두 풀 수 있습니다.

[그림]
        C                     A ------ B
       /                                \
      /   turn left  (+)                 \  turn right (-)
  A ---- B                                C

  cross = (B-A) x (C-A)      + left    0 straight    - right

[시간]
방향, 선분 만남 | O(1)
다각형 넓이 | O(N)
볼록 껍질 | O(N log N)

[언제]
기하 문제의 거의 모든 시작점입니다.

[주의]
좌표가 정수면 끝까지 정수로 계산하세요. 나눗셈이나 기울기를 쓰면 소수 오차가 생깁니다. 넓이도 두 배인 채로 두었다가 마지막에만 2로 나눕니다.
"""


def cross(a, b, c):
    """양수: 왼쪽으로 꺾음, 음수: 오른쪽, 0: 한 줄"""
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def sign(x):
    return (x > 0) - (x < 0)


def segments_meet(a, b, c, d):
    """선분 ab와 cd가 만나는가 (끝점이 닿아도 만난 것으로 본다)"""
    p = sign(cross(a, b, c)) * sign(cross(a, b, d))         # c와 d가 직선 ab의 서로 다른 쪽인가
    q = sign(cross(c, d, a)) * sign(cross(c, d, b))
    if p == q == 0:                             # 한 줄에 있거나 끝점이 닿는 경우: 범위가 겹치는지 본다
        return all(max(min(a[i], b[i]), min(c[i], d[i])) <= min(max(a[i], b[i]), max(c[i], d[i])) for i in (0, 1))
    return p <= 0 and q <= 0


def double_area(points):
    """다각형 넓이의 두 배 (신발끈 공식)"""
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(points, points[1:] + points[:1])))


def convex_hull(points):
    """바깥을 감싸는 점들. 반시계 방향"""
    points = sorted(set(points))
    if len(points) < 3:
        return points

    def half(ps):
        out = []
        for p in ps:
            while len(out) > 1 and cross(out[-2], out[-1], p) <= 0:     # 왼쪽으로 꺾지 않으면 안쪽 점
                out.pop()
            out.append(p)
        return out[:-1]
    return half(points) + half(points[::-1])    # 아래쪽 절반 + 위쪽 절반


def check():
    from fractions import Fraction as F
    from random import Random
    r = Random(81)
    for _ in range(2000):
        a, b, c, d = ((r.randrange(5), r.randrange(5)) for _ in range(4))
        if a == b or c == d:
            continue
        rx, ry, sx, sy = b[0] - a[0], b[1] - a[1], d[0] - c[0], d[1] - c[1]
        det = rx * sy - ry * sx
        if det:                                 # 두 직선의 만나는 점을 분수로 정확히 구한다
            t = F((c[0] - a[0]) * sy - (c[1] - a[1]) * sx, det)
            u = F((c[0] - a[0]) * ry - (c[1] - a[1]) * rx, det)
            meet = 0 <= t <= 1 and 0 <= u <= 1
        else:
            meet = cross(a, b, c) == 0 and any(min(p, q) <= x <= max(p, q) for p, q, x in ((a, b, c), (a, b, d), (c, d, a)))
        assert segments_meet(a, b, c, d) == meet
    for _ in range(300):
        ps = [(r.randrange(6), r.randrange(6)) for _ in range(r.randint(3, 9))]
        h = convex_hull(ps)
        if len(h) > 2:
            assert all(cross(p, q, x) >= 0 for p, q in zip(h, h[1:] + h[:1]) for x in ps)
            assert all(cross(p, q, s) > 0 for p, q, s in zip(h, h[1:] + h[:1], h[2:] + h[:2]))


if __name__ == "__main__":
    print("방향:", sign(cross((0, 0), (4, 0), (5, 3))), sign(cross((0, 0), (4, 0), (5, -3))))
    print("X자로 만나는 두 선분:", segments_meet((0, 0), (4, 4), (0, 4), (4, 0)))
    print("다각형의 넓이:", double_area([(0, 0), (4, 0), (4, 3), (0, 3)]) / 2)
    print("볼록 껍질:", convex_hull([(0, 0), (4, 0), (4, 4), (0, 4), (2, 2), (1, 3)]))
    check()
