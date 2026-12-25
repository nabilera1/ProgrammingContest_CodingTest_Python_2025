/* 모의 대회: 문제를 무작위로 골라 시간을 재고 점수를 매긴다 */
(async () => {
  const box = document.getElementById('main'), clock = document.getElementById('clock');
  let data; try { data = await loadData(); } catch (_) { box.innerHTML = '<p>자료를 불러오지 못했습니다. 새로 고침 해 주세요.</p>'; return; }
  const P = data.problems, KIND = {
    koi: { t: '올림피아드 1차형', m: 100, c: '#3d84d8', lv: [[1, 2], [3], [4, 5]], w: [100, 150, 150], say: ['3문제, 100분', '100점, 150점, 150점. 부분 점수 있음', '2026년 KOI 1차 대회 2교시와 같은 구성'] },
    job: { t: '기업 코딩 테스트형', m: 120, c: '#2fa968', lv: [[1, 2], [2], [3], [3, 4]], w: [100, 100, 100, 100], say: ['4문제, 120분', '문제마다 100점', '구현과 탐색에서 응용까지 고르게'] },
    short: { t: '수업 시간에 한 판', m: 40, c: '#f07c36', lv: [[1, 2], [2, 3]], w: [100, 100], say: ['2문제, 40분', '문제마다 100점', '한 차시 안에 끝내기 좋은 분량'] },
  };
  const pick = (levels) => { const used = new Set(); return levels.map((lv) => { const all = Object.keys(P).filter((x) => lv.includes(P[x].level) && !used.has(x.slice(0, 2))), fresh = all.filter((x) => scoreOf(x) < 100), from = fresh.length ? fresh : all, x = from[Math.floor(Math.random() * from.length)]; used.add(x.slice(0, 2)); return x; }); };
  const time = (s) => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`;
  let tick;
  function intro() {
    clearInterval(tick); clock.hidden = true; document.body.classList.remove('contest');
    const past = store.get('contests', []);
    box.innerHTML = `<div class="page wrap"><h1>모의 대회</h1><p class="lead">시간을 재면서 힌트 없이 풀어 봅니다. 아직 풀지 않은 문제에서 무작위로 고르고, 부분 점수도 매깁니다.</p><div class="pickc">${Object.entries(KIND).map(([k, v]) => `<div style="--c:${v.c}"><h2>${v.t}</h2><ul>${v.say.map((x) => `<li>${x}</li>`).join('')}</ul><button class="btn" type="button" data-k="${k}">시작하기</button></div>`).join('')}</div>
      <section class="band"><h2>점수를 챙기는 순서</h2><ol class="goal"><li>5분 동안 모든 문제를 읽고, N의 크기와 부분 점수를 적습니다.</li><li>가장 쉬운 문제를 먼저 끝냅니다.</li><li>나머지 문제는 느려도 확실한 풀이로 부분 점수부터 받습니다.</li><li>남은 시간에 만점 풀이에 도전합니다.</li></ol></section>
      ${past.length ? `<section class="band"><h2>지난 기록</h2><div class="scroll"><table><thead><tr><th>날짜</th><th>대회</th><th>점수</th><th>걸린 시간</th></tr></thead><tbody>${past.slice(-8).reverse().map((x) => `<tr><td>${esc(x.d)}</td><td>${KIND[x.k].t}</td><td>${x.s} / ${KIND[x.k].w.reduce((a, b) => a + b)}</td><td>${time(x.u)}</td></tr>`).join('')}</tbody></table></div></section>` : ''}</div>`;
    box.querySelectorAll('[data-k]').forEach((b) => b.addEventListener('click', () => { const k = b.dataset.k, ids = pick(KIND[k].lv); ids.forEach((x) => store.set('contest-code-' + x, null)); store.set('contest', { k, ids, at: Date.now(), got: {} }); run(); }));
  }
  function run() {
    const s = store.get('contest'), K = KIND[s.k], total = K.w.reduce((a, b) => a + b); let now = -1;
    const left = () => K.m * 60 - (Date.now() - s.at) / 1000, sum = () => Math.round(s.ids.reduce((a, x, i) => a + (s.got[x] || 0) * K.w[i] / 100, 0));
    document.body.classList.add('contest'); clock.hidden = false;
    const bar = () => { clock.innerHTML = `<div class="wrap"><time>${time(Math.max(0, left()))}</time>${s.ids.map((x, i) => `<button class="t" type="button" style="--c:${unitOf(x).c}" data-i="${i}" aria-pressed="${i === now}"><svg class="dot" viewBox="0 0 24 32" width="18" height="24" aria-hidden="true">${balloon(12, 13, 9.5, unitOf(x).c, s.got[x] || 0)}</svg>${i + 1}번</button>`).join('')}<b>${sum()} / ${total}점</b><button class="btn line end" type="button">끝내기</button></div>`;
      clock.querySelectorAll('.t').forEach((b) => b.addEventListener('click', () => show(+b.dataset.i))); clock.querySelector('.end').addEventListener('click', () => { if (confirm('대회를 끝내고 결과를 볼까요?')) finish(); }); };
    async function show(i) {
      if (i === now) return; PY.stop(); now = i; bar(); const x = s.ids[i];
      box.innerHTML = `<div class="wrap"><div class="page" style="padding:28px 0 8px"><h1><small>${i + 1}번 문제, ${K.w[i]}점</small>${esc(P[x].title)}</h1></div><div id="p"></div></div>`;
      await mountProblem(document.getElementById('p'), x, data, { contest: true, scale: K.w[i] / 100, onscore: (v) => { if (left() <= 0) return; s.got[x] = Math.max(s.got[x] || 0, v); store.set('contest', s); bar(); } });
      scrollTo(0, 0);
    }
    function finish() {
      clearInterval(tick); PY.stop(); store.set('contest', null); s.ids.forEach((x) => setScore(x, s.got[x] || 0));
      const used = Math.min(K.m * 60, (Date.now() - s.at) / 1000), past = store.get('contests', []); past.push({ d: new Date().toLocaleDateString('ko-KR'), k: s.k, s: sum(), u: used }); store.set('contests', past.slice(-30));
      clock.hidden = true; document.body.classList.remove('contest');
      s.ids.forEach((x) => { const c = store.get('contest-code-' + x); if (c && !store.get('code-' + x)) store.set('code-' + x, c); });
      box.innerHTML = `<div class="page wrap"><h1>${total}점 가운데 ${sum()}점</h1><p class="lead">${time(used)} 동안 풀었습니다. 문제를 열면 힌트와 해설을 볼 수 있고, 대회에서 쓴 코드도 이어서 고칠 수 있습니다.</p><ul class="probs" style="max-width:640px">${s.ids.map((x, i) => `<li>${dot(x)}<a href="problem.html?p=${x}">${esc(P[x].title)}</a><small>${Math.round((s.got[x] || 0) * K.w[i] / 100)} / ${K.w[i]}점</small></li>`).join('')}</ul><p class="row" style="margin-top:26px"><button class="btn" type="button">새 대회 고르기</button></p></div>`;
      box.querySelector('.btn').addEventListener('click', intro);
    }
    if (left() <= 0) { finish(); return; }
    show(0);
    tick = setInterval(() => { const t = clock.querySelector('time'); if (t) t.textContent = time(Math.max(0, left())); if (left() <= 0) finish(); }, 1000);
  }
  if (store.get('contest')) run(); else intro();
})();
