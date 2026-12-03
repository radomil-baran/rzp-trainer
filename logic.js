// RZP -> DR trainer: cube model, case data and solution grouping.
(function (root) {
  'use strict';
  const MODEL = {"mv":["U","U'","U2","D","D'","D2","R","R'","R2","L","L'","L2","F","F'","F2","B","B'","B2"],"M":{"U":[[3,0,1,2,4,5,6,7],[0,0,0,0,0,0,0,0],[3,0,1,2,4,5,6,7,8,9,10,11],[0,0,0,0,0,0,0,0,0,0,0,0]],"U'":[[1,2,3,0,4,5,6,7],[0,0,0,0,0,0,0,0],[1,2,3,0,4,5,6,7,8,9,10,11],[0,0,0,0,0,0,0,0,0,0,0,0]],"U2":[[2,3,0,1,4,5,6,7],[0,0,0,0,0,0,0,0],[2,3,0,1,4,5,6,7,8,9,10,11],[0,0,0,0,0,0,0,0,0,0,0,0]],"D":[[0,1,2,3,5,6,7,4],[0,0,0,0,0,0,0,0],[0,1,2,3,5,6,7,4,8,9,10,11],[0,0,0,0,0,0,0,0,0,0,0,0]],"D'":[[0,1,2,3,7,4,5,6],[0,0,0,0,0,0,0,0],[0,1,2,3,7,4,5,6,8,9,10,11],[0,0,0,0,0,0,0,0,0,0,0,0]],"D2":[[0,1,2,3,6,7,4,5],[0,0,0,0,0,0,0,0],[0,1,2,3,6,7,4,5,8,9,10,11],[0,0,0,0,0,0,0,0,0,0,0,0]],"R":[[4,1,2,0,7,5,6,3],[2,0,0,1,1,0,0,2],[8,1,2,3,11,5,6,7,4,9,10,0],[0,0,0,0,0,0,0,0,0,0,0,0]],"R'":[[3,1,2,7,0,5,6,4],[2,0,0,1,1,0,0,2],[11,1,2,3,8,5,6,7,0,9,10,4],[0,0,0,0,0,0,0,0,0,0,0,0]],"R2":[[7,1,2,4,3,5,6,0],[0,0,0,0,0,0,0,0],[4,1,2,3,0,5,6,7,11,9,10,8],[0,0,0,0,0,0,0,0,0,0,0,0]],"L":[[0,2,6,3,4,1,5,7],[0,1,2,0,0,2,1,0],[0,1,10,3,4,5,9,7,8,2,6,11],[0,0,0,0,0,0,0,0,0,0,0,0]],"L'":[[0,5,1,3,4,6,2,7],[0,1,2,0,0,2,1,0],[0,1,9,3,4,5,10,7,8,6,2,11],[0,0,0,0,0,0,0,0,0,0,0,0]],"L2":[[0,6,5,3,4,2,1,7],[0,0,0,0,0,0,0,0],[0,1,6,3,4,5,2,7,8,10,9,11],[0,0,0,0,0,0,0,0,0,0,0,0]],"F":[[1,5,2,3,0,4,6,7],[1,2,0,0,2,1,0,0],[0,9,2,3,4,8,6,7,1,5,10,11],[0,1,0,0,0,1,0,0,1,1,0,0]],"F'":[[4,0,2,3,5,1,6,7],[1,2,0,0,2,1,0,0],[0,8,2,3,4,9,6,7,5,1,10,11],[0,1,0,0,0,1,0,0,1,1,0,0]],"F2":[[5,4,2,3,1,0,6,7],[0,0,0,0,0,0,0,0],[0,5,2,3,4,1,6,7,9,8,10,11],[0,0,0,0,0,0,0,0,0,0,0,0]],"B":[[0,1,3,7,4,5,2,6],[0,0,1,2,0,0,2,1],[0,1,2,11,4,5,6,10,8,9,3,7],[0,0,0,1,0,0,0,1,0,0,1,1]],"B'":[[0,1,6,2,4,5,7,3],[0,0,1,2,0,0,2,1],[0,1,2,10,4,5,6,11,8,9,7,3],[0,0,0,1,0,0,0,1,0,0,1,1]],"B2":[[0,1,7,6,4,5,3,2],[0,0,0,0,0,0,0,0],[0,1,2,7,4,5,6,3,8,9,11,10],[0,0,0,0,0,0,0,0,0,0,0,0]]},"CF":[["U9","R1","F3"],["U7","F1","L3"],["U1","L1","B3"],["U3","B1","R3"],["D3","F9","R7"],["D1","L9","F7"],["D7","B9","L7"],["D9","R9","B7"]],"EF":[["U6","R2"],["U8","F2"],["U4","L2"],["U2","B2"],["D6","R8"],["D2","F8"],["D4","L8"],["D8","B8"],["F6","R4"],["F4","L6"],["B6","L4"],["B4","R6"]],"CC":[["U","R","F"],["U","F","L"],["U","L","B"],["U","B","R"],["D","F","R"],["D","L","F"],["D","B","L"],["D","R","B"]],"EC":[["U","R"],["U","F"],["U","L"],["U","B"],["D","R"],["D","F"],["D","L"],["D","B"],["F","R"],["F","L"],["B","L"],["B","R"]]};
  const MV = MODEL.mv;
  const OPP = { U: 'D', D: 'U', R: 'L', L: 'R', F: 'B', B: 'F' };

  // ---------- cubie model ----------
  const ID = { cp: [0,1,2,3,4,5,6,7], co: [0,0,0,0,0,0,0,0], ep: [0,1,2,3,4,5,6,7,8,9,10,11], eo: [0,0,0,0,0,0,0,0,0,0,0,0] };
  const MS = {};
  for (const m of MV) { const x = MODEL.M[m]; MS[m] = { cp: x[0], co: x[1], ep: x[2], eo: x[3] }; }
  function mul(a, b) {
    const cp = new Array(8), co = new Array(8), ep = new Array(12), eo = new Array(12);
    for (let i = 0; i < 8; i++) { cp[i] = a.cp[b.cp[i]]; co[i] = (a.co[b.cp[i]] + b.co[i]) % 3; }
    for (let i = 0; i < 12; i++) { ep[i] = a.ep[b.ep[i]]; eo[i] = (a.eo[b.ep[i]] + b.eo[i]) % 2; }
    return { cp, co, ep, eo };
  }
  function inv(a) {
    const cp = new Array(8), co = new Array(8), ep = new Array(12), eo = new Array(12);
    for (let i = 0; i < 8; i++) cp[a.cp[i]] = i;
    for (let i = 0; i < 8; i++) co[i] = (3 - a.co[cp[i]]) % 3;
    for (let i = 0; i < 12; i++) ep[a.ep[i]] = i;
    for (let i = 0; i < 12; i++) eo[i] = a.eo[ep[i]];
    return { cp, co, ep, eo };
  }
  function apply(s, moves) { for (const m of moves) s = mul(s, MS[m]); return s; }
  const seqState = moves => apply(ID, moves);
  const parse = str => str.trim().split(/\s+/).filter(Boolean);
  const invMove = m => m.endsWith('2') ? m : (m.endsWith("'") ? m[0] : m + "'");
  const invSeq = ms => ms.slice().reverse().map(invMove);

  // ---------- RZP keys: corner orientation x E-slice edge positions ----------
  const COMBS = [], COMBI = new Int16Array(4096).fill(-1);
  for (let a = 0; a < 12; a++) for (let b = a + 1; b < 12; b++) for (let c = b + 1; c < 12; c++) for (let d = c + 1; d < 12; d++) {
    COMBI[(1 << a) | (1 << b) | (1 << c) | (1 << d)] = COMBS.length; COMBS.push([a, b, c, d]);
  }
  function keyOf(s) {
    let v = 0; for (let i = 0; i < 7; i++) v = v * 3 + s.co[i];
    let mask = 0; for (let p = 0; p < 12; p++) if (s.ep[p] >= 8) mask |= 1 << p;
    return v * 495 + COMBI[mask];
  }
  function stateOfKey(k) {
    let v = Math.floor(k / 495); const e = k % 495;
    const co = new Array(8); let s = 0;
    for (let i = 6; i >= 0; i--) { co[i] = v % 3; v = Math.floor(v / 3); s += co[i]; }
    co[7] = (3 - s % 3) % 3;
    const pos = COMBS[e], ep = new Array(12); let ee = 8, oo = 0;
    for (let p = 0; p < 12; p++) ep[p] = pos.includes(p) ? ee++ : oo++;
    return { cp: ID.cp.slice(), co, ep, eo: ID.eo.slice() };
  }

  // ---------- move encoding in the data files: one letter per move ----------
  const decode = s => Array.from(s, ch => MV[ch.charCodeAt(0) - 97]);
  function trigOf(code) { // moves from the first quarter turn of R/L/F/B to the end
    for (let i = 0; i < code.length; i++) {
      const x = code.charCodeAt(i) - 97, f = (x / 3) | 0, t = x % 3;
      if (f >= 2 && t !== 2) return code.length - i;
    }
    return 0;
  }
  const PRE = [[], ['U'], ["U'"], ['U2'], ['D'], ["D'"], ['D2']];
  for (const u of ['U', "U'", 'U2']) for (const d of ['D', "D'", 'D2']) PRE.push([u, d]);

  // ---------- one DRM: keys, U/D transitions, classes ----------
  function buildDrm(name, text) {
    const nc = +name[0], ke = (+name.split('c')[1].replace('e', '')) / 2;
    const cores = new Map();
    for (const line of text.split('\n')) {
      if (!line) continue;
      const p = line.split(':'); cores.set(+p[0], p.slice(1));
    }
    const keys = [];
    for (let co = 0; co < 2187; co++) {
      let v = co, cnt = 0, s = 0;
      for (let i = 0; i < 7; i++) { const x = v % 3; v = (v / 3) | 0; if (x) cnt++; s += x; }
      if (s % 3) cnt++;
      if (cnt !== nc) continue;
      for (let e = 0; e < 495; e++) {
        let k = 0; for (const p of COMBS[e]) if (p < 8) k++;
        if (k === ke) keys.push(co * 495 + e);
      }
    }
    const idx = new Map(); keys.forEach((k, i) => idx.set(k, i));
    const N = keys.length;
    // single U/D move transitions on key indices
    const one = {};
    for (const m of ['U', "U'", 'U2', 'D', "D'", 'D2']) {
      const t = new Int32Array(N);
      for (let i = 0; i < N; i++) t[i] = idx.get(keyOf(mul(stateOfKey(keys[i]), MS[m])));
      one[m] = t;
    }
    const pre = PRE.map(p => {
      const t = new Int32Array(N);
      for (let i = 0; i < N; i++) { let j = i; for (const m of p) j = one[m][j]; t[i] = j; }
      return t;
    });
    // classes = orbits under U/D turns
    const cls = new Int32Array(N).fill(-1), classes = [];
    for (let i = 0; i < N; i++) {
      if (cls[i] >= 0) continue;
      const c = classes.length, mem = [];
      for (let j = 0; j < PRE.length; j++) { const x = pre[j][i]; if (cls[x] < 0) { cls[x] = c; mem.push(x); } }
      classes.push(mem);
    }
    const coreOf = i => cores.get(keys[i]) || [];
    return { name, keys, idx, N, pre, cls, classes, coreOf };
  }

  // mode 1: exact state, length counts the pre-AUF
  function solsExact(D, i, maxLen) {
    const out = [];
    for (let j = 0; j < PRE.length; j++) for (const c of D.coreOf(D.pre[j][i])) {
      const L = PRE[j].length + c.length;
      if (L <= maxLen) out.push({ pre: PRE[j], core: c, len: L, trig: trigOf(c) });
    }
    out.sort((a, b) => a.len - b.len || cmpStr(fmt(a.pre.concat(decode(a.core))), fmt(b.pre.concat(decode(b.core)))));
    return out;
  }
  // mode 2: U/D independent, length counts only the part after the pre-AUF
  function solsFree(D, i, maxLen) {
    const out = [];
    for (let j = 0; j < PRE.length; j++) for (const c of D.coreOf(D.pre[j][i])) {
      if (c.length <= maxLen) out.push({ pre: PRE[j], core: c, len: c.length, trig: trigOf(c) });
    }
    return out;
  }
  function caseOk1(D, i, o) {
    for (let j = 0; j < PRE.length; j++) for (const c of D.coreOf(D.pre[j][i])) {
      const L = PRE[j].length + c.length, t = trigOf(c);
      if (L <= o.maxOpt && L >= o.minTrig && t >= o.minTrig && t <= o.maxTrig) return true;
    }
    return false;
  }
  function classOk2(D, c, o) {
    for (const i of D.classes[c]) for (const s of D.coreOf(i)) {
      const t = trigOf(s);
      if (s.length <= o.maxOpt && t >= o.minTrig && t <= o.maxTrig) return true;
    }
    return false;
  }
  function optExact(D, i) { let b = 99; for (let j = 0; j < PRE.length; j++) for (const c of D.coreOf(D.pre[j][i])) b = Math.min(b, PRE[j].length + c.length); return b; }
  function optFree(D, i) { let b = 99; for (const x of D.classes[D.cls[i]]) for (const c of D.coreOf(x)) b = Math.min(b, c.length); return b; }

  // ---------- half-turn group membership ----------
  const C96 = new Set();
  (function () {
    const ht = ['U2', 'D2', 'R2', 'L2', 'F2', 'B2'].map(m => MS[m].cp);
    let fr = [ID.cp]; C96.add(ID.cp.join(','));
    while (fr.length) {
      const nf = [];
      for (const p of fr) for (const h of ht) {
        const q = h.map((_, i) => p[h[i]]), k = q.join(',');
        if (!C96.has(k)) { C96.add(k); nf.push(q); }
      }
      fr = nf;
    }
  })();
  const SLICE = [1, 0, 1, 0, 1, 0, 1, 0, 2, 2, 2, 2]; // S slice edges 0,2,4,6; M slice 1,3,5,7; E slice 8-11
  function inH(s) {
    for (let i = 0; i < 8; i++) if (s.co[i]) return false;
    for (let i = 0; i < 12; i++) if (s.eo[i] || SLICE[s.ep[i]] !== SLICE[i]) return false;
    let par = 0; const seen = new Array(12).fill(false);
    for (let i = 0; i < 12; i++) { if (seen[i]) continue; let j = i, len = 0; while (!seen[j]) { seen[j] = true; j = s.ep[j]; len++; } par += len - 1; }
    if (par % 2) return false;
    return C96.has(s.cp.join(','));
  }

  // ---------- symmetries keeping the U/D axis and the F/B axis ----------
  const ROT = [
    { U: 'U', D: 'D', R: 'R', L: 'L', F: 'F', B: 'B' },
    { U: 'D', D: 'U', R: 'R', L: 'L', F: 'B', B: 'F' }, // x2
    { U: 'U', D: 'D', R: 'L', L: 'R', F: 'B', B: 'F' }, // y2
    { U: 'D', D: 'U', R: 'L', L: 'R', F: 'F', B: 'B' }  // z2
  ];
  const SYMS = [];
  for (const r of ROT) for (const mir of [false, true]) SYMS.push({ map: mir ? Object.fromEntries(Object.entries(r).map(([k, v]) => [k, { R: 'L', L: 'R' }[v] || v])) : r, mir });
  function symSeq(sym, ms) { return ms.map(m => { const f = sym.map[m[0]], suf = m.slice(1); return f + (sym.mir ? (suf === '2' ? '2' : (suf === "'" ? '' : "'")) : suf); }); }
  // symmetry acting on an RZP key: positions move with the faces, a mirror reverses corner twists
  const CPOS = MODEL.CC.map(c => c.slice().sort().join('')), EPOS = MODEL.EC.map(c => c.slice().sort().join(''));
  for (const sym of SYMS) {
    sym.cmap = MODEL.CC.map(c => CPOS.indexOf(c.map(f => sym.map[f]).sort().join('')));
    sym.emap = MODEL.EC.map(c => EPOS.indexOf(c.map(f => sym.map[f]).sort().join('')));
  }
  function symKey(k, sym) {
    const st = stateOfKey(k), co = new Array(8), ep = new Array(12).fill(0);
    for (let p = 0; p < 8; p++) co[sym.cmap[p]] = sym.mir ? (3 - st.co[p]) % 3 : st.co[p];
    for (let p = 0; p < 12; p++) if (st.ep[p] >= 8) ep[sym.emap[p]] = 8;
    return keyOf({ cp: ID.cp, co, ep, eo: ID.eo });
  }
  const QS = [];
  for (const u of ['', 'U', 'U2', "U'"]) for (const d of ['', 'D', 'D2', "D'"]) QS.push(seqState([u, d].filter(Boolean)));

  // Sort order inside a case: shortest first, then fewer pre moves, start not on F/B, ending in R, fewer B/L moves
  function sortKey(s) {
    const core = decode(s.core);
    return [s.len, s.pre.length, 'FB'.includes(core[0][0]) ? 1 : 0, core[core.length - 1][0] === 'R' ? 0 : 1, core.filter(m => 'BL'.includes(m[0])).length];
  }
  function cmpStr(a, b) { return a < b ? -1 : a > b ? 1 : 0; }

  // Key of the coset Y·H (H = <U2,D2,R2,L2,F2,B2>): two sequences end in the same coset exactly when they
  // differ only by half turns at the end. Computed on Y^-1, where H acts by relabelling pieces.
  const C96L = [...C96].map(k => k.split(',').map(Number));
  function cosetKey(Y) {
    const Z = inv(Y);
    let best = null;
    for (const g of C96L) {
      let t = ''; for (let i = 0; i < 8; i++) t += g[Z.cp[i]];
      if (best === null || t < best) best = t;
    }
    // edges: slice of each piece, plus parity of the relabelling that sorts each slice
    const cls = [], seenIn = [[], [], []]; const lab = new Array(12);
    for (let i = 0; i < 12; i++) { const sl = SLICE[Z.ep[i]]; cls.push(sl); lab[i] = seenIn[sl].length; seenIn[sl].push(Z.ep[i]); }
    // parity of the map piece -> rank within its slice in position order
    let par = 0;
    for (const arr of seenIn) for (let a = 0; a < arr.length; a++) for (let b = a + 1; b < arr.length; b++) if (arr[a] > arr[b]) par ^= 1;
    return Z.co.join('') + '|' + Z.eo.join('') + '|' + best + '|' + cls.join('') + par;
  }
  // first-move tweaks: half turns on one axis put in front (L' U ... ~ L R2 U ...)
  const TWEAK = [[], ['R2'], ['L2'], ['R2', 'L2'], ['F2'], ['B2'], ['F2', 'B2']].map(seqState);

  // Group the solutions of one case. B is a variant of an earlier main A when B = t·q·σ(A)·h for
  // a front tweak t, a U/D turn q, a symmetry σ (U<->D, R<->L, F<->B, mirror) and half turns h at the end.
  function group(list) {
    const items = list.map(s => ({ ...s, moves: s.pre.concat(decode(s.core)) }));
    items.forEach(s => { s.k = sortKey(s); s.txt = fmt(s.moves); });
    items.sort((a, b) => { for (let i = 0; i < 5; i++) if (a.k[i] !== b.k[i]) return a.k[i] - b.k[i]; return cmpStr(a.txt, b.txt); });
    const owner = new Map();
    for (const s of items) {
      const key = cosetKey(seqState(s.moves));
      const host = owner.get(key);
      if (host) { s.main = false; s.of = host; host.nvar = (host.nvar || 0) + 1; continue; }
      s.main = true;
      for (const sym of SYMS) {
        const ss = seqState(symSeq(sym, decode(s.core))); // the pre-AUF is covered by q
        for (const t of TWEAK) { const ts = mul(t, ss); for (const q of QS) { for (const st of [mul(q, ts), mul(t, mul(q, ss))]) { const k = cosetKey(st); if (!owner.has(k)) owner.set(k, s); } } }
      }
    }
    return items;
  }

  // Display: in a pair of opposite-face moves, the quarter turn goes first (L' R2, not R2 L')
  function fixOrder(ms) {
    const a = ms.slice();
    for (let i = 0; i + 1 < a.length; i++) {
      if (OPP[a[i][0]] === a[i + 1][0] && a[i].endsWith('2') && !a[i + 1].endsWith('2')) { const t = a[i]; a[i] = a[i + 1]; a[i + 1] = t; i++; }
    }
    return a;
  }
  const fmt = ms => fixOrder(ms).join(' ');

  // ---------- facelets for drawing ----------
  const FI = { U: 0, R: 1, F: 2, D: 3, L: 4, B: 5 };
  const fpos = n => FI[n[0]] * 9 + (+n.slice(1)) - 1;
  function facelets(s) {
    const f = new Array(54);
    for (const F of 'URFDLB') f[FI[F] * 9 + 4] = F;
    for (let p = 0; p < 8; p++) for (let k = 0; k < 3; k++) f[fpos(MODEL.CF[p][(k + s.co[p]) % 3])] = MODEL.CC[s.cp[p]][k];
    for (let p = 0; p < 12; p++) for (let k = 0; k < 2; k++) f[fpos(MODEL.EF[p][(k + s.eo[p]) % 2])] = MODEL.EC[s.ep[p]][k];
    return f;
  }

  // ---------- other slices of the same U/D-layer picture ----------
  const SL = { 8: 'FR', 9: 'FL', 10: 'BL', 11: 'BR' };
  const SLICE_LABELS = {
    1: [['Diag 1', [[9], [11]], 'bad edge in the slice at FL or BR'], ['Diag 2', [[8], [10]], 'bad edge in the slice at FR or BL']],
    2: [['Side', [[8, 11], [9, 10]], 'holes FR+BR or FL+BL'], ['Front', [[8, 9], [10, 11]], 'holes FR+FL or BR+BL'], ['Diag 1', [[9, 11]], 'holes FL+BR'], ['Diag 2', [[8, 10]], 'holes FR+BL']],
    3: [['Diag 1', [[8, 10, 11], [8, 9, 10]], 'good edge in the slice at FL or BR'], ['Diag 2', [[9, 10, 11], [8, 9, 11]], 'good edge in the slice at FR or BL']]
  };
  function canon(D, i) { let b = Infinity; for (const sym of SYMS) { const j = D.idx.get(symKey(D.keys[i], sym)); if (j !== undefined) b = Math.min(b, D.cls[j]); } return b; }
  function sliceOptions(D, i) {
    const k = D.keys[i], co = Math.floor(k / 495), pos = COMBS[k % 495];
    const ud = pos.filter(p => p < 8), holes = [8, 9, 10, 11].filter(p => !pos.includes(p));
    const labels = SLICE_LABELS[holes.length];
    if (!labels) return [];
    const out = [];
    for (const [label, sets, title] of labels) {
      const curSet = sets.find(h => h.length === holes.length && h.every(x => holes.includes(x)));
      const h = curSet || sets[0];
      const good = [8, 9, 10, 11].filter(p => !h.includes(p));
      const mask = ud.concat(good).reduce((m, p) => m | (1 << p), 0);
      let e = -1; for (let t = 0; t < COMBS.length; t++) if (COMBS[t].reduce((m, p) => m | (1 << p), 0) === mask) { e = t; break; }
      const j = D.idx.get(co * 495 + e);
      if (j === undefined) continue;
      const c = canon(D, j), same = out.find(o => o.canon === c);
      if (same) { same.label += ' = ' + label; same.title += '; ' + title; if (curSet) { same.i = j; same.current = true; } continue; }
      out.push({ label, title, i: j, canon: c, current: !!curSet });
    }
    return out;
  }

  const api = { MV, MS, ID, mul, inv, apply, seqState, parse, invSeq, keyOf, stateOfKey, decode, trigOf, PRE, buildDrm, solsExact, solsFree, caseOk1, classOk2, optExact, optFree, inH, group, fmt, facelets, SYMS, symSeq, cosetKey, symKey, COMBS, sliceOptions };
  if (typeof module !== 'undefined') module.exports = api; else root.RZP = api;
})(this);
