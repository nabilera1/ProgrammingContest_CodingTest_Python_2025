import sys
input = sys.stdin.readline

rows, cols = map(int, input().split())
grid = [input().strip() for _ in range(rows)]
seen = [[[False, False] for _ in range(cols)] for _ in range(rows)]

def shortest():
    seen[0][0][0] = True
    now, length = [(0, 0, 0)], 1            # (행, 열, 벽을 부순 횟수)
    while now:
        nxt = []
        for r, c, broke in now:
            if r == rows - 1 and c == cols - 1:
                return length
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < rows and 0 <= nc < cols:
                    b = broke + (grid[nr][nc] == "#")
                    if b <= 1 and not seen[nr][nc][b]:
                        seen[nr][nc][b] = True
                        nxt.append((nr, nc, b))
        now, length = nxt, length + 1       # 거리가 같은 칸끼리 한 묶음씩 처리
    return -1

print(shortest())
