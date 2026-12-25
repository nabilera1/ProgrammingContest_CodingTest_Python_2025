/* 단원 본문(units)과 안내 글(guide)을 읽는 화면 */
(async () => {
  const q = new URLSearchParams(location.search), box = document.getElementById('main'), side = document.getElementById('side'), isUnit = document.body.dataset.page === 'unit';
  const GUIDES = { contests: '2026 대회와 코딩 테스트 안내', ai: 'AI와 함께 연습하는 법', toolkit: '파이썬 도구 상자', archive: '이 자료의 뿌리와 수업 활용', sources: '출처와 이용 조건' };
  const u = isUnit ? UNITS.find((x) => x.id === q.get('u')) || UNITS[0] : null, g = isUnit ? null : GUIDES[q.get('g')] ? q.get('g') : 'contests';
  side.innerHTML = `<ol>${UNITS.map((x) => `<li><a style="--c:${x.c}" href="unit.html?u=${x.id}"${x === u ? ' aria-current="page"' : ''}>${+x.id}. ${x.t}</a></li>`).join('')}</ol><ul>${Object.entries(GUIDES).map(([k, t]) => `<li><a href="guide.html?g=${k}"${k === g ? ' aria-current="page"' : ''}>${t}</a></li>`).join('')}</ul>`;
  if (g === 'toolkit') { document.querySelectorAll('.top nav a').forEach((a) => a.toggleAttribute('aria-current', a.href.endsWith('g=toolkit'))); }
  const title = isUnit ? u.t : GUIDES[g];
  document.title = `${title} | 풍선 마흔여덟 개`;
  box.innerHTML = `<h1>${isUnit ? `<small>${+u.id}단원</small>` : ''}${title}</h1>${isUnit ? `<p class="lead">${u.about}</p><section class="viz" style="--c:${u.c}"></section>` : ''}<div class="doc"></div>`;
  try { renderDoc(box.querySelector('.doc'), await loadText(isUnit ? `units/${u.id}.md` : `guide/${g}.md`)); } catch (_) { box.querySelector('.doc').innerHTML = '<p>글을 불러오지 못했습니다. 새로 고침 해 주세요.</p>'; }
  if (!isUnit) return;
  mountViz(box.querySelector('.viz'), u.id);
  const data = await loadData().catch(() => null), k = UNITS.indexOf(u);
  if (data) box.insertAdjacentHTML('beforeend', `<section class="set" style="--c:${u.c}"><h2>이 단원의 문제</h2><ul class="probs">${idsOf(u).map((id) => `<li>${dot(id)}<a href="problem.html?p=${id}">${esc(data.problems[id].title)}</a><small>${LEVEL[data.problems[id].level]}${scoreOf(id) ? `, ${scoreOf(id)}점` : ''}</small></li>`).join('')}</ul></section>`);
  const atlas = u.atlas.length ? await fetch('atlas.json').then((r) => r.json()).catch(() => null) : null;
  if (atlas) box.insertAdjacentHTML('beforeend', `<section class="set" style="--c:${u.c}"><h2>도감에서 원리 보기</h2><ul>${u.atlas.map((k) => `<li><a href="atlas.html?a=${k}">${esc(atlas[k].title)}</a></li>`).join('')}</ul></section>`);
  box.insertAdjacentHTML('beforeend', `<section class="set" style="--c:${u.c}"><h2>더 풀어 보기</h2><ul>${u.boj.map(([n, t]) => `<li><a href="https://www.acmicpc.net/problem/${n}">백준 ${n} ${t}</a></li>`).join('')}${u.more.map(([t, l]) => `<li><a href="${l}">LeetCode ${t}</a></li>`).join('')}</ul>${u.old.length ? `<h3>예전 수업 코드</h3><ul>${u.old.map((p) => `<li><a href="${git(p)}">${esc(p.split('/').pop())}</a></li>`).join('')}</ul>` : ''}</section>
    <nav class="pager" aria-label="앞뒤 단원">${UNITS[k - 1] ? `<a href="unit.html?u=${UNITS[k - 1].id}">이전 단원<br>${UNITS[k - 1].t}</a>` : ''}${UNITS[k + 1] ? `<a href="unit.html?u=${UNITS[k + 1].id}">다음 단원<br>${UNITS[k + 1].t}</a>` : ''}</nav>`);
})();
