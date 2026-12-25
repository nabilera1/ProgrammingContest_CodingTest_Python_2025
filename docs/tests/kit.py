"""문제별 테스트 파일이 함께 쓰는 도구.

각 파일에는 small(r): 작은 무작위 입력 하나, cases(): (부분문제 번호, 입력), brute(t): 느리지만 확실한 답이 있다.
같은 씨앗(seed)을 쓰므로 어디에서 실행해도 같은 입력이 나온다.
"""

from random import Random


def J(rows):
    """여러 줄을 입력 글로 만든다. 리스트는 공백으로 잇는다"""
    return "\n".join(" ".join(map(str, x)) if isinstance(x, (list, tuple)) else str(x) for x in rows)
