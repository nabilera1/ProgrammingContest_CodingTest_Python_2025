import sys
input = sys.stdin.readline

n, m = map(int, input().split())
after = [[] for _ in range(n + 1)]
need = [0] * (n + 1)                    # 아직 듣지 않은 선수 과목 수
for _ in range(m):
    a, b = map(int, input().split())
    after[a].append(b)
    need[b] += 1

now = [x for x in range(1, n + 1) if need[x] == 0]
terms = done = 0
while now:
    terms += 1
    done += len(now)
    nxt = []
    for a in now:                       # 이번 학기에 들을 수 있는 과목을 모두 듣는다
        for b in after[a]:
            need[b] -= 1
            if need[b] == 0:
                nxt.append(b)
    now = nxt
print(terms if done == n else -1)
