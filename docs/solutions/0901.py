n = int(input())
a = list(map(int, input().split()))
total = sum(a)

sums = {a[0]}                           # 0번 학생이 있는 팀이 만들 수 있는 실력 합
for x in a[1:]:
    sums |= {s + x for s in sums}       # x를 이 팀에 넣는 경우를 더한다
print(min(abs(total - 2 * s) for s in sums))
