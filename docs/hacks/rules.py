"""반례 찾기에서 넣은 입력이 문제의 조건에 맞는지 확인한다. 손으로 넣는 작은 입력만 받는다."""


class Bad(Exception):
    """조건에 맞지 않는 입력. 이유를 글로 알려 준다"""


def need(ok, why):
    if not ok:
        raise Bad(why)


def numbers(line, count, low, high, name):
    parts = line.split()
    need(len(parts) == count, f"{name}: 수가 {count}개여야 하는데 {len(parts)}개입니다.")
    need(all(p.lstrip("-").isdigit() for p in parts), f"{name}: 정수만 넣을 수 있습니다.")
    values = [int(p) for p in parts]
    need(all(low <= v <= high for v in values), f"{name}: {low} 이상 {high} 이하여야 합니다.")
    return values


def table(lines, count, width, low, high, name):
    need(len(lines) == count, f"{name}: {count}줄이어야 하는데 {len(lines)}줄입니다.")
    return [numbers(x, width, low, high, f"{name} {i}번째 줄") for i, x in enumerate(lines, 1)]


def one_list(extra_low, extra_high, low, high, second, n_low=1):
    """첫 줄에 N과 다른 수 하나, 둘째 줄에 수 N개가 오는 문제"""
    def rule(lines):
        n, _ = numbers(lines[0], 2, 0, 10**12, "첫째 줄")
        need(n_low <= n <= 200, f"N은 {n_low} 이상이어야 하고, 여기서는 200까지만 넣을 수 있습니다.")
        numbers(lines[0].split()[1], 1, extra_low, extra_high, second)
        need(len(lines) == 2, "두 줄이어야 합니다.")
        numbers(lines[1], n, low, high, "둘째 줄")
    return rule


def plain_list(n_low, n_high, low, high):
    def rule(lines):
        n = numbers(lines[0], 1, n_low, n_high, "N")[0]
        need(len(lines) == 2, "두 줄이어야 합니다.")
        numbers(lines[1], n, low, high, "둘째 줄")
    return rule


def text(lines):
    need(len(lines) == 1 and 1 <= len(lines[0]) <= 200, "한 줄에 1~200자를 넣으세요.")
    need(all(c in "()[]{}" or "a" <= c <= "z" for c in lines[0]), "괄호와 영어 소문자만 넣을 수 있습니다.")


def books(lines):
    n = numbers(lines[0], 1, 1, 100, "N")[0]
    need(all(s < e for s, e in table(lines[1:], n, 2, 0, 10**9, "신청")), "시작 시각이 끝나는 시각보다 작아야 합니다.")


def tasks(lines):
    n = numbers(lines[0], 1, 1, 100, "N")[0]
    table(lines[1:], n, 2, 1, 1000, "과제")


def maze(lines):
    r, c = numbers(lines[0], 2, 1, 30, "첫째 줄")
    need(len(lines) == r + 1, f"미로가 {r}줄이어야 합니다.")
    need(all(len(x) == c and set(x) <= {".", "#"} for x in lines[1:]), f"미로의 각 줄은 . 과 # 으로 된 {c}칸이어야 합니다.")
    need(lines[1][0] == "." and lines[-1][-1] == ".", "시작 칸과 끝 칸은 빈칸이어야 합니다.")


def candy(lines):
    r, c = numbers(lines[0], 2, 1, 30, "첫째 줄")
    table(lines[1:], r, c, -1000, 1000, "사탕")


def bag(lines):
    n, w = numbers(lines[0], 2, 1, 10000, "첫째 줄")
    need(n <= 100, "N은 100 이하여야 합니다.")
    table(lines[1:], n, 2, 1, 10000, "물건")


def buses(lines):
    n, m, k = numbers(lines[0], 3, 0, 1000, "첫째 줄")
    need(2 <= n <= 100 and 1 <= m <= 300 and k <= 5, "N은 2~100, M은 1~300, K는 0~5로 넣으세요.")
    for a, b, w in table(lines[1:], m, 3, 1, 100000, "노선"):
        need(a <= n and b <= n, "도시 번호는 N 이하여야 합니다.")


def tree(lines):
    n = numbers(lines[0], 1, 1, 200, "N")[0]
    group = list(range(n + 1))
    for a, b, w in table(lines[1:], n - 1, 3, 1, 10000, "복도"):
        need(a <= n and b <= n, "교실 번호는 N 이하여야 합니다.")
        need(group[a] != group[b], "두 교실을 오가는 길은 하나뿐이어야 합니다.")
        group = [group[a] if g == group[b] else g for g in group]


RULES = {
    "0402": one_list(1, 10**12, 1, 10**6, "S"), "0501": text, "0102": one_list(1, 1000, 1, 10**9, "K", 2),
    "0701": books, "0703": tasks, "0901": plain_list(2, 16, 1, 10**6), "1003": maze, "1102": candy,
    "1201": bag, "1202": plain_list(1, 200, 1, 10**6), "1303": buses, "1601": tree,
}


def verify(pid, given):
    """조건에 맞으면 None, 아니면 이유"""
    lines = [x.rstrip() for x in given.strip("\n").split("\n")]
    try:
        need(given.strip() != "", "입력이 비어 있습니다.")
        RULES[pid](lines)
    except Bad as e:
        return str(e)
    return None
