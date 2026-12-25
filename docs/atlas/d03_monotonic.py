r"""단조 스택과 단조 덱

[생각]
앞으로 답이 될 수 없는 값은 바로 버립니다. 더 큰 값이 뒤에 나타나면 앞의 작은 값은 쓸모가 없어집니다.
"오른쪽에서 처음 만나는 더 큰 값"은 스택으로, "창 안의 최댓값"은 덱으로 풉니다. 각 값은 한 번 들어가고 한 번 나옵니다.

[그림]
  next greater          4  2  3  7
  stack (waiting) :    [4] [4 2]  -- 3 comes: 2 gets answer 3
                       [4 3]      -- 7 comes: 3 and 4 get answer 7
  answer                7  3  7  -

[시간]
전체 | O(N)

[언제]
주가가 떨어지지 않은 기간, 히스토그램에서 가장 큰 직사각형, 최근 K개의 최댓값에 씁니다.

[주의]
값이 아니라 위치를 담으세요. 거리를 재거나 창 밖으로 나갔는지 확인할 때 위치가 필요합니다.
"""

from collections import deque


def next_greater(a):
    """각 값의 오른쪽에서 처음 나오는 더 큰 값. 없으면 None"""
    answer, waiting = [None] * len(a), []       # waiting: 아직 답을 못 찾은 위치
    for i, x in enumerate(a):
        while waiting and a[waiting[-1]] < x:   # x가 바로 그 답이다
            answer[waiting.pop()] = x
        waiting.append(i)
    return answer


def window_max(a, k):
    """이어진 k개마다의 최댓값"""
    q, out = deque(), []                        # q의 값은 앞에서부터 큰 순서
    for i, x in enumerate(a):
        while q and a[q[-1]] <= x:              # x보다 앞에 있고 작으면 다시는 최댓값이 못 된다
            q.pop()
        q.append(i)
        if q[0] <= i - k:                       # 맨 앞이 창 밖으로 나갔다
            q.popleft()
        if i >= k - 1:
            out.append(a[q[0]])
    return out


def largest_rectangle(h):
    """히스토그램 안의 가장 큰 직사각형"""
    best, stack = 0, []                         # (시작 위치, 높이). 높이가 점점 커진다
    for i, x in enumerate(list(h) + [0]):       # 끝에 0을 넣어 남은 것을 모두 정리한다
        start = i
        while stack and stack[-1][1] >= x:
            start, height = stack.pop()
            best = max(best, height * (i - start))
        stack.append((start, x))                # x 높이로는 start까지 왼쪽으로 뻗을 수 있다
    return best


def check():
    from random import Random
    r = Random(53)
    for _ in range(400):
        n = r.randint(1, 10)
        a, k = [r.randrange(8) for _ in range(n)], r.randint(1, n)
        assert next_greater(a) == [next((y for y in a[i:] if y > x), None) for i, x in enumerate(a)]
        assert window_max(a, k) == [max(a[i:i + k]) for i in range(n - k + 1)]
        assert largest_rectangle(a) == max(min(a[i:j]) * (j - i) for i in range(n) for j in range(i + 1, n + 1))


if __name__ == "__main__":
    print("다음 큰 값:", next_greater([4, 2, 3, 7]))
    print("3개씩의 최댓값:", window_max([1, 5, 2, 4, 3, 6], 3))
    print("가장 큰 직사각형:", largest_rectangle([2, 1, 5, 6, 2, 3]))
    check()
