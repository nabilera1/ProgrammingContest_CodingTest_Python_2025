import sys
input = sys.stdin.readline

n, k = map(int, input().split())
seen = [0] * k                      # seen[r] = 지금까지 나온, 나머지가 r인 카드 수
answer = 0
for x in map(int, input().split()):
    r = x % k
    answer += seen[(k - r) % k]     # 앞에 나온 카드와만 짝지어 두 번 세지 않는다
    seen[r] += 1
print(answer)
