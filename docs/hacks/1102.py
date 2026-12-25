# 제목: 바깥은 0점
# 귀띔: 칸에 음수가 있으면 바깥에서 들어온 것이 더 좋아 보일 수 있습니다.
# 이 코드에는 틀리는 입력이 있습니다. 반례 찾기 화면에서 찾아보세요.
rows, cols = map(int, input().split())
best = [[0] * (cols + 1) for _ in range(rows + 1)]
for r in range(1, rows + 1):
    row = list(map(int, input().split()))
    for c in range(1, cols + 1):
        best[r][c] = max(best[r - 1][c], best[r][c - 1]) + row[c - 1]
print(best[rows][cols])
