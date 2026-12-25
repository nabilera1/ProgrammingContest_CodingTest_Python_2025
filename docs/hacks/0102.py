# 제목: 나머지 0을 잊은 짝꿍
# 귀띔: 카드가 K의 배수일 때 어떤 값을 더하는지 손으로 따라가 보세요.
# 이 코드에는 틀리는 입력이 있습니다. 반례 찾기 화면에서 찾아보세요.
n, k = map(int, input().split())
seen = [0] * (k + 1)
answer = 0
for x in map(int, input().split()):
    r = x % k
    answer += seen[k - r]
    seen[r] += 1
print(answer)
