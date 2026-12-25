"""알고리즘 도감의 단계 그림을 만든다. tools/build.py 가 불러 쓴다.

장면 하나는 {"n": 설명, "r": [[이름, [칸의 값], {위치: 모양}], ...], "g": 그래프} 이다.
모양: on 지금 보는 것, in 후보, ok 정해진 것, no 틀리거나 버린 것, dim 지나간 것, rock 벽, gone 빈칸
그래프: {"p": {이름: [x, y]}, "e": [[a, b, 글, 모양]], "s": {이름: 모양}, "l": {이름: 곁에 적을 글}, "d": 방향이 있으면 1}
"""

import heapq
import re
import sys
from bisect import bisect_left
from collections import deque
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "docs" / "atlas"))
STEPS = {}
PAIRS = {"을(를)": "을를", "이(가)": "이가", "은(는)": "은는", "와(과)": "과와"}


def josa(text):
    """앞 글자의 받침에 맞게 조사를 고른다: 7을(를) → 7을, 2와(과) → 2와"""
    def end(ch):                                # 0 받침 없음, 1 받침 있음, 2 ㄹ 받침
        if "가" <= ch <= "힣":
            tail = (ord(ch) - 44032) % 28
            return 2 if tail == 8 else int(tail > 0)
        return {"0": 1, "1": 2, "3": 1, "6": 1, "7": 2, "8": 2, "L": 2, "R": 2, "l": 2, "r": 2, "M": 1, "N": 1, "m": 1, "n": 1}.get(ch, 0)

    def pick(m):
        for back in range(m.start() - 1, -1, -1):       # 괄호와 띄어쓰기는 건너뛴다
            if text[back] not in ")] '":
                break
        k = end(text[back])
        if m[0] == "(으)로":
            return "으로" if k == 1 else "로"
        return PAIRS[m[0]][0 if k else 1]
    return re.sub(r"을\(를\)|이\(가\)|은\(는\)|와\(과\)|\(으\)로", pick, text)


def add(key):
    def wrap(make):
        title, ask, frames = make()
        STEPS[key] = {"t": title, "ask": ask, "f": frames}
        return make
    return wrap


def F(note, *rows, g=None):
    out = {"n": josa(note)}
    if rows:
        out["r"] = [[name, [("" if x is None else x) for x in cells], {str(k): v for k, v in (marks or {}).items()}] for name, cells, marks in rows]
    if g:
        out["g"] = g
    return out


def G(p, e, s=None, l=None, d=0):
    return {"p": {str(k): v for k, v in p.items()}, "e": [[str(a), str(b), w, c] for a, b, w, c in e],
            "s": {str(k): v for k, v in (s or {}).items()}, "l": {str(k): v for k, v in (l or {}).items()}, "d": d}


def tree_view(root, marks=None, width=460):
    """left, right, key가 있는 트리를 그래프 그림으로"""
    pos, edges, order, marks = {}, [], [], marks or {}

    def walk(v, depth):
        if v:
            walk(v.left, depth + 1)
            pos[v.key] = [0, 28 + 56 * depth]
            order.append(v.key)
            walk(v.right, depth + 1)
            edges.extend((v.key, c.key, "", "") for c in (v.left, v.right) if c)
    walk(root, 0)
    for i, k in enumerate(order):
        pos[k][0] = round(30 + (width - 60) * (i + 0.5) / len(order))
    return G(pos, edges, marks)


@add("a01")
def _():
    a, f = ["3", "7", "9"], []
    p = {"head": [55, 40], "3": [165, 40], "7": [300, 40], "9": [420, 40]}
    base = [("head", "3", "", ""), ("7", "9", "", "")]
    f.append(F("칸마다 값과 다음 칸을 가리키는 화살표가 있습니다. 3과 7 사이에 5를 넣어 봅니다.", g=G(p, base + [("3", "7", "", "")], {"head": "in"}, d=1)))
    f.append(F("head에서 화살표를 따라 앞 칸인 3까지 갑니다.", g=G(p, base + [("3", "7", "", "")], {"head": "in", "3": "on"}, d=1)))
    p5 = {**p, "5": [220, 130]}
    f.append(F("새 칸 5를 만들고, 5의 화살표를 먼저 7에 잇습니다. 순서를 바꾸면 7을 잃어버립니다.", g=G(p5, base + [("3", "7", "", ""), ("5", "7", "", "on")], {"head": "in", "3": "on", "5": "ok"}, d=1)))
    f.append(F("이제 3의 화살표를 5로 바꿉니다. 7과 9는 한 칸도 움직이지 않았습니다.", g=G(p5, base + [("3", "5", "", "on"), ("5", "7", "", "")], {"head": "in", "3": "on", "5": "ok"}, d=1)))
    f.append(F("7을 뺄 때는 5의 화살표가 7을 건너뛰어 9를 가리키게 합니다.", g=G(p5, [("head", "3", "", ""), ("3", "5", "", ""), ("5", "9", "", "on"), ("7", "9", "", "no")], {"head": "in", "7": "dim"}, d=1)))
    return "화살표 바꾸어 끼워 넣기", "값을 옮기지 않고 가운데에 넣을 수 있을까요?", f


@add("a02")
def _():
    s, q, f = [], [], []
    see = lambda n, a=None, b=None: F(n, ("스택", s or ["빔"], a), ("큐", q or ["빔"], b))
    f.append(see("같은 글자를 스택과 큐에 넣고 꺼내 봅니다."))
    for x in "ABC":
        s.append(x), q.append(x)
        f.append(see(f"{x}을(를) 넣습니다. 둘 다 오른쪽 끝에 들어갑니다.", {len(s) - 1: "on"}, {len(q) - 1: "on"}))
    while s:
        a, b = s.pop(), q.pop(0)
        f.append(see(f"스택은 마지막에 넣은 {a}, 큐는 처음에 넣은 {b}가 나왔습니다."))
    return "같은 글자, 다른 순서", "넣는 순서는 같은데 나오는 순서는 어떻게 다를까요?", f


@add("a03")
def _():
    from a03_ring_deque import RingDeque
    d, f = RingDeque(), []

    def see(n):
        size = len(d.box)
        live = [(d.start + i) % size for i in range(d.size)]
        f.append(F(n, ("칸 번호", list(range(size)), {i: "gone" for i in range(size)}), ("배열", [d.box[i] if i in live else "" for i in range(size)], {**{i: "in" for i in live}, **({d.start: "on"} if live else {})}),
                   ("실제 순서", [d[i] for i in range(d.size)] or ["빔"], None)))
    see("칸이 네 개인 배열로 시작합니다. 색칠한 칸이 맨 앞입니다.")
    for x in "ABCD":
        d.push_back(x)
    see("뒤에 A, B, C, D를 넣었습니다.")
    d.pop_front(), see("앞에서 A를 뺍니다. 값은 옮기지 않고 시작 위치만 1로 바꿉니다.")
    d.pop_front(), see("B도 뺍니다. 시작 위치는 2입니다.")
    d.push_back("E"), see("뒤에 E를 넣습니다. (2 + 2) % 4 = 0, 앞쪽의 빈칸으로 돌아갑니다.")
    d.push_back("F"), see("F는 1번 칸에 들어갑니다. 배열이 가득 찼습니다.")
    d.push_back("G"), see("더 넣으려면 두 배 크기의 배열로 옮깁니다. 이때만 모두 옮기므로 평균은 O(1)입니다.")
    return "끝과 처음이 이어진 배열", "앞에서 빼도 나머지를 당기지 않으려면?", f


@add("a04")
def _():
    from a04_hash_table import HashTable
    t, f = HashTable(), []

    def see(n, k=None):
        f.append(F(n, *[(f"{i}번 칸", [str(p[0]) for p in slot] or [""], {j: "on" for j, p in enumerate(slot) if p[0] == k} if slot else {0: "gone"}) for i, slot in enumerate(t.slots)]))
    see("여덟 칸이 비어 있습니다. 수를 8로 나눈 나머지가 칸 번호입니다.")
    for k in (3, 12, 9, 17):
        t.set(k, 1)
        crowd = len(t.slots[k % 8]) > 1
        see(f"{k} % 8 = {k % 8}, {k % 8}번 칸에 넣습니다." + (" 이미 9가 있으므로 그 뒤에 줄을 섭니다. 이것이 충돌입니다." if crowd else ""), k)
    see("17을 찾을 때도 17 % 8 = 1을 계산해 1번 칸만 봅니다. 다른 칸은 볼 필요가 없습니다.", 17)
    return "나머지로 자리 정하기", "17은 어느 칸에 있을까요? 전부 뒤지지 않고 알 수 있습니다.", f


@add("a05")
def _():
    a, f = [2, 5, 3, 9, 6, 8], []
    xy = [[230, 28], [120, 84], [340, 84], [60, 140], [180, 140], [290, 140], [400, 140]]

    def see(n, on=()):
        # 같은 값이 없으므로 값을 이름으로 쓴다
        f.append(F(n, ("리스트", a, {i: "on" for i in on}), g=G({x: xy[i] for i, x in enumerate(a)}, [(a[(i - 1) // 2], a[i], "", "") for i in range(1, len(a))], {a[i]: "on" for i in on})))
    see("모든 부모가 자식보다 작습니다. 아래 리스트가 실제로 저장된 모습입니다.")
    a.append(1)
    i = 6
    see("1을 맨 끝에 넣습니다.", [i])
    while i and a[(i - 1) // 2] > a[i]:
        p = (i - 1) // 2
        a[i], a[p] = a[p], a[i]
        see(f"부모 {a[i]}보다 작으므로 자리를 바꿉니다.", [p])
        i = p
    a[0] = a.pop()
    i = 0
    see(f"가장 작은 1을 꺼내고 맨 끝의 {a[0]}을(를) 맨 위로 옮깁니다.", [0])
    while 2 * i + 1 < len(a):
        c = min((j for j in (2 * i + 1, 2 * i + 2) if j < len(a)), key=lambda j: a[j])
        if a[c] >= a[i]:
            break
        a[i], a[c] = a[c], a[i]
        see(f"더 작은 자식 {a[i]}와(과) 자리를 바꿉니다.", [c])
        i = c
    see("다시 규칙이 지켜집니다. 바꾼 횟수는 트리의 높이를 넘지 않습니다.")
    return "올라가고 내려가는 힙", "맨 위가 항상 가장 작으려면 무엇을 바꿔야 할까요?", f


@add("a06")
def _():
    from a06_bst import insert, remove
    root, f = None, []
    for x in (8, 3, 12, 1, 6, 10, 14):
        root = insert(root, x)
        f.append(F(f"{x}을(를) 넣습니다. 위에서부터 작으면 왼쪽, 크면 오른쪽으로 내려갑니다.", g=tree_view(root, {x: "on"})))
    f.append(F("6을 찾습니다. 8보다 작으니 왼쪽, 3보다 크니 오른쪽. 세 번 만에 찾았습니다.", g=tree_view(root, {8: "in", 3: "in", 6: "on"})))
    f.append(F("8을 빼려고 합니다. 자식이 둘이므로 오른쪽에서 가장 작은 10을 데려옵니다.", g=tree_view(root, {8: "no", 10: "ok"})))
    root = remove(root, 8)
    f.append(F("10이 8의 자리를 채웠습니다. 왼쪽은 모두 10보다 작고 오른쪽은 모두 큽니다.", g=tree_view(root, {10: "ok"})))
    return "넣고, 찾고, 빼기", "빼낸 자리에는 누가 와야 규칙이 지켜질까요?", f


@add("a07")
def _():
    import a07_avl as m
    f = []
    a = m.Node(30)
    a.left = m.Node(20)
    f.append(F("30과 20이 있습니다. 여기에 10을 넣어 봅니다.", g=tree_view(a)))
    a.left.left = m.Node(10)
    f.append(F("왼쪽 높이가 2, 오른쪽이 0입니다. 차이가 2라서 균형이 깨졌습니다. (왼쪽-왼쪽)", g=tree_view(a, {30: "no", 10: "on"})))
    f.append(F("30을 오른쪽으로 한 번 돌리면 20이 위로 올라옵니다.", g=tree_view(m.turn_right(a), {20: "ok"})))
    b = m.Node(30)
    b.left = m.Node(10)
    b.left.right = m.Node(20)
    f.append(F("이번에는 30, 10, 20의 순서입니다. 꺾인 모양이라 한 번 돌려서는 낫지 않습니다. (왼쪽-오른쪽)", g=tree_view(b, {30: "no", 20: "on"})))
    b.left = m.turn_left(b.left)
    f.append(F("먼저 10을 왼쪽으로 돌려 곧게 폅니다.", g=tree_view(b, {30: "no", 20: "on"})))
    f.append(F("그다음 30을 오른쪽으로 돌립니다. 같은 모양이 되었습니다.", g=tree_view(m.turn_right(b), {20: "ok"})))
    root = None
    for k in range(1, 8):
        root = m.insert(root, k)
    f.append(F("1부터 7까지 순서대로 넣어도 높이는 3입니다. 일반 이진 탐색 트리라면 높이가 7입니다.", g=tree_view(root)))
    return "기울면 돌리기", "꺾인 모양은 왜 두 번 돌려야 할까요?", f


@add("a08")
def _():
    p = {"root": [230, 26], "c": [150, 80], "d": [330, 80], "a": [150, 134], "o": [330, 134], "r": [90, 188], "t": [210, 188], "d2": [90, 242]}
    par = {"c": "root", "a": "c", "r": "a", "d2": "r", "t": "a", "d": "root", "o": "d"}
    f, live, ends = [F("빈 트라이에 car, card, cat, do를 넣습니다. 초록색은 낱말이 끝나는 곳입니다.", g=G({"root": p["root"]}, []))], ["root"], set()
    for word, path in (("car", "c a r"), ("card", "c a r d2"), ("cat", "c a t"), ("do", "d o")):
        path = path.split()
        new = [x for x in path if x not in live]
        live += new
        ends.add(path[-1])
        s = {**{x: "in" for x in path}, **{x: "ok" for x in ends}}
        f.append(F(f"{word}: 새로 만든 칸은 {len(new)}개입니다." + (f" 앞의 {len(path) - len(new)}글자는 이미 있는 길을 함께 씁니다." if len(new) < len(path) else ""), g=G({k: p[k] for k in live}, [(par[k], k, "", "") for k in live if k != "root"], s)))
    f.append(F("ca를 찾으면 a까지는 가지만 끝 표시가 없으므로 낱말이 아닙니다. 그 아래를 모두 모으면 car, card, cat이 자동 완성 후보입니다.", g=G(p, [(par[k], k, "", "") for k in par], {"c": "on", "a": "on", **{x: "ok" for x in ends}})))
    return "앞부분을 함께 쓰는 낱말들", "낱말 네 개, 모두 12글자. 칸은 몇 개나 필요할까요?", f


@add("a09")
def _():
    from a09_union_find import UnionFind
    u, f = UnionFind(6), []
    see = lambda n, m=None: F(n, ("번호", list(range(6)), {i: "gone" for i in range(6)}), ("내 위", u.parent[:], m), ("묶음의 크기", [u.size[i] if u.parent[i] == i else "" for i in range(6)], None))
    f.append(see("여섯 명이 모두 자기 자신을 대표로 둡니다."))
    for a, b in ((0, 1), (2, 3), (3, 4), (1, 4), (0, 3)):
        ra, rb = u.find(a), u.find(b)
        ok = u.union(a, b)
        f.append(see(f"{a}의 대표는 {ra}, {b}의 대표는 {rb}. " + (f"대표가 다르므로 작은 묶음의 대표를 큰 묶음의 대표 아래로 옮깁니다." if ok else "대표가 같으므로 이미 한 묶음입니다."), {ra: "on", rb: "on"} if ok else {ra: "ok"}))
    f.append(see("find(1)처럼 대표를 찾을 때마다, 지나온 점을 대표에 바로 붙여 다음에는 한 번에 찾습니다."))
    u.find(0), u.find(1)
    f.append(see("이제 0부터 4까지 모두 대표 2를 바로 가리킵니다. 5는 혼자입니다.", {i: "ok" for i in range(5)}))
    return "대표가 같으면 한 묶음", "0과 4는 같은 묶음일까요? 대표만 견주면 됩니다.", f


@add("a10")
def _():
    from a10_segment_tree import SegmentTree
    t = SegmentTree([3, 1, 2, 5, 9, 1, 4, 2], lambda x, y: x + y, 0)
    f = []

    def see(n, m=None):
        m = m or {}
        p = {i: [round(240 + (2 * (i - (1 << d)) + 1 - (1 << d)) * 230 / (1 << d)), 26 + 56 * d] for d in range(4) for i in range(1 << d, 2 << d)}
        g = G(p, [(i // 2, i, "", "") for i in range(2, 16)], m)
        g["v"] = {str(i): t.t[i] for i in range(1, 16)}
        f.append(F(n, g=g))
    see("맨 아래가 원래 값이고, 위의 칸은 두 자식의 합입니다. 맨 위는 전체의 합입니다.")
    see("왼쪽에서 2번부터 5번까지(2, 5, 9, 1)의 합을 묻습니다. 0번부터 셉니다.", {i: "in" for i in range(10, 14)})
    see("네 칸을 다 볼 필요가 없습니다. 7과 10, 두 칸만 더하면 17입니다.", {5: "on", 6: "on"})
    see("3번 값 5를 0으로 바꿉니다. 이 값이 들어 있는 칸만 고치면 됩니다.", {11: "no"})
    t.set(3, 0)
    see("아래에서 위로 네 칸만 고쳤습니다. 나머지 칸은 그대로입니다.", {11: "on", 5: "in", 2: "in", 1: "in"})
    see("다시 물으면 2 + 10 = 12입니다.", {5: "on", 6: "on"})
    return "구간을 칸 몇 개로 덮기", "네 개의 합을 두 칸만 보고 알 수 있을까요?", f


@add("a11")
def _():
    from a11_fenwick import Fenwick
    a, t, f = [5, 3, 8, 1, 9, 2, 7, 4], Fenwick(8), []
    for i, x in enumerate(a, 1):
        t.add(i, x)
    n = list(range(1, 9))
    see = lambda note, m, v=None: F(note, ("번호", n, {i: "gone" for i in range(8)}), ("2진수", [f"{i:b}" for i in n], None), ("원래 값", a, v), ("칸의 값", t.t[1:], m))
    f.append(see("칸마다 맡은 구간의 합이 적혀 있습니다. 6번 칸은 5번과 6번의 합, 8번 칸은 1~8번의 합입니다.", {}))
    f.append(see("1번부터 7번까지의 합: 7 = 111(2). 7번 칸의 7을 더합니다.", {6: "on"}, {6: "on"}))
    f.append(see("마지막 1을 지우면 110(2) = 6. 6번 칸의 11을 더합니다.", {6: "in", 5: "on"}, {4: "on", 5: "on"}))
    f.append(see("또 지우면 100(2) = 4. 4번 칸의 17을 더합니다. 7 + 11 + 17 = 35", {6: "in", 5: "in", 3: "on"}, {i: "on" for i in range(4)}))
    i, a[4] = 5, 10
    m = {}
    while i <= 8:
        t.t[i] += 1
        m = {**{k: "in" for k in m}, i - 1: "on"}
        f.append(see(f"5번 값에 1을 더할 때는 마지막 1비트를 더하며 올라갑니다. 지금 {i}번 칸" + (f", 다음은 {i} + {i & -i} = {i + (i & -i)}" if i < 8 else "까지 고치면 끝입니다."), m, {4: "on"}))
        i += i & -i
    return "마지막 1비트가 정하는 구간", "7번까지의 합을 세 칸만 보고 구할 수 있을까요?", f


@add("a12")
def _():
    from a12_sparse_table import SparseMin
    a = [5, 2, 4, 7, 1, 3, 6]
    t, f = SparseMin(a), []
    f.append(F("원래 값입니다. 길이가 1인 구간의 최솟값과 같습니다.", ("길이 1", a, None)))
    f.append(F("이웃한 두 칸의 작은 쪽을 적으면 길이 2인 구간의 최솟값이 됩니다.", ("길이 1", a, {0: "on", 1: "on"}), ("길이 2", t.rows[1], {0: "on"})))
    f.append(F("길이 2 두 개를 이으면 길이 4입니다. 0번과 2번을 견줍니다.", ("길이 1", a, None), ("길이 2", t.rows[1], {0: "on", 2: "on"}), ("길이 4", t.rows[2], {0: "on"})))
    f.append(F("1번부터 5번까지(다섯 칸)의 최솟값은? 길이 4짜리 두 개로 덮습니다.", ("길이 1", a, {i: "in" for i in range(1, 6)}), ("길이 2", t.rows[1], None), ("길이 4", t.rows[2], {1: "on", 2: "on"})))
    f.append(F("min(1, 1) = 1. 가운데 세 칸이 겹쳤지만 최솟값은 여러 번 세어도 같습니다. 질문 하나에 두 칸만 봅니다.", ("길이 1", a, {4: "ok"}), ("길이 4", t.rows[2], {1: "ok", 2: "ok"})))
    return "겹쳐서 덮기", "다섯 칸의 최솟값을 두 번만 보고 알 수 있을까요?", f


@add("b01")
def _():
    a, f = [5, 1, 4, 2], []
    f.append(F("버블 정렬: 이웃한 둘을 견주어 순서가 틀리면 바꿉니다.", ("버블", a[:], None)))
    for end in range(3, 0, -1):
        for i in range(end):
            swap = a[i] > a[i + 1]
            if swap:
                a[i], a[i + 1] = a[i + 1], a[i]
            f.append(F(f"{'바꿉니다' if swap else '그대로 둡니다'}. ({a[i]}, {a[i + 1]})" + (f" {a[end]}의 자리가 정해졌습니다." if i == end - 1 else ""), ("버블", a[:], {**{j: "ok" for j in range(end + (i < end - 1), 4)}, i: "on", i + 1: "ok" if i == end - 1 else "on"})))
    a = [5, 1, 4, 2]
    f.append(F("삽입 정렬: 같은 수로 다시 시작합니다. 맨 앞 하나는 이미 정렬된 것으로 봅니다.", ("삽입", a[:], {0: "ok"})))
    for i in range(1, 4):
        x = a.pop(i)
        j = bisect_left(a[:i], x)
        a.insert(j, x)
        f.append(F(f"{x}을(를) 집어, 앞의 정렬된 부분에서 알맞은 자리에 끼웁니다. {i - j}칸이 뒤로 밀렸습니다.", ("삽입", a[:], {**{k: "ok" for k in range(i + 1)}, j: "on"})))
    return "바꾸기와 끼우기", "한 바퀴 돌 때마다 무엇이 정해지는지 보세요.", f


@add("b02")
def _():
    f, L, R, out, i, j, inv = [], [2, 5, 8], [1, 4, 5], [], 0, 0, 0
    see = lambda n: F(n, ("왼쪽", L, {**{k: "dim" for k in range(i)}, **({i: "on"} if i < 3 else {})}), ("오른쪽", R, {**{k: "dim" for k in range(j)}, **({j: "on"} if j < 3 else {})}), ("합친 줄", out or [""], None if out else {0: "gone"}), ("뒤집힌 쌍", [inv], None))
    f.append(see("이미 정렬된 두 줄입니다. 맨 앞끼리 견주어 작은 쪽을 꺼냅니다."))
    while i < 3 and j < 3:
        if L[i] <= R[j]:
            out.append(L[i])
            i += 1
            f.append(see(f"왼쪽의 {out[-1]}을(를) 꺼냅니다." + (" 같으면 왼쪽이 먼저입니다. 그래야 원래 순서가 지켜집니다." if j < 3 and out[-1] == R[j] else "")))
        else:
            out.append(R[j])
            j += 1
            inv += 3 - i
            f.append(see(f"오른쪽의 {out[-1]}이(가) 먼저 나왔습니다. 왼쪽에 남은 {3 - i}개와 순서가 뒤집혀 있었습니다."))
    out += L[i:] + R[j:]
    i = j = 3
    f.append(see(f"한쪽이 비면 나머지를 그대로 붙입니다. 뒤집힌 쌍은 모두 {inv}개입니다."))
    return "두 줄을 하나로", "이미 정렬된 두 줄은 한 번만 훑어 합칠 수 있습니다.", f


@add("b03")
def _():
    a, k, f = [8, 3, 5, 9, 1, 5, 2], 4, []
    f.append(F("4번째로 작은 값을 찾습니다. 전부 정렬하지 않고 찾을 수 있습니다.", ("모두", a, None)))
    f.append(F("기준으로 8을 골랐다고 해 봅시다.", ("모두", a, {0: "on"})))
    f.append(F("8보다 작은 것이 5개, 같은 것이 1개입니다. 4번째는 작은 쪽에 있습니다.", ("작은 것", [3, 5, 1, 5, 2], {i: "in" for i in range(5)}), ("같은 것", [8], None), ("큰 것", [9], {0: "dim"})))
    f.append(F("나머지는 버리고 작은 쪽에서 다시 고릅니다. 이번 기준은 3입니다.", ("남은 것", [3, 5, 1, 5, 2], {0: "on"})))
    f.append(F("3보다 작은 것이 2개, 같은 것이 1개. 모두 3개이므로 4번째는 큰 쪽의 첫 번째입니다.", ("작은 것", [1, 2], {0: "dim", 1: "dim"}), ("같은 것", [3], {0: "dim"}), ("큰 것", [5, 5], {0: "in", 1: "in"})))
    f.append(F("4 - 3 = 1번째를 찾습니다. 답은 5입니다. 7개, 5개, 2개만 살펴보았습니다.", ("남은 것", [5, 5], {0: "ok"})))
    return "필요 없는 쪽은 버리기", "4번째 하나만 필요한데 모두 정렬해야 할까요?", f


@add("b04")
def _():
    a, f = [170, 45, 75, 802, 24], []
    f.append(F("기수 정렬: 일의 자리부터 봅니다.", ("처음", a, None)))
    for unit, name in ((1, "일"), (10, "십"), (100, "백")):
        b = [[x for x in a if x // unit % 10 == d] for d in range(10)]
        f.append(F(f"{name}의 자리 숫자와 같은 번호의 바구니에 담습니다.", ("지금", a, None), *[(f"{d}번", b[d], {i: "on" for i in range(len(b[d]))}) for d in range(10) if b[d]]))
        a = [x for y in b for x in y]
        f.append(F(f"0번 바구니부터 차례로 모읍니다. 이제 아래 {len(str(unit))}자리까지는 순서가 맞습니다.", ("모은 뒤", a, {i: "ok" for i in range(5)} if unit == 100 else None)))
    return "견주지 않고 정렬하기", "작은지 큰지 한 번도 묻지 않고 정렬할 수 있을까요?", f


def board(g, marks=None):
    """격자를 줄 목록으로"""
    return [("", [("" if x == "#" else x) for x in row], {**{c: "rock" for c, x in enumerate(row) if x == "#"}, **{c: m for (r2, c), m in (marks or {}).items() if r2 == r}}) for r, row in enumerate(g)]


@add("c01")
def _():
    from c01_grid_bfs import shortest_path
    g = [list(x) for x in ("S..#", "##..", "...#", ".#.G")]
    show, f, dist, layer = [r[:] for r in g], [], {(0, 0): 0}, [(0, 0)]
    f.append(F("S에서 G까지 가장 짧게 가려고 합니다. 검은 칸은 벽입니다.", *board(show, {(0, 0): "on"})))
    while layer:
        nxt = []
        for r, c in layer:
            for y, x in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if 0 <= y < 4 and 0 <= x < 4 and g[y][x] != "#" and (y, x) not in dist:
                    dist[y, x] = dist[r, c] + 1
                    nxt.append((y, x))
                    if g[y][x] == ".":
                        show[y][x] = dist[y, x]
        if nxt:
            f.append(F(f"거리가 {dist[nxt[0]]}인 칸 {len(nxt)}개로 퍼졌습니다." + (" G에 닿았습니다. 처음 닿은 순간의 거리가 가장 짧은 거리입니다." if (3, 3) in nxt else ""), *board(show, {**{p: "in" for p in dist}, **{p: "on" for p in nxt}})))
        layer = [] if (3, 3) in nxt else nxt
    f.append(F("온 길을 거꾸로 따라가면 실제 길이 나옵니다.", *board(show, {p: "ok" for p in shortest_path(["".join(x) for x in g])})))
    return "물결처럼 퍼지기", "숫자는 출발점에서의 거리입니다.", f


TREE5 = {1: [230, 28], 2: [130, 90], 3: [330, 90], 4: [70, 152], 5: [190, 152]}
EDGE5 = [(1, 2), (1, 3), (2, 4), (2, 5)]


@add("c02")
def _():
    g, f = {1: [2, 3], 2: [4, 5], 3: [], 4: [], 5: []}, []
    st, out, seen = [1], [], [1]

    def see(n):
        f.append(F(n, ("스택", st or ["빔"], {len(st) - 1: "on"} if st else None), ("들어간 순서", seen, None), ("나온 순서", out or [""], None if out else {0: "gone"}), g=G(TREE5, [(a, b, "", "") for a, b in EDGE5], {**{x: "ok" for x in out}, **{x: "in" for x in st}, **({st[-1]: "on"} if st else {})})))
    see("1에서 시작합니다. 스택의 맨 위가 지금 있는 곳입니다.")
    while st:
        v = st[-1]
        n = next((x for x in g[v] if x not in seen), None)
        if n:
            st.append(n), seen.append(n)
            see(f"{v}에서 아직 가지 않은 {n}(으)로 내려갑니다.")
        else:
            out.append(st.pop())
            see(f"{v}에서 더 갈 곳이 없으므로 되돌아옵니다.")
    return "끝까지 갔다가 되돌아오기", "들어간 순서와 나온 순서는 어떻게 다를까요?", f


@add("c03")
def _():
    p = {"A": [120, 40], "B": [320, 40], "C": [320, 150], "D": [120, 150]}
    e, f = [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A")], []
    E = lambda es, bad=(): [(a, b, "", "no" if (a, b) in bad else "") for a, b in es]
    f.append(F("이웃끼리 다른 편이 되게 나눕니다. 색이 다르면 다른 편입니다.", g=G(p, E(e))))
    f.append(F("A를 첫째 편으로 정합니다.", g=G(p, E(e), {"A": "on"})))
    f.append(F("A의 이웃인 B와 D는 둘째 편이어야 합니다.", g=G(p, E(e), {"A": "on", "B": "ok", "D": "ok"})))
    f.append(F("B와 D의 이웃인 C는 첫째 편입니다. 모든 선의 양쪽이 다르므로 나눌 수 있습니다.", g=G(p, E(e), {"A": "on", "B": "ok", "D": "ok", "C": "on"})))
    t = {"A": [220, 30], "B": [330, 160], "C": [110, 160]}
    e = [("A", "B"), ("B", "C"), ("C", "A")]
    f.append(F("이번에는 셋이 서로 이어져 있습니다. A를 첫째 편, B와 C를 둘째 편으로 칠합니다.", g=G(t, E(e), {"A": "on", "B": "ok", "C": "ok"})))
    f.append(F("B와 C는 이웃인데 같은 편입니다. 고리의 길이가 홀수라서 어떻게 해도 나눌 수 없습니다.", g=G(t, E(e, [("B", "C")]), {"A": "on", "B": "ok", "C": "ok"})))
    return "이웃은 반대편으로", "네 명은 되는데 세 명은 왜 안 될까요?", f


@add("c04")
def _():
    cost = {"씻기": 3, "끓이기": 4, "썰기": 2, "볶기": 5, "담기": 1}
    p = {"씻기": [50, 50], "썰기": [165, 50], "끓이기": [110, 150], "볶기": [290, 100], "담기": [420, 100]}
    e = [("씻기", "썰기"), ("썰기", "볶기"), ("끓이기", "볶기"), ("볶기", "담기")]
    wait, start, fin, f = {k: sum(b == k for _, b in e) for k in cost}, {k: 0 for k in cost}, {}, []

    def see(n, on=None):
        f.append(F(n, ("할 일", list(cost), None), ("남은 앞일", [wait[k] for k in cost], {i: "in" for i, k in enumerate(cost) if wait[k] == 0 and k not in fin}), ("끝나는 시각", [fin.get(k) for k in cost], {i: "ok" for i, k in enumerate(cost) if k in fin}),
                   g=G(p, [(a, b, "", "on" if a == on else "") for a, b in e], {**{k: "ok" for k in fin}, **({on: "on"} if on else {})}, {k: f"{v}분" for k, v in cost.items()}, d=1)))
    see("화살표는 먼저 해야 하는 일을 뜻합니다. 남은 앞일이 0인 것부터 할 수 있습니다.")
    q = deque(k for k in cost if wait[k] == 0)
    while q:
        a = q.popleft()
        fin[a] = start[a] + cost[a]
        for x, b in e:
            if x == a:
                wait[b] -= 1
                start[b] = max(start[b], fin[a])
                if not wait[b]:
                    q.append(b)
        see(f"{a}: {start[a]}분에 시작해 {fin[a]}분에 끝납니다." + (" 썰기(5분)와 끓이기(4분)가 모두 끝나야 하므로 5분에 시작했습니다." if a == "볶기" else ""), a)
    see("여럿이 함께 하면 11분 만에 끝납니다. 가장 오래 걸리는 줄(씻기, 썰기, 볶기, 담기)이 전체 시간을 정합니다.")
    return "앞일이 끝난 것부터", "모두 합치면 15분, 함께 하면 몇 분일까요?", f


@add("c05")
def _():
    p = {"A": [70, 40], "B": [330, 40], "C": [70, 160], "D": [330, 160]}
    e = [("A", "B", 4), ("A", "C", 1), ("C", "B", 2), ("B", "D", 1), ("C", "D", 5)]
    INF, f = float("inf"), []
    d, via, done, h = {k: INF for k in p}, {}, [], [(0, "A")]
    d["A"] = 0
    sh = lambda x: "?" if x == INF else x

    def see(n, on=None):
        f.append(F(n, ("힙", [f"{k} {v}" for v, k in sorted(h)] or ["빔"], None), g=G(p, [(a, b, w, "on" if via.get(a) == b or via.get(b) == a else "") for a, b, w in e], {**{k: "ok" for k in done}, **({on: "on"} if on else {})}, {k: f"거리 {sh(v)}" for k, v in d.items()})))
    see("A에서 출발합니다. 다른 곳의 거리는 아직 모릅니다.")
    while h:
        x, a = heapq.heappop(h)
        if x > d[a]:
            see(f"힙에서 나온 {a}의 {x}은(는) 이미 더 짧은 {d[a]}을(를) 찾은 뒤의 낡은 기록입니다. 건너뜁니다.")
            continue
        better = []
        for u, v, w in e:
            for s, t in ((u, v), (v, u)):
                if s == a and x + w < d[t]:
                    better.append(f"{t} {sh(d[t])} → {x + w}")
                    d[t], via[t] = x + w, a
                    heapq.heappush(h, (x + w, t))
        done.append(a)
        see(f"가장 가까운 {a}의 거리를 {x}(으)로 확정합니다." + (f" 줄어든 거리: {', '.join(better)}" if better else " 더 줄어드는 곳은 없습니다."), a)
    see("굵은 선을 따라가면 가장 짧은 길입니다. D까지는 A, C, B, D로 가면 4입니다.")
    return "가장 가까운 곳부터 확정", "A에서 B로 바로 가면 4입니다. 더 싼 길이 있을까요?", f


@add("c06")
def _():
    g = [list(x) for x in (".#.", ".#.", "##.")]
    INF, f = 99, []
    d = {(r, c): INF for r in range(3) for c in range(3)}
    d[0, 0], q = 0, deque([(0, 0)])

    def see(n, on=None):
        rows = []
        for r in range(3):
            rows.append((f"{r}행", [("" if d[r, c] == INF else d[r, c]) for c in range(3)], {**{c: "no" for c in range(3) if g[r][c] == "#"}, **({on[1]: "on"} if on and on[0] == r else {})}))
        f.append(F(n, *rows, ("덱", [f"({r},{c})" for r, c in q] or ["빔"], None)))
    see("왼쪽 위에서 오른쪽 아래로 갑니다. 붉은 칸은 벽이고, 벽 하나를 부수는 비용은 1입니다.")
    while q:
        r, c = q.popleft()
        front, back = [], []
        for y, x in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if (y, x) in d:
                w = g[y][x] == "#"
                if d[r, c] + w < d[y, x]:
                    d[y, x] = d[r, c] + w
                    q.append((y, x)) if w else q.appendleft((y, x))
                    (back if w else front).append(f"({y},{x})")
        if front or back:
            see(f"({r},{c})에서 " + ", ".join(([f"빈칸 {' '.join(front)}은(는) 덱의 앞에"] if front else []) + ([f"벽 {' '.join(back)}은(는) 덱의 뒤에"] if back else [])) + " 넣습니다.", (r, c))
    see("오른쪽 아래까지 벽을 1개만 부수면 됩니다.", (2, 2))
    return "공짜는 앞에, 비용이 들면 뒤에", "숫자는 그 칸까지 부순 벽의 수입니다.", f


@add("c07")
def _():
    p = {"A": [60, 90], "B": [240, 30], "C": [240, 150], "D": [410, 90]}
    e = [("C", "D", 2), ("B", "C", -3), ("A", "C", 2), ("A", "B", 4)]
    INF, d, f = float("inf"), {"A": 0}, []
    see = lambda n, on=(): f.append(F(n, g=G(p, [(a, b, w, "on" if (a, b) in on else "") for a, b, w in e], {"A": "in"}, {k: f"{d.get(k, '?')}" for k in p}, d=1)))
    see("A에서 출발합니다. B에서 C로 가면 비용이 3 줄어듭니다. 선을 C-D, B-C, A-C, A-B 순서로 살핍니다.")
    for k in range(1, 5):
        ch = []
        for a, b, w in e:
            if d.get(a, INF) + w < d.get(b, INF):
                d[b] = d[a] + w
                ch.append((a, b))
        see(f"{k}바퀴: " + (", ".join(f"{b}이(가) {d[b]}(으)로" for a, b in ch) + " 바뀌었습니다." if ch else "바뀐 것이 없으므로 끝입니다. 만약 4바퀴째에도 바뀌면 음수 고리가 있다는 뜻입니다."), ch)
    return "모든 선을 되풀이해 살피기", "운이 나쁜 순서로 살펴도 V-1바퀴면 충분합니다.", f


@add("c08")
def _():
    from c08_floyd_warshall import INF
    n, f = 4, []
    d = [[0 if i == j else INF for j in range(n)] for i in range(n)]
    for a, b, w in [(0, 1, 3), (1, 2, 1), (0, 2, 7), (2, 3, 2), (3, 0, 4)]:
        d[a][b] = w
    sh = lambda ch, k: [(f"{i}에서", ["∞" if x == INF else x for x in d[i]], {**({j: "in" for j in range(n)} if i == k else {}), **({k: "in"} if k is not None else {}), **{j: "on" for (a, j) in ch if a == i}}) for i in range(n)]
    f.append(F("i행 j열은 i에서 j로 바로 가는 비용입니다. ∞는 길이 없다는 뜻입니다.", ("", [f"{j}로" for j in range(n)], {j: "gone" for j in range(n)}), *sh([], None)))
    for k in range(n):
        ch = []
        for i in range(n):
            for j in range(n):
                if d[i][k] + d[k][j] < d[i][j]:
                    d[i][j] = d[i][k] + d[k][j]
                    ch.append((i, j))
        f.append(F(f"이제 {k}번을 거쳐도 됩니다. " + (f"{k}행과 {k}열의 값을 더해 더 작아진 칸이 {len(ch)}개입니다." if ch else "더 작아지는 칸이 없습니다."), ("", [f"{j}로" for j in range(n)], {j: "gone" for j in range(n)}), *sh(ch, k)))
    return "거쳐 가는 점을 하나씩 허락하기", "색칠한 칸이 새로 짧아진 거리입니다.", f


@add("c09")
def _():
    p = {"A": [60, 40], "B": [240, 40], "C": [150, 160], "D": [400, 100]}
    e = sorted([(3, "A", "B"), (1, "A", "C"), (2, "B", "C"), (4, "B", "D"), (6, "C", "D")])
    label, st, f, total = {k: k for k in p}, {}, [], 0
    see = lambda n: f.append(F(n, ("비용", [w for w, _, _ in e], {i: st.get(x) for i, x in enumerate(e) if x in st}), g=G(p, [(a, b, w, st.get((w, a, b), "")) for w, a, b in e], {k: "ok" for k in p if list(label.values()).count(label[k]) > 1})))
    see("네 곳을 가장 싸게 모두 이으려고 합니다. 싼 선부터 봅니다.")
    for x in e:
        w, a, b = x
        if label[a] != label[b]:
            old = label[a]
            label.update({k: label[b] for k in p if label[k] == old})
            total += w
            st[x] = "on"
            see(f"{a}-{b}({w}): 떨어져 있으므로 잇습니다. 지금까지 {total}")
        else:
            st[x] = "no"
            see(f"{a}-{b}({w}): 이미 이어져 있으므로 건너뜁니다. 이으면 고리만 생깁니다.")
    return "싼 선부터, 고리는 빼고", "비용이 3인 선을 왜 고르지 않을까요?", f


@add("c10")
def _():
    p = {1: [50, 60], 2: [180, 60], 3: [300, 60], 5: [430, 60], 4: [180, 165]}
    e = [(1, 2, 3), (2, 3, 2), (3, 5, 4), (2, 4, 6)]
    from c10_tree_diameter import walk
    t = {i: [] for i in p}
    for a, b, w in e:
        t[a].append((b, w)), t[b].append((a, w))
    f = [F("가장 멀리 떨어진 두 점은 어디일까요? 선 위의 수는 길이입니다.", g=G(p, [(a, b, w, "") for a, b, w in e]))]
    d1, d2 = walk(t, 1)[1], walk(t, 4)[1]
    f.append(F("아무 점이나, 여기서는 1에서 모든 점까지의 거리를 잽니다.", g=G(p, [(a, b, w, "") for a, b, w in e], {1: "on"}, {k: str(v) for k, v in d1.items()})))
    f.append(F("가장 먼 점은 4와 5(거리 9)입니다. 둘 가운데 아무거나 골라도 됩니다. 4를 고릅니다.", g=G(p, [(a, b, w, "") for a, b, w in e], {1: "in", 4: "on"}, {k: str(v) for k, v in d1.items()})))
    f.append(F("4에서 다시 거리를 재면 가장 먼 점은 5, 거리는 12입니다. 이것이 지름입니다.", g=G(p, [(a, b, w, "on" if a != 1 else "") for a, b, w in e], {4: "ok", 5: "ok"}, {k: str(v) for k, v in d2.items()})))
    return "두 번 훑어 지름 찾기", "모든 쌍을 재지 않고 가장 먼 두 점을 찾을 수 있을까요?", f


@add("c11")
def _():
    p = {0: [230, 26], 1: [130, 78], 2: [340, 78], 3: [70, 130], 4: [190, 130], 5: [340, 130], 6: [70, 182]}
    par = {1: 0, 2: 0, 3: 1, 4: 1, 5: 2, 6: 3}
    g = lambda s: G(p, [(b, a, "", "") for a, b in par.items()], s)
    up = ("번호", list(range(7)), {i: "gone" for i in range(7)}), ("1칸 위", [0, 0, 0, 1, 1, 2, 3], None), ("2칸 위", [0, 0, 0, 0, 0, 0, 1], None)
    f = [F("각 점에서 1칸 위와 2칸 위의 조상을 적어 두었습니다. 2칸 위는 1칸 위의 1칸 위입니다.", *up, g=g({}))]
    f.append(F("6과 5의 공통 조상을 찾습니다. 6의 깊이는 3, 5의 깊이는 2입니다.", *up, g=g({6: "on", 5: "on"})))
    f.append(F("깊은 6을 1칸 올려 깊이를 맞춥니다. 이제 3과 5입니다.", *up, g=g({6: "dim", 3: "on", 5: "on"})))
    f.append(F("2칸 위는 둘 다 0입니다. 같으므로 너무 많이 올라간 것일 수 있어 뛰지 않습니다.", *up, g=g({3: "on", 5: "on", 0: "in"})))
    f.append(F("1칸 위는 1과 2로 서로 다릅니다. 함께 1칸 올라갑니다.", *up, g=g({3: "dim", 5: "dim", 1: "on", 2: "on"})))
    f.append(F("더 뛸 걸음이 없습니다. 바로 위인 0이 답입니다.", *up, g=g({1: "on", 2: "on", 0: "ok"})))
    return "함께 뛰어올라 만나기 직전에 멈추기", "한 칸씩 오르지 않고 공통 조상을 찾습니다.", f


@add("d01")
def _():
    a, s, f = [2, 5, 1, 4, 3], [0], []
    f.append(F("맨 앞에 0을 하나 두고 시작합니다.", ("값", a, None), ("누적합", [0] + [""] * 5, {0: "on"})))
    for i, x in enumerate(a):
        s.append(s[-1] + x)
        f.append(F(f"{s[-2]} + {x} = {s[-1]}", ("값", a, {i: "on"}), ("누적합", s + [""] * (5 - len(s) + 1), {i: "in", i + 1: "on"})))
    f.append(F("1번부터 3번까지(5, 1, 4)의 합은 12 - 2 = 10. 뺄셈 한 번입니다.", ("값", a, {1: "ok", 2: "ok", 3: "ok"}), ("누적합", s, {1: "on", 4: "on"})))
    f.append(F("나머지로 생각하기: 3으로 나눈 나머지가 같은 두 곳을 빼면 3의 배수입니다. 0, 12, 15의 나머지가 0이므로 2+5+1+4와 3은 3의 배수입니다.", ("누적합", s, {0: "ok", 4: "ok", 5: "ok"}), ("3의 나머지", [x % 3 for x in s], {0: "ok", 4: "ok", 5: "ok"})))
    return "뺄셈 한 번으로 구간의 합", "질문이 만 개라도 더하기는 한 번만 합니다.", f


@add("d02")
def _():
    a, T, l, tot, cnt, f = [2, 3, 4, 2, 7], 9, 0, 0, 0, []
    see = lambda n, r, ok=False: f.append(F(n, ("값", a, {**{i: "dim" for i in range(l)}, **{i: "ok" if ok else "on" for i in range(l, r + 1)}}), ("합", [tot], None), ("찾은 수", [cnt], None)))
    see("합이 9인 이어진 구간을 셉니다.", -1)
    for r, x in enumerate(a):
        tot += x
        see(f"오른쪽을 늘려 {x}을(를) 더합니다. 합은 {tot}", r)
        while tot > T:
            tot -= a[l]
            l += 1
            see(f"9보다 크므로 왼쪽의 {a[l - 1]}을(를) 뺍니다. 합은 {tot}", r)
        if tot == T:
            cnt += 1
            see(f"9입니다. {cnt}번째로 찾았습니다.", r, True)
    return "늘리고 당기기", "왼쪽 끝도 오른쪽 끝도 뒤로 가지 않습니다.", f


@add("d03")
def _():
    a, k, q, out, f = [1, 5, 2, 4, 3, 6], 3, deque(), [], []
    see = lambda n, i: f.append(F(n, ("값", a, {**{j: "in" for j in range(max(0, i - k + 1), i + 1)}, **({i: "on"} if i >= 0 else {})}), ("덱", [a[j] for j in q] or ["빔"], {0: "ok"} if q else None), ("창의 최댓값", out or [""], None if out else {0: "gone"})))
    see("크기가 3인 창을 한 칸씩 옮기며 최댓값을 구합니다.", -1)
    for i, x in enumerate(a):
        gone = []
        while q and a[q[-1]] <= x:
            gone.append(a[q.pop()])
        q.append(i)
        old = a[q.popleft()] if q[0] <= i - k else None
        if i >= k - 1:
            out.append(a[q[0]])
        see(f"{x}이(가) 들어옵니다." + (f" 더 작은 {', '.join(map(str, gone))}은(는) 다시는 최댓값이 될 수 없어 버립니다." if gone else "") + (f" 창 밖으로 나간 {old}을(를) 앞에서 뺍니다." if old else "") + (f" 맨 앞의 {out[-1]}이(가) 최댓값입니다." if out else ""), i)
    return "쓸모없는 값은 바로 버리기", "덱의 맨 앞이 언제나 최댓값인 까닭은?", f


@add("d04")
def _():
    w, lo, hi, f = [7, 2, 5, 10, 8], 9, 32, []

    def groups(x):
        out = [[]]
        for v in w:
            if sum(out[-1]) + v > x:
                out.append([])
            out[-1].append(v)
        return out
    f.append(F("책 다섯 권을 순서대로 두 묶음 이하로 나눕니다. 가장 무거운 묶음을 가장 가볍게 하려면? 9는 10짜리 책 때문에 안 되고, 32는 한 묶음으로 됩니다.", ("책", w, None), ("안 됨, 됨", [lo, hi], {0: "no", 1: "ok"})))
    while hi - lo > 1:
        mid = (lo + hi) // 2
        gs = groups(mid)
        ok = len(gs) <= 2
        lo, hi = (lo, mid) if ok else (mid, hi)
        f.append(F(f"한도를 {mid}(으)로 하면 {len(gs)}묶음. {'됩니다. 더 줄여 봅니다.' if ok else '안 됩니다. 더 늘려야 합니다.'}", *[(f"{i}묶음", x, {j: ("on", "in")[i % 2] for j in range(len(x))}) for i, x in enumerate(gs, 1)], ("안 됨, 됨", [lo, hi], {0: "no", 1: "ok"})))
    f.append(F(f"안 되는 {lo}와(과) 되는 {hi}이(가) 이웃했습니다. 답은 {hi}입니다.", *[(f"{i}묶음", x, {j: "ok" for j in range(len(x))}) for i, x in enumerate(groups(hi), 1)], ("안 됨, 됨", [lo, hi], {0: "no", 1: "ok"})))
    return "안 되는 값과 되는 값 사이 좁히기", "답을 직접 구하지 않고 '이만큼이면 될까?'만 묻습니다.", f


@add("d05")
def _():
    m, f, free, st = sorted([(0, 2), (1, 5), (4, 6), (3, 8), (7, 8)], key=lambda x: (x[1], x[0])), [], 0, {}
    see = lambda n: f.append(F(n, ("시각", list(range(8)), {i: "gone" for i in range(8)}), *[(f"{s}~{e}시", ["■" if s <= t < e else "" for t in range(8)], {t: st.get((s, e), "in") for t in range(s, e)}) for s, e in m]))
    see("끝나는 시각이 빠른 순서로 늘어놓았습니다. 겹치지 않게 가장 많이 고릅니다.")
    for s, e in m:
        ok = s >= free
        st[s, e] = "ok" if ok else "no"
        see(f"{s}~{e}시: " + ("앞의 것과 겹치지 않으므로 고릅니다." if ok else f"{free}시까지 자리가 차 있어 버립니다."))
        free = e if ok else free
    return "일찍 끝나는 것부터", "가장 일찍 끝나는 것을 고르면 왜 손해가 없을까요?", f


@add("e01")
def _():
    n, st, f = 30, {}, []
    see = lambda t: f.append(F(t, *[("", list(range(i, i + 10)), {j: st.get(i + j, "") for j in range(10)}) for i in (1, 11, 21)]))
    st[1] = "dim"
    see("1부터 30까지 적습니다. 1은 소수가 아닙니다.")
    for p in range(2, 6):
        if st.get(p) == "dim":
            continue
        st[p] = "on"
        new = [x for x in range(p * p, n + 1, p) if st.get(x) != "dim"]
        for x in new:
            st[x] = "no"
        see(f"{p}은(는) 소수입니다. {p}×{p} = {p * p}부터 {p}의 배수를 지웁니다. 새로 지운 수는 {len(new)}개입니다.")
        for x in new:
            st[x] = "dim"
        st[p] = "ok"
    for x in range(2, n + 1):
        if st.get(x) != "dim":
            st[x] = "ok"
    see("다음 소수 7은 7×7 = 49가 30보다 크므로 멈춥니다. 남은 10개가 모두 소수입니다.")
    return "배수 지우기", "왜 5까지만 지워도 30까지의 소수가 모두 나올까요?", f


@add("e02")
def _():
    a, b, f = 48, 18, []
    f.append(F("48과 18의 최대공약수를 구합니다.", ("a, b", [a, b], {0: "on", 1: "in"})))
    while b:
        q, r = divmod(a, b)
        f.append(F(f"{a} = {b} × {q} + {r}. " + (f"{a}와(과) {b}을(를) 모두 나누는 수는 {r}도 나눕니다. 그래서 ({b}, {r})로 바꾸어도 최대공약수는 같습니다." if r else f"나머지가 0이므로 {b}이(가) 최대공약수입니다."), ("a, b", [a, b], {0: "on", 1: "ok" if not r else "in"}), ("몫, 나머지", [q, r], None)))
        a, b = b, r
    f.append(F("거꾸로 올라가면 6 = 18 - 12 × 1, 그리고 12 = 48 - 18 × 2 이므로 6 = 48 × (-1) + 18 × 3 입니다.", ("48, 18의 계수", [-1, 3], {0: "ok", 1: "ok"})))
    return "나머지로 바꾸어 가기", "큰 수를 약수로 나누어 보지 않고도 구할 수 있습니다.", f


@add("e03")
def _():
    f, out, a, e, k = [], 1, 7, 13, 0
    bits = [int(x) for x in "1101"]
    f.append(F("7의 13제곱을 100으로 나눈 나머지를 구합니다. 13을 2진수로 쓰면 1101입니다.", ("자리의 값", [8, 4, 2, 1], None), ("13의 2진수", bits, None)))
    while e:
        use = e & 1
        old = out
        out = out * a % 100 if use else out
        f.append(F(f"{1 << k}의 자리는 {use}. " + (f"7^{1 << k} = {a}(나머지)을 곱합니다. {old} × {a} → {out}" if use else "곱하지 않고 넘어갑니다."), ("자리의 값", [8, 4, 2, 1], {3 - k: "on"}), ("13의 2진수", bits, {3 - k: "on"}), ("지금 거듭제곱", [a], None), ("답", [out], {0: "ok"} if use else None)))
        a, e, k = a * a % 100, e >> 1, k + 1
    assert out == 7 ** 13 % 100
    f.append(F(f"곱셈 열세 번 대신 일곱 번으로 끝났습니다. 답은 {out}입니다. 지수가 10억이어도 60번쯤이면 됩니다.", ("답", [out], {0: "ok"})))
    return "지수를 2진수로 쪼개기", "7을 열세 번 곱하지 않고 구할 수 있을까요?", f


@add("e04")
def _():
    from math import factorial
    left, out, k, f = [1, 2, 3, 4], [], 9, []
    f.append(F("1, 2, 3, 4로 만든 순열 24개 가운데 9번째(0부터)는 무엇일까요?", ("남은 수", left[:], None)))
    while left:
        b = factorial(len(left) - 1)
        i, r = divmod(k, b)
        f.append(F(f"맨 앞을 정하면 뒤는 {b}가지입니다. {k} ÷ {b} = 몫 {i}, 나머지 {r}. 남은 수 가운데 {i}번을 고릅니다.", ("남은 수", left[:], {i: "on"}), ("정한 수", out or [""], None if out else {0: "gone"})))
        out.append(left.pop(i))
        k = r
    f.append(F("9번째 순열은 2 3 4 1입니다. 앞의 것을 하나도 만들지 않고 찾았습니다.", ("정한 수", out, {i: "ok" for i in range(4)})))
    return "묶음째 건너뛰기", "앞의 아홉 개를 만들지 않고 바로 찾습니다.", f


@add("f01")
def _():
    items, L, f = [(2, 4), (3, 6), (4, 7)], 7, []
    dp = [0] * (L + 1)
    f.append(F("아직 물건이 없으므로 가치는 모두 0입니다. 칸은 배낭의 한도입니다.", ("한도", list(range(L + 1)), {i: "gone" for i in range(L + 1)}), ("가치", dp[:], None)))
    for w, v in items:
        old = dp[:]
        for x in range(L, w - 1, -1):
            dp[x] = max(dp[x], dp[x - w] + v)
        ch = {i: "on" for i in range(L + 1) if dp[i] != old[i]}
        f.append(F(f"무게 {w}, 가치 {v}인 물건을 더합니다. 예를 들어 한도 7은 '넣지 않으면 {old[7]}'과 '넣으면 한도 {7 - w}의 {old[7 - w]} + {v} = {old[7 - w] + v}' 가운데 큰 쪽입니다.", ("한도", list(range(L + 1)), {i: "gone" for i in range(L + 1)}), ("더하기 전", old, {7 - w: "in", 7: "in"}), ("더한 뒤", dp[:], ch)))
    f.append(F("한도 7의 답은 13입니다. 무게 3과 4인 물건을 고른 것입니다.", ("한도", list(range(L + 1)), {i: "gone" for i in range(L + 1)}), ("가치", dp[:], {7: "ok"})))
    return "넣을까, 말까", "더하기 전의 줄만 보면 새 줄을 채울 수 있습니다.", f


@add("f02")
def _():
    a, b = "ACAY", "CAPA"
    dp, f = [[0] * 5 for _ in range(5)], []
    head = ("", ["", "·"] + list(b), {i: "gone" for i in range(6)})
    rows = lambda i0, on, path=(): [head] + [("", [("·" + a)[i]] + [dp[i][j] if i <= i0 else "" for j in range(5)], {0: "gone", **{j + 1: "ok" for (r, j) in path if r == i}, **{j + 1: "on" for j in on if i == i0}}) for i in range(5)]
    f.append(F("ACAY와 CAPA의 가장 긴 공통 수열을 찾습니다. 빈 문자열과의 답은 0입니다.", *rows(0, [])))
    for i in range(1, 5):
        same = []
        for j in range(1, 5):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
                same.append(j)
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
        f.append(F(f"{a[i - 1]}의 줄: " + (f"글자가 같은 칸(색칠)은 왼쪽 위 대각선의 값에 1을 더합니다. 다른 칸은 위와 왼쪽 가운데 큰 값입니다." if same else "같은 글자가 없으므로 위와 왼쪽 가운데 큰 값을 그대로 가져옵니다."), *rows(i, same)))
    i, j, path, word = 4, 4, [], ""
    while i and j:
        if a[i - 1] == b[j - 1]:
            path.append((i, j))
            word = a[i - 1] + word
            i, j = i - 1, j - 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    f.append(F(f"오른쪽 아래에서 거꾸로 따라가면 글자가 같았던 칸에서 {word}를 얻습니다. 길이는 {dp[4][4]}입니다.", *rows(4, [], path)))
    return "두 문자열을 견주는 표", "같으면 대각선, 다르면 위나 왼쪽.", f


@add("f03")
def _():
    g = [[1, 1, 1, 0], [1, 1, 1, 1], [0, 1, 1, 1], [1, 1, 1, 1]]
    d, f = [[""] * 4 for _ in range(4)], []
    see = lambda n, m=None: f.append(F(n, *[(("원래 표" if r < 0 else f"{r + 1}행"), row, mk) for r, row, mk in [(r, d[r], {c: k for (y, c), k in (m or {}).items() if y == r}) for r in range(4)]]))
    f.append(F("1로만 된 가장 큰 정사각형을 찾습니다.", *[(f"{r + 1}행", row, {c: "in" for c in range(4) if row[c]}) for r, row in enumerate(g)]))
    for r in range(4):
        for c in range(4):
            near = [d[y][x] if y >= 0 and x >= 0 else 0 for y, x in ((r - 1, c), (r, c - 1), (r - 1, c - 1))]
            d[r][c] = 1 + min(near) if g[r][c] else 0
        if r == 0:
            see("각 칸에 '이 칸이 오른쪽 아래 모서리인 가장 큰 정사각형의 한 변'을 적습니다. 첫 줄은 그대로입니다.", {(0, c): "on" for c in range(4)})
        elif r == 1:
            see("둘째 줄: 위, 왼쪽, 왼쪽 위 가운데 가장 작은 값에 1을 더합니다. 셋이 모두 1이면 2가 됩니다.", {(1, 1): "on", (0, 0): "in", (0, 1): "in", (1, 0): "in"})
        else:
            see(f"{r + 1}째 줄을 채웠습니다." + (" 이웃이 1, 0, 1이면 가장 작은 0 때문에 1에 머뭅니다." if r == 2 else ""), {(r, c): "on" for c in range(4)})
    see("가장 큰 값 3이 답입니다. 오른쪽 아래 모서리가 이 칸인 3×3 정사각형이 있습니다.", {(y, x): "ok" for y in (1, 2, 3) for x in (1, 2, 3)})
    return "세 이웃의 가장 작은 값에 1 더하기", "가장 큰 정사각형을 한 번만 훑어 찾을 수 있을까요?", f


@add("f04")
def _():
    c = [[0, 10, 15, 20], [5, 0, 9, 10], [6, 13, 0, 12], [8, 8, 9, 0]]
    INF, f = float("inf"), []
    dp = {(1, 0): 0}
    f.append(F("도시 0, 1, 2, 3을 한 번씩 들르고 돌아옵니다. 들른 곳을 2진수 네 자리로 적습니다. 오른쪽 끝이 0번입니다.", ("도시", [3, 2, 1, 0], None), ("들른 곳", [0, 0, 0, 1], {3: "on"})))
    for size in (2, 3, 4):
        new = {}
        for (seen, here), v in dp.items():
            if seen.bit_count() == size - 1:
                for t in range(4):
                    if not seen >> t & 1:
                        k = seen | 1 << t, t
                        new[k] = min(new.get(k, INF), v + c[here][t])
        dp.update(new)
        ks = sorted(new)
        extra = {2: "0번에서 한 곳을 더 들른 상태가 3가지입니다.", 3: "들른 곳이 같아도 지금 있는 곳이 다르면 다른 상태입니다. 모두 6가지입니다.", 4: "0123과 0213처럼 순서만 다른 길은 더 싼 것 하나만 남습니다. 그래서 순열을 모두 볼 필요가 없습니다."}[size]
        f.append(F(extra, ("들른 곳", [f"{s:04b}" for s, _ in ks], {i: "in" for i in range(len(ks))}), ("지금 있는 곳", [h for _, h in ks], None), ("비용", [new[k] for k in ks], None)))
    back = [dp[15, i] + c[i][0] for i in (1, 2, 3)]
    f.append(F(f"마지막으로 0번에 돌아오는 비용을 더합니다. 가장 싼 {min(back)}이 답입니다.", ("지금 있는 곳", [1, 2, 3], None), ("돌아온 비용", back, {back.index(min(back)): "ok"})))
    assert min(back) == 35
    return "순서는 잊고, 들른 곳만 기억하기", "들른 순서가 달라도 앞으로 할 일은 같습니다.", f


@add("g01")
def _():
    from g01_kmp import failure
    t, w, f, k = "abacababab", "abab", [], 0
    fail = failure(w)
    f.append(F("찾는 말의 앞과 뒤가 얼마나 같은지 먼저 적어 둡니다. abab는 앞의 ab와 뒤의 ab가 같으므로 2입니다.", ("찾는 말", list(w), None), ("같은 길이", fail, None)))

    def see(n, i, m):
        s = i - m + 1
        f.append(F(n, ("글", list(t), {**{j: "in" for j in range(s, i + 1)}, i: "on"}), ("찾는 말", [""] * s + list(w), {**{j: "gone" for j in range(s)}, **{j: "ok" for j in range(s, i + 1)}})))
    for i, ch in enumerate(t):
        while k and ch != w[k]:
            old = k
            k = fail[k - 1]
            f.append(F(f"{i}번 글자 {ch}이(가) 다릅니다. 맞았던 {old}글자 가운데 앞뒤가 같은 {k}글자는 이미 맞은 셈입니다. 말을 {old - k}칸 밉니다.", ("글", list(t), {i: "no"}), ("찾는 말", [""] * (i - k) + list(w), {**{j: "gone" for j in range(i - k)}, **{j: "ok" for j in range(i - k, i)}})))
        if ch == w[k]:
            k += 1
            if k in (3, 4) or i == 0:
                see(f"{k}글자가 맞았습니다." + (f" {i - 3}번에서 찾았습니다!" if k == 4 else ""), i, k)
        if k == len(w):
            k = fail[k - 1]
            if i < len(t) - 1:
                see(f"겹쳐서 나올 수도 있으므로, 앞뒤가 같은 {k}글자를 남기고 이어서 봅니다.", i, k)
    return "맞은 만큼은 다시 보지 않기", "틀렸을 때 처음부터 다시 견주어야 할까요?", f


@add("h01")
def _():
    from h01_ccw_geometry import cross
    pts = {"A": (0, 0), "B": (4, 0), "C": (4, 3), "D": (0, 3), "E": (2, 1), "F": (1, 2)}
    p = {k: [70 + 80 * x, 200 - 58 * y] for k, (x, y) in pts.items()}
    f = [F("여섯 점을 모두 감싸는 가장 작은 울타리를 만듭니다. x가 작은 점부터 차례로 봅니다.", g=G(p, []))]

    def half(order, base, name):
        st = []
        for k in order:
            while len(st) > 1 and cross(pts[st[-2]], pts[st[-1]], pts[k]) <= 0:
                f.append(F(f"{st[-2]}, {st[-1]}, {k}: 왼쪽으로 꺾지 않습니다. {st[-1]}은(는) 안쪽 점이므로 뺍니다.", g=G(p, base + [(a, b, "", "on") for a, b in zip(st, st[1:])] + [(st[-1], k, "", "no")], {st[-1]: "no", k: "on"})))
                st.pop()
            st.append(k)
            if len(st) > 1:
                f.append(F(f"{name}: {st[-2]}에서 {k}(으)로 잇습니다.", g=G(p, base + [(a, b, "", "on") for a, b in zip(st, st[1:])], {**{x: "in" for x in st}, k: "on"})))
        return st
    order = sorted(pts, key=pts.get)
    low = half(order, [], "아래쪽")
    base = [(a, b, "", "ok") for a, b in zip(low, low[1:])]
    up = half(order[::-1], base, "위쪽")
    f.append(F("아래쪽과 위쪽을 합치면 울타리가 완성됩니다. E와 F는 안쪽에 있습니다.", g=G(p, base + [(a, b, "", "ok") for a, b in zip(up, up[1:])], {x: "ok" for x in low + up})))
    return "왼쪽으로만 꺾어 울타리 만들기", "오른쪽으로 꺾이면 가운데 점은 울타리가 아닙니다.", f


if __name__ == "__main__":
    print({k: len(v["f"]) for k, v in STEPS.items()}, len(STEPS))
