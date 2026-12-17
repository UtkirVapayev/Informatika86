// ===== Maqsad va o'quv yo'li
// Ball chegaralari: Vazirlar Mahkamasining 2021-yil 17-sentabrdagi 572-son qarori bilan tasdiqlangan Nizom, 44-band (toifa) va 48-band (70% ustama).
const TOIFA = { mut: 'Mutaxassis', t2: 'Ikkinchi toifa', t1: 'Birinchi toifa', oliy: 'Oliy toifa' };
const AIMS = {
  mut: [{ k: 't2', b: 60, t: 'Ikkinchi toifani olish', s: '60 ball va undan yuqori' }, { k: 'keep', b: 55, t: 'Lavozimni saqlash', s: '55 ball va undan yuqori' }],
  t2: [{ k: 'u86', b: 86, t: 'Birinchi toifa + 70% ustama', s: '86 ball va undan yuqori' }, { k: 't1', b: 70, t: 'Birinchi toifani olish', s: '70 ball va undan yuqori' }, { k: 'keep', b: 60, t: 'Ikkinchi toifani saqlash', s: '60 ball va undan yuqori' }],
  t1: [{ k: 'u86', b: 86, t: 'Oliy toifa + 70% ustama', s: '86 ball va undan yuqori' }, { k: 'oliy', b: 80, t: 'Oliy toifani olish', s: '80 ball va undan yuqori' }, { k: 'keep', b: 70, t: 'Birinchi toifani saqlash', s: '70 ball va undan yuqori' }],
  oliy: [{ k: 'u86', b: 86, t: 'Oliy toifa + 70% ustama', s: '86 ball va undan yuqori' }, { k: 'keep', b: 80, t: 'Oliy toifani saqlash', s: '80 ball va undan yuqori' }],
};
const MARGIN = 4;
const goalB = () => (st.goal && st.goal.b) || 86;
const goalSafe = () => Math.min(100, goalB() + MARGIN);
const goalAim = () => st.goal ? (AIMS[st.goal.cur] || []).find(x => x.k === st.goal.aim) : null;
const goalName = () => { const a = goalAim(); return a ? a.t : '86+ ball'; };
function outcome(cur, s) { // Nizom 44-band
  if (cur === 'oliy') return s >= 80 ? ['Oliy toifa saqlanadi', 1] : ['Birinchi toifaga tushiriladi', -1];
  if (cur === 't1') return s >= 80 ? ['Oliy toifa beriladi', 2] : s >= 70 ? ['Birinchi toifa saqlanadi', 1] : ['Ikkinchi toifaga tushiriladi', -1];
  if (cur === 't2') return s >= 70 ? ['Birinchi toifa beriladi', 2] : s >= 60 ? ['Ikkinchi toifa saqlanadi', 1] : ['Mutaxassis lavozimiga tushiriladi', -1];
  return s >= 60 ? ['Ikkinchi toifa beriladi', 2] : s >= 55 ? ['Lavozim saqlanadi', 1] : ["Lavozimga muvofiq emas deb hisoblanadi", -1];
}
// 48-band: 86+ ball va natijada oliy yoki birinchi toifa olinsa/saqlansa
const ustama = (cur, s) => s >= 86 && cur !== 'mut';
const Phi = z => 0.5 * (1 + Math.tanh(0.7978845608 * (z + 0.044715 * z * z * z)));
function readiness() {
  if (!st.hist.length) return null;
  const f = forecast(), sd = Math.max(3, (f.hi - f.lo) / 2);
  return Math.max(1, Math.min(99, Math.round(100 * Phi((f.mid - goalB() + 0.5) / sd))));
}
function verdictText(score) {
  const T = goalB(), parts = [];
  if (st.goal) {
    const [o] = outcome(st.goal.cur, score);
    parts.push(`Bu natija bilan: ${o}${ustama(st.goal.cur, score) ? ' + 70% ustama' : ''}.`);
  }
  parts.push(score >= T ? `Maqsad («${goalName()}», ${T} ball) bajarildi${score < goalSafe() ? `, lekin xavfsiz zonaga (${goalSafe()}+) yana ${goalSafe() - score} ball kerak` : ''}.` : `Maqsadgacha («${goalName()}», ${T} ball) ${T - score} ball qoldi.`);
  return parts.join(' ');
}

// --- O'quv yo'li: maqsadga yetish uchun majburiy darslar
function pathLessons() {
  if (!COURSES) return [];
  const all = [];
  COURSES.modules.forEach((m, mi) => {
    const p = secP(m.sec, st.th[m.sec] || 0);
    m.lessons.forEach((l, i) => all.push({ id: l.id, mi, i, v: 2 * m.q / m.lessons.length * (1 - p) * (i === 0 ? 1.15 : 1) }));
  });
  all.sort((a, b) => (b.v - a.v) || (a.mi - b.mi) || (a.i - b.i));
  if (goalB() >= 86) return all.map(x => x.id);
  const need = Math.max(0, goalSafe() - forecast().mid) / 0.55;
  const out = []; let acc = 0;
  for (const x of all) { if (out.length >= 6 && acc >= need) break; out.push(x.id); acc += x.v; }
  return out;
}
const pathSet = () => new Set(pathLessons());
function stages() {
  const pl = pathLessons(), done = pl.filter(id => lesOk(id)).length, f = forecast(), T = goalB(), rd = readiness();
  const ex = st.exams.slice(-2), exOk = ex.length === 2 && ex.every(e => e.score >= T + 2);
  const any = st.hist.length > 0;
  const S = [
    { k: 'goal', ic: '🎯', t: 'Maqsad va diagnostika', s: !st.goal ? 'Hozirgi toifangiz va maqsadingizni tanlang (1 daqiqa).' : !st.diag ? `Maqsad: ${goalName()} — ${T} ball. Endi 29 savollik diagnostika (≈35 daqiqa).` : `Maqsad: ${goalName()} — ${T} ball. Diagnostika: ${st.diag.f} ball.`, ok: !!(st.goal && st.diag), go: !st.goal ? 'goal' : 'diag', b: !st.goal ? 'Tanlash' : 'Boshlash' },
    { k: 'learn', ic: '📘', t: "Bilim: yo'lingizdagi darslar", s: `${done} / ${pl.length} dars o'zlashtirildi` + (pl.length < 58 ? ` · qolgan ${58 - pl.length} tasi ixtiyoriy` : ' · 86+ uchun barcha darslar'), ok: pl.length > 0 && done >= pl.length, pr: pl.length ? done / pl.length : 0, go: 'course', b: 'Darslar' },
    { k: 'train', ic: '🎯', t: 'Mashq: prognozni maqsadga yetkazish', s: any ? `Prognoz ${f.mid} (oraliq ${f.lo}–${f.hi}) → maqsad ${T}, xavfsiz zona ${goalSafe()}+` : 'Har kuni takrorlash + adaptiv mashq. Prognoz shu yerda ko\'rinadi.', ok: any && f.lo >= T, pr: any ? Math.min(1, f.mid / goalSafe()) : 0, go: 'practice', b: 'Mashq' },
    { k: 'mock', ic: '📝', t: 'Nazorat: ketma-ket 2 ta sinov', s: `Oxirgi sinovlar: ${ex.length ? ex.map(e => e.score).join(', ') : '—'} · ikkalasi ${T + 2}+ bo'lishi kerak`, ok: exOk, pr: ex.length ? ex.filter(e => e.score >= T + 2).length / 2 : 0, go: 'exam', b: 'Sinov' },
    { k: 'ready', ic: '🏁', t: 'Imtihonga tayyor', s: rd == null ? "Maqsadga erishish ehtimoli mashqdan keyin hisoblanadi." : `Maqsadga erishish ehtimoli: ${rd}%`, ok: exOk && any && f.lo >= T },
  ];
  let cur = S.findIndex(x => !x.ok); if (cur < 0) cur = S.length - 1;
  S.forEach((x, i) => x.now = i === cur);
  return S;
}
function pathHtml(compact) {
  const S = stages();
  if (compact) {
    const c = S.find(x => x.now), i = S.indexOf(c);
    return `<div class="pc"><span class="pcs">${S.map((x, k) => `<i class="${x.ok ? 'ok' : k === i ? 'now' : ''}"></i>`).join('')}</span><div><small>O'quv yo'li · ${i + 1}/${S.length}-bosqich</small><b>${c.ic} ${esc(c.t)}</b><small>${esc(c.s)}</small></div>${c.go ? `<button type="button" class="btn sm" data-go="${c.go}">${esc(c.b || 'Ochish')}</button>` : ''}</div>`;
  }
  return `<ol class="path">${S.map((x, k) => `<li class="${x.ok ? 'ok' : x.now ? 'now' : ''}"><span class="n">${x.ok ? '✓' : k + 1}</span><div><b>${x.ic} ${esc(x.t)}</b><small>${esc(x.s)}</small>${x.pr != null && !x.ok ? `<span class="tr"><i style="width:${Math.max(3, x.pr * 100)}%"></i></span>` : ''}</div>${x.go && !x.ok ? `<button type="button" class="btn2 sm" data-go="${x.go}">${esc(x.b || 'Ochish')}</button>` : ''}</li>`).join('')}</ol>`;
}

// --- Maqsad tanlash oynasi
let gSel = null;
function renderGoal() {
  gSel = gSel || Object.assign({ cur: 't2', aim: null, date: (st.plan && st.plan.date) || '' }, st.goal || {});
  const aims = AIMS[gSel.cur]; if (!aims.find(a => a.k === gSel.aim)) gSel.aim = aims[0].k;
  $('goalBody').innerHTML = `<div class="kicker">maqsad</div><h2 class="s" style="font-size:24px">Maqsadingizni tanlang</h2>
    <p class="note">Reja, darslar ro'yxati, kunlik XP va sinov chegaralari shu maqsadga moslashadi. Istalgan vaqtda o'zgartirish mumkin.</p>
    <h3 class="gq">1. Hozirgi toifangiz</h3>
    <div class="gtoifa">${Object.entries(TOIFA).map(([k, v]) => `<button type="button" data-gcur="${k}" class="${gSel.cur === k ? 'on' : ''}">${v}</button>`).join('')}</div>
    <h3 class="gq">2. Maqsadingiz</h3>
    <div class="gaims">${aims.map(a => `<button type="button" data-gaim="${a.k}" class="${gSel.aim === a.k ? 'on' : ''}"><b>${esc(a.t)}</b><span class="gb">${a.b}+</span><small>${esc(a.s)}${a.k === 'u86' ? ' · ikkala bosqichda qatnashish shart' : ''}</small></button>`).join('')}</div>
    ${gSel.cur === 'mut' ? `<p class="gnote">ℹ️ Toifa bir pog'onadan oshiriladi: mutaxassis 86 ball olsa ham ikkinchi toifani oladi. 70% ustama faqat oliy yoki birinchi toifa olingan/saqlanganda beriladi.</p>` : `<p class="gnote">ℹ️ Toifa bir pog'onadan oshiriladi. 70% ustama 86+ ball bilan oliy yoki birinchi toifa olinganda/saqlanganda 2 yilga beriladi; milliy sertifikat bilan berilgan ball 86 ga qo'shilmaydi.</p>`}
    <h3 class="gq">3. Attestatsiya sanasi</h3>
    <label class="fld" style="margin-top:0"><input type="date" id="gDate" min="${new Date(Date.now() + DAY).toISOString().slice(0, 10)}" value="${esc(gSel.date || '')}"></label>
    <div class="gsum" id="gSum"></div>
    <div style="display:grid;gap:10px;margin-top:14px"><button class="btn" type="button" id="gSave">${st.diag ? 'Saqlash va rejani yangilash' : 'Saqlash va diagnostikaga o\'tish'}</button>${st.goal ? '<button class="btn2" type="button" data-go="plan">Bekor qilish</button>' : ''}</div>
    <p class="note" style="margin-top:12px">Manba: Vazirlar Mahkamasining 2021-yil 17-sentabrdagi 572-son qarori bilan tasdiqlangan Nizom (44- va 48-bandlar). Chegaralar o'zgargan bo'lsa, lex.uz dagi amaldagi tahririni tekshiring.</p>`;
  gSum();
}
function gSum() {
  const a = AIMS[gSel.cur].find(x => x.k === gSel.aim), d = $('gDate').value;
  const n = d ? Math.round((new Date(d + 'T00:00').getTime() - dayStart()) / DAY) : null;
  $('gSum').innerHTML = `<b>${esc(TOIFA[gSel.cur])} → ${esc(a.t)}</b><span>Kerakli ball: <b>${a.b}</b> · xavfsiz zona: <b>${Math.min(100, a.b + MARGIN)}+</b>${n && n > 0 ? ` · ${n} kun qoldi` : ''}</span>`;
}
$('goalBody').addEventListener('click', e => {
  const c = e.target.closest('[data-gcur]'), a = e.target.closest('[data-gaim]');
  if (c) { gSel.date = $('gDate').value; gSel.cur = c.dataset.gcur; gSel.aim = null; renderGoal(); }
  else if (a) { gSel.date = $('gDate').value; gSel.aim = a.dataset.gaim; renderGoal(); }
  else if (e.target.id === 'gSave') {
    const x = AIMS[gSel.cur].find(z => z.k === gSel.aim), d = $('gDate').value || null;
    st.goal = { cur: gSel.cur, aim: x.k, b: x.b, t: Date.now() };
    st.plan = Object.assign({}, st.plan, { date: d });
    if (st.diag) makePlan();
    save(); gSel = null;
    if (st.diag) { renderPlan(); show('vPlan'); } else startQuiz('diag');
  }
});
$('goalBody').addEventListener('input', e => { if (e.target.id === 'gDate') gSum(); });

// --- Xatolar daftari: oxirgi javobi xato bo'lgan savollar
function buildMist() {
  const last = new Map(); for (const h of st.hist) last.set(h.id, h);
  return [...last.values()].filter(h => !h.ok).sort((a, b) => b.t - a.t).map(h => byId(h.id)).filter(Boolean).slice(0, 20);
}
const mistN = () => { const last = new Map(); for (const h of st.hist) last.set(h.id, h.ok); let n = 0; for (const v of last.values()) if (!v) n++; return n; };

// --- O'z testingiz (maxsus test)
let cSel = null;
function openCustom() {
  cSel = cSel || { secs: new Set(SECS.map(([s]) => s)), n: 20 };
  const body = `<div class="ctsecs">${SECS.map(([s]) => `<button type="button" data-cs="${esc(s)}" class="${cSel.secs.has(s) ? 'on' : ''}">${secCode(s)} · ${esc(short(s))}</button>`).join('')}</div>
    <div class="ctn">${[10, 20, 30].map(n => `<button type="button" data-cn="${n}" class="${cSel.n === n ? 'on' : ''}">${n} ta</button>`).join('')}</div>`;
  $('ctBody').innerHTML = body; $('ctDlg').hidden = false;
}
$('ctBody').addEventListener('click', e => {
  const s = e.target.closest('[data-cs]'), n = e.target.closest('[data-cn]');
  if (s) { const v = s.dataset.cs; if (cSel.secs.has(v)) { if (cSel.secs.size > 1) cSel.secs.delete(v); } else cSel.secs.add(v); openCustom(); }
  if (n) { cSel.n = +n.dataset.cn; openCustom(); }
});
$('ctNo').addEventListener('click', () => $('ctDlg').hidden = true);
$('ctGo').addEventListener('click', () => { $('ctDlg').hidden = true; startQuiz('custom'); });
function buildCustom() {
  const secs = [...cSel.secs], avoid = new Set(), out = [];
  for (let i = 0; i < cSel.n * 3 && out.length < cSel.n; i++) { const sec = secs[i % secs.length], q = pick(sec, 1, avoid)[0]; if (q) { avoid.add(q.id); out.push(q); } }
  return shuffle(out);
}
window.__goal = { goalB, outcome, ustama, pathLessons, stages, readiness, buildMist, renderGoal, AIMS };
