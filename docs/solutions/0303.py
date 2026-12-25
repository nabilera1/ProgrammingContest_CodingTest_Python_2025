def turn(grid):
    """시계 방향으로 돌린 뒤 돌을 떨어뜨린다"""
    columns = ["".join(row) for row in grid]        # 돌린 뒤의 열 = 돌리기 전의 행을 아래에서부터
    fallen = []
    for row in columns[::-1]:
        parts = row.split("#")                      # 받침대 사이마다 돌이 아래(뒤)로 몰린다
        fallen.append("#".join("." * p.count(".") + "O" * p.count("O") for p in parts))
    return tuple("".join(x) for x in zip(*fallen))  # 열들을 다시 행으로

r, c, k = map(int, input().split())
grid = tuple(input() for _ in range(r))
seen, history = {grid: 0}, [grid]
step = 0
while step < k:
    grid = turn(grid)
    step += 1
    if grid in seen:                                # 주기를 찾았다
        start = seen[grid]
        grid = history[start + (k - start) % (step - start)]
        break
    seen[grid] = step
    history.append(grid)
print("\n".join(grid))
