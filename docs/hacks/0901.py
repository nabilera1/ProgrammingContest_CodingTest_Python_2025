# 제목: 약한 팀에 한 명씩
# 귀띔: 큰 수 두 개와 작은 수 여러 개가 정확히 나누어떨어지는 경우를 찾아보세요.
# 이 코드에는 틀리는 입력이 있습니다. 반례 찾기 화면에서 찾아보세요.
n = int(input())
a = sorted(map(int, input().split()), reverse=True)
x = y = 0
for s in a:
    if x <= y:
        x += s
    else:
        y += s
print(abs(x - y))
