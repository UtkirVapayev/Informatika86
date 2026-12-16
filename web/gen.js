// Informatika 86+ — hisob-kitob savollari generatori.
// Har bir shablon yangi savol yaratadi; toʻgʻri javob kod bilan hisoblanadi.
(function (root) {
'use strict';
const R = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
const pick = a => a[Math.floor(Math.random() * a.length)];
const shuffle = a => { const r = a.slice(); for (let i = r.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [r[i], r[j]] = [r[j], r[i]]; } return r; };
const ROST = 'ROST', YOL = 'YOLGʻON';

// Toʻgʻri javob + chalgʻituvchi variantlar: 4 ta har xil variant (kam boʻlsa — boricha)
let noPad = false;
function opts(correct, cands, n = 4) {
  const c = String(correct), out = [c];
  const add = x => { const s = String(x); if (out.length < n && s !== '' && s !== 'NaN' && s !== 'undefined' && !out.includes(s)) out.push(s); };
  cands.forEach(add);
  const num = Number(c);
  if (/^-?\d+$/.test(c) && !noPad) for (const d of [2, -2, 3, 4, -3, 5]) if (num + d >= 0) add(num + d);
  return out;
}
function mk(sec, top, q, correct, cands, e, m, tpl, chk) {
  const o = opts(correct, cands);
  if (o.length < 2) return null;
  return { sec, top, t: 'Y1', q, o, a: 0, e, m, src: 'Generator', real: false, gen: true, tpl, chk };
}
const S1 = '1. Axborot va raqamli savodxonlik', S2 = '2. Kompyuter tizimlari va ofis', S3 = '3. Mantiq va algoritmlar', S4 = "4. Dasturlash va ma'lumotlar", S5 = '5. Grafika va veb', S6 = '6. Tarmoqlar';
const M = {
  sanoq: '7-sinf (2021), 3–4-darslar: sanoq sistemalari, 13–20-betlar',
  mantiq: '9-sinf (2020), 1- va 4-darslar: mantiq asoslari, rostlik jadvali, 5–13-betlar',
  sikl: '9-sinf (2020), 49–50-darslar: for operatori, 83-bet; 22-dars: takrorlanuvchi algoritmlar, 41-bet',
  py: '9-sinf (2020), 38-dars: Pythonda operator va ifodalar, 69-bet',
  satr: '9-sinf (2020), 36-dars: Pythonda satrlar bilan ishlash, 66-bet',
  olchov: '5-sinf (2020), 4-dars: axborot oʻlchov birliklari, 18-bet; 7-sinf (2021), 6-dars: matnli axborotni kodlash, 26-bet',
  grafik: '7-sinf (2021), 7-dars: grafik axborotlarni kodlash, 29-bet',
  excel: '10-sinf (2021), 12–14-darslar: elektron jadvalda formulalar va funksiyalar, 43–52-betlar',
  ip: '11-sinf (2021), 27–28-darslar: IP-manzillash, 172-bet',
  komb: 'Kombinatorika (oʻrin almashtirish) — matematika kursi; darsliklar indeksida alohida dars yoʻq'
};
const BASES = { 2: 'ikkilik', 8: 'sakkizlik', 10: 'oʻnlik', 16: 'oʻn oltilik' };
const toB = (n, b) => n.toString(b).toUpperCase();

// ---------- 1. Sanoq sistemasidan oʻtkazish
function conv() {
  const n = R(20, 999), from = pick([10, 2, 8, 16]), to = pick([2, 8, 10, 16].filter(b => b !== from));
  const src = toB(n, from), ans = toB(n, to);
  const cands = shuffle([n + 1, n - 1, n + 2, n + to, n - to, n * 2]).map(x => toB(x, to));
  cands.unshift(ans.split('').reverse().join(''));
  let e;
  if (from !== 10) e = `${src}(${from}) = ` + src.split('').map((d, i) => `${parseInt(d, from)}·${from}^${src.length - 1 - i}`).join(' + ') + ` = ${n}(10)` + (to !== 10 ? `; keyin ${n} ni ${to} ga ketma-ket boʻlib, qoldiqlarni teskari tartibda yozamiz: ${ans}(${to}).` : '.');
  else { const st = []; let x = n; while (x > 0) { st.push(`${x}:${to}=${Math.floor(x / to)} (qoldiq ${toB(x % to, to)})`); x = Math.floor(x / to); } e = `${n} ni ${to} ga ketma-ket boʻlamiz: ${st.join('; ')}. Qoldiqlarni oxiridan yozamiz: ${ans}.`; }
  if ((from === 2 && (to === 8 || to === 16)) || (to === 2 && (from === 8 || from === 16))) e += ` Tez usul: ${from === 2 ? to : from} lik raqamning har biri ${(from === 8 || to === 8) ? 3 : 4} ta ikkilik raqamga mos keladi.`;
  return mk(S3, 'Sanoq sistemalari', `${src}(${from}) sonini ${BASES[to]} sanoq sistemasiga oʻtkazing.`, ans, cands, e, M.sanoq, 'conv', { k: 'conv', src, from, to, ans });
}
// ---------- 2. Aralash asosli ifoda
function arith() {
  const x = R(16, 255), y = R(8, 511), z = R(4, 63), ans = x + y - z;
  const xs = toB(x, 16), ys = toB(y, 8), zs = toB(z, 2);
  const naive = parseInt(ys, 10) + x - z;
  const cands = shuffle([x + y + z, naive, ans + 1, ans - 1, ans + 16, ans - 8]);
  const e = `${xs}(16) = ${x}, ${ys}(8) = ${y}, ${zs}(2) = ${z}. Natija: ${x} + ${y} − ${z} = ${ans}.`;
  return mk(S3, 'Sanoq sistemalari', `Hisoblang va natijani oʻnlik sanoq sistemasida yozing: ${xs}(16) + ${ys}(8) − ${zs}(2) = ?(10)`, ans, cands, e, M.sanoq, 'arith', { k: 'arith', xs, ys, zs, ans });
}
// ---------- 3. Qaysi sanoq sistemasida bajarilgan?
const parseB = (s, b) => [...s].every(d => parseInt(d, 36) < b) ? parseInt(s, b) : NaN;
function whichBase() {
  for (let t = 0; t < 200; t++) {
    const b = R(4, 9), x = R(b * b, b * b * b - 1), y = R(b * b, b * b * b - 1);
    const xs = toB(x, b), ys = toB(y, b), zs = toB(x + y, b);
    const okIn = c => { const a = parseB(xs, c), d = parseB(ys, c), s = parseB(zs, c); return !isNaN(a) && !isNaN(d) && !isNaN(s) && a + d === s; };
    const cands = [b - 1, b + 1, b + 2, b - 2, 10].filter(c => c >= 2 && c !== b);
    if (cands.some(okIn) || zs.length < 3) continue;
    const e = `${b} lik sistemada: ${xs} = ${x}, ${ys} = ${y}, ${zs} = ${x + y} (oʻnlikda), ${x} + ${y} = ${x + y} ✓. Maslahat: oxirgi raqamlardan boshlang — ${xs.slice(-1)} + ${ys.slice(-1)} yigʻindisi ${zs.slice(-1)} ga va «elde»ga qanday ajraladi, shuni tekshiring.`;
    return mk(S3, 'Sanoq sistemalari', `${xs} + ${ys} = ${zs} tenglik qaysi sanoq sistemasida toʻgʻri?`, b, shuffle(cands), e, M.sanoq, 'whichBase', { k: 'whichBase', xs, ys, zs, ans: b });
  }
  return null;
}
// ---------- 4. Darajaning oxirgi raqami
function lastDigit() {
  const b = pick([3, 4, 5, 6, 7, 8, 9]), n = R(2, 9), k = R(11, 40);
  let r = 1; for (let i = 0; i < k; i++) r = (r * n) % b;
  const cyc = []; let v = 1; for (let i = 1; i <= b + 1; i++) { v = (v * n) % b; cyc.push(v); }
  const digits = shuffle([...Array(b).keys()].filter(d => d !== r));
  const e = `${b} lik sistemadagi oxirgi raqam — sonning ${b} ga boʻlgandagi qoldigʻi. ${n}^1, ${n}^2, … qoldiqlari: ${cyc.slice(0, 6).join(', ')}… (davriy takrorlanadi). ${n}^${k} mod ${b} = ${r}.`;
  noPad = true; const q_ = mk(S3, 'Sanoq sistemalari', `${n}^${k} sonining ${b} lik sanoq sistemasidagi oxirgi raqamini toping.`, r, digits, e, M.sanoq, 'lastDigit', { k: 'lastDigit', n, p: k, b, ans: r }); noPad = false; return q_;
}
// ---------- Mantiqiy ifodalar
const OPS = [['AND', (a, b) => a && b], ['OR', (a, b) => a || b], ['→', (a, b) => !a || b]];
function rexpr(vars, depth) {
  if (depth === 0 || Math.random() < 0.25) { const v = pick(vars); return Math.random() < 0.3 ? { s: `NOT ${v}`, f: e => !e[v] } : { s: v, f: e => e[v] }; }
  const [name, fn] = pick(OPS), l = rexpr(vars, depth - 1); let r = rexpr(vars, depth - 1);
  for (let i = 0; i < 8 && (r.s === l.s || r.s.replace('NOT ', '') === l.s.replace('NOT ', '')); i++) r = rexpr(vars, depth - 1);
  if (r.s.replace('NOT ', '') === l.s.replace('NOT ', '')) return l;
  const node = { s: `(${l.s} ${name} ${r.s})`, f: e => fn(l.f(e), r.f(e)) };
  return Math.random() < 0.2 ? { s: `NOT ${node.s}`, f: e => !node.f(e) } : node;
}
const strip = s => s.startsWith('(') && s.endsWith(')') && balanced(s.slice(1, -1)) ? s.slice(1, -1) : s;
function balanced(s) { let d = 0; for (const c of s) { if (c === '(') d++; if (c === ')') d--; if (d < 0) return false; } return d === 0; }
const RULES = 'Eslatma: AND — ikkalasi ROST boʻlsagina ROST; OR — kamida bittasi ROST boʻlsa ROST; A → B faqat A=ROST, B=YOLGʻON boʻlganda YOLGʻON; NOT birinchi bajariladi.';
function logicPick() {
  const env = { A: Math.random() < .5, B: Math.random() < .5, C: Math.random() < .5 };
  for (let t = 0; t < 300; t++) {
    const ex = [...Array(12)].map(() => rexpr(['A', 'B', 'C'], 2)).filter(x => x.s.length > 7 && x.s.length < 40);
    const tr = ex.filter(x => x.f(env)), fl = ex.filter(x => !x.f(env));
    if (!tr.length || fl.length < 3) continue;
    const good = tr[0], bad = [...new Set(fl.map(x => strip(x.s)))].slice(0, 3);
    if (bad.length < 3 || bad.includes(strip(good.s))) continue;
    const val = v => env[v] ? ROST : YOL;
    const e = `A = ${val('A')}, B = ${val('B')}, C = ${val('C')} qiymatlarni qoʻyib, ichki qavslardan boshlab hisoblaymiz: ${strip(good.s)} = ROST; qolgan uchtasi YOLGʻON. ${RULES}`;
    return mk(S3, 'Mantiq', `A = ${val('A')}, B = ${val('B')}, C = ${val('C')} boʻlsa, quyidagi ifodalardan qaysi biri ROST?`, strip(good.s), bad, e, M.mantiq, 'logicPick', { k: 'logic', env, good: strip(good.s), bad });
  }
  return null;
}
function truthCount() {
  for (let t = 0; t < 100; t++) {
    const x = rexpr(['A', 'B', 'C'], 2); if (x.s.length < 12 || x.s.length > 44) continue;
    const vs = ['A', 'B', 'C']; if (!vs.every(v => x.s.includes(v))) continue;
    let c = 0; const rows = [];
    for (let i = 0; i < 8; i++) { const e = { A: !!(i & 4), B: !!(i & 2), C: !!(i & 1) }; const r = x.f(e); if (r) { c++; rows.push(`${+e.A}${+e.B}${+e.C}`); } }
    if (c === 0 || c === 8) continue;
    const ex = `3 ta oʻzgaruvchi → 2³ = 8 satr. X = 1 boʻladigan satrlar (ABC): ${rows.join(', ')} — jami ${c} ta. ${RULES}`;
    return mk(S3, 'Mantiq', `X = ${strip(x.s)} funksiyasining rostlik jadvalida nechta satrda X = 1 (ROST) boʻladi?`, c, shuffle([c - 1, c + 1, 8 - c, c + 2, c - 2].filter(v => v >= 0 && v <= 8)), ex, M.mantiq, 'truthCount', { k: 'truth', s: strip(x.s), ans: c });
  }
  return null;
}
function boundX() {
  const CMP = { '<': (x, a) => x < a, '<=': (x, a) => x <= a, '>': (x, a) => x > a, '>=': (x, a) => x >= a };
  for (let t = 0; t < 100; t++) {
    const a = R(5, 40), b = a + R(3, 25), o1 = pick(['<', '<=']), o2 = pick(['<', '<=']), big = Math.random() < .5;
    // NOT (X o1 a) AND (X o2 b)
    const set = []; for (let x = -100; x <= 200; x++) if (!CMP[o1](x, a) && CMP[o2](x, b)) set.push(x);
    if (!set.length) continue;
    const ans = big ? set[set.length - 1] : set[0];
    const e = `NOT (X ${o1} ${a}) ⇔ X ${o1 === '<' ? '>=' : '>'} ${a}. Demak, ${o1 === '<' ? a : a + 1} ≤ X ≤ ${o2 === '<' ? b - 1 : b}. ${big ? 'Eng katta' : 'Eng kichik'} butun son: ${ans}.`;
    return mk(S3, 'Mantiq', `Quyidagi ifoda ROST boʻladigan ${big ? 'eng katta' : 'eng kichik'} butun X sonni toping: NOT (X ${o1} ${a}) AND (X ${o2} ${b})`, ans, shuffle([ans + 1, ans - 1, a, b, big ? b + 1 : a - 1]), e, M.mantiq, 'boundX', { k: 'bound', a, b, o1, o2, big, ans });
  }
  return null;
}
// ---------- Kombinatorika
function perms() {
  const zero = Math.random() < .5, k = R(4, 6), n = R(2, 3);
  const digs = shuffle([1, 2, 3, 4, 5, 6, 7, 8, 9]).slice(0, zero ? k - 1 : k).sort(); if (zero) digs.unshift(0);
  const P = (a, b) => { let r = 1; for (let i = 0; i < b; i++) r *= a - i; return r; };
  const ans = zero ? (k - 1) * P(k - 1, n - 1) : P(k, n);
  const e = zero ? `Birinchi xonaga 0 qoʻyib boʻlmaydi: ${k - 1} usul; qolgan ${n - 1} xonaga qolgan ${k - 1} raqamdan takrorlanmasdan: ${P(k - 1, n - 1)} usul. Jami ${k - 1}·${P(k - 1, n - 1)} = ${ans}.` : `Takrorlanmaydigan oʻrinlashtirish: ${k}·${k - 1}${n === 3 ? '·' + (k - 2) : ''} = ${ans}.`;
  return mk(S3, 'Algoritmlar', `${digs.join(', ')} raqamlaridan foydalanib, raqamlari takrorlanmaydigan nechta ${n} xonali son tuzish mumkin?`, ans, shuffle([P(k, n), Math.pow(k, n), (zero ? k - 1 : k) * Math.pow(k, n - 1), ans + k, P(k, n) / P(n, n)]).filter(x => x !== ans), e, M.komb, 'perms', { k: 'perms', digs, n, ans });
}
// ---------- Axborot hajmi
function infoMsg() {
  const Mn = pick([16, 26, 32, 33, 50, 64, 100, 128, 200, 256]), N = pick([40, 64, 80, 100, 128, 150, 200, 256]);
  const i = Math.ceil(Math.log2(Mn)), bits = N * i, inBytes = bits % 8 === 0 && Math.random() < .5;
  const ans = inBytes ? bits / 8 : bits, unit = inBytes ? 'bayt' : 'bit';
  const c = inBytes ? [N * Math.floor(Math.log2(Mn)) / 8, N, bits, N * 8 / 8 * 2] : [N * Math.floor(Math.log2(Mn)), N * 8, bits / 8, N * (i + 1)];
  const e = `Bitta belgi uchun i bit: 2^i ≥ ${Mn} ⇒ i = ${i} (2^${i} = ${Math.pow(2, i)}). Hajm = ${N} · ${i} = ${bits} bit${inBytes ? ` = ${bits / 8} bayt` : ''}.`;
  return mk(S1, "Axborot, kodlash, o'lchov birliklari", `${Mn} ta belgidan iborat alifbo bilan yozilgan ${N} ta belgili xabarning axborot hajmi necha ${unit}? (Har bir belgi bir xil, eng kam bitlar bilan kodlanadi.)`, ans, shuffle(c).filter(x => Number.isInteger(x)), e, M.olchov, 'infoMsg', { k: 'info', Mn, N, unit, ans });
}
function units() {
  const kind = pick(['kb2bit', 'bit2kb', 'mb2kb']);
  if (kind === 'kb2bit') { const x = R(2, 16), ans = x * 1024 * 8; return mk(S1, "Axborot, kodlash, o'lchov birliklari", `${x} Kbayt necha bitga teng?`, ans, shuffle([x * 1000 * 8, x * 1024, x * 8000, ans * 2]), `1 Kbayt = 1024 bayt, 1 bayt = 8 bit. ${x} · 1024 · 8 = ${ans} bit.`, M.olchov, 'units', { k: 'units', kind, x, ans }); }
  if (kind === 'bit2kb') { const p = R(14, 20), ans = Math.pow(2, p - 13); return mk(S1, "Axborot, kodlash, o'lchov birliklari", `2^${p} bit necha Kbayt?`, ans, shuffle([Math.pow(2, p - 10), Math.pow(2, p - 3), ans * 2, ans / 2].filter(Number.isInteger)), `2^${p} bit = 2^${p - 3} bayt (8 = 2³ ga boʻlamiz) = 2^${p - 13} Kbayt (1024 = 2¹⁰) = ${ans} Kbayt.`, M.olchov, 'units', { k: 'units', kind, p, ans }); }
  const x = R(2, 12), ans = x * 1024; return mk(S1, "Axborot, kodlash, o'lchov birliklari", `${x} Mbayt necha Kbayt?`, ans, shuffle([x * 1000, x * 1024 * 8, x * 100, x * 1024 * 1024]), `1 Mbayt = 1024 Kbayt. ${x} · 1024 = ${ans} Kbayt.`, M.olchov, 'units', { k: 'units', kind, x, ans });
}
function image() {
  const b = pick([1, 2, 4, 8, 16, 24]), K = Math.pow(2, b);
  const W = pick([64, 128, 256, 320, 512, 640, 1024]), H = pick([32, 64, 128, 256, 480, 512]);
  const bits = W * H * b; if (bits % 8192) return image();
  const ans = bits / 8192;
  const e = `${K} xil rang uchun 2^i = ${K} ⇒ i = ${b} bit/piksel. Hajm = ${W}·${H}·${b} = ${bits} bit = ${bits / 8} bayt = ${ans} Kbayt.`;
  return mk(S5, 'Grafika', `${W}×${H} pikselli rasmda ${K} xil rang ishlatilgan. Rasm (siqilmagan holda) necha Kbayt joy egallaydi?`, ans, shuffle([ans * 8, ans * 2, W * H * K / 8192, ans / 2].filter(x => Number.isInteger(x) && x > 0)), e, M.grafik, 'image', { k: 'image', W, H, K, ans });
}
// ---------- Excel
function excelFn() {
  const v = [...Array(5)].map(() => R(1, 12));
  const sum = a => a.reduce((s, x) => s + x, 0);
  const cases = [
    () => { const t = R(3, 8); return [`=COUNTIF(A1:A5;">${t}")`, v.filter(x => x > t).length, `${t} dan katta qiymatlar: ${v.filter(x => x > t).join(', ') || 'yoʻq'}.`, [v.filter(x => x >= t).length, v.filter(x => x < t).length, 5 - v.filter(x => x > t).length]]; },
    () => { const t = R(3, 8), s = sum(v.filter(x => x >= t)); return [`=SUMIF(A1:A5;">=${t}")`, s, `${t} dan katta yoki teng qiymatlar: ${v.filter(x => x >= t).join(' + ') || '0'} = ${s}.`, [sum(v.filter(x => x > t)), sum(v), v.filter(x => x >= t).length]]; },
    () => { const r = Math.max(...v) - Math.min(...v); return ['=MAX(A1:A5)-MIN(A1:A5)', r, `MAX = ${Math.max(...v)}, MIN = ${Math.min(...v)}, farq = ${r}.`, [Math.max(...v), v[4] - v[0], Math.max(...v) + Math.min(...v)]]; },
    () => { const s = sum(v.slice(0, 3)) * 2; return ['=SUM(A1:A3)*2', s, `A1 + A2 + A3 = ${sum(v.slice(0, 3))}, ×2 = ${s}.`, [sum(v) * 2, sum(v.slice(0, 3)), sum(v.slice(0, 2)) * 2]]; },
    () => { const s = sum(v.slice(1, 5)); if (s % 4) return null; return ['=AVERAGE(A2:A5)', s / 4, `(${v.slice(1).join(' + ')}) / 4 = ${s / 4}.`, [sum(v) / 5, s, (s + v[0]) / 4]]; },
    () => ['=COUNT(A1:A5)+A5', 5 + v[4], `COUNT — sonli kataklar soni: 5; A5 = ${v[4]}; 5 + ${v[4]} = ${5 + v[4]}.`, [sum(v) + v[4], 4 + v[4], v[4]]]
  ];
  let c = null; while (!c) c = pick(cases)();
  const [f, ans, e, cand] = c;
  const tbl = v.map((x, i) => `A${i + 1} = ${x}`).join('; ');
  return mk(S2, 'MS Excel', `Elektron jadvalda ${tbl}. B1 katakda ${f} formulasi yozilgan. B1 da qanday qiymat chiqadi?`, ans, shuffle(cand.concat([ans + 1, ans - 1])).filter(x => Number.isFinite(x)), e, M.excel, 'excelFn', { k: 'excelFn', v, f, ans });
}
const COLS = 'ABCDEFGH';
function shiftRef(ref, dc, dr) {
  const m = ref.match(/^(\$?)([A-H])(\$?)(\d+)$/);
  const col = m[1] ? m[2] : COLS[COLS.indexOf(m[2]) + dc], row = m[3] ? +m[4] : +m[4] + dr;
  return `${m[1]}${col}${m[3]}${row}`;
}
function excelCopy() {
  for (let t = 0; t < 50; t++) {
    const refs = [...Array(3)].map(() => { const c = COLS[R(0, 3)], r = R(1, 4), k = R(0, 3); return (k === 1 || k === 3 ? '$' : '') + c + (k === 2 || k === 3 ? '$' : '') + r; });
    const opsy = [pick(['+', '-', '*']), pick(['+', '*'])];
    const fs = r => `=${r[0]}${opsy[0]}${r[1]}${opsy[1]}${r[2]}`;
    const fc = R(2, 4), fr = R(1, 3), dc = R(1, 2), dr = R(1, 3);
    const from = COLS[fc] + fr, to = COLS[fc + dc] + (fr + dr);
    const res = refs.map(r => shiftRef(r, dc, dr));
    const plain = refs.map(r => r.replace(/\$/g, ''));
    const all = plain.map(r => shiftRef(r, dc, dr)), none = refs, rowsOnly = refs.map(r => shiftRef(r, 0, dr)), colsOnly = refs.map(r => shiftRef(r, dc, 0));
    if (res.some(r => !/^[$]?[A-H][$]?\d+$/.test(r))) continue;
    const ans = fs(res), cand = [fs(all), fs(none), fs(rowsOnly), fs(colsOnly)].filter(x => x !== ans);
    if (new Set(cand).size < 2) continue;
    const e = `${from} dan ${to} ga: ustun +${dc}, qator +${dr}. $ belgisi qoʻyilgan qism (ustun yoki qator) oʻzgarmaydi, qolgani siljiydi: ${refs.map((r, i) => `${r} → ${res[i]}`).join(', ')}.`;
    return mk(S2, 'MS Excel', `${from} katakda ${fs(refs)} formulasi bor. U ${to} katakka nusxalansa, formula qanday koʻrinishga keladi?`, ans, cand, e, M.excel, 'excelCopy', { k: 'excelCopy', refs, dc, dr, ans });
  }
  return null;
}
// ---------- Tarmoq
function hosts() {
  const n = R(20, 30), ans = Math.pow(2, 32 - n) - 2, ip = `192.168.${R(0, 254)}.0`;
  const e = `/${n} — 32 bitdan ${n} tasi tarmoq qismi, ${32 - n} tasi xost qismi. Manzillar: 2^${32 - n} = ${ans + 2}; tarmoq manzili va keng tarqatish (broadcast) manzili chiqariladi: ${ans + 2} − 2 = ${ans}.`;
  return mk(S6, 'Tarmoqlar va Internet', `${ip}/${n} tarmoqda qurilmalarga (xostlarga) nechta IP-manzil berish mumkin?`, ans, shuffle([ans + 2, ans + 1, Math.pow(2, n), ans * 2 + 2]), e, M.ip, 'hosts', { k: 'hosts', n, ans });
}
function mask() {
  const n = R(17, 30), bits = '1'.repeat(n) + '0'.repeat(32 - n);
  const m = [0, 8, 16, 24].map(i => parseInt(bits.slice(i, i + 8), 2)).join('.');
  const e = `Niqobdagi birlar sonini sanaymiz: ${[0, 8, 16, 24].map(i => bits.slice(i, i + 8)).join('.')} — ${n} ta bir. Demak /${n}.`;
  return mk(S6, 'Tarmoqlar va Internet', `${m} tarmoq niqobi qaysi prefiksga (CIDR) mos keladi?`, '/' + n, shuffle([n - 1, n + 1, n - 8, n + 2].filter(x => x > 0 && x <= 32)).map(x => '/' + x), e, M.ip, 'mask', { k: 'mask', m, ans: n });
}
// ---------- Python
const pyDiv = (a, b) => Math.floor(a / b), pyMod = (a, b) => ((a % b) + b) % b;
function pyArith() {
  const a = R(10, 99), b = R(3, 9), neg = Math.random() < .5, A = neg ? -a : a;
  const kind = pick(['divmod', 'mix']);
  if (kind === 'divmod') {
    const q = pyDiv(A, b), r = pyMod(A, b), ans = `${q} ${r}`;
    const tq = Math.trunc(A / b), tr = A % b;
    const e = `Pythonda // — pastga (−∞ tomonga) yaxlitlab boʻlish, % — qoldiq boʻluvchi ishorasini oladi va A = (A // b)·b + A % b sharti bajariladi: ${A} // ${b} = ${q}, ${A} % ${b} = ${r}${neg ? ` (C/Pascal’dagi kabi ${tq} va ${tr} emas!)` : ''}.`;
    return mk(S4, 'Python', `Dastur natijasini toping:\nprint(${A} // ${b}, ${A} % ${b})`, ans, shuffle([`${tq} ${tr}`, `${q} ${-r}`, `${q + 1} ${r}`, `${tq} ${r}`, `${q} ${r + 1}`]), e, M.py, 'pyArith', { k: 'py', code: `print(${A} // ${b}, ${A} % ${b})`, ans });
  }
  const c = R(2, 5), ans = String(pyDiv(A, b) * c + pyMod(A, c) - (A % b === 0 ? 0 : 1) * 0);
  const code = `print(${A} // ${b} * ${c} + ${A} % ${c})`;
  const e = `Amallar tartibi: //, *, % bir xil darajada, chapdan oʻngga: (${A} // ${b}) * ${c} = ${pyDiv(A, b) * c}; ${A} % ${c} = ${pyMod(A, c)}; yigʻindi ${ans}.`;
  return mk(S4, 'Python', `Dastur natijasini toping:\n${code}`, ans, shuffle([Math.trunc(A / b) * c + A % c, pyDiv(A, b * c) + pyMod(A, c), +ans + 1, +ans - c]).map(String), e, M.py, 'pyArith', { k: 'py', code, ans });
}
function pySlice() {
  const s = pick(['informatika', 'attestatsiya', 'algoritmlar', 'dasturlash', 'kompyuter', 'tarmoqlar', 'pedagogika']);
  const L = s.length, kind = pick(['ab', 'neg', 'step', 'rev']);
  const sl = (a, b, st) => { const out = []; if (st > 0) for (let i = a; i < b; i += st) out.push(s[i]); else for (let i = a; i > b; i += st) out.push(s[i]); return out.join(''); };
  let code, ans, cand, e;
  if (kind === 'ab') { const a = R(1, 4), b = R(a + 2, Math.min(L - 1, a + 6)); code = `s[${a}:${b}]`; ans = sl(a, b, 1); cand = [sl(a - 1, b, 1), sl(a, b + 1, 1), sl(a + 1, b + 1, 1), sl(a - 1, b - 1, 1)]; e = `Indekslash 0 dan boshlanadi; s[${a}:${b}] — ${a}-indeksdan ${b}-indeksgacha (${b} kirmaydi): «${ans}».`; }
  else if (kind === 'neg') { const k = R(3, 5); code = `s[-${k}:]`; ans = sl(L - k, L, 1); cand = [sl(L - k - 1, L, 1), sl(L - k + 1, L, 1), sl(0, k, 1), sl(L - k, L - 1, 1)]; e = `Manfiy indeks oxiridan sanaladi: s[-${k}:] — oxirgi ${k} ta belgi: «${ans}».`; }
  else if (kind === 'step') { const a = R(0, 2), st = pick([2, 3]); code = `s[${a}::${st}]`; ans = sl(a, L, st); cand = [sl(a + 1, L, st), sl(a, L, st + 1), sl(0, L, st), sl(a, L - 1, st)]; e = `s[${a}::${st}] — ${a}-indeksdan boshlab har ${st}-belgi: «${ans}».`; }
  else { const a = R(1, 3); code = `s[::-1][:${a + 2}]`; ans = sl(L - 1, -1, -1).slice(0, a + 2); cand = [s.slice(0, a + 2), sl(L - 1, -1, -1).slice(0, a + 1), sl(L - 1, -1, -1).slice(1, a + 3), s.slice(-(a + 2))]; e = `s[::-1] satrni teskari aylantiradi: «${sl(L - 1, -1, -1)}», keyin [:${a + 2}] — birinchi ${a + 2} belgi: «${ans}».`; }
  return mk(S4, 'Python', `Dastur natijasini toping:\ns = "${s}"\nprint(${code})`, ans, shuffle(cand).filter(x => x), e, M.satr, 'pySlice', { k: 'slice', s, code, ans });
}
function pyLoop() {
  const kind = pick(['for', 'while']);
  if (kind === 'for') {
    const a = R(1, 5), b = a + R(4, 9), st = pick([1, 2, 3]), k = pick([1, 2, 3]), op = pick(['+', '*']);
    let s = op === '*' ? 1 : 0; const it = []; for (let i = a; i < b; i += st) { it.push(i); s = op === '*' ? s * (k === 1 ? i : i % k + 1) : s + i * k; }
    if (op === '*' && s > 1e6) return pyLoop();
    const body = op === '*' ? (k === 1 ? 's *= i' : `s *= i % ${k} + 1`) : (k === 1 ? 's += i' : `s += i * ${k}`);
    const code = `s = ${op === '*' ? 1 : 0}\nfor i in range(${a}, ${b}${st > 1 ? ', ' + st : ''}):\n    ${body}\nprint(s)`;
    const it2 = []; for (let i = a; i <= b; i += st) it2.push(i);
    const alt = arr => { let x = op === '*' ? 1 : 0; for (const i of arr) x = op === '*' ? x * (k === 1 ? i : i % k + 1) : x + i * k; return x; };
    const e = `range(${a}, ${b}${st > 1 ? ', ' + st : ''}) qiymatlari: ${it.join(', ')} (${b} kirmaydi). Har qadamda ${body}: natija ${s}.`;
    return mk(S4, 'Python', `Dastur natijasini toping:\n${code}`, s, shuffle([alt(it2), alt(it.slice(1)), alt(it.slice(0, -1)), s + k]), e, M.sikl, 'pyLoop', { k: 'pyrun', code, ans: s });
  }
  const x0 = R(50, 500), d = pick([2, 3]), m = pick([0, 1, 2]), wantK = Math.random() < .5;
  let x = x0, k = 0; const tr = [x]; while (x > m) { x = Math.floor(x / d); k++; tr.push(x); }
  const code = `x = ${x0}\nk = 0\nwhile x > ${m}:\n    x = x // ${d}\n    k += 1\nprint(${wantK ? 'k' : 'x, k'})`;
  const ans = wantK ? String(k) : `${x} ${k}`;
  const e = `x qiymatlari: ${tr.join(' → ')}. Shart x > ${m} yolgʻon boʻlganda sikl toʻxtaydi; tana ${k} marta bajarildi.`;
  const cand = wantK ? [k + 1, k - 1, k + 2].map(String) : [`${x} ${k + 1}`, `${tr[tr.length - 2]} ${k - 1}`, `${x} ${k - 1}`, `${tr[tr.length - 2]} ${k}`];
  return mk(S3, 'Algoritmlar', `Dastur natijasini toping:\n${code}`, ans, shuffle(cand), e, M.sikl, 'pyWhile', { k: 'pyrun', code, ans });
}

// ---------- Veb: HEX rang, JavaScript sikli
function hexColor() {
  const c = [R(0, 255), R(0, 255), R(0, 255)].map(x => pick([0, 51, 102, 128, 153, 204, 255, x]));
  const hex = '#' + c.map(x => x.toString(16).toUpperCase().padStart(2, '0')).join('');
  const ans = `rgb(${c.join(', ')})`;
  const sw = [`rgb(${c[2]}, ${c[1]}, ${c[0]})`, `rgb(${c.map(x => parseInt(x.toString(16).padStart(2, '0'), 10) || 0).join(', ')})`, `rgb(${c[1]}, ${c[0]}, ${c[2]})`, `rgb(${c.map(x => Math.min(255, x + 16)).join(', ')})`];
  const e = `HEX kodda juft-juft 16 lik raqamlar: ${hex.slice(1, 3)} → ${c[0]} (qizil), ${hex.slice(3, 5)} → ${c[1]} (yashil), ${hex.slice(5, 7)} → ${c[2]} (ko'k). Masalan, ${hex.slice(1, 3)}(16) = ${parseInt(hex[1], 16)}·16 + ${parseInt(hex[2], 16)} = ${c[0]}.`;
  return mk(S5, 'HTML / CSS', `CSS'dagi ${hex} rangi RGB ko'rinishida qanday yoziladi?`, ans, shuffle(sw), e, '10-sinf (2021): CSS ranglari; 7-sinf (2021), 11-dars: rang modellari, 43-bet', 'hexColor', { k: 'hex', hex, ans });
}
function jsLoop() {
  const a = R(1, 4), b = a + R(3, 7), st = pick([1, 2]), kind = pick(['sum', 'str', 'cond']);
  let code, out;
  if (kind === 'sum') {
    let s = 0; for (let i = a; i <= b; i += st) s += i;
    code = `let s = 0;\nfor (let i = ${a}; i <= ${b}; i${st === 1 ? '++' : ' += ' + st}) {\n  s += i;\n}\nconsole.log(s);`; out = String(s);
    let s2 = 0; for (let i = a; i < b; i += st) s2 += i;
    return mk(S4, 'JavaScript', `JavaScript dasturi konsolga nima chiqaradi?\n${code}`, out, shuffle([s2, s + b, s - a, s + st]).map(String), `i qiymatlari: ${a} dan ${b} gacha (≤ — ${b} ham kiradi)${st > 1 ? ', qadam ' + st : ''}; yig'indi ${s}.`, 'Cambridge 10–11-sinf (2023), 19-bob: JavaScript, 313-bet', 'jsLoop', { k: 'js', code, ans: out });
  }
  if (kind === 'str') {
    let t = ''; for (let i = a; i < b; i += st) t += i;
    code = `let t = "";\nfor (let i = ${a}; i < ${b}; i${st === 1 ? '++' : ' += ' + st}) {\n  t += i;\n}\nconsole.log(t);`; out = t;
    let n = 0; for (let i = a; i < b; i += st) n += i;
    let t2 = ''; for (let i = a; i <= b; i += st) t2 += i;
    return mk(S4, 'JavaScript', `JavaScript dasturi konsolga nima chiqaradi?\n${code}`, out, shuffle([String(n), t2, t.slice(1), t + 'undefined'.slice(0, 0) + String(b)]).filter(x => x !== out), `t — satr (""), shuning uchun += sonlarni QO'SHMAY, satrga ulaydi: "${t}". Taqqoslang: t = 0 bo'lganda natija ${n} bo'lardi.`, 'Cambridge 10–11-sinf (2023), 19-bob: JavaScript, 313-bet', 'jsLoop', { k: 'js', code, ans: out });
  }
  const m = pick([2, 3]); let c = 0; for (let i = a; i <= b + 5; i++) if (i % m === 0) c++;
  code = `let c = 0;\nfor (let i = ${a}; i <= ${b + 5}; i++) {\n  if (i % ${m} === 0) c++;\n}\nconsole.log(c);`; out = String(c);
  return mk(S4, 'JavaScript', `JavaScript dasturi konsolga nima chiqaradi?\n${code}`, out, shuffle([c + 1, c - 1, b + 5 - a, Math.floor((b + 5) / m)]).map(String), `${a} dan ${b + 5} gacha ${m} ga qoldiqsiz bo'linadigan sonlar soni: ${c}.`, 'Cambridge 10–11-sinf (2023), 19-bob: JavaScript, 313-bet', 'jsLoop', { k: 'js', code, ans: out });
}

// ---------- Excel: IF, matn funksiyalari, avtoto'ldirish, yaxlitlash
const XL = { IF: 'ЕСЛИ', LEFT: 'ЛЕВСИМВ', RIGHT: 'ПРАВСИМВ', MID: 'ПСТР', LEN: 'ДЛСТР', ROUND: 'ОКРУГЛ', INT: 'ЦЕЛОЕ', MOD: 'ОСТАТ', ABS: 'ABS', CONCATENATE: 'СЦЕПИТЬ', AVERAGE: 'СРЗНАЧ', SUM: 'СУММ', AND: 'И', OR: 'ИЛИ' };
function fn(ru) { return n => ru ? XL[n] : n; }
const pairs = f => Object.keys(XL).filter(k => f.includes(XL[k] + '(')).map(k => `${XL[k]} = ${k}`).join(', ');
function excelIf() {
  const ru = Math.random() < .5, F = fn(ru), a = R(-9, 20), b = R(-9, 20), c = R(1, 15);
  const kind = pick(['simple', 'and', 'or']);
  let f, ans, e;
  if (kind === 'simple') { const t = R(0, 12); f = `=${F('IF')}(A1+B1>${t};A1*2;B1-C1)`; const cond = a + b > t; ans = cond ? a * 2 : b - c; e = `A1+B1 = ${a + b} ${cond ? '>' : '≤'} ${t} ⇒ shart ${cond ? 'ROST' : 'YOLGʻON'} ⇒ ${cond ? `A1*2 = ${ans}` : `B1−C1 = ${ans}`}.`; }
  else if (kind === 'and') { f = `=${F('IF')}(${F('AND')}(A1>0;B1>C1);A1+B1;C1-A1)`; const cond = a > 0 && b > c; ans = cond ? a + b : c - a; e = `A1>0 — ${a > 0 ? 'rost' : 'yolgʻon'}, B1>C1 — ${b > c ? 'rost' : 'yolgʻon'}; ${ru ? 'И' : 'AND'} ⇒ ${cond ? 'ROST' : 'YOLGʻON'} ⇒ ${ans}.`; }
  else { f = `=${F('IF')}(${F('OR')}(A1<0;C1>B1);A1*C1;A1-B1)`; const cond = a < 0 || c > b; ans = cond ? a * c : a - b; e = `A1<0 — ${a < 0 ? 'rost' : 'yolgʻon'}, C1>B1 — ${c > b ? 'rost' : 'yolgʻon'}; ${ru ? 'ИЛИ' : 'OR'} ⇒ ${cond ? 'ROST' : 'YOLGʻON'} ⇒ ${ans}.`; }
  const alt = kind === 'simple' ? [a * 2, b - c, a + b, c - b] : kind === 'and' ? [a + b, c - a, a - c, b + c] : [a * c, a - b, b - a, a + c];
  if (ru) e += ` (${pairs(f)})`;
  return mk(S2, 'MS Excel', `MS Excel. A1 = ${a}, B1 = ${b}, C1 = ${c}. D1 katakda ${f} formulasi bor. D1 qiymati nechaga teng?`, ans, shuffle(alt), e, '10-sinf (2021), 13–14-darslar: mantiqiy funksiyalar, 46–52-betlar', 'excelIf', { k: 'xlIf', a, b, c, f, kind, ans });
}
function excelText() {
  const ru = Math.random() < .5, F = fn(ru);
  const w = pick(['Informatika', 'Algoritm', 'Kompyuter', 'Attestatsiya', 'Dasturlash', 'Pedagogika', 'Toshkent', 'Samarqand']);
  const kind = pick(['mid', 'leftright', 'len', 'concat']);
  let f, ans, e, alt;
  if (kind === 'mid') { const st = R(2, 4), n = R(2, 4); f = `=${F('MID')}(A1;${st};${n})`; ans = w.substr(st - 1, n); e = `${ru ? 'ПСТР' : 'MID'}(matn; boshlanish; soni): ${st}-belgidan boshlab ${n} ta belgi ⇒ «${ans}».`; alt = [w.substr(st, n), w.substr(st - 1, n + 1), w.substr(st - 2, n), w.substr(0, n)]; }
  else if (kind === 'leftright') { const l = R(2, 4), r = R(2, 3); f = `=${F('CONCATENATE')}(${F('LEFT')}(A1;${l});${F('RIGHT')}(A1;${r}))`; ans = w.slice(0, l) + w.slice(-r); e = `${ru ? 'ЛЕВСИМВ' : 'LEFT'} — chapdan ${l} belgi «${w.slice(0, l)}», ${ru ? 'ПРАВСИМВ' : 'RIGHT'} — oʻngdan ${r} belgi «${w.slice(-r)}»; birlashtirilgan: «${ans}».`; alt = [w.slice(-r) + w.slice(0, l), w.slice(0, l + 1) + w.slice(-r), w.slice(0, l) + w.slice(-r - 1), w.slice(0, r) + w.slice(-l)]; }
  else if (kind === 'len') { const k = R(2, 5); f = `=${F('LEN')}(A1)*${k}-${F('LEN')}(${F('LEFT')}(A1;3))`; ans = w.length * k - 3; e = `${ru ? 'ДЛСТР' : 'LEN'}(A1) = ${w.length}; ${w.length}·${k} − 3 = ${ans}.`; alt = [w.length * k, (w.length - 3) * k, ans + 1, ans - k]; }
  else { f = `=${F('CONCATENATE')}(${F('MID')}(A1;1;3);"-";${F('LEN')}(A1))`; ans = w.slice(0, 3) + '-' + w.length; e = `Birinchi 3 belgi «${w.slice(0, 3)}», keyin «-», keyin uzunlik ${w.length}.`; alt = [w.slice(0, 3) + w.length, w.slice(1, 4) + '-' + w.length, w.slice(0, 3) + '-' + (w.length - 1), w.slice(0, 4) + '-' + w.length]; }
  if (ru) e += ` (${pairs(f)})`;
  return mk(S2, 'MS Excel', `MS Excel. A1 katakda «${w}» matni bor. B1 katakdagi ${f} formulasi natijasi qanday?`, ans, shuffle(alt).filter(x => String(x) !== String(ans)), e, '10-sinf (2021), 13-dars: matnli funksiyalar, 46-bet', 'excelText', { k: 'xlText', w, f, kind, ans: String(ans) });
}
function excelFill() {
  const ru = Math.random() < .5, F = fn(ru), a1 = R(-6, 6), d = pick([-3, -2, 2, 3, 4, 5]), n = R(6, 10), col = Math.random() < .5;
  const last = col ? 'A' + n : 'ABCDEFGHIJ'[n - 1] + '1', second = col ? 'A2' : 'B1';
  const seq = [...Array(n)].map((_, i) => a1 + i * d), sum = seq.reduce((x, y) => x + y, 0);
  const useAvg = sum % n === 0 && Math.random() < .6, k = R(2, 4);
  const f = useAvg ? `=${F('AVERAGE')}(A1:${last})*${k}` : `=${F('SUM')}(A1:${last})`;
  const ans = useAvg ? sum / n * k : sum;
  const e = `Ikki katak belgilanib tortilganda arifmetik progressiya davom etadi: ${seq.join(', ')}. Yigʻindi ${sum}${useAvg ? `, oʻrtacha ${sum / n}, ×${k} = ${ans}` : ''}.${ru ? ` (${pairs(f)})` : ''}`;
  const wrongSeq = [...Array(n)].map(() => a1).reduce((x, y) => x + y, 0);
  const alt = useAvg ? [(sum / n) * k + d, sum * k, (sum - seq[n - 1]) / (n - 1) * k, ans - k] : [sum - seq[n - 1], sum + a1 + n * d, wrongSeq, sum + d];
  return mk(S2, 'MS Excel', `MS Excel. A1 katakka ${a1}, ${second} katakka ${a1 + d} yozildi. Ikkala katak belgilanib, avtotoʻldirish markeri ${last} gacha tortildi. ${f} formulasi natijasi nechaga teng?`, ans, shuffle(alt).filter(Number.isInteger), e, '10-sinf (2021), 10–12-darslar: elektron jadval, 35–45-betlar', 'excelFill', { k: 'xlFill', a1, d, n, f, useAvg, kk: k, ans });
}
function excelRound() {
  const ru = Math.random() < .5, F = fn(ru);
  const x = (R(-999, 999) + R(1, 99) / 100), y = R(10, 99), m = R(3, 9);
  const kind = pick(['round', 'int', 'mod']);
  let f, ans, e, alt;
  const r1 = v => Math.sign(v) * Math.round(Math.abs(v) * 10) / 10;
  if (kind === 'round') { f = `=${F('ROUND')}(A1;1)+${F('ABS')}(B1)`; ans = +(r1(x) + y).toFixed(1); e = `${ru ? 'ОКРУГЛ' : 'ROUND'}(${x};1) = ${r1(x)} (bir xonagacha yaxlitlash); |${y}| = ${y}; yigʻindi ${ans}.`; alt = [+(Math.trunc(x * 10) / 10 + y).toFixed(1), +(r1(x) - y).toFixed(1), +(Math.round(x) + y).toFixed(1), +(r1(x) + y + 0.1).toFixed(1)]; }
  else if (kind === 'int') { f = `=${F('INT')}(A1)+${F('MOD')}(B1;${m})`; const i = Math.floor(x), md = ((y % m) + m) % m; ans = i + md; e = `${ru ? 'ЦЕЛОЕ' : 'INT'} pastga yaxlitlaydi: ${ru ? 'ЦЕЛОЕ' : 'INT'}(${x}) = ${i}${x < 0 ? ' (manfiyda nolga emas, pastga!)' : ''}; ${ru ? 'ОСТАТ' : 'MOD'}(${y};${m}) = ${md}; jami ${ans}.`; alt = [Math.trunc(x) + md, i + Math.floor(y / m), Math.round(x) + md, ans + 1]; }
  else { const yy = -y; f = `=${F('MOD')}(B1;${m})+${F('ABS')}(${F('INT')}(A1))`; const md = ((yy % m) + m) % m, i = Math.abs(Math.floor(x)); ans = md + i; e = `Excel'da ${ru ? 'ОСТАТ' : 'MOD'} natijasi boʻluvchi ishorasida: ${ru ? 'ОСТАТ' : 'MOD'}(${yy};${m}) = ${md}; |${ru ? 'ЦЕЛОЕ' : 'INT'}(${x})| = ${i}; jami ${ans}.`; alt = [(yy % m) + i, md + Math.abs(Math.trunc(x)), -md + i, ans + m];
    if (ru) e += ` (${pairs(f)})`;
    return mk(S2, 'MS Excel', `MS Excel. A1 = ${x}, B1 = ${yy}. C1 katakdagi ${f} formulasi natijasi nechaga teng?`, ans, shuffle(alt), e, '10-sinf (2021), 13–14-darslar: matematik funksiyalar, 46–52-betlar', 'excelRound', { k: 'xlRound', x, y: yy, m, f, kind, ans: String(ans) }); }
  if (ru) e += ` (${pairs(f)})`;
  return mk(S2, 'MS Excel', `MS Excel. A1 = ${x}, B1 = ${y}. C1 katakdagi ${f} formulasi natijasi nechaga teng?`, ans, shuffle(alt), e, '10-sinf (2021), 13–14-darslar: matematik funksiyalar, 46–52-betlar', 'excelRound', { k: 'xlRound', x, y, m, f, kind, ans: String(ans) });
}

const T = { conv, arith, whichBase, lastDigit, logicPick, truthCount, boundX, perms, infoMsg, units, image, excelFn, excelCopy, hosts, mask, pyArith, pySlice, pyLoop, hexColor, jsLoop, excelIf, excelText, excelFill, excelRound };
// Har shablon: boʻlim va mavzu (statistikada savol bilan teng ishlaydi)
const META = {
  conv: [S3, 'Sanoq sistemalari'], arith: [S3, 'Sanoq sistemalari'], whichBase: [S3, 'Sanoq sistemalari'], lastDigit: [S3, 'Sanoq sistemalari'],
  logicPick: [S3, 'Mantiq'], truthCount: [S3, 'Mantiq'], boundX: [S3, 'Mantiq'], perms: [S3, 'Algoritmlar'], pyLoop: [S4, 'Python'],
  infoMsg: [S1, "Axborot, kodlash, o'lchov birliklari"], units: [S1, "Axborot, kodlash, o'lchov birliklari"], image: [S5, 'Grafika'],
  excelFn: [S2, 'MS Excel'], excelCopy: [S2, 'MS Excel'], hosts: [S6, 'Tarmoqlar va Internet'], mask: [S6, 'Tarmoqlar va Internet'], pyArith: [S4, 'Python'], pySlice: [S4, 'Python'], hexColor: [S5, 'HTML / CSS'], jsLoop: [S4, 'JavaScript'], excelIf: [S2, 'MS Excel'], excelText: [S2, 'MS Excel'], excelFill: [S2, 'MS Excel'], excelRound: [S2, 'MS Excel']
};
function make(name) { for (let i = 0; i < 20; i++) { const q = T[name](); if (q && q.o.length >= 2) { const m = META[name]; q.sec = m[0]; q.id = 'g-' + name; return q; } } return null; }
root.GEN = { names: Object.keys(T), meta: META, make };
})(typeof window !== 'undefined' ? window : globalThis);
