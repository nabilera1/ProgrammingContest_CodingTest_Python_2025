r"""0-1 너비 우선 탐색

[생각]
비용이 0 아니면 1뿐이라면 힙이 필요 없습니다. 비용 0으로 갈 수 있는 곳은 덱의 앞에, 1로 갈 수 있는 곳은 뒤에 넣습니다.
그러면 덱 안의 거리가 항상 작은 것부터 늘어서 있습니다.

[그림]
  S # .        break walls: cost 1
  . # .        open cell  : cost 0
  # # G
                 front                  back
  deque :   [ cost d , cost d , ... , cost d+1 ]

[시간]
전체 | O(점 + 선)

[언제]
벽을 부수는 횟수를 가장 적게, 방향을 바꾸는 횟수를 가장 적게 하는 길을 찾을 때 씁니다.

[주의]
일반 BFS처럼 "넣을 때 방문 표시"를 하면 안 됩니다. 나중에 더 싼 길이 나올 수 있으므로 거리가 줄어드는지 확인해야 합니다.
"""

from collections import deque


def fewest_walls(grid):
    """왼쪽 위에서 오른쪽 아래까지 부숴야 하는 벽(#)의 최소 개수"""
    h, w = len(grid), len(grid[0])
    dist = [[float("inf")] * w for _ in range(h)]
    dist[0][0] = 0
    q = deque([(0, 0)])
    while q:
        r, c = q.popleft()
        for y, x in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if 0 <= y < h and 0 <= x < w:
                cost = grid[y][x] == "#"        # True는 1, False는 0으로 계산된다
                if dist[r][c] + cost < dist[y][x]:
                    dist[y][x] = dist[r][c] + cost
                    if cost:
                        q.append((y, x))        # 한 칸 더 먼 곳은 뒤로
                    else:
                        q.appendleft((y, x))    # 같은 거리는 앞으로
    return dist[-1][-1]


def check():
    from heapq import heappop, heappush
    from random import Random
    rnd = Random(36)
    for _ in range(300):
        h, w = rnd.randint(1, 6), rnd.randint(1, 6)
        g = ["".join(rnd.choice("#..#") for _ in range(w)) for _ in range(h)]
        done, heap = {}, [(0, 0, 0)]            # 다익스트라와 견준다
        while heap:
            d, r, c = heappop(heap)
            if (r, c) in done:
                continue
            done[r, c] = d
            for y, x in ((r-1, c), (r+1, c), (r, c-1), (r, c+1)):
                if 0 <= y < h and 0 <= x < w:
                    heappush(heap, (d + (g[y][x] == "#"), y, x))
        assert fewest_walls(g) == done[h - 1, w - 1]


if __name__ == "__main__":
    print("부술 벽:", fewest_walls([".#.", ".#.", "##."]))
    print("길이 열려 있으면:", fewest_walls(["..#", "#..", "##."]))
    check()
