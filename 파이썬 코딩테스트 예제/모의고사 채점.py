"""찍는 규칙이 있는 세 사람 채점하기

문제 출처: 프로그래머스 '모의고사'  https://school.programmers.co.kr/learn/courses/30/lessons/42840
(문제 글은 위 주소에서 보세요. 아래는 풀이만 있습니다.)

핵심: 규칙의 길이로 나눈 나머지를 쓰면 정답이 몇 개든 규칙을 되풀이할 수 있다.

    문제 번호 i        0 1 2 3 4 5 6 7 ...
    i % 5             0 1 2 3 4 0 1 2 ...
"""

RULES = [
    [1, 2, 3, 4, 5],
    [2, 1, 2, 3, 2, 4, 2, 5],
    [3, 3, 1, 1, 2, 2, 4, 4, 5, 5],
]


def solution(answers):
    scores = [sum(a == rule[i % len(rule)] for i, a in enumerate(answers)) for rule in RULES]
    best = max(scores)
    return [person for person, s in enumerate(scores, 1) if s == best]      # 같은 점수면 모두


print(solution([1, 2, 3, 4, 5]), solution([1, 3, 2, 4, 2]))
assert solution([1, 2, 3, 4, 5]) == [1] and solution([1, 3, 2, 4, 2]) == [1, 2, 3]
