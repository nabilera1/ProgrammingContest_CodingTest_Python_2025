import sys
input = sys.stdin.readline

n, q = map(int, input().split())
tree = [0] * n + list(map(int, input().split()))    # 맨 아래 칸은 tree[n:]
for i in range(n - 1, 0, -1):
    tree[i] = max(tree[2 * i], tree[2 * i + 1])

total = 0
for _ in range(q):
    kind, a, b = map(int, input().split())
    if kind == 1:
        i = a - 1 + n
        tree[i] = b
        while i > 1:                                # 위로 올라가며 다시 계산
            i //= 2
            tree[i] = max(tree[2 * i], tree[2 * i + 1])
    else:
        left, right, best = a - 1 + n, b + n, 0     # [left, right) 구간
        while left < right:
            if left % 2:                            # 오른쪽 자식이면 혼자 쓰고 옆으로
                best = max(best, tree[left])
                left += 1
            if right % 2:
                right -= 1
                best = max(best, tree[right])
            left //= 2
            right //= 2
        total += best
print(total)
