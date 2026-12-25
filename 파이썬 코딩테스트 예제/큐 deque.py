"""collections.deque 사용법

    appendleft / popleft                         append / pop
                 <--->  [ a | b | c | d ]  <--->
                        왼쪽           오른쪽

리스트의 pop(0)은 뒤의 값을 모두 한 칸씩 당기지만, deque는 양 끝에서 넣고 빼는 일이 모두 O(1)입니다.
공식 문서: https://docs.python.org/ko/3/library/collections.html#collections.deque
"""

from collections import deque

# 스택: 한쪽 끝만 쓴다
stack = deque()
for x in "ABC":
    stack.append(x)
print("스택:", stack.pop(), stack.pop(), stack.pop())       # 나중에 넣은 것부터

# 큐: 뒤에 넣고 앞에서 뺀다
queue = deque()
for x in "ABC":
    queue.append(x)
print("큐:", queue.popleft(), queue.popleft(), queue.popleft())     # 먼저 넣은 것부터

# 빈 곳에서 꺼내면 IndexError. 꺼내기 전에 확인한다
if not queue:
    print("큐가 비었습니다")

d = deque([3, 4, 5])
d.appendleft(2)
d.extend([6, 7])
d.extendleft([1, 0])                                # 하나씩 왼쪽에 넣으므로 순서가 뒤집힌다: 1을 넣고 0을 넣는다
print(d)

d.rotate(2)                                         # 오른쪽으로 두 칸 돌리기. 음수면 왼쪽으로
print("돌린 뒤:", *d)

recent = deque(maxlen=3)                            # 꽉 차면 반대쪽 끝이 저절로 밀려난다
for page in ("홈", "뉴스", "지도", "메일"):
    recent.append(page)
print("최근에 본 것 세 개:", *recent)
