# 제목: 커지면 바로 고르기
# 귀띔: 처음에 아주 큰 기록이 나오면 어떻게 될까요?
# 이 코드에는 틀리는 입력이 있습니다. 반례 찾기 화면에서 찾아보세요.
n = int(input())
a = list(map(int, input().split()))
count, last = 0, 0
for x in a:
    if x > last:
        count += 1
        last = x
print(count)
