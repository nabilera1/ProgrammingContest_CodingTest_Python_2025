# 제목: 가성비 순으로 담기
# 귀띔: 무게당 값이 가장 큰 물건을 담느라 자리가 어중간하게 남는 경우를 만들어 보세요.
# 이 코드에는 틀리는 입력이 있습니다. 반례 찾기 화면에서 찾아보세요.
n, limit = map(int, input().split())
items = [tuple(map(int, input().split())) for _ in range(n)]
items.sort(key=lambda x: -x[1] / x[0])
total = 0
for weight, value in items:
    if weight <= limit:
        limit -= weight
        total += value
print(total)
