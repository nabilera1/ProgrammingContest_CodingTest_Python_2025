r"""표와 구간의 동적 계획법

[생각]
작은 칸의 답으로 큰 칸의 답을 만듭니다. 가장 큰 정사각형은 "이 칸이 오른쪽 아래 모서리인 정사각형"을 저장합니다. 위, 왼쪽, 대각선 가운데 가장 작은 것이 한계가 됩니다.
구간 문제는 짧은 구간부터 풀고, 마지막으로 나누는 자리를 모두 시도합니다.

[그림]
  largest square             interval: [i ........ j]
  1 1 1     1 1 1            last split at k
  1 1 1 ->  1 2 2             [i .. k][k .. j]  + cost(i, k, j)
  0 1 1     0 1 2             try every k, shortest intervals first

[시간]
정사각형 | O(가로 × 세로)
구간 | O(N³)

[언제]
격자에서 가장 큰 빈 땅, 파일 합치기, 행렬 곱하는 순서 정하기에 씁니다.

[주의]
구간 문제는 채우는 순서가 핵심입니다. 길이가 짧은 것부터 채워야 필요한 답이 이미 있습니다.
"""


def largest_square(grid):
    """1로만 된 가장 큰 정사각형의 한 변"""
    best = 0
    above = [0] * (len(grid[0]) + 1)
    for row in grid:
        now = [0]
        for c, cell in enumerate(row, 1):
            now.append(1 + min(above[c], now[c - 1], above[c - 1]) if cell else 0)
        best = max(best, *now)
        above = now                             # 바로 윗줄만 있으면 된다
    return best


def matrix_chain(sizes):
    """크기가 sizes[i] × sizes[i+1]인 행렬들을 모두 곱하는 최소 곱셈 횟수"""
    n = len(sizes) - 1
    dp = [[0] * (n + 1) for _ in range(n + 1)]              # dp[i][j]: i번부터 j번 앞까지
    for length in range(2, n + 1):                          # 짧은 구간부터
        for i in range(n - length + 1):
            j = i + length
            dp[i][j] = min(dp[i][k] + dp[k][j] + sizes[i] * sizes[k] * sizes[j] for k in range(i + 1, j))
    return dp[0][n]


def check():
    from random import Random
    r = Random(63)
    for _ in range(300):
        h, w = r.randint(1, 5), r.randint(1, 5)
        g = [[int(r.random() < 0.75) for _ in range(w)] for _ in range(h)]
        best = max([0] + [s for s in range(1, min(h, w) + 1) for y in range(h - s + 1) for x in range(w - s + 1)
                          if all(g[y + a][x + b] for a in range(s) for b in range(s))])
        assert largest_square(g) == best
        sizes = tuple(r.randint(1, 9) for _ in range(r.randint(2, 7)))

        def slow(t):                            # 이웃한 두 행렬을 고르는 모든 순서
            return min((t[i - 1] * t[i] * t[i + 1] + slow(t[:i] + t[i + 1:]) for i in range(1, len(t) - 1)), default=0)
        assert matrix_chain(sizes) == slow(sizes)


if __name__ == "__main__":
    print("가장 큰 정사각형의 한 변:", largest_square([[1, 1, 1, 0], [1, 1, 1, 1], [0, 1, 1, 1], [1, 1, 1, 1]]))
    print("행렬 곱 최소 횟수:", matrix_chain([10, 30, 5, 60]), " (다른 순서로는 27000)")
    check()
