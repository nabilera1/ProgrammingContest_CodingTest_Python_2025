r"""구간 고르기 (그리디)

[생각]
겹치지 않게 가장 많이 고르려면 "가장 일찍 끝나는 것"부터 고릅니다. 일찍 끝날수록 뒤에 남는 시간이 많기 때문입니다.
어떤 최선의 답이 있어도, 그 첫 구간을 가장 일찍 끝나는 구간으로 바꿀 수 있습니다. 개수는 그대로이고 겹치지도 않습니다. 그래서 이 선택은 손해가 없습니다.

[그림]
  time  0  1  2  3  4  5  6  7  8
  a     [====]                      take
  b        [==========]             overlaps a
  c                 [====]          take
  d              [=============]    overlaps c
  e                          [=]    take

[시간]
전체 | O(N log N). 정렬에 듭니다

[언제]
회의실 하나 배정, 가장 적은 화살로 풍선 터뜨리기, 카메라 놓기에 씁니다.

[주의]
"가장 짧은 것부터"나 "가장 일찍 시작하는 것부터"는 틀립니다. 반례를 직접 만들어 보세요. 구간마다 가치가 다르면 그리디가 아니라 동적 계획법입니다.
"""


def most_meetings(meetings):
    """겹치지 않게 고른 구간들. (시작, 끝)이고 끝과 다음 시작은 같아도 된다"""
    chosen, free_at = [], float("-inf")
    for start, end in sorted(meetings, key=lambda m: (m[1], m[0])):     # 끝나는 시각, 같으면 시작 시각
        if start >= free_at:
            chosen.append((start, end))
            free_at = end
    return chosen


def rooms_needed(meetings):
    """모두 열려면 필요한 방의 수: 동시에 열리는 회의의 최대 개수"""
    events = sorted([(s, 1) for s, e in meetings] + [(e, -1) for s, e in meetings])     # 같은 시각이면 끝(-1)이 먼저
    now = most = 0
    for _, change in events:
        now += change
        most = max(most, now)
    return most


def check():
    from random import Random
    r = Random(55)
    for _ in range(300):
        m = [(s, s + r.randint(1, 4)) for s in (r.randrange(8) for _ in range(r.randint(1, 7)))]
        best = 0
        for mask in range(1 << len(m)):
            pick = sorted(x for i, x in enumerate(m) if mask >> i & 1)
            if all(a[1] <= b[0] for a, b in zip(pick, pick[1:])):
                best = max(best, len(pick))
        assert len(most_meetings(m)) == best
        assert rooms_needed(m) == max(sum(s <= t < e for s, e in m) for t in range(12))


if __name__ == "__main__":
    m = [(0, 2), (1, 5), (4, 6), (3, 8), (7, 8)]
    print("고른 회의:", most_meetings(m))
    print("모두 열려면 방이", rooms_needed(m), "개")
    check()
