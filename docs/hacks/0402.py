# 제목: 한 번만 줄이기
# 귀띔: 시작 날짜를 당기는 부분을 자세히 보세요. 한 번 당긴 뒤에도 합이 아직 S 이상이면 어떻게 될까요?
# 이 코드에는 틀리는 입력이 있습니다. 반례 찾기 화면에서 찾아보세요.
n, s = map(int, input().split())
a = list(map(int, input().split()))
best, total, start = n + 1, 0, 0
for end in range(n):
    total += a[end]
    if total >= s:
        best = min(best, end - start + 1)
        total -= a[start]
        start += 1
print(best if best <= n else 0)
