/* 알고리즘 도감: 목록, 한 편 보기, 백준 문제 지도 */
const SHELF = [
  ['담아 두기', '#e5483d', '자료구조를 직접 만들어 보면 언제 무엇을 쓸지 보입니다.', ['a01', 'a02', 'a03', 'a04', 'a05', 'a06', 'a07', 'a08', 'a09']],
  ['늘어놓기', '#f4a72a', '정렬하는 여러 방법과 각각의 쓸모.', ['b01', 'b02', 'b03', 'b04']],
  ['훑고 좁히기', '#2fa968', '이어진 구간을 두 번 세지 않는 요령과 이분 탐색, 그리디.', ['d01', 'd02', 'd03', 'd04', 'd05']],
  ['길 찾기', '#3d84d8', '그래프를 훑고, 가장 짧은 길과 가장 싼 연결을 찾습니다.', ['c01', 'c02', 'c03', 'c04', 'c05', 'c06', 'c07', 'c08', 'c09']],
  ['트리와 구간 질문', '#98694a', '값이 바뀌어도 구간의 답을 빠르게.', ['c10', 'c11', 'a10', 'a11', 'a12']],
  ['수와 조합', '#e2557d', '소수, 나머지, 경우의 수.', ['e01', 'e02', 'e03', 'e04']],
  ['작은 답으로 큰 답 만들기', '#8058d0', '동적 계획법의 네 가지 모양.', ['f01', 'f02', 'f03', 'f04']],
  ['글자와 도형', '#1ea898', '문자열 찾기와 기하의 시작점.', ['g01', 'h01']],
];

/* 장면 하나를 그림으로. tools/atlas_steps.py 가 만든 모양이다 */
const FILL = { on: 'var(--c)', in: 'var(--tip)', ok: 'var(--ok-bg)', no: 'var(--no-bg)', dim: 'var(--tint)' }, EDGE_C = { on: 'var(--c)', ok: 'var(--ok)', no: 'var(--no)' };
function drawGraph(g) {
  const xs = Object.values(g.p), w = Math.max(...xs.map((p) => p[0])) + 50, h = Math.max(...xs.map((p) => p[1])) + (g.l && Object.keys(g.l).length ? 46 : 28);
  const R = (k) => { const t = String(g.v?.[k] ?? k).replace(/^([a-z])2$/, '$1'); return t.length > 2 ? 11 + t.length * 8 : 19; };
  const lines = g.e.map(([a, b, t, c]) => {
    const [x, y] = g.p[a], [p, q] = g.p[b], len = Math.hypot(p - x, q - y), ux = (p - x) / len, uy = (q - y) / len;
    // 화살표 끝은 도착점의 테두리에 맞춘다
    const rb = Math.min(R(b) / Math.max(Math.abs(ux), 0.01), 19 / Math.max(Math.abs(uy), 0.01), Math.hypot(R(b), 19)) + 2, ex = p - ux * rb, ey = q - uy * rb, col = EDGE_C[c] || 'var(--soft)';
    return `<line x1="${x}" y1="${y}" x2="${g.d ? ex - ux * 8 : p}" y2="${g.d ? ey - uy * 8 : q}" stroke="${col}" stroke-width="${c ? 5 : 2}"${c === 'no' ? ' stroke-dasharray="7 6"' : ''}/>${g.d ? `<path d="M${ex} ${ey}l${-ux * 13 - uy * 7} ${-uy * 13 + ux * 7}l${uy * 14} ${-ux * 14}z" fill="${col}"/>` : ''}${t !== '' ? `<rect x="${(x + p) / 2 - 14}" y="${(y + q) / 2 - 12}" width="28" height="24" rx="5" fill="var(--bg)"/><text x="${(x + p) / 2}" y="${(y + q) / 2 + 5}" text-anchor="middle">${t}</text>` : ''}`;
  }).join('');
  const nodes = Object.entries(g.p).map(([k, [x, y]]) => {
    const s = g.s[k], t = String(g.v?.[k] ?? k).replace(/^([a-z])2$/, '$1'), r = R(k);
    return `<rect x="${x - r}" y="${y - 19}" width="${2 * r}" height="38" rx="19" fill="${FILL[s] || 'var(--bg)'}" stroke="${s === 'ok' ? 'var(--ok)' : s === 'no' ? 'var(--no)' : 'var(--ink)'}" stroke-width="${s ? 2.4 : 1.5}"/><text x="${x}" y="${y + 5}" text-anchor="middle"${s === 'on' ? ' style="fill:#1d1329"' : ''}>${esc(t)}</text>${g.l?.[k] !== undefined ? `<text x="${x}" y="${y + 37}" text-anchor="middle" style="paint-order:stroke;stroke:var(--bg);stroke-width:7px;stroke-linejoin:round">${esc(g.l[k])}</text>` : ''}`;
  }).join('');
  return `<svg viewBox="0 0 ${w} ${h}" width="${Math.round(w * 1.15)}" role="img" aria-label="점과 선으로 그린 그림">${lines}${nodes}</svg>`;
}
const drawRows = (rows) => rows.map(([name, cells, m]) => `<div class="cells">${rows.some((r) => r[0]) ? `<em>${esc(name)}</em>` : ''}${cells.map((x, i) => `<span class="c ${m[i] || ''}">${esc(x)}</span>`).join('')}</div>`).join('');

(async () => {
  const main = document.getElementById('main'), q = new URLSearchParams(location.search), data = await fetch('atlas.json').then((r) => r.json()).catch(() => null);
  if (!data) { main.innerHTML = '<div class="wrap page"><p>도감을 불러오지 못했습니다. 새로 고침 해 주세요.</p></div>'; return; }
  const order = SHELF.flatMap(([, , , ids]) => ids), key = data[q.get('a')] ? q.get('a') : null;
  const boj = (n, t) => `<a href="https://www.acmicpc.net/problem/${n}">${n} ${esc(t)}</a>`;
  if (!key) {
    main.innerHTML = `<div class="wrap page atlas"><h1>알고리즘 도감</h1><p class="lead">${order.length}가지 알고리즘을 단계 그림, 도표, 주석이 있는 코드로 보여 줍니다. 모든 코드에는 느리지만 확실한 방법과 견주는 점검이 들어 있고, 이 화면에서 고쳐 가며 실행할 수 있습니다.</p>
      <p class="row"><a class="btn line" href="#map">백준 문제 지도로 가기</a></p>
      ${SHELF.map(([t, c, about, ids]) => `<section class="shelf" style="--c:${c}"><h2>${t}</h2><p style="color:var(--soft);margin:4px 0 0">${about}</p><ul>${ids.map((k) => `<li><a href="atlas.html?a=${k}"><b>${esc(data[k].title)}</b><span>${esc(data[k].steps.ask)}</span></a></li>`).join('')}</ul></section>`).join('')}
      <section class="shelf map" id="map" style="--c:var(--ink)"><h2>백준 문제 지도</h2><p class="lead" style="margin:6px 0 0">대표 문제 ${MAP.reduce((n, [, l]) => n + l.length, 0)}개를 풀 때 처음 떠올려야 할 생각을 한 줄로 적었습니다. 문제를 충분히 고민한 다음 펼쳐 보세요.</p><input class="find" type="search" placeholder="번호, 제목, 낱말로 찾기" aria-label="문제 찾기"><p class="none" hidden>맞는 문제가 없습니다. 더 짧은 낱말로 찾아보세요.</p>
      ${MAP.map(([t, l]) => `<div class="grp"><h3 style="margin-top:28px">${t}</h3><div class="scroll"><table><thead><tr><th>문제</th><th>핵심 생각</th><th>도감</th></tr></thead><tbody>${l.map(([n, name, idea, ids]) => `<tr><td>${boj(n, name)}</td><td>${esc(idea)}</td><td>${ids.map((k) => `<a href="atlas.html?a=${k}">${esc(data[k].title.replace(/ \(.*/, ''))}</a>`).join('')}</td></tr>`).join('')}</tbody></table></div></div>`).join('')}</section></div>`;
    main.querySelector('.find').addEventListener('input', (e) => {
      const w = e.target.value.trim().toLowerCase(); let any = 0;
      main.querySelectorAll('.grp').forEach((g) => { let n = 0; g.querySelectorAll('tbody tr').forEach((r) => { const ok = r.textContent.toLowerCase().includes(w); r.hidden = !ok; n += ok; }); g.hidden = !n; any += n; });
      main.querySelector('.none').hidden = !!any;
    });
    if (location.hash === '#map') document.getElementById('map').scrollIntoView();
    return;
  }

  const a = data[key], shelf = SHELF.find(([, , , ids]) => ids.includes(key)), at = order.indexOf(key), use = MAP.flatMap(([, l]) => l).filter(([, , , ids]) => ids.includes(key)), units = UNITS.filter((u) => u.atlas.includes(key));
  document.title = `${a.title} | 알고리즘 도감`;
  main.innerHTML = `<div class="book wrap"><nav class="side" aria-label="도감 목록">${SHELF.map(([t, c, , ids]) => `<ul><li><b style="padding:6px 8px;display:block">${t}</b></li>${ids.map((k) => `<li><a style="--c:${c}" href="atlas.html?a=${k}"${k === key ? ' aria-current="page"' : ''}>${esc(data[k].title.replace(/ \(.*/, ''))}</a></li>`).join('')}</ul>`).join('')}</nav>
    <div class="page atlas" style="--c:${shelf[1]}"><h1><small><a href="atlas.html" style="color:inherit">알고리즘 도감</a></small>${esc(a.title)}</h1><div class="doc" style="font-size:18px;margin-top:14px">${a.idea.map((p) => `<p>${esc(p)}</p>`).join('')}</div>
    <section class="viz"></section>
    <div class="doc"><h2>한눈에 보는 그림</h2><pre class="fig">${esc(a.fig)}</pre>
      <h2>걸리는 시간</h2><div class="scroll"><table><tbody>${a.cost.map(([k, v]) => `<tr><td>${esc(k)}</td><td><b>${esc(v)}</b></td></tr>`).join('')}</tbody></table></div>
      <h2>언제 쓰나</h2><p>${esc(a.when)}</p><h2>자주 하는 실수</h2><p>${esc(a.care)}</p></div>
    <section class="lab"><h2>코드</h2><p style="margin:4px 0 10px;color:var(--soft)">값을 바꾸어 실행해 보세요. 마지막의 check()는 느리지만 확실한 방법과 답을 견주므로, 코드를 고쳐 틀리면 바로 알 수 있습니다.</p><div class="edit"></div><div class="row" style="margin-top:12px"><button type="button" class="btn go">실행</button><button type="button" class="btn line stop" hidden>멈추기</button><button type="button" class="text back">처음 코드로</button><a href="${git('docs/atlas/' + a.file)}">깃허브에서 보기</a></div><div class="res"></div></section>
    ${use.length ? `<section class="set"><h2>이 생각을 쓰는 백준 문제</h2><ul>${use.map(([n, t]) => `<li>${boj(n, t)}</li>`).join('')}</ul><p><a href="atlas.html#map">핵심 생각은 문제 지도에서 볼 수 있습니다.</a></p></section>` : ''}
    ${units.length ? `<section class="set"><h2>함께 볼 단원</h2><ul>${units.map((u) => `<li><a href="unit.html?u=${u.id}">${+u.id}단원 ${u.t}</a></li>`).join('')}</ul></section>` : ''}
    <nav class="pager" aria-label="앞뒤 도감">${order[at - 1] ? `<a href="atlas.html?a=${order[at - 1]}">이전<br>${esc(data[order[at - 1]].title)}</a>` : ''}${order[at + 1] ? `<a href="atlas.html?a=${order[at + 1]}">다음<br>${esc(data[order[at + 1]].title)}</a>` : ''}</nav></div></div>`;
  mountViz(main.querySelector('.viz'), key, { t: a.steps.t, ask: a.steps.ask, make: () => a.steps.f.map((f) => ({ note: f.n, html: (f.g ? drawGraph(f.g) : '') + (f.r ? drawRows(f.r) : '') })) });

  { const side = main.querySelector('.side'), on = side.querySelector('[aria-current]'); side.scrollTop = on.offsetTop - 160; }
  const $ = (s) => main.querySelector(s), res = $('.res'), first = (await loadText('atlas/' + a.file).catch(() => '')).replace(/^r"""[\s\S]*?"""\n+/, '');
  const show = (r) => {
    res.innerHTML = '';
    const add = (cls, t, tag = 'p') => { const e = document.createElement(tag); e.className = cls; e.textContent = t; res.append(e); };
    if (r.kind) add('say no', PY.tips[r.kind] || (r.kind === 'AssertionError' ? '점검에서 답이 달랐습니다. 고친 부분을 다시 살펴보세요.' : '실행하다가 오류가 났습니다.')); else add('say yes', `점검까지 마쳤습니다. ${r.time.toFixed(2)}초`);
    if (r.out) add('io', r.out, 'pre'); if (r.err) add('err', r.err, 'pre');
  };
  const run = async () => {
    if ($('.go').disabled) return; $('.go').disabled = true; $('.stop').hidden = false; res.innerHTML = `<p>${PY.warm ? '실행하고 있습니다.' : '파이썬을 준비하고 있습니다. 처음 한 번은 몇 초 걸립니다.'}</p>`;
    let r; try { r = await PY.ask('run', { code: ed.value, input: '' }, { patience: 60 }); } catch (e) { r = { kind: e.message === 'stop' ? 'stop' : 'load' }; }
    $('.go').disabled = false; $('.stop').hidden = true; show(r);
  };
  const ed = makeEditor($('.edit'), '도감 코드', run); ed.value = first;
  $('.go').addEventListener('click', run); $('.stop').addEventListener('click', () => PY.stop()); $('.back').addEventListener('click', () => { ed.value = first; res.innerHTML = ''; });
})();
