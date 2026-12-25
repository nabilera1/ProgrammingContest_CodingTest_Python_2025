# 제목: 짧은 예약부터
# 귀띔: 짧은 신청 하나가 긴 신청 두 개의 사이를 가로막는 모양을 만들어 보세요.
# 이 코드에는 틀리는 입력이 있습니다. 반례 찾기 화면에서 찾아보세요.
n = int(input())
books = [tuple(map(int, input().split())) for _ in range(n)]
books.sort(key=lambda x: x[1] - x[0])
chosen = []
for start, end in books:
    if all(end <= s or e <= start for s, e in chosen):
        chosen.append((start, end))
print(len(chosen))
