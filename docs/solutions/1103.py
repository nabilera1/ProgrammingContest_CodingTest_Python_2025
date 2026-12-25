import sys
input = sys.stdin.readline

input()
rest, one, two = 0, -10**9, -10**9      # 오늘까지 이어서 일한 날이 0, 1, 2일일 때의 최댓값
for p in map(int, input().split()):
    rest, one, two = max(rest, one, two), rest + p, one + p
print(max(rest, one, two))
