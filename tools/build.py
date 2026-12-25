"""문제의 정답 출력을 만들고 검증한다. 저장소 맨 위 폴더에서 실행한다.

    python tools/build.py            모든 문제를 검증하고 docs/data.json 을 만든다
    python tools/build.py 0402 0701  고른 문제만 검증한다 (data.json 은 만들지 않는다)
    python tools/build.py atlas      알고리즘 도감만 검증하고 docs/atlas.json 을 만든다

검증: 작은 무작위 입력 300개에서 정답 코드와 완전 탐색(brute)의 답이 같은지, 채점 입력에서 오래 걸리지 않는지 확인한다.
"""

import importlib
import json
import re
import subprocess
import sys
import time
from io import BytesIO, StringIO, TextIOWrapper
from pathlib import Path
from random import Random
from zlib import crc32

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
sys.path.insert(0, str(DOCS / "tests"))
sys.dont_write_bytecode = True


def run(code, text):
    """코드를 이 프로세스에서 실행하고 출력을 돌려준다"""
    old = sys.stdin, sys.stdout
    sys.stdin, sys.stdout = TextIOWrapper(BytesIO((text + "\n").encode()), encoding="utf-8"), StringIO()
    try:
        exec(code, {"__name__": "__main__"})
        return "\n".join(x.rstrip() for x in sys.stdout.getvalue().rstrip().split("\n"))
    finally:
        sys.stdin, sys.stdout = old


def read_problem(path):
    _, head, body = path.read_text(encoding="utf-8").split("---\n", 2)
    meta = {"title": re.search(r"title: (.*)", head)[1], "level": int(re.search(r"level: (\d)", head)[1]),
            "points": [[int(a), b] for a, b in re.findall(r"points: (\d+) (.*)", head)]}
    examples = re.findall(r"### 예제\n\n```text\n(.*?)\n```", body, re.S)
    return meta, examples


def check(path):
    pid = path.stem
    meta, examples = read_problem(path)
    kit = importlib.import_module(pid)
    code = compile((DOCS / "solutions" / f"{pid}.py").read_text(encoding="utf-8"), pid, "exec")
    r = Random(int(pid))
    tries = [kit.small(r) for _ in range(300)] + examples
    for text in tries:
        got, want = run(code, text), "\n".join(x.rstrip() for x in kit.brute(text).rstrip().split("\n"))
        assert got == want, f"{pid} 답이 다름\n[입력]\n{text}\n[정답 코드]\n{got}\n[완전 탐색]\n{want}"
    outs, slow, groups = [], 0, set()
    for group, text in kit.cases():
        start = time.time()
        outs.append([group, run(code, text)])
        slow = max(slow, time.time() - start)
        groups.add(group)
    assert groups == set(range(len(meta["points"]))), f"{pid} 부분문제 번호 {groups}"
    assert sum(p for p, _ in meta["points"]) == 100 and outs == sorted(outs, key=lambda x: x[0]), pid
    print(f"{pid} {meta['title']}: 작은 입력 {len(set(tries))}종, 채점 {len(outs)}개, 가장 느린 {slow:.2f}초")
    # 긴 출력은 길이와 검사 값만 저장한다. 틀렸을 때 보여 줄 기대 출력은 브라우저가 정답 코드로 다시 만든다
    outs = [[g, o if len(o) < 200 else [len(o), crc32(o.encode())]] for g, o in outs]
    return {**meta, "examples": [[e, run(code, e)] for e in examples], "outs": outs}


def check_hacks():
    """틀린 코드가 예제는 통과하고, 조건에 맞는 어떤 작은 입력에서는 틀리는지 확인한다"""
    sys.path.insert(0, str(DOCS / "hacks"))
    from rules import RULES, verify
    result = {}
    for path in sorted((DOCS / "hacks").glob("[0-9]*.py")):
        pid, text = path.stem, path.read_text(encoding="utf-8")
        wrong = compile(text, pid, "exec")
        right = compile((DOCS / "solutions" / f"{pid}.py").read_text(encoding="utf-8"), pid, "exec")
        kit, r = importlib.import_module(pid), Random(7)
        _, examples = read_problem(DOCS / "problems" / f"{pid}.md")
        for e in examples:
            assert verify(pid, e) is None and run(wrong, e) == run(right, e), f"{pid} 예제에서 이미 틀림"
        found = 0
        for _ in range(3000):
            text_in = kit.small(r)
            assert verify(pid, text_in) is None, (pid, text_in, verify(pid, text_in))
            found += run(wrong, text_in) != run(right, text_in)
        assert found, f"{pid} 반례를 찾지 못함"
        title, hint = re.search(r"# 제목: (.*)", text)[1], re.search(r"# 귀띔: (.*)", text)[1]
        result[pid] = {"title": title, "hint": hint}
        print(f"틀린 코드 {pid} {title}: 무작위 입력 3000개 가운데 {found}개가 반례")
    assert set(result) == set(RULES)
    return result


def check_pages():
    """본문의 파이썬 코드 바로 뒤에 결과(text)가 있으면 실제로 실행해 견준다"""
    count = 0
    for path in sorted([*(DOCS / "units").glob("*.md"), *(DOCS / "guide").glob("*.md")]):
        for code, want in re.findall(r"```python\n(.*?)```\n\n```text\n(.*?)```", path.read_text(encoding="utf-8"), re.S):
            got = run(compile(code, path.name, "exec"), "")
            assert got == want.rstrip(), f"{path.name}\n{code}\n[실제]\n{got}\n[원고]\n{want}"
            count += 1
    print("본문 코드", count, "개의 결과가 원고와 같음")


def build_atlas():
    """도감 코드를 실행해(파일마다 check()가 들어 있다) 설명, 출력, 단계 그림을 docs/atlas.json 으로 모은다"""
    from atlas_steps import STEPS, josa
    result = {}
    for path in sorted((DOCS / "atlas").glob("*.py")):
        key, text = path.stem[:3], path.read_text(encoding="utf-8")
        head, body = re.match(r'r"""(.*?)"""\n+(.*)', text, re.S).groups()
        title, rest = head.split("\n\n", 1)
        part = {k: v.strip("\n") for k, v in re.findall(r"\[(생각|그림|시간|언제|주의)\]\n(.*?)(?=\n\n\[|\Z)", rest, re.S)}
        assert len(part) == 5, (path.name, list(part))
        done = subprocess.run([sys.executable, "-W", "error", "-B", str(path)], capture_output=True, text=True, encoding="utf-8", timeout=120)
        assert done.returncode == 0, f"{path.name}\n{done.stderr}"
        result[key] = {"file": path.name, "title": title, "idea": part["생각"].split("\n"), "fig": part["그림"],
                       "cost": [x.split(" | ") for x in part["시간"].split("\n")], "when": part["언제"], "care": part["주의"],
                       "out": done.stdout.rstrip(), "steps": STEPS[key]}
    assert set(result) == set(STEPS)
    (DOCS / "atlas.json").write_text(json.dumps(result, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("도감", len(result), "편의 코드를 실행하고 docs/atlas.json 을 만들었습니다")


def main():
    picked = sys.argv[1:]
    if picked == ["atlas"]:
        build_atlas()
        return
    paths = [p for p in sorted((DOCS / "problems").glob("*.md")) if not picked or p.stem in picked]
    data = {p.stem: check(p) for p in paths}
    if not picked:
        check_pages()
        build_atlas()
        data = {"problems": data, "hacks": check_hacks()}
        (DOCS / "data.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print("docs/data.json 을 만들었습니다")


if __name__ == "__main__":
    main()
