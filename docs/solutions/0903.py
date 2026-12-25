n = int(input())
board = [input() for _ in range(n)]
cols, plus, minus = set(), set(), set()

def place(r):
    """r행부터 끝까지 놓는 방법의 수"""
    if r == n:
        return 1
    ways = 0
    for c in range(n):
        if board[r][c] == "#" or c in cols or r + c in plus or r - c in minus:
            continue
        cols.add(c); plus.add(r + c); minus.add(r - c)
        ways += place(r + 1)
        cols.remove(c); plus.remove(r + c); minus.remove(r - c)
    return ways

print(place(0))
