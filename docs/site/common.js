/* 모든 화면이 함께 쓰는 것: 저장, 풍선 그림, 머리글과 발 글, 원고 읽기, 코드 칸 */
const REPO = 'https://github.com/nabilera1/ProgrammingContest_CodingTest_Python_2025', KEY = 'balloon48';
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const store = { get(k, d = null) { try { return JSON.parse(localStorage.getItem(`${KEY}-${k}`)) ?? d; } catch (_) { return d; } }, set(k, v) { try { if (v === null) localStorage.removeItem(`${KEY}-${k}`); else localStorage.setItem(`${KEY}-${k}`, JSON.stringify(v)); } catch (_) { /* 저장할 수 없는 창 */ } } };
const scoreOf = (id) => store.get('score', {})[id] || 0;
const setScore = (id, p) => { const s = store.get('score', {}); if (p > (s[id] || 0)) { s[id] = p; store.set('score', s); } };
const unitOf = (id) => UNITS[+id.slice(0, 2) - 1], idsOf = (u) => [1, 2, 3].map((k) => u.id + '0' + k);
const git = (p) => { const [, repo, path] = /^(?:([\w-]+):)?(.*)$/.exec(p); return `${repo ? `https://github.com/nabilera1/${repo}` : REPO}/blob/main/${path.split('/').map(encodeURIComponent).join('/')}`; };
const loadData = () => fetch('data.json').then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); });
const loadText = (p) => fetch(p).then((r) => { if (!r.ok) throw new Error(r.status); return r.text(); });

/* 풍선 하나. (x, y)는 풍선 가운데. 점수가 100이면 가득 차고, 부분 점수면 그만큼 색이 찬다 */
let clipNo = 0;
function balloon(x, y, r, color, score) {
  const h = r * 1.18, id = `b${++clipNo}`, top = y + h - (2 * h * score) / 100;
  return `<g class="bal${score >= 100 ? ' full' : ''}"><path d="M${x} ${y + h - 1}l-${r * 0.2} ${r * 0.28}h${r * 0.4}z" fill="${color}" stroke="${color}"/><ellipse cx="${x}" cy="${y}" rx="${r}" ry="${h}" class="skin" fill="${color}" stroke="${color}"/>${score ? `<clipPath id="${id}"><rect x="${x - r}" y="${top}" width="${2 * r}" height="${2 * h}"/></clipPath><ellipse cx="${x}" cy="${y}" rx="${r}" ry="${h}" fill="${color}" clip-path="url(#${id})"/>` : ''}<path d="M${x - r * 0.5} ${y - h * 0.25}q${r * 0.05} -${h * 0.4} ${r * 0.42} -${h * 0.42}" fill="none" stroke="#fff" stroke-width="${r * 0.15}" stroke-linecap="round" opacity=".8"/></g>`;
}
const dot = (id) => { const u = unitOf(id); return `<svg class="dot" viewBox="0 0 24 32" width="21" height="28" aria-hidden="true">${balloon(12, 13, 9.5, u.c, scoreOf(id))}</svg>`; };

(() => {
  const here = document.body.dataset.page, nav = [['home', 'index.html', '풍선'], ['atlas', 'atlas.html', '알고리즘 도감'], ['guide', 'guide.html?g=contests', '2026 대회 안내'], ['contest', 'contest.html', '모의 대회'], ['hack', 'hack.html', '반례 찾기'], ['tool', 'guide.html?g=toolkit', '파이썬 도구 상자']];
  document.body.insertAdjacentHTML('afterbegin', `<a class="skip" href="#main">본문으로</a><header class="top"><div class="wrap"><a class="brand" href="index.html">풍선 마흔여덟 개</a><button type="button" class="menu" aria-expanded="false">메뉴</button><nav aria-label="주요 메뉴">${nav.map(([k, u, t]) => `<a href="${u}"${k === here ? ' aria-current="page"' : ''}>${t}</a>`).join('')}</nav><button type="button" class="mode"></button></div></header>`);
  document.body.insertAdjacentHTML('beforeend', `<footer class="foot"><div class="wrap"><div><h2>저자 연락처</h2><p>김동균(<a href="mailto:nabilera1@naver.com">nabilera1@naver.com</a>)<br>웹사이트 : <a href="https://teacher.wikidocs.net/">teacher.wikidocs.net</a><br>블로그 : <a href="https://blog.naver.com/nabilera1">blog.naver.com/nabilera1</a></p></div><p><a href="guide.html?g=archive">이 자료의 뿌리와 수업 활용</a><br><a href="guide.html?g=sources">출처와 이용 조건</a><br><a href="guide.html?g=ai">AI와 함께 연습하는 법</a><br><a href="${REPO}">깃허브 저장소</a><br><a href="https://nabilera1.github.io/informatics-python-class/">정보과학 파이썬 교실</a><br><a href="https://nabilera1.github.io/data-science-class/">데이터 과학 교실</a></p></div></footer>`);
  const menu = document.querySelector('.menu'), bar = document.querySelector('.top nav'), mode = document.querySelector('.mode'), html = document.documentElement;
  menu.addEventListener('click', () => { const on = bar.classList.toggle('open'); menu.setAttribute('aria-expanded', on); });
  const label = () => { mode.textContent = html.dataset.theme === 'dark' ? '밝은 화면' : '어두운 화면'; };
  label();
  mode.addEventListener('click', () => { html.dataset.theme = html.dataset.theme === 'dark' ? 'light' : 'dark'; try { localStorage.setItem(`${KEY}-theme`, html.dataset.theme); } catch (_) { /* 저장할 수 없는 창 */ } label(); });
})();

/* md 원고를 화면에 맞게 바꾼다 */
function renderDoc(box, text) {
  // 0~100 의 물결표가 취소선이 되지 않게, ~~ 두 개일 때만 취소선으로 읽는다
  if (!renderDoc.ready) { renderDoc.ready = true; marked.use({ tokenizer: { del(src) { const m = /^~~(?=\S)([\s\S]*?\S)~~/.exec(src); return m ? { type: 'del', raw: m[0], text: m[1], tokens: this.lexer.inlineTokens(m[1]) } : undefined; } } }); }
  box.innerHTML = marked.parse(text);
  box.querySelectorAll('table').forEach((t) => { const w = document.createElement('div'); w.className = 'scroll'; t.replaceWith(w); w.append(t); });
  box.querySelectorAll('pre code').forEach((c) => {
    const python = c.classList.contains('language-python'), code = c.textContent, w = document.createElement('div');
    w.className = python ? 'code' : 'code plain'; c.parentNode.replaceWith(w); const pre = document.createElement('pre'); pre.append(c); w.append(pre);
    if (!python) return;
    c.innerHTML = hljs.highlight(code, { language: 'python' }).value;
    const b = document.createElement('button'); b.type = 'button'; b.className = 'text copy'; b.textContent = '복사'; w.append(b);
    b.addEventListener('click', async () => { try { await navigator.clipboard.writeText(code); b.textContent = '복사했습니다'; } catch (_) { b.textContent = '직접 골라 복사하세요'; } setTimeout(() => { b.textContent = '복사'; }, 1500); });
  });
  // 결과 상자는 바로 앞 코드에 붙인다
  box.querySelectorAll('.code:not(.plain) + .code.plain').forEach((x) => x.classList.add('out'));
}

/* 줄 번호와 색이 있는 코드 칸 */
function makeEditor(box, name, onRun) {
  box.classList.add('ed');
  box.innerHTML = `<div class="in"><div class="no" aria-hidden="true"></div><div class="cell"><div class="now"></div><pre aria-hidden="true"></pre><textarea spellcheck="false" autocapitalize="off" autocomplete="off" wrap="off" aria-label="${name}. 탭 키는 들여쓰기이며, Esc를 누른 뒤 탭을 누르면 다음 칸으로 갑니다."></textarea></div></div>`;
  const area = box.querySelector('textarea'), pre = box.querySelector('pre'), no = box.querySelector('.no'), now = box.querySelector('.now');
  let line = 0, leave = false;
  const paint = () => {
    pre.innerHTML = hljs.highlight(area.value + '\n', { language: 'python' }).value;
    no.innerHTML = Array.from({ length: area.value.split('\n').length }, (_, i) => (i + 1 === line ? `<mark>${i + 1}</mark>` : i + 1)).join('\n');
    now.style.display = line ? 'block' : 'none'; now.style.top = 10 + (line - 1) * 24 + 'px';
  };
  const ed = {
    area, onchange: null,
    get value() { return area.value; },
    set value(t) { area.value = t; line = 0; paint(); box.scrollTo(0, 0); },
    // 그 줄을 색칠하고 보이는 곳으로 옮긴다
    mark(n) { line = n || 0; paint(); if (n) { const y = (n - 1) * 24; if (y < box.scrollTop + 24 || y > box.scrollTop + box.clientHeight - 90) box.scrollTop = y - box.clientHeight / 2; } },
  };
  area.addEventListener('input', () => { line = 0; paint(); ed.onchange?.(); });
  area.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') { leave = true; return; }
    if (e.isComposing) return;
    const from = area.selectionStart, to = area.selectionEnd, start = area.value.lastIndexOf('\n', from - 1) + 1, text = area.value.slice(start, from);
    const put = (t, a = from) => { e.preventDefault(); area.setRangeText(t, a, to, 'end'); area.dispatchEvent(new Event('input')); };
    if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); onRun?.(); }
    else if (e.key === 'Tab' && !leave) {
      if (area.value.slice(from, to).includes('\n') || e.shiftKey) {        // 여러 줄 들여쓰기와 내어쓰기
        e.preventDefault();
        const part = area.value.slice(start, to), next = e.shiftKey ? part.replace(/^ {1,4}/gm, '') : part.replace(/^(?=.)/gm, '    ');
        area.setRangeText(next, start, to, from === to ? 'end' : 'select'); area.dispatchEvent(new Event('input'));
      } else put('    ');
    } else if (e.key === 'Enter') put('\n' + text.match(/^ */)[0] + (/:\s*(#.*)?$/.test(text) ? '    ' : ''));
    else if (e.key === 'Backspace' && from === to && /^( {4})+$/.test(text)) put('', from - 4);
    leave = false;
  });
  paint();
  return ed;
}
