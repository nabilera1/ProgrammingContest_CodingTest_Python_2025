from kit import *

def small(r):
    return "".join(r.choice("()[]a") for _ in range(r.randint(1, 7)))
def good(r, n):
    s = []; o = []
    while len(s) < n:
        if o and r.random() < .5: s.append(o.pop())
        else:
            a = r.choice(["()", "[]", "{}"]); s.append(a[0]); o.append(a[1])
    return "".join(s) + "".join(reversed(o))
def cases():
    r = Random(501)
    for t in ("a", ")", "(", "([)]"): yield 0, t
    g = good(r, 1000); yield 0, g
    yield 0, "(" * 100000 + ")" * 100000
    yield 0, "(" * 100000 + ")" * 99999
    g = good(r, 150000); yield 0, g[:100000] + "x" + g[100000:]
    yield 0, g[:99999] + "]" + g[99999:]
def brute(t):
    import re
    def rest(s):
        s = re.sub("[a-z]", "", s)
        while True:
            u = s.replace("()", "").replace("[]", "").replace("{}", "")
            if u == s: return s
            s = u
    for i in range(1, len(t) + 1):
        if any(c in ")]}" for c in rest(t[:i])): return str(i)
    return str(len(t) + 1) if rest(t) else "OK"
