a, b = input().strip(), input().strip()
before = list(range(len(b) + 1))            # A의 앞 0글자를 B의 앞 j글자로 바꾸는 횟수
for i, x in enumerate(a, 1):
    now = [i]
    for j, y in enumerate(b, 1):
        if x == y:
            now.append(before[j - 1])
        else:
            now.append(1 + min(before[j], now[-1], before[j - 1]))   # 지우기, 넣기, 바꾸기
    before = now
print(before[-1])
