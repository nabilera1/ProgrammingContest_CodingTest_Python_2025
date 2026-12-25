/* 문제 하나: 문제 글 + 코드 칸 + 채점. mountProblem(자리, 번호, 자료, 설정) */
const LIMIT = 5;                    // 한 입력에 허용하는 시간(초). 브라우저의 파이썬은 보통 컴퓨터보다 두세 배 느려 넉넉히 둔다
async function mountProblem(box, id, data, opt = {}) {
  const p = data.problems[id], u = unitOf(id), raw = (await loadText(`problems/${id}.md`)).split('---\n').slice(2).join('---\n');
  const parts = raw.split(/^### (?=예제|힌트|해설)/m), body = parts[0], hints = parts.filter((x) => x.startsWith('힌트')).map((x) => x.slice(2)), note = parts.find((x) => x.startsWith('해설')).slice(2);
  box.style.setProperty('--c', u.c);
  box.innerHTML = `<div class="work"><div class="st">
    <p class="meta"><span>난이도 ${LEVEL[p.level]}</span><span>시간 제한 ${LIMIT}초(브라우저 기준)</span>${opt.contest ? '' : `<a href="unit.html?u=${u.id}">${+u.id}단원 ${u.t}</a>`}</p>
    <div class="text1"></div><h3>부분 점수</h3><ul class="pts">${p.points.map(([a, b]) => `<li><b>${Math.round(a * (opt.scale || 1))}점</b>${esc(b)}</li>`).join('')}</ul>
    ${p.examples.map(([a, b], i) => `<div class="ex"><b>예제 입력${p.examples.length > 1 ? ' ' + (i + 1) : ''}</b><b>예제 출력${p.examples.length > 1 ? ' ' + (i + 1) : ''}</b><pre class="io">${esc(a)}</pre><pre class="io">${esc(b)}</pre></div>`).join('')}
    ${opt.contest ? '' : `<div class="hints">${hints.map((_, i) => `<details data-h="${i}"><summary>힌트 ${i + 1}</summary><div></div></details>`).join('')}<details data-h="note"><summary>해설과 풀이</summary><div></div></details></div>`}</div>
    <div class="pane"><div class="edit"></div><div class="row"><button class="btn judge" type="button">채점하기</button><button class="btn line try" type="button">실행해 보기</button><button class="btn line stop" type="button" hidden>멈추기</button><button class="text wipe" type="button">지우고 다시</button></div>
    <details class="give"><summary>실행해 볼 입력 바꾸기</summary><textarea rows="4" spellcheck="false" aria-label="실행해 볼 입력"></textarea></details><div class="res" aria-live="polite"></div></div></div>`;
  const $ = (s) => box.querySelector(s), res = $('.res'), give = $('.give textarea');
  renderDoc($('.text1'), body);
  give.value = p.examples[0][0];
  const ed = makeEditor($('.edit'), `${p.title} 풀이`, () => $('.judge').click()), key = (opt.contest ? 'contest-code-' : 'code-') + id;
  ed.area.placeholder = '여기에 파이썬 코드를 쓰세요';
  ed.value = store.get(key, '');
  ed.onchange = () => store.set(key, ed.value || null);
  box.querySelectorAll('.hints details').forEach((d) => d.addEventListener('toggle', async () => {
    const t = d.querySelector('div'); if (!d.open || t.innerHTML) return;
    if (d.dataset.h === 'note') { const sol = await loadText(`solutions/${id}.py`); renderDoc(t, `${note}\n\n\`\`\`python\n${sol}\`\`\``); } else renderDoc(t, hints[+d.dataset.h]);
  }));

  let busy = false;
  const lock = (on) => { busy = on; $('.judge').disabled = $('.try').disabled = on; $('.stop').hidden = !on; };
  const trouble = (r) => `${r.err ? `<div class="err">${esc(r.err)}</div>` : ''}${PY.tips[r.kind || r.state] ? `<p>${PY.tips[r.kind || r.state]}</p>` : ''}`;
  const compare = (want, got) => {
    const a = want.split('\n'), b = got.split('\n'), paint = (x, y) => x.map((l, i) => (l === y[i] ? esc(l) : `<mark>${esc(l) || '(빈 줄)'}</mark>`)).join('\n');
    return `<div class="cmp"><b>맞는 답</b><b>내 답</b><pre class="io">${paint(a, b)}</pre><pre class="io">${got ? paint(b, a) : '출력이 없습니다'}</pre></div>`;
  };
  async function work(say, job) {
    if (busy) return;
    if (!ed.value.trim()) { res.innerHTML = '<p class="say no">코드를 먼저 써 보세요.</p>'; ed.area.focus(); return; }
    lock(true); res.innerHTML = `<p class="say">${PY.warm ? say : '파이썬을 준비하고 있습니다. 처음 한 번은 몇 초 걸립니다.'}</p>`;
    try { await PY.boot(); await job(ed.value); } catch (e) { res.innerHTML = `<p class="say no">${PY.tips[e.message] || PY.tips.load}</p>`; }
    lock(false);
  }
  $('.stop').addEventListener('click', () => PY.stop());
  $('.wipe').addEventListener('click', () => { if (ed.value.trim() && !confirm('쓴 코드를 지울까요?')) return; ed.value = ''; store.set(key, null); res.replaceChildren(); ed.area.focus(); });
  $('.try').addEventListener('click', () => work('실행하고 있습니다.', async (code) => {
    const r = await PY.ask('run', { code, input: give.value });
    const sample = p.examples.find((x) => x[0] === give.value.trimEnd()), same = sample && r.out?.trimEnd().split('\n').map((x) => x.trimEnd()).join('\n') === sample[1];
    res.innerHTML = `<p class="say ${r.kind ? 'no' : same ? 'yes' : ''}">${r.kind ? '실행하지 못했습니다' : sample ? (same ? '예제와 같습니다' : '예제와 다릅니다') : '실행 결과'}</p>${r.out ? `<pre class="io">${esc(r.out)}</pre>` : ''}${r.kind ? trouble(r) : ''}`;
  }));

  async function findSmall(code) {
    const at = document.createElement('div'); at.className = 'found'; at.innerHTML = '<p>작은 입력을 만들어 가며 견주고 있습니다.</p>'; res.append(at);
    const r = await PY.ask('small', { pid: id, code, seed: Math.floor(Math.random() * 1e6) });
    at.innerHTML = r.best ? `<h3>이 입력에서 틀립니다</h3><pre class="io">${esc(r.best.input)}</pre>${r.best.kind ? trouble(r.best) : compare(r.best.want, r.best.got)}` : r.kind ? `<p>${PY.tips[r.kind] || ''} 작은 입력에서도 끝나지 않는 반복이 있는지 살펴보세요.</p>` : `<p>작은 무작위 입력 ${r.tried}개에서는 모두 맞았습니다. 틀린 답보다는 시간 제한, 아주 큰 값, 재귀 깊이를 살펴보세요.</p>`;
  }
  $('.judge').addEventListener('click', () => work('채점하고 있습니다.', async (code) => {
    const outs = p.outs, state = [];
    const paint = () => { res.innerHTML = `<p class="say">채점하고 있습니다.</p>` + p.points.map(([a], g) => `<p class="gr"><b>부분 점수 ${Math.round(a * (opt.scale || 1))}점</b>${outs.map(([og], i) => (og === g ? `<span class="${{ ok: 'ok', run: 'run' }[state[i]] || (state[i] ? 'bad' : '')}" title="${{ ok: '맞음', wrong: '틀림', time: '시간 초과', run: '실행 중' }[state[i]] || (state[i] ? '오류' : '채점 전')}"></span>` : '')).join('')}</p>`).join('') + '<div class="more"></div>'; };
    paint();
    let at = 0, seen = null;
    const r = await PY.ask('judge', { pid: id, code, outs, limit: LIMIT }, { patience: LIMIT + 6, step: (s) => { at = s.i; seen = s.first || seen; state[s.i] = s.step === 'start' ? 'run' : s.state; paint(); } });
    if (r.syntax) { res.innerHTML = `<p class="say no">실행하지 못했습니다</p>${trouble(r)}`; return; }
    if (r.kind) { state[at] = r.kind === 'time' ? 'time' : 'stop'; paint(); }
    const score = p.points.reduce((s, [a], g) => s + (outs.every(([og], i) => og !== g || state[i] === 'ok') ? a : 0), 0), more = res.querySelector('.more'), say = res.querySelector('.say');
    say.className = `say ${score === 100 ? 'yes' : 'no'}`;
    say.textContent = score === 100 ? '100점! 풍선을 달았습니다.' : r.kind === 'stop' ? '멈췄습니다.' : score ? `${Math.round(score * (opt.scale || 1))}점. 부분 점수를 받았습니다.` : '아직 점수를 받지 못했습니다.';
    const was = scoreOf(id);
    if (!opt.contest) setScore(id, score);
    opt.onscore?.(score, was);
    if (score === 100 || r.kind === 'stop') return;
    const f = r.first || seen || { state: r.kind };
    more.innerHTML = f.input !== undefined ? `<p><b>처음 틀린 입력</b></p><pre class="io">${esc(f.input)}</pre>${f.err ? trouble(f) : compare(f.want, f.got)}` : f.state === 'time' ? `<p>${LIMIT}초 안에 끝나지 않은 입력이 있습니다. ${opt.contest ? '' : 'N이 가장 클 때 몇 번 계산하는지 세어 보세요. 첫 번째 힌트가 도움이 됩니다.'}</p>` : `${f.err ? trouble(f) : '<p>큰 입력에서 답이 다릅니다. 입력이 길어 여기에 보여 주지 않습니다.</p>'}`;
    if (/input\(\s*[rf]?["']/.test(code)) more.insertAdjacentHTML('beforeend', '<p>input() 안의 안내 문구도 출력으로 채점됩니다. 괄호 안을 비워 보세요.</p>');
    if (!opt.contest && f.state !== 'time') { const b = document.createElement('button'); b.type = 'button'; b.className = 'btn line'; b.textContent = '작은 반례 찾기'; b.addEventListener('click', async () => { b.remove(); lock(true); try { await findSmall(ed.value); } finally { lock(false); } }); more.append(b); }
  }));
  return ed;
}
