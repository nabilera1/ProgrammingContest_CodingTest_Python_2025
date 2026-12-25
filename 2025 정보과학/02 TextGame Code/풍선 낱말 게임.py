"""풍선 낱말 게임: 풍선이 다 터지기 전에 낱말 맞히기

    ( ) ( ) ( ) ( ) ( ) ( )      틀릴 때마다 하나씩 터진다
     |   |   |   |   |   |
    낱말:  _ a _ a _ a

함수마다 한 가지 일만 합니다. 계산하는 함수와 화면에 보여 주는 함수를 나누어, 계산은 따로 점검할 수 있습니다.

    play --- show        화면에 보여 주기
         |-- ask         올바른 글자가 들어올 때까지 묻기
         |-- mask        맞힌 글자만 보이는 낱말 만들기
         +-- is_done     모두 맞혔는지 확인하기
"""

import random

BALLOONS = 6
WORDS = {"동물": ["giraffe", "penguin", "dolphin", "hamster"],
         "과일": ["banana", "cherry", "peach", "mango"],
         "컴퓨터": ["keyboard", "python", "variable", "function"]}


def mask(word, tried):
    """맞힌 글자는 보여 주고 나머지는 _ 로"""
    return " ".join(ch if ch in tried else "_" for ch in word)


def wrong_letters(word, tried):
    return [ch for ch in tried if ch not in word]


def is_done(word, tried):
    return set(word) <= set(tried)                  # 낱말의 모든 글자가 말한 글자 안에 있는가


def show(topic, word, tried):
    missed = wrong_letters(word, tried)
    left = BALLOONS - len(missed)
    print()
    print("( ) " * left + " *  " * len(missed))
    print(" |  " * left)
    print(f"주제 {topic}   낱말  {mask(word, tried)}")
    if missed:
        print("없는 글자:", " ".join(missed))


def ask(tried):
    """영어 소문자 한 글자를, 아직 말하지 않은 것으로 받을 때까지 묻는다"""
    while True:
        ch = input("글자 하나를 넣으세요: ").strip().lower()
        if len(ch) != 1 or not ("a" <= ch <= "z"):
            print("영어 알파벳 한 글자만 넣어 주세요.")
        elif ch in tried:
            print("이미 말한 글자입니다.")
        else:
            return ch


def play():
    topic = random.choice(list(WORDS))
    word, tried = random.choice(WORDS[topic]), []
    while True:
        show(topic, word, tried)
        if is_done(word, tried):
            print("맞혔습니다! 풍선을 지켰어요.")
            return True
        if len(wrong_letters(word, tried)) == BALLOONS:
            print(f"풍선이 모두 터졌습니다. 낱말은 {word}였습니다.")
            return False
        tried.append(ask(tried))


def check():
    """게임을 하지 않고도 규칙이 맞는지 확인한다"""
    assert mask("banana", ["a"]) == "_ a _ a _ a"
    assert wrong_letters("banana", ["a", "x"]) == ["x"]
    assert is_done("banana", ["n", "a", "b"]) and not is_done("banana", ["n", "a"])


if __name__ == "__main__":
    check()
    wins = games = 0
    while True:
        games += 1
        wins += play()
        print(f"{games}판 가운데 {wins}판 성공")
        if input("한 판 더 할까요? (y/n) ").strip().lower() != "y":
            break

# 바꾸어 보기
# 1) 모음(a, e, i, o, u)을 말하면 점수를 깎는 규칙을 넣어 보세요.
# 2) 낱말을 words_easy.txt 에서 읽어 오게 바꾸어 보세요.
# 3) 남은 풍선이 두 개일 때 힌트를 한 번 주는 기능을 만들어 보세요.
