r"""병합 정렬

[생각]
반으로 나누어 각각 정렬한 뒤, 두 줄의 맨 앞을 견주며 작은 것부터 꺼내 합칩니다. 어떤 자료든 O(N log N)입니다.
합칠 때 오른쪽 값이 먼저 나오면, 왼쪽에 남아 있는 모든 값과 순서가 뒤집혀 있었다는 뜻입니다. 그래서 뒤집힌 쌍도 함께 셀 수 있습니다.

[그림]
        [5 2 4 1]
        /       \
     [5 2]     [4 1]          split
      |          |
     [2 5]     [1 4]          sort each half
        \       /
        [1 2 4 5]             merge: 1 | 2 | 4 | 5

[시간]
항상 | O(N log N)
메모리 | O(N)

[언제]
안정 정렬이 필요할 때, 뒤집힌 쌍을 셀 때, 메모리에 다 올라가지 않는 큰 파일을 나누어 정렬할 때 씁니다.

[주의]
같은 값이면 왼쪽을 먼저 꺼내야(<=) 안정 정렬이 되고, 뒤집힌 쌍도 정확히 셉니다.
"""


def merge_sort(a):
    """정렬된 새 리스트와 뒤집힌 쌍의 수"""
    if len(a) <= 1:
        return list(a), 0
    mid = len(a) // 2
    left, x = merge_sort(a[:mid])
    right, y = merge_sort(a[mid:])
    out, i, j, crossed = [], 0, 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:                 # 같으면 왼쪽 먼저: 안정 정렬
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
            crossed += len(left) - i            # 왼쪽에 남은 모두가 이 값보다 크다
    out += left[i:] + right[j:]                 # 남은 것은 이미 정렬되어 있다
    return out, x + y + crossed


def check():
    from random import Random
    r = Random(22)
    for _ in range(400):
        a = [r.randrange(10) for _ in range(r.randint(0, 14))]
        assert merge_sort(a) == (sorted(a), sum(a[i] > a[j] for j in range(len(a)) for i in range(j)))


if __name__ == "__main__":
    print(merge_sort([5, 2, 4, 1]))
    check()
