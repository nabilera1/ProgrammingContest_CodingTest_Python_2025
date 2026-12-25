# 풍선 마흔여덟 개: 파이썬 알고리즘 대회와 코딩 테스트

[![첫 화면의 풍선 벽. 문제를 풀 때마다 풍선이 하나씩 채워진다](docs/site/preview.png)](https://nabilera1.github.io/ProgrammingContest_CodingTest_Python_2025/)

**학습 사이트: https://nabilera1.github.io/ProgrammingContest_CodingTest_Python_2025/**

대구과학고등학교에서 쓴 알고리즘 수업 자료를 바탕으로 다시 만든 학습 사이트입니다. 설치 없이 브라우저에서 파이썬 코드를 쓰고 바로 채점합니다.

| 내용 | 설명 |
| --- | --- |
| 16단원 본문 | 시간 복잡도부터 세그먼트 트리까지. 단원마다 움직이는 그림 하나 |
| 48문제 | 새로 만든 문제. 부분 점수, 단계별 힌트, 해설과 풀이 |
| 반례 찾기 | 예제는 통과하지만 틀린 코드 12개의 반례 찾기 |
| 모의 대회 | 올림피아드 1차형, 기업 코딩 테스트형, 수업 시간용 |
| 안내 글 | 2026년 대회와 코딩 테스트의 변화, AI와 함께 연습하는 법, 파이썬 도구 상자 |

## 폴더

| 폴더 | 내용 |
| --- | --- |
| `docs/` | 학습 사이트. `units`(본문), `problems`(문제), `solutions`(풀이), `tests`(채점 입력), `hacks`(틀린 코드), `guide`(안내 글) |
| `tools/build.py` | 모든 문제를 검증하고 `docs/data.json`을 만드는 도구 |
| 그 밖의 폴더 | 2024~2026년 수업에서 쓴 원본 자료. 사이트에는 배포되지 않습니다 |

## 문제를 고치거나 더할 때

문제 하나는 같은 번호의 파일 세 개로 되어 있습니다.

1. `docs/problems/0101.md`: 문제 글, 부분 점수, 예제, 힌트, 해설
2. `docs/solutions/0101.py`: 정답 코드
3. `docs/tests/0101.py`: 작은 무작위 입력 `small`, 채점 입력 `cases`, 느리지만 확실한 풀이 `brute`

고친 뒤에는 저장소 맨 위 폴더에서 검증 도구를 실행합니다. 정답 코드와 완전 탐색의 답이 다르면 어떤 입력에서 다른지 알려 줍니다.

```bash
python tools/build.py 0101
python tools/build.py
```

## 저자 연락처

김동균(nabilera1@naver.com)  
웹사이트 : [teacher.wikidocs.net](https://teacher.wikidocs.net/)  
블로그 : [blog.naver.com/nabilera1](https://blog.naver.com/nabilera1)
