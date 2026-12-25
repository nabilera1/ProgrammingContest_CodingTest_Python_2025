/* 단원마다 하나씩 있는 움직이는 그림. 각 그림은 장면(frame) 목록을 만들고, 한 장면은 {html, note} 이다 */
const VIZ = (() => {
  const rnd = (a, b) => a + Math.floor(Math.random() * (b - a + 1)), many = (n, a, b) => Array.from({ length: n }, () => rnd(a, b));
  // 칸 한 줄. mark(i)는 그 칸의 모양 이름
  const cells = (list, mark = () => '', name = '') => `<div class="cells">${name ? `<em>${name}</em>` : ''}${list.map((x, i) => `<span class="c ${mark(i)}">${esc(x)}</span>`).join('')}</div>`;
  const grid = (g, mark) => g.map((row, r) => cells(row, (c) => mark(r, c))).join('');
  const DIR = [[0, 1], [1, 0], [0, -1], [-1, 0]];
  const node = (x, y, t, on, r = 19) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${on === 1 ? 'var(--c)' : on === 2 ? 'var(--ok-bg)' : 'var(--bg)'}" stroke="${on === 2 ? 'var(--ok)' : 'var(--ink)'}" stroke-width="1.6"/><text x="${x}" y="${y + 5}" text-anchor="middle"${on === 1 ? ' style="fill:#1d1329"' : ''}>${t}</text>`;
  const POS = { A: [50, 90], B: [170, 30], C: [170, 150], D: [310, 30], E: [310, 150], F: [430, 90] };
  const EDGE = [['A', 'B', 4], ['A', 'C', 2], ['B', 'C', 1], ['B', 'D', 5], ['C', 'E', 8], ['D', 'E', 2], ['D', 'F', 6], ['E', 'F', 3]];
  const graph = (on, state, label) => `<svg viewBox="0 -18 480 220" width="480">${EDGE.map(([a, b, w], i) => { const [x, y] = POS[a], [p, q] = POS[b], s = on(i); return `<line x1="${x}" y1="${y}" x2="${p}" y2="${q}" stroke="${s === 'on' ? 'var(--c)' : s === 'no' ? 'var(--no)' : 'var(--line)'}" stroke-width="${s ? 6 : 2.5}"${s === 'no' ? ' stroke-dasharray="6 6"' : ''}/><rect x="${(x + p) / 2 - 11}" y="${(y + q) / 2 - 11}" width="22" height="22" fill="var(--bg)" rx="4"/><text x="${(x + p) / 2}" y="${(y + q) / 2 + 5}" text-anchor="middle">${w}</text>`; }).join('')}${Object.entries(POS).map(([k, [x, y]]) => node(x, y, label ? label(k) : k, state(k), 21) + (label ? `<text x="${x}" y="${y > 100 ? y + 38 : y - 27}" text-anchor="middle">${k}</text>` : '')).join('')}</svg>`;

  return {
    '02': { t: '리스트의 pop(0)과 deque의 popleft()', ask: '앞에서 하나를 꺼내면 나머지는 어떻게 될까요?', make() {
      const f = [], a = many(7, 1, 99), n = a.length; let moves = 0, one = 0, l = [...a], d = [...a], gap = 0;
      const see = (hot) => cells(l, (i) => (hot ? 'in' : ''), '리스트') + cells([...Array(gap).fill('·'), ...d], (i) => (i < gap ? 'gone' : ''), 'deque') + `<p style="margin:8px 0 0">지금까지 옮긴 횟수: 리스트 <b>${moves}</b>번, deque <b>${one}</b>번</p>`;
      f.push({ html: see(), note: '두 줄에 같은 수가 들어 있습니다. 맨 앞을 차례로 꺼내 봅니다.' });
      for (let k = 0; k < n - 1; k++) { const x = l.shift(); d.shift(); gap++; moves += l.length; one++; f.push({ html: see(1), note: `${x}을(를) 꺼냈습니다. 리스트는 남은 ${l.length}개를 모두 한 칸씩 당기지만, deque는 시작 위치만 옮깁니다.` }); }
      f.push({ html: see(), note: `N개를 모두 꺼내면 리스트는 약 N²/2번, deque는 N번입니다. N이 10만이면 50억 번과 10만 번의 차이입니다.` }); return f;
    } },
    '03': { t: '방향 배열로 달팽이처럼 돌기', ask: '막히면 다음 방향으로. 방향은 번호 하나로 기억합니다.', make() {
      const n = 5, g = Array.from({ length: n }, () => Array(n).fill('')), f = [], name = ['오른쪽', '아래', '왼쪽', '위']; let r = 0, c = 0, d = 0; g[0][0] = 1;
      f.push({ html: grid(g, (y, x) => (y === 0 && x === 0 ? 'on' : '')), note: '(0, 0)에서 오른쪽을 보고 출발합니다. d = 0' });
      for (let k = 2; k <= n * n; k++) { let turned = false, y = r + DIR[d][0], x = c + DIR[d][1]; if (!(y >= 0 && y < n && x >= 0 && x < n && g[y][x] === '')) { d = (d + 1) % 4; turned = true; y = r + DIR[d][0]; x = c + DIR[d][1]; } r = y; c = x; g[r][c] = k; f.push({ html: grid(g, (a, b) => (a === r && b === c ? 'on' : '')), note: turned ? `앞이 막혀 방향을 바꿉니다. d = (${(d + 3) % 4} + 1) % 4 = ${d}, 이제 ${name[d]}입니다.` : `${name[d]}으로 한 칸 갑니다. (${r}, ${c})에 ${k}` }); }
      return f;
    } },
    '04': { t: '투 포인터로 가장 짧은 구간 찾기', ask: '합이 S 이상인 가장 짧은 구간은? 끝을 늘리고, 되면 시작을 당깁니다.', make() {
      const a = many(9, 1, 9), S = rnd(13, 18), f = []; let s = 0, t = 0, best = 0;
      const see = (e) => cells(a, (i) => (i >= s && i <= e ? 'on' : i < s ? 'dim' : '')) + `<p style="margin:8px 0 0">S = ${S}, 지금 합 <b>${t}</b>, 가장 짧은 길이 <b>${best || '없음'}</b></p>`;
      f.push({ html: see(-1), note: '아직 아무것도 고르지 않았습니다.' });
      a.forEach((x, e) => { t += x; f.push({ html: see(e), note: `끝을 늘려 ${x}을(를) 더합니다. 합은 ${t}` + (t >= S ? `, ${S} 이상입니다.` : `, 아직 ${S}보다 작습니다.`) }); while (t >= S) { const len = e - s + 1; best = best ? Math.min(best, len) : len; t -= a[s]; s++; f.push({ html: see(e), note: `길이 ${len}을(를) 기록하고, 시작을 당겨 ${a[s - 1]}을(를) 뺍니다. 합은 ${t}` }); } });
      f.push({ html: see(a.length - 1), note: `끝났습니다. 시작과 끝 모두 뒤로 돌아간 적이 없으므로 많아야 2N번 움직였습니다.` }); return f;
    } },
    '05': { t: '단조 스택으로 더 따뜻한 날 찾기', ask: '스택에는 아직 답을 못 찾은 날이 기다립니다.', make() {
      const a = many(8, 5, 28), w = a.map(() => ''), st = [], f = [];
      const see = (i) => cells(a, (k) => (k === i ? 'on' : st.includes(k) ? 'in' : ''), '기온') + cells(w, (k) => (w[k] !== '' ? 'ok' : ''), '기다린 날') + cells(st.length ? st.map((k) => a[k]) : ['빔'], () => '', '스택');
      f.push({ html: see(-1), note: '왼쪽부터 하루씩 봅니다.' });
      a.forEach((x, i) => { while (st.length && a[st.at(-1)] < x) { const k = st.pop(); w[k] = i - k; f.push({ html: see(i), note: `${x}도는 스택 맨 위의 ${a[k]}도보다 따뜻합니다. ${a[k]}도였던 날의 답은 ${i - k}일입니다.` }); } st.push(i); f.push({ html: see(i), note: `${x}도인 날을 스택에 넣습니다. 스택은 아래에서 위로 갈수록 기온이 높아지지 않습니다.` }); });
      st.forEach((k) => { w[k] = 0; }); st.length = 0; f.push({ html: see(-1), note: '끝까지 남은 날에는 더 따뜻한 날이 없으므로 0입니다. 모든 날이 한 번 들어가고 한 번 나왔습니다.' }); return f;
    } },
    '06': { t: '힙에 넣고 꺼내기', ask: '부모가 자식보다 크지 않기만 하면 됩니다. 전체가 정렬되어 있지는 않습니다.', make() {
      const h = [], f = [], XY = [[240, 26], [120, 80], [360, 80], [60, 136], [180, 136], [300, 136], [420, 136]];
      const see = (on = []) => `<svg viewBox="0 0 480 165" width="480">${h.map((_, i) => (i ? `<line x1="${XY[i][0]}" y1="${XY[i][1]}" x2="${XY[(i - 1) >> 1][0]}" y2="${XY[(i - 1) >> 1][1]}" stroke="var(--line)" stroke-width="2.5"/>` : '')).join('')}${h.map((x, i) => node(...XY[i], x, on.includes(i) ? 1 : 0)).join('')}</svg>` + cells(h.length ? h : ['빔'], (i) => (on.includes(i) ? 'on' : ''), '리스트');
      f.push({ html: see(), note: '빈 힙에 수를 하나씩 넣습니다.' });
      many(7, 1, 60).forEach((x) => { h.push(x); let i = h.length - 1; f.push({ html: see([i]), note: `${x}을(를) 맨 끝에 넣습니다.` }); while (i && h[(i - 1) >> 1] > h[i]) { const p = (i - 1) >> 1; [h[p], h[i]] = [h[i], h[p]]; i = p; f.push({ html: see([i]), note: `부모보다 작으므로 자리를 바꿉니다.` }); } });
      for (let k = 0; k < 2; k++) { const top = h[0], last = h.pop(); h[0] = last; let i = 0; f.push({ html: see([0]), note: `가장 작은 ${top}을(를) 꺼내고, 맨 끝의 ${last}을(를) 맨 위로 옮깁니다.` }); for (;;) { let c = 2 * i + 1; if (c >= h.length) break; if (c + 1 < h.length && h[c + 1] < h[c]) c++; if (h[c] >= h[i]) break; [h[c], h[i]] = [h[i], h[c]]; i = c; f.push({ html: see([i]), note: '더 작은 자식과 자리를 바꾸며 내려갑니다.' }); } }
      f.push({ html: see(), note: '높이가 log N이므로 넣고 꺼내는 일 모두 O(log N)입니다.' }); return f;
    } },
    '07': { t: '일찍 끝나는 예약부터 고르기', ask: '겹치지 않게 가장 많이 고르려면?', make() {
      const b = Array.from({ length: 8 }, () => { const s = rnd(0, 16); return [s, Math.min(20, s + rnd(2, 7))]; }).sort((x, y) => x[1] - y[1]), st = b.map(() => 0), f = []; let free = 0, n = 0;
      const see = (i) => `<svg viewBox="0 0 480 ${b.length * 24 + 24}" width="480">${[0, 5, 10, 15, 20].map((t) => `<line x1="${10 + t * 23}" x2="${10 + t * 23}" y1="0" y2="${b.length * 24}" stroke="var(--line)"/><text x="${10 + t * 23}" y="${b.length * 24 + 18}" text-anchor="middle">${t}</text>`).join('')}<line x1="${10 + free * 23}" x2="${10 + free * 23}" y1="0" y2="${b.length * 24}" stroke="var(--ink)" stroke-width="2.5"/>${b.map(([s, e], k) => `<rect x="${10 + s * 23}" y="${k * 24 + 3}" width="${(e - s) * 23}" height="18" rx="4" fill="${st[k] === 1 ? 'var(--c)' : 'var(--tint)'}" stroke="${k === i ? 'var(--ink)' : st[k] === 2 ? 'var(--no)' : 'var(--c)'}" stroke-width="${k === i ? 3 : 1.5}" opacity="${st[k] === 2 ? 0.45 : 1}"/>`).join('')}</svg>`;
      f.push({ html: see(-1), note: '예약 8개를 끝나는 시각 순서로 놓았습니다. 굵은 세로줄은 체육관이 비는 시각입니다.' });
      b.forEach(([s, e], i) => { if (s >= free) { free = e; n++; st[i] = 1; f.push({ html: see(i), note: `${s}시에 시작하니 받을 수 있습니다. 이제 ${e}시에 빕니다. 받은 예약 ${n}개` }); } else { st[i] = 2; f.push({ html: see(i), note: `${s}시에 시작하는데 ${free}시까지 쓰고 있어 받지 못합니다.` }); } });
      f.push({ html: see(-1), note: `모두 ${n}개를 받았습니다. 한 번 고른 것을 되돌리지 않았는데도 항상 가장 많습니다.` }); return f;
    } },
    '08': { t: '되는 길이와 안 되는 길이의 경계', ask: '막대를 잘라 같은 길이의 응원봉을 K개 이상 만들 때, 가장 긴 길이는?', make() {
      const bars = many(4, 20, 99), K = rnd(6, 12), f = []; let lo = 0, hi = Math.max(...bars) + 1; const top = hi, X = (v) => 10 + (v / top) * 460;
      const see = (m) => `<svg viewBox="0 0 480 82" width="480"><rect x="${X(0)}" y="28" width="${X(lo) - X(0)}" height="20" fill="var(--ok-bg)"/><rect x="${X(hi)}" y="28" width="${X(top) - X(hi)}" height="20" fill="var(--no-bg)"/><rect x="10" y="28" width="460" height="20" fill="none" stroke="var(--ink)"/>${m ? `<line x1="${X(m)}" x2="${X(m)}" y1="20" y2="56" stroke="var(--c)" stroke-width="5"/><text x="${X(m)}" y="15" text-anchor="middle">${m}</text>` : ''}<text x="${Math.max(24, X(lo))}" y="74" text-anchor="end">lo ${lo}</text><text x="${Math.min(440, X(hi) + 4)}" y="74">hi ${hi}</text></svg><p style="margin:6px 0 0">막대 ${bars.join(', ')}. ${K}개 이상 필요</p>`;
      f.push({ html: see(), note: `길이 0은 항상 되고, ${hi}은(는) 항상 안 됩니다. 그 사이에 경계가 있습니다.` });
      while (hi - lo > 1) { const m = (lo + hi) >> 1, n = bars.reduce((s, b) => s + Math.floor(b / m), 0), ok = n >= K; const html = see(m); if (ok) lo = m; else hi = m; f.push({ html, note: `가운데 ${m}(으)로 자르면 ${n}개입니다. ${ok ? '충분하니 lo를 올립니다.' : '모자라니 hi를 내립니다.'}` }); }
      f.push({ html: see(), note: `lo와 hi가 붙었습니다. 답은 ${lo}입니다. 범위가 10억이어도 30번이면 끝납니다.` }); return f;
    } },
    '09': { t: '퀸 다섯 개 놓기', ask: '놓을 수 없으면 바로 돌아옵니다.', make() {
      const n = 5, at = [], f = [], see = (r, c, bad) => grid(Array.from({ length: n }, (_, y) => Array.from({ length: n }, (_, x) => (at[y] === x || (y === r && x === c) ? '♛' : ''))), (y, x) => (y === r && x === c ? (bad ? 'no' : 'on') : at[y] === x ? 'ok' : ''));
      let tries = 0;
      const go = (r) => { if (r === n) return true; for (let c = 0; c < n; c++) { tries++; const hit = at.findIndex((x, y) => x === c || Math.abs(x - c) === r - y); f.push({ html: see(r, c, hit >= 0), note: hit >= 0 ? `${r + 1}행 ${c + 1}열은 ${hit + 1}행의 퀸이 공격합니다. 다음 칸을 봅니다.` : `${r + 1}행 ${c + 1}열에 놓고 다음 행으로 내려갑니다.` }); if (hit < 0) { at.push(c); if (go(r + 1)) return true; at.pop(); f.push({ html: see(-1), note: `${r + 2}행에 놓을 곳이 없습니다. ${r + 1}행의 퀸을 들고 다음 칸으로 옮깁니다.` }); } } return false; };
      f.push({ html: see(-1), note: '한 행에 하나씩, 왼쪽 칸부터 놓아 봅니다.' }); go(0); f.push({ html: see(-1), note: `찾았습니다. 칸을 ${tries}번 확인했습니다. 모든 배치 5⁵ = 3125가지를 보지 않아도 됩니다.` }); return f;
    } },
    '10': { t: 'BFS와 DFS가 퍼지는 모양', ask: '같은 미로를 큐와 스택으로 탐색합니다. 칸의 수는 방문한 순서입니다.', make() {
      const n = 6; let w; const free = (y, x) => y >= 0 && x >= 0 && y < n && x < n && !w[y][x];
      const order = (queue) => { const seen = new Set(['0,0']), out = [], q = [[0, 0]]; while (q.length) { const [y, x] = queue ? q.shift() : q.pop(); out.push([y, x]); [[1, 0], [0, 1], [-1, 0], [0, -1]].forEach(([a, b]) => { const k = `${y + a},${x + b}`; if (free(y + a, x + b) && !seen.has(k)) { seen.add(k); q.push([y + a, x + b]); } }); } return out; };
      do { w = Array.from({ length: n }, (_, y) => Array.from({ length: n }, (_, x) => x + y > 0 && Math.random() < 0.2)); } while (order(true).length < 24);
      const A = order(true), B = order(false), see = (k) => `<div class="duo">${[['큐를 쓰는 BFS', A], ['스택을 쓰는 DFS', B]].map(([t, o]) => { const g = Array.from({ length: n }, () => Array(n).fill('')); o.slice(0, k).forEach(([y, x], i) => { g[y][x] = i + 1; }); const l = o[k - 1]; return `<div><b>${t}</b>${grid(g, (y, x) => (w[y][x] ? 'rock' : l && l[0] === y && l[1] === x ? 'on' : g[y][x] ? 'ok' : ''))}</div>`; }).join('')}</div>`;
      return Array.from({ length: A.length + 1 }, (_, k) => ({ html: see(k), note: k === 0 ? '왼쪽 위에서 출발합니다.' : k === A.length ? '둘 다 갈 수 있는 모든 칸을 한 번씩 방문했습니다. 가장 적은 칸으로 가는 길은 BFS만 보장합니다.' : 'BFS는 가까운 칸부터 고르게, DFS는 한 길을 끝까지 따라갑니다.' }));
    } },
    '11': { t: '사탕 줍기 표 채우기', ask: '위에서 온 값과 왼쪽에서 온 값 가운데 큰 쪽에 이 칸의 사탕을 더합니다.', make() {
      const n = 4, g = Array.from({ length: n }, () => many(n, -5, 9)), d = Array.from({ length: n }, () => Array(n).fill('')), f = []; const see = (r, c, from) => `<div class="duo"><div><b>사탕</b>${grid(g, (y, x) => (y === r && x === c ? 'on' : ''))}</div><div><b>여기까지의 최댓값</b>${grid(d, (y, x) => (y === r && x === c ? 'on' : from && from[0] === y && from[1] === x ? 'in' : ''))}</div></div>`;
      f.push({ html: see(-1), note: '빈 표를 왼쪽 위부터 채웁니다.' });
      for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) { const u = r ? d[r - 1][c] : null, l = c ? d[r][c - 1] : null; let from = null, note; if (u === null && l === null) { d[r][c] = g[r][c]; note = `출발 칸은 ${g[r][c]}입니다.`; } else { const up = l === null || (u !== null && u >= l), best = up ? u : l; from = up ? [r - 1, c] : [r, c - 1]; d[r][c] = best + g[r][c]; note = u === null || l === null ? `${u === null ? '왼쪽' : '위'}에서만 올 수 있습니다. ${best} + (${g[r][c]}) = ${d[r][c]}` : `max(위 ${u}, 왼쪽 ${l}) + (${g[r][c]}) = ${d[r][c]}`; } f.push({ html: see(r, c, from), note }); }
      f.push({ html: see(n - 1, n - 1), note: `답은 오른쪽 아래의 ${d[n - 1][n - 1]}입니다. 길은 20가지지만 16칸만 계산했습니다.` }); return f;
    } },
    '12': { t: '배낭 표 채우기', ask: '넣지 않을 때와 넣을 때를 견줍니다.', make() {
      const it = [[3, rnd(5, 9)], [4, rnd(7, 12)], [2, rnd(2, 6)]], W = 8, d = [Array(W + 1).fill(0)], f = []; const see = (i, w, from) => cells(Array.from({ length: W + 1 }, (_, k) => k), () => 'gone', '용량') + d.map((row, y) => cells(row.concat(Array(W + 1 - row.length).fill('')), (x) => (y === i && x === w ? 'on' : from && from[0] === y && from[1] === x ? 'in' : ''), y ? `무게${it[y - 1][0]} 값${it[y - 1][1]}` : '처음')).join('');
      f.push({ html: see(-1), note: '아무 물건도 보지 않았으면 용량이 얼마든 0입니다.' });
      it.forEach(([w, v], i) => { d.push([]); for (let c = 0; c <= W; c++) { const skip = d[i][c], take = c >= w ? d[i][c - w] + v : null, best = take !== null && take > skip; d[i + 1].push(best ? take : skip); f.push({ html: see(i + 1, c, [i, best ? c - w : c]), note: take === null ? `용량 ${c}에는 무게 ${w}인 물건이 들어가지 않습니다. 윗줄의 ${skip}을(를) 그대로 씁니다.` : `넣지 않으면 ${skip}, 넣으면 ${d[i][c - w]} + ${v} = ${take}. 큰 쪽은 ${Math.max(skip, take)}` }); } });
      f.push({ html: see(it.length, W), note: `용량 ${W}일 때의 답은 ${d[it.length][W]}입니다.` }); return f;
    } },
    '13': { t: '다익스트라로 가장 짧은 길 찾기', ask: 'A에서 출발합니다. 아직 확정되지 않은 곳 가운데 가장 가까운 곳을 확정합니다.', make() {
      const d = { A: 0, B: Infinity, C: Infinity, D: Infinity, E: Infinity, F: Infinity }, fix = new Set(), f = [], via = {}; const see = (now, hot) => graph((i) => (hot.includes(i) || Object.values(via).includes(i) ? 'on' : ''), (k) => (k === now ? 1 : fix.has(k) ? 2 : 0), (k) => (d[k] === Infinity ? '∞' : d[k]));
      f.push({ html: see('', []), note: '동그라미 안의 수는 지금까지 아는 가장 짧은 거리입니다.' });
      while (fix.size < 6) { const now = Object.keys(d).filter((k) => !fix.has(k)).sort((a, b) => d[a] - d[b])[0]; fix.add(now); f.push({ html: see(now, []), note: `남은 곳 가운데 ${now}이(가) ${d[now]}(으)로 가장 가깝습니다. 이 거리는 더 줄어들 수 없습니다.` }); EDGE.forEach(([a, b, w], i) => { const to = a === now ? b : b === now ? a : null; if (!to || fix.has(to)) return; const was = d[to], v = d[now] + w; if (v < was) { d[to] = v; via[to] = i; } f.push({ html: see(now, [i]), note: `${now}을(를) 거쳐 ${to}(으)로 가면 ${d[now]} + ${w} = ${v}. ${v < was ? `${was === Infinity ? '처음 찾은 길입니다' : `${was}보다 짧아 고쳐 씁니다`}.` : `이미 아는 ${was}보다 짧지 않습니다.`}` }); }); }
      f.push({ html: see('', []), note: '색칠된 길만 따라가면 어디든 가장 짧게 갈 수 있습니다.' }); return f;
    } },
    '14': { t: '크루스칼로 가장 싸게 잇기', ask: '싼 길부터 봅니다. 이미 이어진 둘을 또 이으면 순환이 생깁니다.', make() {
      const p = Object.fromEntries('ABCDEF'.split('').map((k) => [k, k])), on = {}, f = []; let sum = 0, n = 0; const find = (x) => (p[x] === x ? x : find(p[x])), see = (i) => graph((k) => (on[k] || (k === i ? 'on' : '')), (k) => (EDGE[i] && EDGE[i].includes(k) ? 1 : 0)) + `<p style="margin:4px 0 0">묶음: ${[...new Set(Object.keys(p).map(find))].map((r) => Object.keys(p).filter((k) => find(k) === r).join('')).join(', ')}. 비용 ${sum}</p>`;
      f.push({ html: see(-1), note: '처음에는 모두 따로 떨어져 있습니다.' });
      EDGE.map((e, i) => [e[2], i]).sort((a, b) => a[0] - b[0]).forEach(([w, i]) => { if (n === 5) return; const [a, b] = EDGE[i], x = find(a), y = find(b); if (x !== y) { p[x] = y; on[i] = 'on'; sum += w; n++; f.push({ html: see(i), note: `비용 ${w}인 ${a}-${b}. 서로 다른 묶음이므로 잇습니다.` }); } else { on[i] = 'no'; f.push({ html: see(i), note: `비용 ${w}인 ${a}-${b}. 이미 같은 묶음이라 건너뜁니다.` }); } });
      f.push({ html: see(-1), note: `여섯 곳을 다섯 개의 길로 모두 이었습니다. 가장 적은 비용은 ${sum}입니다.` }); return f;
    } },
    '15': { t: '에라토스테네스의 체', ask: '소수를 만나면 그 배수를 한꺼번에 지웁니다.', make() {
      const N = 60, out = Array(N + 1).fill(0), f = []; const see = (p, hot = []) => { let h = ''; for (let r = 0; r < N / 10; r++) h += cells(Array.from({ length: 10 }, (_, c) => r * 10 + c + 1), (c) => { const x = r * 10 + c + 1; return x === p ? 'on' : hot.includes(x) ? 'no' : x === 1 || out[x] ? 'dim' : p === 0 ? 'ok' : ''; }); return h; };
      f.push({ html: see(-1), note: '1은 소수가 아니므로 빼고 시작합니다.' });
      for (let p = 2; p * p <= N; p++) { if (out[p]) { f.push({ html: see(p), note: `${p}은(는) 이미 지워졌으니 건너뜁니다.` }); continue; } const hot = []; for (let x = p * p; x <= N; x += p) { if (!out[x]) hot.push(x); out[x] = 1; } f.push({ html: see(p, hot), note: `${p}은(는) 소수입니다. ${p} × ${p} = ${p * p}부터 배수를 지웁니다. 그보다 작은 배수는 이미 지워졌습니다.` }); }
      f.push({ html: see(0), note: `8 × 8 = 64는 60보다 크므로 7까지만 보면 됩니다. 남은 ${out.filter((x, i) => i > 1 && !x).length}개가 60 이하의 소수입니다.` }); return f;
    } },
    '16': { t: '세그먼트 트리에서 최댓값 묻고 고치기', ask: '값 하나가 바뀌어도 위로 log N칸만 고칩니다.', make() {
      const n = 8, t = [...Array(n).fill(0), ...many(n, 1, 60)], f = []; for (let i = n - 1; i; i--) t[i] = Math.max(t[2 * i], t[2 * i + 1]);
      const see = (on = [], ok = []) => `<svg viewBox="0 0 480 200" width="480">${[1, 2, 4, 8].map((w, y) => Array.from({ length: w }, (_, k) => { const i = w + k, W = 464 / w; return `<rect x="${8 + k * W + 2}" y="${6 + y * 44}" width="${W - 4}" height="36" rx="6" fill="${on.includes(i) ? 'var(--c)' : ok.includes(i) ? 'var(--ok-bg)' : 'var(--bg)'}" stroke="${ok.includes(i) ? 'var(--ok)' : 'var(--ink)'}"/><text x="${8 + k * W + W / 2}" y="${29 + y * 44}" text-anchor="middle"${on.includes(i) ? ' style="fill:#1d1329"' : ''}>${t[i]}</text>${w === 8 ? `<text x="${8 + k * W + W / 2}" y="194" text-anchor="middle" style="fill:var(--soft)">${k + 1}번</text>` : ''}`; }).join('')).join('')}</svg>`;
      f.push({ html: see(), note: '맨 아래가 원래 값이고, 위 칸은 바로 아래 두 칸 가운데 큰 값입니다.' });
      const a = rnd(1, 3), b = rnd(6, 8); let l = a - 1 + n, r = b + n, best = 0; const got = []; while (l < r) { if (l % 2) { best = Math.max(best, t[l]); got.push(l); l++; f.push({ html: see([], [...got]), note: `${a}~${b}번의 최댓값: 이 칸은 구간 안에 꼭 맞으므로 씁니다. 지금까지 ${best}` }); } if (r % 2) { r--; best = Math.max(best, t[r]); got.push(r); f.push({ html: see([], [...got]), note: `${a}~${b}번의 최댓값: 이 칸도 구간 안에 꼭 맞습니다. 지금까지 ${best}` }); } l >>= 1; r >>= 1; }
      f.push({ html: see([], got), note: `초록 칸 ${got.length}개만 보고 ${a}~${b}번의 최댓값 ${best}을(를) 구했습니다.` });
      let i = rnd(1, 8) + n - 1; const v = rnd(61, 99); t[i] = v; f.push({ html: see([i]), note: `${i - n + 1}번 값을 ${v}(으)로 바꿉니다.` }); while (i > 1) { i >>= 1; t[i] = Math.max(t[2 * i], t[2 * i + 1]); f.push({ html: see([i]), note: '바로 위 칸을 다시 계산합니다.' }); }
      return f;
    } },
  };
})();

// 수와 알파벳 뒤의 '을(를)' 같은 말을 읽는 소리에 맞게 고른다
const josa = (s) => s.replace(/([0-9A-Z])(을\(를\)|은\(는\)|이\(가\)|\(으\)로)/g, (_, c, j) => { const end = '013678'.includes(c); return c + ({ '을(를)': '을를', '은(는)': '은는', '이(가)': '이가' }[j]?.[end ? 0 : 1] ?? ('036'.includes(c) ? '으로' : '로')); });

function mountViz(box, id, given) {
  if (id === '01') {                    // 시간 복잡도는 장면 대신 N을 직접 바꾸어 본다
    const ROW = [['O(log N)', (n) => Math.log2(n)], ['O(N)', (n) => n], ['O(N log N)', (n) => n * Math.log2(n)], ['O(N²)', (n) => n * n], ['O(N³)', (n) => n ** 3], ['O(2^N)', (n) => 2 ** n]];
    const say = (s) => (s < 0.01 ? '눈 깜짝할 사이' : s < 1 ? `${s.toFixed(2)}초` : s < 60 ? `${s.toFixed(1)}초` : s < 3600 ? `${Math.round(s / 60)}분` : s < 86400 ? `${Math.round(s / 3600)}시간` : s < 3.15e7 ? `${Math.round(s / 86400)}일` : s < 3.15e9 ? `${Math.round(s / 3.15e7)}년` : '100년 넘게');
    box.innerHTML = `<h2>N이 커지면 얼마나 걸릴까</h2><p class="ask">1초에 2천만 번 계산한다고 어림잡은 시간입니다. 손잡이를 움직여 보세요.</p><div class="see"></div><div class="row"><b style="min-width:8.5em"></b><input type="range" min="1" max="7" step=".1" value="3" aria-label="N의 크기"></div><p class="note"></p>`;
    const inp = box.querySelector('input'), draw = () => {
      const n = Math.round(10 ** +inp.value), T = ROW.map(([k, f]) => [k, f(n) / 2e7]);
      box.querySelector('.row b').textContent = `N = ${n.toLocaleString('ko-KR')}`;
      box.querySelector('.see').innerHTML = `<div class="bar2">${T.map(([k, s]) => `<span>${k}</span><i class="${s > 2 ? 'over' : ''}" style="width:${Math.max(1, Math.min(100, (Math.log10(Math.max(s, 1e-7)) + 7) / 9 * 100))}%"></i><span>${say(s)}</span>`).join('')}</div>`;
      const ok = T.filter(([, s]) => s <= 2).map(([k]) => k); box.querySelector('.note').textContent = `2초 안에 끝나는 것은 ${ok.at(-1)}까지입니다. 막대는 한 눈금이 열 배인 로그 눈금입니다.`;
    };
    inp.addEventListener('input', draw); draw(); return;
  }
  const v = given || VIZ[id]; let f, k, timer;
  box.innerHTML = `<h2>${v.t}</h2><p class="ask">${v.ask}</p><div class="see"></div><p class="note" aria-live="polite"></p><div class="row"><button class="btn play" type="button">재생</button><button class="btn line back" type="button">이전</button><button class="btn line next" type="button">다음</button><input type="range" min="0" value="0" aria-label="장면"><button class="text new" type="button">새 입력</button></div>`;
  const $ = (s) => box.querySelector(s), bar = $('input');
  const show = (i) => { k = Math.max(0, Math.min(f.length - 1, i)); $('.see').innerHTML = f[k].html; $('.note').textContent = josa(f[k].note); bar.value = k; $('.back').disabled = k === 0; $('.next').disabled = k === f.length - 1; };
  const stop = () => { clearInterval(timer); timer = null; $('.play').textContent = '재생'; };
  const fresh = () => { stop(); f = v.make(); bar.max = f.length - 1; show(0); };
  $('.play').addEventListener('click', () => { if (timer) { stop(); return; } if (k === f.length - 1) show(0); $('.play').textContent = '멈춤'; timer = setInterval(() => { if (k >= f.length - 1) stop(); else show(k + 1); }, id === '10' || id === '03' ? 450 : 1300); });
  $('.back').addEventListener('click', () => { stop(); show(k - 1); }); $('.next').addEventListener('click', () => { stop(); show(k + 1); }); bar.addEventListener('input', () => { stop(); show(+bar.value); });
  $('.new').addEventListener('click', fresh); $('.new').hidden = !!given || ['03', '09', '13', '14', '15'].includes(id);
  fresh();
}
