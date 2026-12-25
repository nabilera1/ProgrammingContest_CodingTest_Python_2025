from bisect import bisect_left

input()
tails = []                              # tails[k] = 길이가 k+1일 때 가능한 가장 작은 마지막 값
for x in map(int, input().split()):
    i = bisect_left(tails, x)
    if i == len(tails):
        tails.append(x)                 # 지금까지의 어떤 것보다 길게 이을 수 있다
    else:
        tails[i] = x                    # 같은 길이에서 마지막 값을 더 작게 바꾼다
print(len(tails))
