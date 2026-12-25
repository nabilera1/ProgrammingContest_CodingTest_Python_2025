/* 브라우저 안에서 파이썬 3.12를 실행하는 일꾼. 채점, 작은 반례 찾기, 틀린 코드 견주기를 한다 */
const PYODIDE = 'https://cdn.jsdelivr.net/pyodide/v0.26.4/full/', DOCS = new URL('../', self.location.href).href;
const MAIN = `
import importlib, io, json, sys, time, traceback
from random import Random
from zlib import crc32
sys.path[:0] = ["/work/tests", "/work/hacks"]

class TooLong(BaseException):
    pass

class _Out(io.BytesIO):
    size = 0
    def write(self, b):
        self.size += len(b)
        if self.size > 8_000_000:
            raise TooLong
        return super().write(b)

def clean(s):
    return "\\n".join(x.rstrip() for x in s.rstrip().split("\\n"))

def execute(code, given):
    """(출력, 오류 이름, 오류 글, 걸린 시간)"""
    raw = _Out()
    out = io.TextIOWrapper(raw, encoding="utf-8", newline="\\n")
    old = sys.stdin, sys.stdout, sys.stderr
    sys.stdin = io.TextIOWrapper(io.BytesIO((given + "\\n").encode()), encoding="utf-8")
    sys.stdout = sys.stderr = out
    sys.setrecursionlimit(1000)
    kind = err = ""
    start = time.perf_counter()
    try:
        try:
            exec(code, {"__name__": "__main__"})
        except SystemExit:
            pass
        out.flush()
    except TooLong:
        kind = "long"
    except BaseException as e:
        kind = type(e).__name__
        rows = [f for f in traceback.extract_tb(e.__traceback__) if f.filename == "내 코드"][-4:]
        err = "".join(f"{f.lineno}번째 줄 ({f.name})\\n" for f in rows) + "".join(traceback.format_exception_only(type(e), e)).strip()
        try:
            out.flush()
        except BaseException:
            pass
    finally:
        spent = time.perf_counter() - start
        sys.stdin, sys.stdout, sys.stderr = old
        sys.setrecursionlimit(1000)
    return raw.getvalue().decode("utf-8", "replace"), kind, err, spent

def _compile(code):
    try:
        return compile(code, "내 코드", "exec"), None
    except SyntaxError as e:
        return None, {"kind": type(e).__name__, "err": f"{e.lineno}번째 줄\\n" + "".join(traceback.format_exception_only(type(e), e)).strip()}
    except ValueError as e:
        return None, {"kind": "ValueError", "err": str(e)}

def _file(path):
    with open("/work/" + path, encoding="utf-8") as f:
        return f.read()

def _solution(pid):
    return compile(_file(f"solutions/{pid}.py"), "정답", "exec")

def do_run(d, post):
    code, bad = _compile(d["code"])
    if bad:
        return {**bad, "out": "", "time": 0}
    out, kind, err, spent = execute(code, d["input"])
    return {"out": out[:30000], "kind": kind, "err": err, "time": spent}

def do_judge(d, post):
    pid = d["pid"]
    code, bad = _compile(d["code"])
    if bad:
        return {**bad, "syntax": True}
    kit = importlib.import_module(pid)
    first = None
    for i, (group, given) in enumerate(kit.cases()):
        want = d["outs"][i][1]
        post({"step": "start", "i": i})
        out, kind, err, spent = execute(code, given)
        got = clean(out)
        same = got == want if isinstance(want, str) else [len(got), crc32(got.encode())] == want
        state = "time" if spent > d["limit"] else kind or ("ok" if same else "wrong")
        if state != "ok" and first is None:
            first = {"i": i, "state": state, "err": err}
            if len(given) < 500 and state not in ("time", "long"):
                first.update(input=given, got=got[:3000], want=clean(execute(_solution(pid), given)[0])[:3000])
        post({"step": "end", "i": i, "state": state, "time": spent, "first": first})
        if state == "time":
            break
    return {"first": first}

def do_small(d, post):
    """작은 무작위 입력으로 정답 코드와 견주어, 틀리는 입력 가운데 가장 짧은 것을 찾는다"""
    pid = d["pid"]
    code, bad = _compile(d["code"])
    if bad:
        return {**bad, "syntax": True}
    kit, right, r = importlib.import_module(pid), _solution(pid), Random(d["seed"])
    best, tried, end = None, 0, time.perf_counter() + 4
    while tried < 3000 and time.perf_counter() < end:
        tried += 1
        given = kit.small(r)
        if best and len(given) >= len(best["input"]):
            continue
        out, kind, err, _ = execute(code, given)
        want = clean(execute(right, given)[0])
        if kind or clean(out) != want:
            best = {"input": given, "got": clean(out)[:2000], "want": want, "err": err, "kind": kind}
    return {"best": best, "tried": tried}

def do_hack(d, post):
    from rules import verify
    pid, given = d["pid"], "\\n".join(x.rstrip() for x in d["input"].strip("\\n").split("\\n"))
    why = verify(pid, given)
    if why:
        return {"why": why}
    wrong = execute(compile(_file(f"hacks/{pid}.py"), "내 코드", "exec"), given)
    return {"wrong": clean(wrong[0]) or wrong[2], "right": clean(execute(_solution(pid), given)[0])}
`;
let py; const have = new Set();
const loading = (async () => { importScripts(PYODIDE + 'pyodide.js'); py = await loadPyodide({ indexURL: PYODIDE }); ['tests', 'solutions', 'hacks'].forEach((d) => py.FS.mkdirTree('/work/' + d)); py.runPython(MAIN); })();
loading.then(() => postMessage({ type: 'ready' }), () => postMessage({ type: 'fail' }));
async function need(paths) {
  await Promise.all(paths.filter((p) => !have.has(p)).map(async (p) => { const r = await fetch(DOCS + p); if (!r.ok) throw new Error('자료를 불러오지 못했습니다: ' + p); py.FS.writeFile('/work/' + p, await r.text()); have.add(p); }));
}
onmessage = async ({ data: d }) => {
  try {
    await loading;
    if (d.pid) await need(['tests/kit.py', `tests/${d.pid}.py`, `solutions/${d.pid}.py`, ...(d.job === 'hack' ? ['hacks/rules.py', `hacks/${d.pid}.py`] : [])]);
    postMessage({ type: 'go', id: d.id });
    const f = py.globals.get('do_' + d.job), dumps = py.runPython('lambda f, d, post: json.dumps(f(json.loads(d), lambda x: post(json.dumps(x))), ensure_ascii=False)');
    const r = dumps(f, JSON.stringify(d), (x) => postMessage({ type: 'step', id: d.id, ...JSON.parse(x) }));
    f.destroy(); dumps.destroy();
    postMessage({ type: 'done', id: d.id, r: JSON.parse(r) });
  } catch (e) { postMessage({ type: 'done', id: d.id, r: { kind: 'Crash', err: String(e.message || e).slice(-300), out: '' } }); }
};
