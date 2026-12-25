r"""문자열 찾기 (KMP)

[생각]
견주다가 틀려도 처음부터 다시 시작하지 않습니다. 지금까지 맞은 부분의 "앞과 뒤가 똑같은 길이"를 알면 그만큼은 이미 맞은 셈이기 때문입니다.
그 길이를 찾는 말에서 미리 구해 둔 표가 실패 함수입니다.

[그림]
  text     a b a b a c
  word     a b a b x           4 letters matched, then failed
  "abab" : front "ab" == back "ab"  (length 2)
  slide        a b a b x       continue from the 3rd letter

[시간]
전체 | O(글의 길이 + 찾는 말의 길이)

[언제]
겹쳐서 나오는 것까지 모두 찾을 때, 문자열이 되풀이되는 주기를 알고 싶을 때 씁니다. 그냥 들어 있는지만 볼 때는 파이썬의 in과 find가 충분히 빠릅니다.

[주의]
str.count는 겹친 것을 세지 않습니다. "aaaa".count("aa")는 2이지만 실제로는 세 곳에서 나옵니다.
"""


def failure(word):
    """f[i]: word[:i+1]에서 앞과 뒤가 같은 가장 긴 길이 (전체는 빼고)"""
    f, k = [0] * len(word), 0
    for i in range(1, len(word)):
        while k and word[i] != word[k]:
            k = f[k - 1]                        # 더 짧은 후보로 물러난다
        if word[i] == word[k]:
            k += 1
        f[i] = k
    return f


def find_all(text, word):
    """word가 시작하는 모든 위치. 겹친 것도 센다"""
    f, k, found = failure(word), 0, []
    for i, ch in enumerate(text):
        while k and ch != word[k]:
            k = f[k - 1]
        if ch == word[k]:
            k += 1
        if k == len(word):
            found.append(i - k + 1)
            k = f[k - 1]                        # 겹쳐서 이어질 수 있는 만큼 남긴다
    return found


def period(text):
    """text가 앞부분을 되풀이한 것이라면 그 앞부분의 가장 짧은 길이"""
    p = len(text) - failure(text)[-1]
    return p if len(text) % p == 0 else len(text)


def check():
    from random import Random
    r = Random(71)
    for _ in range(1000):
        t = "".join(r.choice("ab") for _ in range(r.randint(1, 14)))
        w = "".join(r.choice("ab") for _ in range(r.randint(1, 4)))
        assert find_all(t, w) == [i for i in range(len(t)) if t.startswith(w, i)]
        assert period(t) == next(p for p in range(1, len(t) + 1) if len(t) % p == 0 and t[:p] * (len(t) // p) == t)


if __name__ == "__main__":
    print("abab의 실패 함수:", failure("abab"))
    print("aaaa에서 aa:", find_all("aaaa", "aa"), " count로 세면", "aaaa".count("aa"))
    print("abcabcabc의 주기:", period("abcabcabc"))
    check()
