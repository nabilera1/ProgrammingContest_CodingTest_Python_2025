import sys
input = sys.stdin.readline

n = int(input())
books = sorted((tuple(map(int, input().split())) for _ in range(n)), key=lambda x: x[1])
count, free = 0, 0                      # free: 체육관이 비는 시각
for start, end in books:
    if start >= free:
        count += 1
        free = end
print(count)
