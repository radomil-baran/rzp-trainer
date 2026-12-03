// Scrambler worker: cubejs (Kociemba two-phase), MIT licence, by Petri Lehtinen.
importScripts('cube.js', 'solve.js');
let ready = false;
self.onmessage = function (e) {
  const a = e.data;
  try {
    if (a.cmd === 'init') {
      if (!ready) { Cube.initSolver(); ready = true; }
      self.postMessage({ cmd: 'init', ok: true });
    } else if (a.cmd === 'solve') {
      if (!ready) { Cube.initSolver(); ready = true; }
      const c = new Cube();
      c.move(a.scramble);
      self.postMessage({ cmd: 'solve', id: a.id, alg: c.solve() });
    }
  } catch (err) {
    self.postMessage({ cmd: 'error', id: a.id, msg: String(err) });
  }
};
