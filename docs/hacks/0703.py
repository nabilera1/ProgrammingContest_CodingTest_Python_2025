# 제목: 큰 점수를 가장 빠른 날에
# 귀띔: 점수가 큰 과제를 꼭 1일에 해야 할까요? 마감이 넉넉하다면요?
# 이 코드에는 틀리는 입력이 있습니다. 반례 찾기 화면에서 찾아보세요.
n = int(input())
tasks = [tuple(map(int, input().split())) for _ in range(n)]
tasks.sort(key=lambda x: -x[1])
used = set()
total = 0
for deadline, point in tasks:
    for day in range(1, deadline + 1):
        if day not in used:
            used.add(day)
            total += point
            break
print(total)
