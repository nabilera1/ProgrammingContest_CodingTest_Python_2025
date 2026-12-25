import sys
input = sys.stdin.readline

rows, cols = map(int, input().split())
land = [[ch == "#" for ch in input().strip()] for _ in range(rows)]
count = biggest = 0
for r in range(rows):
    for c in range(cols):
        if not land[r][c]:
            continue
        count += 1
        size = 0
        land[r][c] = False                  # 방문한 땅은 바다로 바꾼다
        stack = [(r, c)]
        while stack:
            y, x = stack.pop()
            size += 1
            for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= ny < rows and 0 <= nx < cols and land[ny][nx]:
                    land[ny][nx] = False    # 넣을 때 표시해야 두 번 들어가지 않는다
                    stack.append((ny, nx))
        biggest = max(biggest, size)
print(count, biggest)
