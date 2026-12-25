이 저장소에는 직접 쓴 것과 다른 곳에서 가져온 것이 함께 있습니다. 어느 쪽인지 알 수 있게 정리했습니다. 가져온 파이썬 파일은 맨 윗줄에도 `# 출처:`를 적었습니다.

## 이용 조건

| 대상 | 조건 |
| --- | --- |
| `docs/`의 본문, 문제, 풀이, 도감, 그림과 `tools/` | 저장소의 [MIT 라이선스](https://github.com/nabilera1/ProgrammingContest_CodingTest_Python_2025/blob/main/LICENSE) |
| 아래 표에 출처가 적힌 자료 | 원래 저작자의 조건을 따릅니다. 저장소의 MIT 라이선스가 적용되지 않습니다 |
| 백준, LeetCode, 프로그래머스 문제 | 문제 글의 권리는 각 사이트와 출제자에게 있습니다. 여기에는 번호, 제목, 주소와 새로 쓴 설명만 둡니다 |

## 새 자료로 바꾼 것

공개된 예제 소스, 책의 목차, 파일에 적혀 있던 주소를 견주어 책이나 사이트의 자료로 보이는 파일은 빼고, 같은 주제의 자료를 새로 썼습니다.

| 있던 자료 | 원본 | 대신 넣은 것 |
| --- | --- | --- |
| 알고리즘학습 폴더 103개 | 《Do it! 알고리즘 코딩 테스트: 파이썬 편》(김종관, 이지스퍼블리싱)의 예제. 파일의 문제 순서와 분류가 책의 목차와 같습니다 | [알고리즘 도감](atlas.html) 42편과 [문제 지도](atlas.html#map) 101문제 |
| 연결 리스트, 큐, 덱 7개 | 《파이썬 자료구조와 알고리즘》(미아 스타인, 한빛미디어)의 예제 소스 | 도감의 [연결 리스트](atlas.html?a=a01), [스택과 큐](atlas.html?a=a02), [덱](atlas.html?a=a03) |
| 이진 탐색 트리, AVL 트리 4개 | 대학 교재의 코드로 짐작됩니다. 원본과 견주지는 못했습니다 | 도감의 [이진 탐색 트리](atlas.html?a=a06), [AVL 트리](atlas.html?a=a07) |
| 그리디, 구현, DFS와 BFS, 이진 탐색, 계수 정렬 등 13개 | 《이것이 취업을 위한 코딩 테스트다 with 파이썬》(나동빈, 한빛미디어)의 예제와 같은 문제 | 도감의 해당 편과 [3단원](unit.html?u=03), [7단원](unit.html?u=07) 문제 |
| 스택 2개, BFS 1개, 완전수 1개 | GeeksforGeeks의 예제 | `큐 deque.py`, `수학 완전수.py`를 새로 씀, 도감의 [격자 최단 거리](atlas.html?a=c01) |
| 행맨 게임 3개 | *Invent Your Own Computer Games with Python*(Al Sweigart)의 hangman.py | `풍선 낱말 게임.py` |
| game 패키지 예제 폴더 2개 | 《점프 투 파이썬》(박응용) [5-3 패키지](https://wikidocs.net/1418) | `05 패키지 실습`의 cafe 패키지 |
| beatles.png, 겨울 숲 사진 | 인터넷에서 받은 이미지 | 코드로 직접 그리는 `sample_image.png` |

## 출처를 적고 남긴 것

| 파일 | 출처 | 가져온 부분 |
| --- | --- | --- |
| 딕셔너리 디폴트.py | [Medium, swlh](https://medium.com/swlh/python-collections-defaultdict-dictionary-with-default-values-and-automatic-keys-305540540d2a) | 영어 설명과 예제의 흐름 |
| 리스트 리스트 컴프리헨션.py | [위키독스 84393](https://wikidocs.net/84393) | 문법 설명 |
| 리스트 퀴즈.py | [PYnative](https://pynative.com/python-list-quiz/) | 퀴즈 소개 문장 |
| 순열 itertools.py | [위키독스 23278](https://wikidocs.net/23278) | 순열과 조합의 구분 |
| Date calendar.py | [w3resource](https://www.w3resource.com/python/module/calendar/monthrange.php) | monthrange 설명 |
| 정규표현식 기초1.py | [Python Tutorial](https://www.pythontutorial.net/advanced-python/python-none/) | None 비교 |
| 윈도우 tkinter0001.py | [파이썬 공식 문서](https://docs.python.org/3/library/tkinter.html) | 첫 예제 |
| 모의고사 채점.py | [프로그래머스 42840](https://school.programmers.co.kr/learn/courses/30/lessons/42840) | 문제의 규칙. 풀이는 새로 씀 |
| 행맨게임 레벨 1, 2, 4, 반별 실습 노트북 | [Invent with Python](https://inventwithpython.com/) | 교수대 그림의 모양 |
| 03 예외처리의 노트북, class학습.ipynb | [점프 투 파이썬](https://wikidocs.net/book/1) | 수업에서 따라 입력한 예제. 책은 CC BY-NC-ND(저작자 표시, 비영리, 변경 금지)로 표시되어 있습니다 |
| cumsum학습.py, 넘파이 piecewise.py | [NumPy 공식 문서](https://numpy.org/doc/stable/) | 설명과 예제 |
| 넘파이 npwhere.py | [codetorial](https://codetorial.net/numpy/functions/numpy_where.html) | 설명 문장과 예제 |
| 넘파이 변곡점.py | [super-master 블로그](https://super-master.tistory.com/7) | piecewise 설명 |
| 넘파이 변곡점1.py | [Data Science Stack Exchange 8457](https://datascience.stackexchange.com/questions/8457) | 조각별 직선 맞추기 코드 |
| pandas mean.py | [GeeksforGeeks](https://www.geeksforgeeks.org/how-to-use-axis0-and-axis1-in-pandas/) | axis 예제 |
| 00 퀴즈 1.ipynb | [pandas 공식 문서](https://pandas.pydata.org/docs/getting_started/intro_tutorials/07_reshape_table_layout.html), [seaborn-data](https://github.com/mwaskom/seaborn-data) | 표 모양 바꾸기 설명, healthexp.csv |
| 캐글 학생 점수 예측.ipynb | [Kaggle](https://www.kaggle.com/datasets/spscientist/students-performance-in-exams) | 자료 |
| ioi 2025 practice contest 1 aplusb.py | [IOI 2025](https://ioi2025.bo/tasks) | 문제(CC BY) |
| 백준 acmicpc_net, segment_tree.py | [백준 온라인 저지](https://www.acmicpc.net/) | 문제 번호와 조건 |
| leetcode 53 Maximum Subarray.py | [LeetCode](https://leetcode.com/problems/maximum-subarray/) | 문제 |
| alice_in_wonderland.txt, shakespeare.txt | 루이스 캐럴, 윌리엄 셰익스피어 | 저작권 보호 기간이 끝난 작품 |

## 아직 확인하지 못한 것

아래 자료는 원본을 찾지 못했습니다. 저자가 직접 만든 것인지, 받은 것인지 확인해야 합니다.

| 파일 | 확인할 점 |
| --- | --- |
| 1주차미션_느티나무.ipynb, 00 퀴즈 1.ipynb | 연수에서 받은 과제 글인지 |
| 회귀모델 농어 데이터셋.ipynb | 물고기 길이와 무게 자료를 어디에서 가져왔는지 |
