r"""버블 정렬과 삽입 정렬

[생각]
버블 정렬은 이웃한 둘을 견주어 순서가 틀리면 바꾸는 일을 되풀이합니다. 한 바퀴 돌 때마다 가장 큰 값이 맨 뒤로 갑니다.
삽입 정렬은 카드를 한 장씩 집어 이미 정렬된 앞부분의 알맞은 자리에 끼웁니다. 거의 정렬된 자료에서는 O(N)에 가깝습니다.

[그림]
  bubble, one pass                 insertion, picking 2
  5 1 4 2   swap 5,1               1 4 5 | 2
  1 5 4 2   swap 5,4               1 4 _ 5      5 > 2, shift
  1 4 5 2   swap 5,2               1 _ 4 5      4 > 2, shift
  1 4 2 5   5 is done              1 2 4 5      1 < 2, put here

[시간]
평균, 최악 | O(N²)
거의 정렬된 경우의 삽입 정렬 | O(N)

[언제]
정렬의 원리를 배울 때 씁니다. 파이썬의 sort()도 짧은 조각은 삽입 정렬로 처리합니다. 실제 정렬에는 sort()를 쓰세요.

[주의]
버블 정렬에서 바꾸는 횟수는 "순서가 뒤집힌 쌍의 수"와 같습니다. 횟수만 필요하다면 정렬하지 말고 병합 정렬이나 펜윅 트리로 O(N log N)에 셉니다.
"""


def bubble_sort(a):
    """정렬된 새 리스트와 바꾼 횟수"""
    a, swaps = list(a), 0
    for end in range(len(a) - 1, 0, -1):
        moved = False
        for i in range(end):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swaps += 1
                moved = True
        if not moved:                           # 한 번도 바꾸지 않았으면 이미 정렬되었다
            break
    return a, swaps


def insertion_sort(a):
    a = list(a)
    for i in range(1, len(a)):
        card, j = a[i], i
        while j and a[j - 1] > card:            # 큰 값을 한 칸씩 뒤로 민다
            a[j] = a[j - 1]
            j -= 1
        a[j] = card
    return a


def check():
    from random import Random
    r = Random(21)
    for _ in range(300):
        a = [r.randrange(10) for _ in range(r.randint(0, 12))]
        done, swaps = bubble_sort(a)
        assert done == insertion_sort(a) == sorted(a)
        assert swaps == sum(a[i] > a[j] for j in range(len(a)) for i in range(j))


if __name__ == "__main__":
    print("버블 정렬:", *bubble_sort([5, 1, 4, 2]))
    print("삽입 정렬:", insertion_sort([5, 1, 4, 2]))
    check()
