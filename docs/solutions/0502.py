import sys
input = sys.stdin.readline

n = int(input())
temp = list(map(int, input().split()))
wait = [0] * n
stack = []                                  # 아직 더 따뜻한 날을 못 만난 날의 번호
for day, t in enumerate(temp):
    while stack and temp[stack[-1]] < t:
        before = stack.pop()
        wait[before] = day - before
    stack.append(day)
print(*wait)
