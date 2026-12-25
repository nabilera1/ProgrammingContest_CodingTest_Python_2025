## 시작할 때 쓰는 틀

```python
import sys
input = sys.stdin.readline

def main():
    pass                        # n = int(input()) ...

main()
```

코드를 `main()` 안에 넣으면 변수가 지역 변수가 되어 CPython에서 조금 더 빠릅니다.

## 입력 모양별로 읽기

| 입력 | 코드 |
| --- | --- |
| 수 하나 | `n = int(input())` |
| 한 줄에 여러 수 | `a, b = map(int, input().split())` |
| 한 줄에 수 N개 | `a = list(map(int, input().split()))` |
| N줄의 격자 | `grid = [input().strip() for _ in range(n)]` |
| 붙어 있는 숫자 `10110` | `row = list(map(int, input().strip()))` |
| 이름과 수가 섞인 줄 | `name, x = input().split(); x = int(x)` |
| 끝까지 모두 | `data = sys.stdin.read().split()` |

## CPython과 PyPy

같은 파이썬 코드라도 PyPy로 실행하면 반복문이 많은 코드는 몇 배에서 수십 배 빨라집니다. KOI는 PyPy3를 씁니다.

| | CPython | PyPy |
| --- | --- | --- |
| 잘하는 일 | 문자열, 정렬, 표준 라이브러리 | 단순한 반복문, 정수 계산 |
| 조심할 일 | 수천만 번 반복 | 깊은 재귀, 메모리 |

2026년 KOI 2차 대회의 PyPy는 **파이썬 3.9** 문법입니다. 최근에 배운 문법이 되지 않을 수 있습니다.

| 3.9에서 되는 것 | 3.10 이후라서 안 되는 것 |
| --- | --- |
| `math.lcm`, `math.comb`, `math.isqrt` | `match` 문 |
| `pow(a, -1, m)` | `bisect_left(a, x, key=…)` |
| `functools.cache` | `itertools.pairwise`, `itertools.batched` |
| 바다코끼리 연산자 `:=` | `수.bit_count()` |

## 결과를 보고 원인 짐작하기

| 결과 | 가장 흔한 원인 |
| --- | --- |
| 시간 초과 | 리스트의 `in`, `pop(0)`, 반복문 안의 `sum`, `input()`을 10만 번 부르기 |
| 틀렸습니다 | 가장자리 값(N=1, 0, 최댓값), 같은 값의 처리, 출력 모양 |
| 실행 오류(IndexError) | 격자의 범위를 확인하지 않음, 0부터인지 1부터인지 헷갈림 |
| 실행 오류(RecursionError) | 깊은 재귀. 스택으로 바꾸기 |
| 메모리 초과 | 2차원 리스트가 너무 큼. 앞 행만 남기거나 `bytearray` 쓰기 |

## 제출하기 전에 10초

- 예제를 **모두** 넣어 보았나요?
- N이 가장 작을 때와 가장 클 때를 생각했나요?
- 시험하려고 넣은 `print`를 지웠나요?
- `input()` 안에 안내 문구가 남아 있지 않나요?
