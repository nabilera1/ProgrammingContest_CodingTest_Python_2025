/* 첫 화면: 풍선 벽과 단원 목록 */
(async () => {
  const wall = document.getElementById('wall'), list = document.getElementById('units'), tally = document.getElementById('tally');
  let data; try { data = await loadData(); } catch (_) { tally.textContent = '문제 목록을 불러오지 못했습니다. 새로 고침 해 주세요.'; return; }
  const P = data.problems, SPOT = [[20, 62, 17], [52, 50, 17], [36, 24, 17]];
  wall.innerHTML = UNITS.map((u, i) => `<div class="bunch" style="--c:${u.c}"><svg viewBox="0 0 72 176">${SPOT.map(([x, y, r]) => { const top = (2 - (i % 3)) * 14; return `<path class="str" d="M${x} ${y + top + r * 1.45}Q${x + (36 - x) * 0.3} ${105 + top} 36 176"/>`; }).join('')}${idsOf(u).map((id, k) => { const [x, y, r] = SPOT[k]; return `<a class="b" href="problem.html?p=${id}" aria-label="${esc(P[id].title)}, ${scoreOf(id)}점"><title>${esc(P[id].title)}</title>${balloon(x, y + (2 - (i % 3)) * 14, r, u.c, scoreOf(id))}</a>`; }).join('')}</svg><a href="unit.html?u=${u.id}"><b>${+u.id}</b>${u.s}</a></div>`).join('');
  const all = UNITS.flatMap(idsOf), full = all.filter((x) => scoreOf(x) === 100).length, next = all.find((x) => scoreOf(x) < 100);
  tally.innerHTML = full === 48 ? '풍선 48개를 모두 달았습니다. 축하합니다!' : `${full ? `풍선 48개 가운데 ${full}개를 달았습니다. ` : ''}<a class="btn" href="problem.html?p=${next}">${full ? `이어서 풀기: ${esc(P[next].title)}` : '첫 문제 풀기'}</a>`;
  list.innerHTML = UNITS.map((u) => `<li style="--c:${u.c}"><span class="n">${+u.id}</span><div><h3><a href="unit.html?u=${u.id}">${u.t}</a></h3><p>${u.about}</p></div><ul class="probs">${idsOf(u).map((id) => `<li>${dot(id)}<a href="problem.html?p=${id}">${esc(P[id].title)}</a><small>${LEVEL[P[id].level]}</small></li>`).join('')}</ul></li>`).join('');
})();
