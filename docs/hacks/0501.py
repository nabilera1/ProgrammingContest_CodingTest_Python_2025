# 제목: 개수만 세기
# 귀띔: 괄호의 개수가 모두 맞아도 순서가 틀릴 수 있습니다.
# 이 코드에는 틀리는 입력이 있습니다. 반례 찾기 화면에서 찾아보세요.
text = input()
count = {"(": 0, "[": 0, "{": 0}
pair = {")": "(", "]": "[", "}": "{"}
answer = "OK"
for i, ch in enumerate(text, 1):
    if ch in count:
        count[ch] += 1
    elif ch in pair:
        count[pair[ch]] -= 1
        if count[pair[ch]] < 0:
            answer = i
            break
if answer == "OK" and any(count.values()):
    answer = len(text) + 1
print(answer)
