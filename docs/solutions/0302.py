n, r, c = map(int, input().split())
k = min(r, c, n + 1 - r, n + 1 - c) - 1     # 바깥에서 몇 번째 테두리인지 (0부터)
m = n - 2 * k                               # 이 테두리의 한 변 길이
base = n * n - m * m                        # 바깥 테두리들에 있는 좌석 수
r, c = r - k, c - k                         # 테두리 안에서의 위치 (1~m)

if r == 1:
    answer = base + c
elif c == m:
    answer = base + (m - 1) + r
elif r == m:
    answer = base + 2 * (m - 1) + (m - c + 1)
else:
    answer = base + 3 * (m - 1) + (m - r + 1)
print(answer)
