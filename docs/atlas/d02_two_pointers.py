r"""투 포인터와 미끄러지는 창

[생각]
구간의 오른쪽 끝을 하나씩 늘리다가, 조건을 넘으면 왼쪽 끝을 당깁니다. 두 끝이 모두 앞으로만 가므로 전체가 O(N)입니다.
정렬된 배열에서는 양 끝에서 시작해 합이 작으면 왼쪽을, 크면 오른쪽을 움직입니다.

[그림]
  sum == 9 ?   2  3  4  2  7
              [-------]            sum 9  found
                 [-------]         sum 9  found
                       [----]      sum 9  found

  pair in a sorted array:  1  3  4  6  9     target 10
                           L           R     1 + 9 = 10

[시간]
전체 | O(N). 정렬이 필요하면 O(N log N)

[언제]
이어진 구간의 합, 서로 다른 글자로 된 가장 긴 구간, 두 수의 합에 씁니다.

[주의]
구간 합에 쓰려면 값이 모두 양수여야 합니다. 그래야 "늘리면 커지고 줄이면 작아진다"가 지켜집니다. 음수가 있으면 누적합과 딕셔너리를 쓰세요.
"""


def count_sum(a, target):
    """합이 target인 이어진 구간의 수. a의 값은 모두 양수"""
    left = total = count = 0
    for right, x in enumerate(a):
        total += x
        while total > target:                   # 넘치면 왼쪽을 뺀다
            total -= a[left]
            left += 1
        count += total == target and left <= right
    return count


def longest_distinct(text):
    """같은 글자가 없는 가장 긴 구간의 길이"""
    last, left, best = {}, 0, 0
    for right, ch in enumerate(text):
        if last.get(ch, -1) >= left:            # 창 안에 같은 글자가 있으면
            left = last[ch] + 1                 # 그 글자 다음으로 왼쪽 끝을 옮긴다
        last[ch] = right
        best = max(best, right - left + 1)
    return best


def find_pair(a, target):
    """정렬된 a에서 합이 target인 두 수. 없으면 None"""
    i, j = 0, len(a) - 1
    while i < j:
        s = a[i] + a[j]
        if s == target:
            return a[i], a[j]
        if s < target:
            i += 1                              # 모자라면 더 큰 수로
        else:
            j -= 1
    return None


def check():
    from random import Random
    r = Random(52)
    for _ in range(400):
        a = [r.randint(1, 5) for _ in range(r.randint(1, 9))]
        n, t = len(a), r.randint(1, 12)
        assert count_sum(a, t) == sum(sum(a[i:j]) == t for i in range(n) for j in range(i + 1, n + 1))
        s = "".join(r.choice("abcd") for _ in range(n))
        assert longest_distinct(s) == max(j - i for i in range(n) for j in range(i + 1, n + 1) if len(set(s[i:j])) == j - i)
        a.sort()
        got = find_pair(a, t)
        assert (got is not None) == any(a[i] + a[j] == t for i in range(n) for j in range(i))
        assert got is None or sum(got) == t


if __name__ == "__main__":
    print("합이 9인 구간:", count_sum([2, 3, 4, 2, 7], 9))
    print("abcabdb에서 가장 긴 길이:", longest_distinct("abcabdb"))
    print("합이 10인 두 수:", find_pair([1, 3, 4, 6, 9], 10))
    check()
