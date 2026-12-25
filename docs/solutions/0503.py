import sys
from collections import deque
input = sys.stdin.readline

n, k = map(int, input().split())
price = list(map(int, input().split()))
window = deque()                            # 날짜. 가격은 앞에서 뒤로 갈수록 커진다
total = 0
for day, p in enumerate(price):
    while window and price[window[-1]] >= p:
        window.pop()
    window.append(day)
    if window[0] <= day - k:                # 너무 오래된 날
        window.popleft()
    total += price[window[0]]
print(total)
