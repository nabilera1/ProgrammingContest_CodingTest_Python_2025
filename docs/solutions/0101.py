import sys
input = sys.stdin.readline

n = int(input())
a = list(map(int, input().split()))
total = sum(a)                      # 반복문 밖에서 한 번만!
above = sum(x * n > total for x in a)
print(max(a), min(a), above)
