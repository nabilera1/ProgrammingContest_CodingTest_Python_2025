r"""해시 테이블

[생각]
키를 수로 바꾸고(해시) 칸 수로 나눈 나머지를 자리 번호로 씁니다. 찾을 때도 같은 계산을 하면 바로 그 칸으로 갑니다.
서로 다른 키가 같은 칸에 오면(충돌) 그 칸에 줄을 세웁니다. 줄이 길어지지 않게, 칸에 비해 키가 많아지면 칸을 늘립니다.

[그림]
  key --hash--> number --% 8--> slot
  slot 0: -
  slot 1: (kim, 85) -> (lee, 92)     collision: same slot
  slot 2: -
  slot 3: (park, 78)

[시간]
넣기, 찾기, 빼기 | 평균 O(1), 모두 한 칸에 몰리면 O(N)

[언제]
파이썬의 dict와 set이 바로 이 구조입니다. "있는가?", "몇 번 나왔는가?"를 빠르게 알고 싶을 때 씁니다.

[주의]
키는 바뀌지 않는 값이어야 합니다. 리스트는 키로 쓸 수 없고 튜플은 쓸 수 있습니다. 안의 값이 바뀌면 해시도 바뀌어 다시 찾을 수 없기 때문입니다.
"""


class HashTable:
    def __init__(self):
        self.slots = [[] for _ in range(8)]
        self.size = 0

    def _slot(self, key):
        return self.slots[hash(key) % len(self.slots)]

    def set(self, key, value):
        slot = self._slot(key)
        for pair in slot:
            if pair[0] == key:                  # 이미 있는 키면 값만 바꾼다
                pair[1] = value
                return
        slot.append([key, value])
        self.size += 1
        if self.size > len(self.slots) * 0.75:  # 너무 붐비면 칸을 두 배로
            self._grow()

    def _grow(self):
        old = [pair for slot in self.slots for pair in slot]
        self.slots = [[] for _ in range(len(self.slots) * 2)]
        for key, value in old:                  # 칸 수가 바뀌면 자리도 모두 다시 계산한다
            self._slot(key).append([key, value])

    def get(self, key, default=None):
        for k, v in self._slot(key):
            if k == key:
                return v
        return default

    def remove(self, key):
        slot = self._slot(key)
        for i, pair in enumerate(slot):
            if pair[0] == key:
                slot.pop(i)
                self.size -= 1
                return True
        return False


def check():
    from random import Random
    r = Random(4)
    mine, real = HashTable(), {}
    for _ in range(20000):
        k, v = r.randrange(500), r.random()
        if r.random() < 0.7:
            mine.set(k, v)
            real[k] = v
        else:
            assert mine.remove(k) == (real.pop(k, None) is not None)
        q = r.randrange(500)
        assert mine.get(q) == real.get(q) and mine.size == len(real)


if __name__ == "__main__":
    t = HashTable()
    for i in (1, 9, 3, 17, 4):                  # 1, 9, 17은 8로 나눈 나머지가 모두 1
        t.set(i, i * i)
    for number, slot in enumerate(t.slots):
        print(f"{number}번 칸:", slot)
    print("17의 값:", t.get(17), " 없는 키:", t.get(100))
    check()
