(async () => {
  const box = document.getElementById('main'), ask = new URLSearchParams(location.search).get('p'), id = /^(0[1-9]|1[0-6])0[1-3]$/.test(ask) ? ask : '0101', u = unitOf(id);
  let data; try { data = await loadData(); } catch (_) { box.innerHTML = '<div class="page"><h1>문제를 불러오지 못했습니다</h1><p>새로 고침 해 주세요.</p></div>'; return; }
  const title = data.problems[id].title, all = UNITS.flatMap(idsOf), k = all.indexOf(id);
  document.title = `${title} | 풍선 마흔여덟 개`;
  box.innerHTML = `<div class="page" style="padding-bottom:12px"><h1><small>${+u.id}단원 ${+id[3]}번 문제</small><span class="mark">${dot(id)}</span> ${esc(title)}</h1></div><div id="p"></div><nav class="pager" style="max-width:none" aria-label="앞뒤 문제">${all[k - 1] ? `<a href="problem.html?p=${all[k - 1]}">이전 문제<br>${esc(data.problems[all[k - 1]].title)}</a>` : ''}${all[k + 1] ? `<a href="problem.html?p=${all[k + 1]}">다음 문제<br>${esc(data.problems[all[k + 1]].title)}</a>` : ''}</nav>`;
  await mountProblem(document.getElementById('p'), id, data, { onscore: (s, was) => { const m = box.querySelector('.mark'); m.innerHTML = dot(id); if (s === 100 && was < 100) m.querySelector('.bal').classList.add('new'); } });
})();
