/* 일꾼(worker.js)에게 일을 맡기고 답을 기다린다. 정해진 시간 동안 소식이 없으면 멈춘 것으로 본다 */
const PY = (() => {
  const url = new URL('worker.js', document.currentScript.src).href;
  let worker, ready, giveUp, now = null, seq = 0;
  function kill(r) { worker?.terminate(); worker = ready = null; giveUp?.(new Error(r?.kind || 'load')); giveUp = null; if (now) { const j = now; now = null; clearTimeout(j.timer); j.ok(r); } }
  function boot() {
    return ready ??= new Promise((ok, no) => {
      giveUp = no; const fail = () => kill({ kind: 'load' });
      try { worker = new Worker(url); } catch (_) { fail(); return; }
      worker.onerror = fail;
      worker.onmessage = ({ data: d }) => {
        if (d.type === 'ready') ok(); else if (d.type === 'fail') fail(); else if (now && now.id === d.id) {
          clearTimeout(now.timer);
          if (d.type === 'done') { const j = now; now = null; j.ok(d.r); return; }
          now.timer = setTimeout(() => kill({ kind: 'time' }), now.patience * 1000);
          if (d.type === 'step') now.step?.(d);
        }
      };
    });
  }
  return {
    get warm() { return !!ready; }, boot,
    async ask(job, data, { step, patience = 12 } = {}) { await boot(); return new Promise((ok) => { const id = ++seq; now = { id, ok, step, patience, timer: setTimeout(() => kill({ kind: 'time' }), 40000) }; worker.postMessage({ ...data, job, id }); }); },
    stop() { kill({ kind: 'stop' }); },
    tips: {
      SyntaxError: '괄호, 따옴표, 콜론(:)이 빠지지 않았는지 그 줄과 바로 윗줄을 살펴보세요.', IndentationError: '들여쓰기 칸 수를 맞춰 보세요.', TabError: '탭과 띄어쓰기가 섞여 있습니다.',
      NameError: '이름의 철자와 대소문자를 확인하세요.', TypeError: '문자열과 수를 섞어 계산하지 않았는지 확인하세요. input()으로 받은 값은 문자열입니다.',
      ValueError: '한 줄에 여러 값이 있다면 split()이 필요합니다. 빈 줄을 int로 바꾸지 않았는지도 확인하세요.', IndexError: '번호가 범위를 벗어났습니다. 0부터 세는지 1부터 세는지 확인하세요.', KeyError: '딕셔너리에 없는 키입니다. in으로 먼저 확인하거나 get()을 써 보세요.',
      EOFError: '주어진 입력보다 input()을 더 많이 불렀습니다.', RecursionError: '재귀가 너무 깊습니다. 끝나는 조건을 확인하고, 깊이가 정말 깊다면 스택으로 바꿔 보세요.', ZeroDivisionError: '0으로 나누었습니다.',
      ModuleNotFoundError: '표준 라이브러리만 쓸 수 있습니다. 대회에서도 마찬가지입니다.', long: '출력이 너무 많아 멈췄습니다. 반복이 끝나는 조건을 확인하세요.', time: '시간 안에 끝나지 않았습니다.', stop: '멈췄습니다.', load: '파이썬을 불러오지 못했습니다. 인터넷 연결을 확인하고 다시 눌러 보세요.',
      Crash: '실행 도중 멈췄습니다. 다시 눌러 보세요.',
    },
  };
})();
