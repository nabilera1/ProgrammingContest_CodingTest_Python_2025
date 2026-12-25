PAIR = {")": "(", "]": "[", "}": "{"}

def check(text):
    stack = []
    for i, ch in enumerate(text, 1):
        if ch in "([{":
            stack.append(ch)
        elif ch in PAIR:
            if not stack or stack.pop() != PAIR[ch]:
                return i
    return len(text) + 1 if stack else "OK"

print(check(input()))
