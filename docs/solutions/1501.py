a, b = map(int, input().split())
prime = bytearray([1]) * (b + 1)
prime[:2] = b"\0" * len(prime[:2])          # 0과 1은 소수가 아니다
p = 2
while p * p <= b:
    if prime[p]:
        prime[p * p::p] = bytes(len(range(p * p, b + 1, p)))    # p의 배수를 한꺼번에 지운다
    p += 1
found = [x for x in range(a, b + 1) if prime[x]]
print(len(found), sum(found))
