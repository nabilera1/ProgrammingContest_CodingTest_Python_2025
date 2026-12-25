r"""이진 힙

[생각]
부모가 두 자식보다 크지 않다는 규칙만 지키는 트리입니다. 그러면 맨 위가 항상 가장 작습니다.
빈틈없이 왼쪽부터 채우므로 화살표 없이 리스트 하나로 충분합니다. i번 칸의 자식은 2i+1, 2i+2번이고 부모는 (i-1)//2번입니다.

[그림]
          2                index  0 1 2 3 4 5
        /   \              list  [2,5,3,9,6,8]
       5     3
      / \   /              children of i : 2i+1, 2i+2
     9   6 8               parent of i   : (i-1)//2

[시간]
넣기, 가장 작은 것 꺼내기 | O(log N)
가장 작은 것 보기 | O(1)
리스트를 힙으로 바꾸기 | O(N)

[언제]
"그때그때 가장 작은 것"이 필요할 때입니다. 다익스트라, 작업 순서 정하기, K번째 수에 씁니다. 실제로는 heapq를 쓰세요.

[주의]
힙은 정렬된 리스트가 아닙니다. 맨 앞만 가장 작다고 보장됩니다.
"""


class MinHeap:
    def __init__(self, values=()):
        self.a = list(values)
        for i in range(len(self.a) // 2 - 1, -1, -1):   # 자식이 있는 칸만 뒤에서부터 정리: O(N)
            self._down(i)

    def push(self, x):
        self.a.append(x)
        i = len(self.a) - 1
        while i and self.a[(i - 1) // 2] > self.a[i]:   # 부모보다 작은 동안 위로
            p = (i - 1) // 2
            self.a[i], self.a[p] = self.a[p], self.a[i]
            i = p

    def pop(self):
        top, last = self.a[0], self.a.pop()
        if self.a:
            self.a[0] = last                            # 맨 끝을 맨 위로 옮기고
            self._down(0)                               # 제자리까지 내려보낸다
        return top

    def _down(self, i):
        n = len(self.a)
        while True:
            small = i
            for child in (2 * i + 1, 2 * i + 2):
                if child < n and self.a[child] < self.a[small]:
                    small = child
            if small == i:
                return
            self.a[i], self.a[small] = self.a[small], self.a[i]
            i = small


def check():
    from random import Random
    r = Random(5)
    for n in range(60):
        a = [r.randrange(30) for _ in range(n)]
        one, two = MinHeap(a), MinHeap()
        for x in a:
            two.push(x)
        assert [one.pop() for _ in a] == [two.pop() for _ in a] == sorted(a)


if __name__ == "__main__":
    h = MinHeap([9, 5, 8, 2, 6, 3])
    print("힙이 된 리스트:", h.a)
    h.push(1)
    print("1을 넣은 뒤:", h.a)
    print("차례로 꺼내기:", [h.pop() for _ in range(7)])
    check()
