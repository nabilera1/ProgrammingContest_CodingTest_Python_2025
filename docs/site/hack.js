/* 반례 찾기: 그럴듯하지만 틀린 코드에서 틀리는 입력을 만들어 낸다 */
(async () => {
  const box = document.getElementById('hack'), q = new URLSearchParams(location.search);
  let data; try { data = await loadData(); } catch (_) { box.textContent = '자료를 불러오지 못했습니다. 새로 고침 해 주세요.'; return; }
  const ids = Object.keys(data.hacks).sort(), won = new Set(store.get('hacked', []));
  let id = ids.includes(q.get('p')) ? q.get('p') : ids.find((x) => !won.has(x)) || ids[0];
  const side = () => { document.getElementById('list').innerHTML = `<p style="padding-right:8px">${won.size ? `${ids.length}개 가운데 ${won.size}개를 찾았습니다.` : '아직 찾은 반례가 없습니다.'}</p><ul>${ids.map((x) => `<li><a style="--c:${unitOf(x).c}" href="hack.html?p=${x}"${x === id ? ' aria-current="page"' : ''}>${esc(data.hacks[x].title)}${won.has(x) ? ' (찾음)' : ''}</a></li>`).join('')}</ul>`; };
  side();
  const h = data.hacks[id], p = data.problems[id], [raw, code] = await Promise.all([loadText(`problems/${id}.md`), loadText(`hacks/${id}.py`)]);
  box.style.setProperty('--c', unitOf(id).c);
  box.innerHTML = `<h2>${esc(h.title)}</h2><p>문제는 <a href="problem.html?p=${id}">${esc(p.title)}</a>입니다. 이 코드는 예제를 통과하지만 틀린 코드입니다.</p><details class="give"><summary>문제 다시 읽기</summary><div class="st"></div></details><div class="wrong"></div>
    <h3>틀리는 입력을 만들어 보세요</h3><p>문제의 조건에 맞는 작은 입력이면 됩니다. 아래에는 예제가 들어 있습니다.</p><div class="give"><textarea rows="7" spellcheck="false" aria-label="반례로 넣을 입력"></textarea></div><div class="row"><button class="btn" type="button">이 입력으로 견주기</button></div><div class="res" aria-live="polite"></div><div class="hints"><details><summary>귀띔</summary><div>${esc(h.hint)}</div></details></div>`;
  renderDoc(box.querySelector('.st'), raw.split('---\n').slice(2).join('---\n').split(/^### (?=예제)/m)[0]);
  renderDoc(box.querySelector('.wrong'), '```python\n' + code.replace(/^(# .*\n)+/, '') + '```');
  const area = box.querySelector('textarea'), go = box.querySelector('.btn'), res = box.querySelector('.res');
  area.value = p.examples[0][0];
  go.addEventListener('click', async () => {
    go.disabled = true; res.innerHTML = `<p class="say">${PY.warm ? '두 코드를 실행하고 있습니다.' : '파이썬을 준비하고 있습니다. 처음 한 번은 몇 초 걸립니다.'}</p>`;
    let r; try { r = await PY.ask('hack', { pid: id, input: area.value }); } catch (_) { r = { kind: 'load' }; }
    go.disabled = false;
    if (r.kind) { res.innerHTML = `<p class="say no">${PY.tips[r.kind] || '실행하지 못했습니다.'}</p>`; return; }
    if (r.why) { res.innerHTML = `<p class="say no">문제의 조건에 맞지 않는 입력입니다</p><p>${esc(r.why)}</p>`; return; }
    const hit = r.wrong !== r.right;
    if (hit) { won.add(id); store.set('hacked', [...won]); side(); }
    const next = ids.find((x) => !won.has(x));
    res.innerHTML = `<p class="say ${hit ? 'yes' : ''}">${hit ? '반례를 찾았습니다!' : '이 입력에서는 두 답이 같습니다. 다른 입력을 넣어 보세요.'}</p><div class="cmp"><b>맞는 답</b><b>이 코드의 답</b><pre class="io">${esc(r.right)}</pre><pre class="io">${esc(r.wrong)}</pre></div>${hit ? `<p style="margin-top:12px">왜 틀렸는지 한 문장으로 설명해 보세요. ${next ? `<a href="hack.html?p=${next}">다음 코드: ${esc(data.hacks[next].title)}</a>` : '12개를 모두 찾았습니다.'}</p>` : ''}`;
  });
})();
