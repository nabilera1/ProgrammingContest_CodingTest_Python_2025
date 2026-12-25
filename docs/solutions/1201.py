import sys
input = sys.stdin.readline

n, limit = map(int, input().split())
best = [0] * (limit + 1)                # best[w] = 용량이 w일 때의 최댓값
for _ in range(n):
    weight, value = map(int, input().split())
    if weight <= limit:
        # w >= weight 이면 (넣지 않기, 넣기) 가운데 큰 쪽. best[:-weight]는 넣기 전 용량
        best[weight:] = [max(a, b + value) for a, b in zip(best[weight:], best[:-weight])]
print(best[limit])
