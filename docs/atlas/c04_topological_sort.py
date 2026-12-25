r"""위상 정렬과 가장 오래 걸리는 길

[생각]
먼저 해야 할 일이 모두 끝난 것부터 꺼냅니다. 남은 선행 작업의 수를 세어 두고, 하나가 끝날 때마다 뒤따르는 일의 수를 1씩 줄입니다.
꺼내는 순서대로 "가장 늦게 끝나는 선행 작업"을 넘겨주면 전체가 끝나는 가장 빠른 시각도 나옵니다.

[그림]
  wash(3) ---> cut(2) ---+
                         +--> cook(5) --> serve(1)
  boil water(4) ---------+

  finish time: wash 3, cut 5, boil 4, cook max(5,4)+5 = 10, serve 11

[시간]
전체 | O(점 + 선)

[언제]
선수 과목, 빌드 순서, 여러 사람이 동시에 일할 때의 최소 완료 시간에 씁니다.

[주의]
다 꺼냈는데 남은 일이 있다면 서로를 기다리는 고리가 있다는 뜻입니다. 꺼낸 개수를 꼭 확인하세요.
"""

from collections import deque


def schedule(cost, before):
    """cost[일] = 걸리는 시간, before = (먼저, 나중) 목록.
    (할 순서, 끝나는 시각)을 돌려준다. 고리가 있으면 None"""
    wait = {job: 0 for job in cost}             # 아직 끝나지 않은 선행 작업의 수
    after = {job: [] for job in cost}
    for a, b in before:
        after[a].append(b)
        wait[b] += 1
    start = {job: 0 for job in cost}            # 시작할 수 있는 가장 빠른 시각
    finish, order = {}, []
    q = deque(job for job in cost if wait[job] == 0)
    while q:
        a = q.popleft()
        order.append(a)
        finish[a] = start[a] + cost[a]
        for b in after[a]:
            start[b] = max(start[b], finish[a]) # 가장 늦게 끝나는 선행 작업을 기다린다
            wait[b] -= 1
            if wait[b] == 0:
                q.append(b)
    return (order, finish) if len(order) == len(cost) else None


def check():
    from random import Random
    r = Random(34)
    for _ in range(300):
        n = r.randint(1, 7)
        name = list(range(n))
        r.shuffle(name)
        edges = [(name[i], name[j]) for i in range(n) for j in range(i + 1, n) if r.random() < 0.35]
        cost = {i: r.randint(1, 9) for i in range(n)}
        order, finish = schedule(cost, edges)
        assert all(order.index(a) < order.index(b) for a, b in edges)

        def slow(j):
            return cost[j] + max((slow(a) for a, b in edges if b == j), default=0)
        assert all(finish[j] == slow(j) for j in cost)
        if edges:
            a, b = edges[0]
            assert schedule(cost, edges + [(b, a)]) is None


if __name__ == "__main__":
    cost = {"재료 씻기": 3, "물 끓이기": 4, "썰기": 2, "볶기": 5, "담기": 1}
    order, finish = schedule(cost, [("재료 씻기", "썰기"), ("썰기", "볶기"), ("물 끓이기", "볶기"), ("볶기", "담기")])
    print("순서:", " > ".join(order))
    print("끝나는 시각:", finish)
    print("서로 기다리면:", schedule({"A": 1, "B": 1}, [("A", "B"), ("B", "A")]))
    check()
