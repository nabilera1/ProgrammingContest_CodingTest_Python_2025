r"""트라이

[생각]
낱말들의 앞부분을 함께 쓰는 트리입니다. 글자 하나가 가지 하나이고, 낱말이 끝나는 곳에 표시를 해 둡니다.
낱말이 몇 개든 찾는 시간은 찾는 낱말의 길이에만 달려 있습니다.

[그림]
  words: car, card, cat, do
          (root)
          /    \
         c      d
         |      |
         a      o*
        / \
      r*   t*          * : a word ends here
      |
      d*

[시간]
넣기, 찾기, 앞부분으로 찾기 | O(낱말 길이)

[언제]
자동 완성, 금칙어 검사, 사전에서 앞부분이 같은 낱말 모으기에 씁니다.

[주의]
car가 있다고 ca가 있는 것은 아닙니다. 끝 표시를 꼭 확인하세요. 낱말이 있는지만 알고 싶다면 set이 더 간단하고 빠릅니다.
"""

END = "*"                                       # 낱말이 끝났다는 표시 (글자와 겹치지 않는 것)


class Trie:
    def __init__(self, words=()):
        self.root = {}
        for w in words:
            self.add(w)

    def add(self, word):
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})      # 가지가 없으면 만들고 내려간다
        node[END] = True

    def _walk(self, text):
        """text를 따라 내려간 곳. 길이 끊기면 None"""
        node = self.root
        for ch in text:
            if ch not in node:
                return None
            node = node[ch]
        return node

    def __contains__(self, word):
        node = self._walk(word)
        return node is not None and END in node

    def complete(self, prefix):
        """prefix로 시작하는 모든 낱말을 사전순으로"""
        found, start = [], self._walk(prefix)

        def collect(node, text):
            if END in node:
                found.append(text)
            for ch in sorted(k for k in node if k != END):
                collect(node[ch], text + ch)

        if start is not None:
            collect(start, prefix)
        return found


def check():
    from random import Random
    r = Random(8)
    words = {"".join(r.choice("abc") for _ in range(r.randint(1, 5))) for _ in range(120)}
    t = Trie(words)
    for _ in range(500):
        q = "".join(r.choice("abc") for _ in range(r.randint(1, 5)))
        assert (q in t) == (q in words)
        assert t.complete(q) == sorted(w for w in words if w.startswith(q))


if __name__ == "__main__":
    t = Trie(["car", "card", "cat", "do"])
    print("car:", "car" in t, " ca:", "ca" in t)
    print("ca로 시작하는 낱말:", t.complete("ca"))
    check()
