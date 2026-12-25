r"""격자 최단 거리 (너비 우선 탐색)

[생각]
출발점에서 물결이 퍼지듯, 거리가 1인 칸을 모두 본 다음 2인 칸을 봅니다. 그래서 어떤 칸에 처음 닿은 순간의 거리가 가장 짧습니다.
어디에서 왔는지도 적어 두면 도착점에서 거꾸로 따라가 실제 길을 알 수 있습니다.

[그림]
  S . . #        0 1 2 #
  # # . .        # # 3 4
  . . . #        6 5 4 #
  . # . G        7 # 5 6      distance from S

[시간]
한 번 탐색 | O(칸의 수)

[언제]
한 걸음의 비용이 모두 같을 때의 가장 짧은 길입니다. 출발점이 여러 개면 처음부터 모두 큐에 넣습니다.

[주의]
방문 표시는 큐에 넣을 때 합니다. 꺼낼 때 하면 같은 칸이 여러 번 들어가 느려집니다.
"""

from collections import deque


def shortest_path(grid):
    """S에서 G까지 지나는 칸의 목록. 길이 없으면 None"""
    cells = {(r, c): ch for r, row in enumerate(grid) for c, ch in enumerate(row)}
    start = next(p for p, ch in cells.items() if ch == "S")
    came = {start: None}                        # 방문 표시와 "어디에서 왔는지"를 함께 적는다
    q = deque([start])
    while q:
        r, c = here = q.popleft()
        if cells[here] == "G":
            path = []
            while here:                         # 도착점에서 거꾸로 따라간다
                path.append(here)
                here = came[here]
            return path[::-1]
        for there in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if cells.get(there, "#") != "#" and there not in came:
                came[there] = here
                q.append(there)
    return None


def check():
    from random import Random
    rnd = Random(31)
    for _ in range(300):
        h, w = rnd.randint(1, 5), rnd.randint(2, 5)
        g = [["#" if rnd.random() < 0.3 else "." for _ in range(w)] for _ in range(h)]
        a, b = rnd.sample([(r, c) for r in range(h) for c in range(w)], 2)
        g[a[0]][a[1]], g[b[0]][b[1]] = "S", "G"
        dist = {(r, c): 99 for r in range(h) for c in range(w) if g[r][c] != "#"}
        dist[a] = 0
        for _ in range(h * w):                  # 느린 방법: 더 줄어들지 않을 때까지 되풀이
            for (r, c) in dist:
                dist[r, c] = min([dist[r, c]] + [dist.get(p, 99) + 1 for p in ((r+1, c), (r-1, c), (r, c+1), (r, c-1))])
        path = shortest_path(["".join(x) for x in g])
        assert (path is None) == (dist[b] >= 99)
        if path:
            assert len(path) - 1 == dist[b] and path[0] == a and path[-1] == b
            assert all(abs(x[0] - y[0]) + abs(x[1] - y[1]) == 1 for x, y in zip(path, path[1:]))


if __name__ == "__main__":
    board = ["S..#", "##..", "...#", ".#.G"]
    path = shortest_path(board)
    print("움직인 횟수:", len(path) - 1)
    for r, row in enumerate(board):
        print(" ".join("o" if (r, c) in path and ch == "." else ch for c, ch in enumerate(row)))
    check()
