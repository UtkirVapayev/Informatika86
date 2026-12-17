// ===== Kurslar: xarita, modul, taqdimot (slaydlar) va dars tekshiruvi =====
let crs = { mod: null, res: null }, ls = null;
const CRS_ST = () => (st.course = st.course || { done: {}, pos: {} });
const cmd = s => esc(String(s || '')).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/`(.+?)`/g, '<code>$1</code>').replace(/\n/g, '<br>');
const lesMeta = lid => { if (!COURSES) return null; for (const m of COURSES.modules) for (const l of m.lessons) if (l.id === lid) return { m, l }; return null; };
const lesDone = lid => (CRS_ST().done[lid] || null);
const lesOk = lid => { const d = lesDone(lid); return !!(d && d.best >= 4); };
const lesFree = lid => { const x = lesMeta(lid); return !!(x && x.l.free); };
const starsOf = ok => ok >= 5 ? 3 : ok >= 4 ? 2 : ok >= 3 ? 1 : 0;
const modDone = m => m.lessons.every(l => l.ready && lesOk(l.id));
const starStr = n => '★'.repeat(n) + '☆'.repeat(3 - n);
const lesHas = (L, q) => (L.secs || [L.sec]).includes(q.sec) && (!L.top || (Array.isArray(L.top) ? L.top : [L.top]).includes(q.top));
const lesText = q => [q.q, ...(q.o || []), ...(q.L || []), ...(q.R || [])].join(' ');
function lessonFor(q) {
  if (!COURSES || !q || !q.q) return null;
  const text = lesText(q);
  for (const [lid, L] of Object.entries(COURSES.lessons)) {
    if (!lesHas(L, q)) continue;
    try { if (new RegExp(L.match, 'i').test(L.mq ? q.q : text)) return lid; } catch (e) {}
  }
  return null;
}
function nextLesson() {
  if (!COURSES) return null;
  // zaif bo'limlar (diagnostika/Elo) birinchi navbatda
  if (typeof pathLessons === 'function') { const p = pathLessons().find(id => !lesOk(id)); if (p) return COURSES.lessons[p]; }
  const weak = SECS.map(([s]) => [s, secP(s, st.th[s] || 0)]).sort((a, b) => a[1] - b[1]).map(x => x[0]);
  const ready = Object.values(COURSES.lessons).filter(L => !lesOk(L.id));
  ready.sort((a, b) => weak.indexOf(a.sec) - weak.indexOf(b.sec));
  return ready[0] || null;
}

// --- Kurslar xaritasi
function renderCourses() {
  const el = $('crsBody');
  if (!COURSES) { el.innerHTML = '<p class="note">Kurslar yuklanmoqda…</p>'; return; }
  if (crs.res) return renderLessonResult();
  if (crs.mod) return renderModule(crs.mod);
  const all = COURSES.modules.reduce((s, m) => s + m.lessons.length, 0);
  const okN = COURSES.modules.reduce((s, m) => s + m.lessons.filter(l => lesOk(l.id)).length, 0);
  const stars = Object.values(CRS_ST().done).reduce((s, d) => s + (d.stars || 0), 0);
  const nx = nextLesson(), PS = typeof pathSet === 'function' ? pathSet() : new Set(), pOk = [...PS].filter(id => lesOk(id)).length;
  el.innerHTML = `<div class="kicker">avval tushun → keyin yech</div><h2 class="s">Kurslar</h2>
    ${st.goal ? `<div class="card crsGoal"><span>🎯</span><div><b>${esc(goalName())} · ${goalB()} ball</b><small>Yo'lingizda <b>${PS.size}</b> ta dars (${pOk} tasi o'zlashtirildi)${PS.size < all ? ` · qolgan ${all - PS.size} tasi ixtiyoriy, ★ belgisiz` : ' · 86+ uchun barcha darslar'}</small></div></div>` : `<button type="button" class="card crsGoal" data-go="goal"><span>🎯</span><div><b>Maqsadingizni tanlang</b><small>Qaysi darslar majburiy ekanini maqsadga qarab belgilaymiz</small></div></button>`}
    <div class="card crsHead"><div><b>${okN}</b><small>/ ${all} dars o'zlashtirildi</small></div><div><b>${stars}</b><small>★ yulduz</small></div><div><b>${COURSES.modules.filter(modDone).length}</b><small>🏆 sertifikat</small></div><div class="tr"><i style="width:${Math.max(2, okN / all * 100)}%"></i></div></div>
    ${nx ? `<button type="button" class="crsNext" data-go="lesson" data-lid="${nx.id}"><span class="ic">▶</span><span><small>${lesDone(nx.id) ? 'Davom ettirish' : 'Keyingi dars'}</small>${esc(nx.title)}<small>≈${nx.min} daqiqa · ${nx.slides.length} slayd · imtihonda ${esc(nx.exam)}</small></span></button>` : ''}
    <div class="crsMods">${COURSES.modules.map(m => {
      const ready = m.lessons.filter(l => l.ready).length, ok = m.lessons.filter(l => lesOk(l.id)).length, inP = m.lessons.filter(l => PS.has(l.id)).length;
      return `<button type="button" class="crsMod" data-mod="${m.id}" style="--mc:${m.color}"><span class="mi">${m.icon}</span><span><b>${esc(m.title)}</b><small>imtihonda ${m.q} ta savol · ${m.lessons.length} dars${st.goal && inP < m.lessons.length ? ` · ★ yo'lingizda ${inP}` : ''}</small><span class="tr"><i style="width:${Math.max(2, ok / m.lessons.length * 100)}%"></i></span></span><span class="cnt">${ok}/${m.lessons.length}</span></button>`;
    }).join('')}</div>
    <p class="note" style="margin-top:14px">${all} ta dars ilova uchun yangidan yozilgan; darsliklarga bet bilan havola beriladi. Har dars oxirida bazadan 5 ta savol: 4 tasi to'g'ri bo'lsa — o'zlashtirildi.</p>`;
}
function renderModule(mid) {
  const m = COURSES.modules.find(x => x.id === mid); if (!m) { crs.mod = null; return renderCourses(); }
  const prem = isPrem(), PS = typeof pathSet === 'function' && st.goal ? pathSet() : null;
  $('crsBody').innerHTML = `<button type="button" class="crsBack" data-crs="back">‹ Kurslar</button>
    <div class="crsMH" style="--mc:${m.color}"><span class="mi">${m.icon}</span><div><div class="kicker" style="color:inherit">modul ${esc(m.sec.split('.')[0])} · imtihonda ${m.q} ta savol</div><h2>${esc(m.title)}</h2></div></div>
    ${modDone(m) ? `<div class="cert" style="--mc:${m.color}"><div class="ci">🏆</div><div><small>Sertifikat</small><b>«${esc(m.title)}» moduli to'liq o'zlashtirildi</b><small>${m.lessons.length} dars · ${m.lessons.reduce((t, l) => t + ((lesDone(l.id) || {}).stars || 0), 0)} ★</small></div></div>` : ''}
    ${m.id === 'm4' ? `<button type="button" class="crsTool" data-go="code"><span>⌨️</span><span><b>Kod trenajyori</b><small>Kodni qadamba-qadam bajarib, o'zgaruvchilarni kuzating</small></span><b>›</b></button>` : ''}
    <ol class="crsPath" style="--mc:${m.color}">${m.lessons.map((l, i) => {
      const d = lesDone(l.id), ok = lesOk(l.id), L = COURSES.lessons[l.id], lock = l.ready && !l.free && !prem;
      const state = !l.ready ? 'soon' : ok ? 'ok' : lock ? 'lock' : 'open';
      const sub = !l.ready ? 'Tez orada' : lock ? '🔒 Premium' : `≈${L.min} daqiqa · ${L.slides.length} slayd${d ? ` · <span class="st">${starStr(d.stars || 0)}</span>` : ''}${l.free && !prem ? ' · bepul' : ''}`;
      return `<li class="${state}"><button type="button" ${l.ready ? `data-go="lesson" data-lid="${l.id}"` : 'disabled'}><span class="nd">${ok ? '✓' : !l.ready ? '·' : i + 1}</span><span><b>${esc(l.title)}${PS && PS.has(l.id) ? ' <span class="pstar" title="Yo\'lingizda">★</span>' : ''}</b><small>${sub}</small></span></button></li>`;
    }).join('')}</ol>`;
}
$('crsBody').addEventListener('click', e => {
  const b = e.target.closest('[data-mod],[data-crs]'); if (!b) return;
  if (b.dataset.mod) { crs.mod = b.dataset.mod; renderCourses(); window.scrollTo(0, 0); }
  else if (b.dataset.crs === 'back') { crs.mod = null; crs.res = null; renderCourses(); }
  else if (b.dataset.crs === 'replay') { const lid = crs.res.lid; crs.res = null; openLesson(lid, true); }
  else if (b.dataset.crs === 'check') { const lid = crs.res.lid; crs.res = null; startLessonCheck(lid); }
  else if (b.dataset.crs === 'mod') { const x = lesMeta(crs.res.lid); crs.res = null; crs.mod = x ? x.m.id : null; renderCourses(); }
});

// --- Taqdimot pleyeri
function openLesson(lid, fromStart) {
  const L = COURSES && COURSES.lessons[lid]; if (!L) return;
  refreshLic();
  if (!lesFree(lid) && !isPrem()) { paywall('lesson'); return; }
  const C = CRS_ST(); const pos = fromStart ? 0 : Math.min(C.pos[lid] || 0, L.slides.length - 1);
  ls = { lid, L, i: pos, rev: {}, ans: {}, cls: {}, perm: {}, x: {}, dir: 1 };
  L.slides.forEach((s, k) => { if (s.t === 'quiz' || s.t === 'multi') ls.perm[k] = shuffle(s.o.map((_, j) => j)); if (s.t === 'order') ls.perm[k] = shuffle(s.items.map((_, j) => j)); if (s.t === 'match') ls.perm[k] = shuffle(s.pairs.map((_, j) => j)); });
  show('vLesson'); renderSlide();
}
const INTER = ['quiz', 'classify', 'order', 'match', 'multi', 'input', 'tf', 'fill'];
const lsS = (k, def) => (ls.x[k] = ls.x[k] || def);
function slideReady(s, k) {
  const x = ls.x[k];
  if (['order', 'multi', 'input', 'fill'].includes(s.t)) return !!(x && x.done);
  if (s.t === 'match') return !!(x && Object.keys(x.ok || {}).length >= s.pairs.length);
  if (s.t === 'tf') return !!(x && x.ans && x.ans.length >= s.items.length);
  if (s.t === 'steps') return (ls.rev[k] || 0) >= s.steps.length;
  if (s.t === 'quiz') return ls.ans[k] != null;
  if (s.t === 'classify') return Object.keys(ls.cls[k] || {}).length >= s.items.length;
  return true;
}
function renderSlide() {
  const { L, i } = ls, s = L.slides[i], n = L.slides.length;
  $('lsProg').style.width = ((i + 1) / n * 100) + '%'; $('lsCnt').textContent = `${i + 1} / ${n}`;
  const meta = lesMeta(ls.lid), color = meta ? meta.m.color : 'var(--acc)';
  let h = '';
  const fig = svg => svg ? `<div class="fig lsFig">${svg}</div>` : '';
  if (s.t === 'cover') {
    h = `<div class="lsCover" style="--mc:${color}"><div class="lsIcon">${s.icon}</div><div class="kicker">${esc(meta ? meta.m.title : '')}</div><h1>${cmd(s.h)}</h1><p>${cmd(s.p)}</p>
      <div class="lsChips"><span>⏱ ≈${L.min} daqiqa</span><span>🗂 ${n} slayd</span><span>🎯 imtihonda ${esc(L.exam)}</span></div>
      <div class="lsGoal"><b>Dars oxirida siz:</b> ${cmd(L.goal)}</div></div>`;
  } else if (s.t === 'text') {
    h = `<h2>${cmd(s.h)}</h2>${s.p ? `<p>${cmd(s.p)}</p>` : ''}${s.big ? `<div class="lsBig">${cmd(s.big)}</div>` : ''}${s.list ? `<ul class="lsList">${s.list.map(x => `<li>${cmd(x)}</li>`).join('')}</ul>` : ''}${fig(s.svg)}`;
  } else if (s.t === 'steps') {
    const r = ls.rev[i] || 0;
    h = `<h2>${cmd(s.h)}</h2>${s.p ? `<p>${cmd(s.p)}</p>` : ''}${s.code ? `<pre class="lsCode">${esc(s.code)}</pre>` : ''}${fig(s.svg)}<ol class="lsSteps">${s.steps.slice(0, r).map((x, k) => `<li class="${x.ok ? 'ok' : ''}${k === r - 1 ? ' new' : ''}">${cmd(x.p)}</li>`).join('')}</ol>
      ${r < s.steps.length ? `<p class="note lsHint">«Keyingi qadam» tugmasini bosing — ${s.steps.length - r} ta qadam qoldi.</p>` : ''}`;
  } else if (s.t === 'quiz') {
    const a = ls.ans[i], perm = ls.perm[i];
    h = `<div class="lsQk">❓ mini-savol</div><h2>${cmd(s.q)}</h2>${fig(s.svg)}${s.code ? `<pre class="lsCode">${esc(s.code)}</pre>` : ''}<div class="lsOpts">${perm.map((oi, k) => {
      let c = ''; if (a != null) c = oi === s.a ? ' right' : oi === a ? ' wrong' : ' dim';
      return `<button type="button" class="lsOpt${c}" data-qo="${oi}" ${a != null ? 'disabled' : ''}><span>${'ABCD'[k]}</span>${cmd(s.o[oi])}</button>`;
    }).join('')}</div>${a != null ? `<div class="lsFb ${a === s.a ? 'ok' : 'bad'}"><b>${a === s.a ? '✓ Barakalla!' : '✗ Deyarli…'}</b> ${cmd(s.e)}</div>` : ''}`;
  } else if (s.t === 'trap') {
    h = `<div class="lsQk" style="color:var(--bad)">⚠ ${cmd(s.h)}</div><div class="lsTrap bad"><span>✗</span><div>${cmd(s.wrong)}</div></div><div class="lsTrap ok"><span>✓</span><div>${cmd(s.right)}</div></div>${s.p ? `<p>${cmd(s.p)}</p>` : ''}`;
  } else if (s.t === 'key') {
    h = `<div class="lsKey"><div class="k">🔑 ${cmd(s.h)}</div><div class="v">${cmd(s.big)}</div></div>${s.p ? `<p>${cmd(s.p)}</p>` : ''}`;
  } else if (s.t === 'sum') {
    h = `<h2>${cmd(s.h)}</h2><ul class="lsList sum">${s.list.map(x => `<li>${cmd(x)}</li>`).join('')}</ul><div class="lsGoal"><b>Endi tekshiruv:</b> darsga bog'liq 5 ta savol. 4 tasiga to'g'ri javob bersangiz, dars o'zlashtirilgan hisoblanadi.</div>`;
  } else if (s.t === 'classify') {
    const got = ls.cls[i] || {}, okN = Object.entries(got).filter(([k, v]) => s.items[k][1] === v).length;
    h = `<h2>${cmd(s.h)}</h2><p>${cmd(s.p)}</p><div class="lsCls">${s.items.map(([txt, right], k) => {
      const v = got[k];
      return `<div class="it${v != null ? (v === right ? ' ok' : ' bad') : ''}"><div class="t">${cmd(txt)}</div><div class="ch">${s.opts.map((o, j) => `<button type="button" data-ci="${k}" data-cj="${j}" class="${v != null && j === right ? 'right' : v === j ? 'wrong' : ''}" ${v != null ? 'disabled' : ''}>${esc(o)}</button>`).join('')}</div></div>`;
    }).join('')}</div>${Object.keys(got).length >= s.items.length ? `<div class="lsFb ${okN === s.items.length ? 'ok' : 'bad'}"><b>${s.items.length} tadan ${okN} ta to'g'ri.</b> ${okN === s.items.length ? 'Ajoyib!' : 'Qizil belgilanganlarni yana bir bor ko\'rib chiqing.'}</div>` : ''}`;
  } else if (s.t === 'order') {
    const x = lsS(i, { pick: [] }), perm = ls.perm[i], done = x.done, ok = done && x.pick.every((v, k) => v === k);
    h = `<h2>${cmd(s.h)}</h2>${s.p ? `<p>${cmd(s.p)}</p>` : ''}${fig(s.svg)}<ol class="lsPick">${x.pick.map((v, k) => `<li class="${done ? (v === k ? 'ok' : 'bad') : ''}">${cmd(s.items[v])}</li>`).join('') || '<li class="ph">Bosqichlarni tartib bilan bosing…</li>'}</ol>
      <div class="lsChipBox">${perm.filter(j => !x.pick.includes(j)).map(j => `<button type="button" class="chip" data-ord="${j}">${cmd(s.items[j])}</button>`).join('')}</div>
      ${done ? `<div class="lsFb ${ok ? 'ok' : 'bad'}"><b>${ok ? '✓ To\'g\'ri tartib!' : '✗ Tartib boshqacha.'}</b> ${ok ? cmd(s.e || '') : 'To\'g\'risi: ' + s.items.map((t, k) => `${k + 1}) ${cmd(t)}`).join('; ') + '. ' + cmd(s.e || '')}</div>` : (x.pick.length ? '<button type="button" class="btn2 sm" data-undo="1">↶ Oxirgisini qaytarish</button>' : '')}`;
  } else if (s.t === 'match') {
    const x = lsS(i, { ok: {}, sel: null, err: 0, bad: null }), perm = ls.perm[i];
    const all = Object.keys(x.ok).length >= s.pairs.length;
    h = `<h2>${cmd(s.h)}</h2>${s.p ? `<p>${cmd(s.p)}</p>` : '<p class="note">Chapdan birini, keyin o\'ngdan uning juftini bosing.</p>'}<div class="lsMatch"><div>${s.pairs.map((pp, k) => `<button type="button" data-ml="${k}" class="${x.ok[k] != null ? 'ok' : x.sel === k ? 'sel' : ''}" ${x.ok[k] != null ? 'disabled' : ''}>${cmd(pp[0])}</button>`).join('')}</div>
      <div>${(all ? s.pairs.map((_, k) => k) : perm).map(k => { const used = Object.values(x.ok).includes(k); return `<button type="button" data-mr="${k}" class="${used ? 'ok' : x.bad === k ? 'bad' : ''}" ${used ? 'disabled' : ''}>${cmd(s.pairs[k][1])}</button>`; }).join('')}</div></div>
      ${all ? `<div class="lsFb ${x.err ? 'bad' : 'ok'}"><b>${x.err ? `${x.err} ta xato bilan bajarildi.` : '✓ Hammasi birinchi urinishda!'}</b> ${cmd(s.e || '')}</div>` : ''}`;
  } else if (s.t === 'multi') {
    const x = lsS(i, { sel: [] }), perm = ls.perm[i], done = x.done;
    const ok = done && x.sel.length === s.a.length && s.a.every(v => x.sel.includes(v));
    h = `${s.lvl ? '' : '<div class="lsQk">☑ bir nechta javob</div>'}<h2>${cmd(s.q)}</h2>${fig(s.svg)}<div class="lsOpts">${perm.map((oi, k) => {
      const on = x.sel.includes(oi); let c = on ? ' sel' : ''; if (done) c = s.a.includes(oi) ? (on ? ' right' : ' miss') : on ? ' wrong' : ' dim';
      return `<button type="button" class="lsOpt${c}" data-mu="${oi}" ${done ? 'disabled' : ''}><span>${on ? '✓' : ''}</span>${cmd(s.o[oi])}</button>`; }).join('')}</div>
      ${done ? `<div class="lsFb ${ok ? 'ok' : 'bad'}"><b>${ok ? '✓ Barakalla!' : '✗ To\'liq emas.'}</b> ${cmd(s.e)}</div>` : `<button type="button" class="btn sm lsCheck" data-mchk="1" ${x.sel.length ? '' : 'disabled'}>Tekshirish</button>`}`;
  } else if (s.t === 'input') {
    const x = lsS(i, { tries: 0, val: '' }), done = x.done;
    h = `<div class="lsQk">⌨ javobni yozing</div><h2>${cmd(s.q)}</h2>${fig(s.svg)}${s.code ? `<pre class="lsCode">${esc(s.code)}</pre>` : ''}
      <div class="lsInp"><input type="text" id="lsIn" value="${esc(x.val)}" placeholder="${esc(s.ph || 'Javob')}" autocomplete="off" autocapitalize="off" spellcheck="false" ${done ? 'disabled' : ''} inputmode="${s.num ? 'numeric' : 'text'}">${done ? '' : '<button type="button" class="btn sm" data-ichk="1">Tekshirish</button>'}</div>
      ${x.miss && !done ? `<div class="lsFb bad"><b>✗ Hali emas.</b> ${cmd(s.hint || 'Yana bir urinib ko\'ring.')}</div>` : ''}
      ${done ? `<div class="lsFb ${x.ok ? 'ok' : 'bad'}"><b>${x.ok ? '✓ To\'g\'ri!' : '✗ To\'g\'ri javob: ' + esc(s.ans[0])}</b> ${cmd(s.e)}</div>` : ''}`;
  } else if (s.t === 'tf') {
    const x = lsS(i, { ans: [] }), k = x.ans.length, okN = x.ans.filter((v, j) => v === s.items[j][1]).length;
    h = `<div class="lsQk">⚡ rost yoki yolg'on</div><h2>${cmd(s.h)}</h2>${k < s.items.length ? `<div class="lsTf"><small>${k + 1} / ${s.items.length}</small><div class="card">${cmd(s.items[k][0])}</div>
      <div class="lsTfB"><button type="button" class="no" data-tf="0">✗ Yolg'on</button><button type="button" class="yes" data-tf="1">✓ Rost</button></div></div>` : ''}
      <ul class="lsList tfl">${x.ans.map((v, j) => `<li class="${v === s.items[j][1] ? 'ok' : 'bad'}"><b>${s.items[j][1] ? 'Rost' : 'Yolg\'on'}:</b> ${cmd(s.items[j][0])}${s.items[j][2] ? `<small>${cmd(s.items[j][2])}</small>` : ''}</li>`).reverse().join('')}</ul>
      ${k >= s.items.length ? `<div class="lsFb ${okN === k ? 'ok' : 'bad'}"><b>${k} tadan ${okN} ta to'g'ri.</b></div>` : ''}`;
  } else if (s.t === 'fill') {
    const x = lsS(i, { sel: s.opts.map(() => null), cur: 0 }), done = x.done, ok = done && x.sel.every((v, g) => v === s.a[g]);
    let code = esc(s.code); s.opts.forEach((_, g) => { const v = x.sel[g]; code = code.replace(`[[${g}]]`, `<button type="button" class="gap${x.cur === g && !done ? ' cur' : ''}${done ? (v === s.a[g] ? ' ok' : ' bad') : ''}" data-gap="${g}">${v == null ? '___' : esc(s.opts[g][v])}</button>`); });
    h = `<div class="lsQk">🧩 bo'sh joyni to'ldiring</div><h2>${cmd(s.h)}</h2>${s.p ? `<p>${cmd(s.p)}</p>` : ''}<pre class="lsCode fill">${code}</pre>
      ${done ? `<div class="lsFb ${ok ? 'ok' : 'bad'}"><b>${ok ? '✓ To\'g\'ri!' : '✗ To\'g\'risi: ' + s.a.map((v, g) => esc(s.opts[g][v])).join(', ')}</b> ${cmd(s.e)}</div>`
        : `<div class="lsChipBox">${s.opts[x.cur].map((o, j) => `<button type="button" class="chip" data-fo="${j}">${esc(o)}</button>`).join('')}</div><button type="button" class="btn sm lsCheck" data-fchk="1" ${x.sel.every(v => v != null) ? '' : 'disabled'}>Tekshirish</button>`}`;
  } else if (s.t === 'try') {
    h = `<div class="lsQk" style="color:var(--ok)">🧪 ${cmd(s.h)}</div><p>${cmd(s.p)}</p><div class="lsTry" id="lsTry"></div>`;
  }
  if (s.t !== 'cover') { const ph = s.lvl ? '⭐ Murakkabroq' : ['text', 'steps', 'key', 'trap', 'sum'].includes(s.t) ? '💡 Tushuntirish' : '✋ Sinab ko\'r'; h = `<div class="lsPh ${s.lvl ? 'hard' : ['text', 'steps', 'key', 'trap', 'sum'].includes(s.t) ? '' : 'try'}">${ph}</div>` + h; }
  const st_ = $('lsStage'), changed = ls.shown !== i; ls.shown = i; st_.className = 'lsStage' + (changed ? ' enter' + (ls.dir < 0 ? ' back' : '') : ''); st_.innerHTML = `<div class="lsSlide">${h}</div>`;
  void st_.offsetWidth;
  if (s.t === 'try') tryWidget(s);
  const ready = slideReady(s, i), last = i === n - 1;
  $('lsPrev').disabled = i === 0;
  $('lsNext').textContent = s.t === 'steps' && !ready ? 'Keyingi qadam ›' : INTER.includes(s.t) && !ready ? 'Topshiriqni bajaring' : last ? 'Tekshiruv: 5 savol ›' : 'Keyingi ›';
  $('lsNext').disabled = INTER.includes(s.t) && !ready;
  const C = CRS_ST(); C.pos[ls.lid] = i; save();
  st_.scrollTop = 0; window.scrollTo(0, 0);
}
function lsGo(d) {
  const s = ls.L.slides[ls.i];
  if (d > 0 && s.t === 'steps' && !slideReady(s, ls.i)) { ls.rev[ls.i] = (ls.rev[ls.i] || 0) + 1; renderSlide(); return; }
  if (d > 0 && !slideReady(s, ls.i)) return;
  if (d > 0 && ls.i === ls.L.slides.length - 1) { const lid = ls.lid; CRS_ST().pos[lid] = 0; save(); startLessonCheck(lid); return; }
  const j = ls.i + d; if (j < 0 || j >= ls.L.slides.length) return;
  ls.dir = d; ls.i = j; renderSlide();
}
$('lsNext').addEventListener('click', () => lsGo(1));
$('lsPrev').addEventListener('click', () => lsGo(-1));
$('lsX').addEventListener('click', () => { const x = lesMeta(ls.lid); ls = null; crs.mod = x ? x.m.id : null; renderCourses(); show('vCourse'); });
$('lsStage').addEventListener('click', e => {
  const o = e.target.closest('[data-qo]');
  if (o) { ls.ans[ls.i] = +o.dataset.qo; const s = ls.L.slides[ls.i]; if (ls.ans[ls.i] !== s.a) vib(); renderSlide(); return; }
  const S = ls.L.slides[ls.i], X = ls.x[ls.i], d = e.target.closest('[data-ord],[data-undo],[data-ml],[data-mr],[data-mu],[data-mchk],[data-ichk],[data-tf],[data-gap],[data-fo],[data-fchk]');
  if (d) {
    const ds = d.dataset;
    if (ds.ord != null) { X.pick.push(+ds.ord); if (X.pick.length === S.items.length) { X.done = true; if (!X.pick.every((v, k) => v === k)) vib(); } }
    else if (ds.undo) X.pick.pop();
    else if (ds.ml != null) X.sel = +ds.ml;
    else if (ds.mr != null) { if (X.sel == null) return; if (+ds.mr === X.sel) { X.ok[X.sel] = +ds.mr; X.sel = null; X.bad = null; } else { X.err++; X.bad = +ds.mr; vib(); } }
    else if (ds.mu != null) { const v = +ds.mu, j = X.sel.indexOf(v); if (j >= 0) X.sel.splice(j, 1); else X.sel.push(v); }
    else if (ds.mchk) { X.done = true; if (!(X.sel.length === S.a.length && S.a.every(v => X.sel.includes(v)))) vib(); }
    else if (ds.ichk) { const raw = $('lsIn').value; X.val = raw; const nz = t => String(t).toLowerCase().replace(/\s+/g, '').replace(/[‘’‘’`']/g, "'").replace(',', '.');
      if (S.ans.some(a => nz(a) === nz(raw))) { X.done = true; X.ok = true; } else { X.tries++; X.miss = true; vib(); if (X.tries >= 2) { X.done = true; X.ok = false; } } }
    else if (ds.tf != null) { const v = ds.tf === '1'; X.ans.push(v); if (v !== S.items[X.ans.length - 1][1]) vib(); }
    else if (ds.gap != null) X.cur = +ds.gap;
    else if (ds.fo != null) { X.sel[X.cur] = +ds.fo; const nx = X.sel.findIndex(v => v == null); if (nx >= 0) X.cur = nx; }
    else if (ds.fchk) { X.done = true; if (!X.sel.every((v, g) => v === S.a[g])) vib(); }
    renderSlide(); return;
  }
  const c = e.target.closest('[data-ci]');
  if (c) { const k = +c.dataset.ci; (ls.cls[ls.i] = ls.cls[ls.i] || {})[k] = +c.dataset.cj; if (+c.dataset.cj !== ls.L.slides[ls.i].items[k][1]) vib(); renderSlide(); }
});
let tX = null, tY = null;
$('lsStage').addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.id === 'lsIn') { const b = document.querySelector('[data-ichk]'); if (b) b.click(); } });
$('lsStage').addEventListener('touchstart', e => { const t = e.touches[0]; tX = t.clientX; tY = t.clientY; }, { passive: true });
$('lsStage').addEventListener('touchend', e => {
  if (tX == null) return; const t = e.changedTouches[0], dx = t.clientX - tX, dy = t.clientY - tY; tX = null;
  if (Math.abs(dx) > 60 && Math.abs(dx) > Math.abs(dy) * 1.5 && !e.target.closest('input,select,textarea,.lsTry,.lsMatch,.lsCode')) lsGo(dx < 0 ? 1 : -1);
});
document.addEventListener('keydown', e => { if (!ls || $('vLesson').hidden || e.target.closest('input,textarea,select')) return; if (e.key === 'ArrowRight') lsGo(1); if (e.key === 'ArrowLeft') lsGo(-1); });

// --- Interaktiv vositalar
function tryWidget(s) {
  const el = $('lsTry');
  if (s.w === 'base') {
    el.innerHTML = `<div class="row"><label>Son (10 lik)<input type="number" id="twN" value="45" min="0" max="4095" inputmode="numeric"></label>
      <div class="seg" id="twB"><button type="button" data-b="2" class="on">2 lik</button><button type="button" data-b="8">8 lik</button><button type="button" data-b="16">16 lik</button></div></div><div id="twOut"></div>`;
    let base = 2;
    const run = () => {
      let n = Math.max(0, Math.min(4095, parseInt($('twN').value || '0', 10) || 0)); const rows = []; let x = n;
      if (!x) rows.push('0 → natija 0');
      while (x) { rows.push(`${x} : ${base} = ${Math.floor(x / base)},  qoldiq <b>${'0123456789ABCDEF'[x % base]}</b>`); x = Math.floor(x / base); }
      $('twOut').innerHTML = `<ol class="lsSteps">${rows.map(r => `<li>${r}</li>`).join('')}</ol><div class="lsBig">${n}<sub>10</sub> = ${n.toString(base).toUpperCase()}<sub>${base}</sub></div>`;
    };
    $('twN').addEventListener('input', run);
    $('twB').addEventListener('click', e => { const b = e.target.closest('[data-b]'); if (!b) return; base = +b.dataset.b; for (const x of $('twB').children) x.classList.toggle('on', x === b); run(); });
    run();
  } else if (s.w === 'logic') {
    const vs = s.vars, val = Object.fromEntries(vs.map(v => [v, 0]));
    const f = new Function(...vs, `return (${s.expr}) ? 1 : 0;`);
    const run = () => {
      const out = f(...vs.map(v => val[v]));
      const rows = []; for (let m = 0; m < 1 << vs.length; m++) { const bits = vs.map((_, k) => (m >> (vs.length - 1 - k)) & 1); rows.push({ bits, out: f(...bits), cur: bits.every((b, k) => b === val[vs[k]]) }); }
      el.innerHTML = `${s.svg ? `<div class="fig lsFig">${s.svg}</div>` : ''}<div class="lgIn">${vs.map(v => `<button type="button" data-lv="${v}" class="${val[v] ? 'on' : ''}">${v} = ${val[v]}</button>`).join('')}</div>
        <div class="lgOut ${out ? 'on' : ''}"><span>💡</span> F = ${esc(s.label)} = <b>${out}</b></div>
        <table class="lgTab"><tr>${vs.map(v => `<th>${v}</th>`).join('')}<th>F</th></tr>${rows.map(r => `<tr class="${r.cur ? 'cur' : ''}">${r.bits.map(b => `<td>${b}</td>`).join('')}<td><b>${r.out}</b></td></tr>`).join('')}</table>`;
    };
    el.onclick = e => { const b = e.target.closest('[data-lv]'); if (!b) return; val[b.dataset.lv] ^= 1; run(); };
    run();
  } else if (s.w === 'turtle') {
    el.innerHTML = `<label class="rng">Takrorlar soni (n): <b id="tuN"></b><input type="range" id="tuNi" min="3" max="12" value="${s.n || 5}"></label>
      <label class="rng">Burilish burchagi: <b id="tuA"></b><input type="range" id="tuAi" min="30" max="170" step="1" value="${s.a || 72}"></label>
      <div class="lsBig" id="tuP"></div><div class="fig lsFig" id="tuS"></div><p class="note" id="tuM"></p>`;
    const run = () => {
      const n = +$('tuNi').value, a = +$('tuAi').value; $('tuN').textContent = n; $('tuA').textContent = a + '°';
      $('tuP').textContent = `REPEAT ${n} [FD 60 RT ${a}]`;
      let x = 0, y = 0, h = 90; const pts = [[0, 0]];
      for (let k = 0; k < n; k++) { x += 60 * Math.cos(h * Math.PI / 180); y += 60 * Math.sin(h * Math.PI / 180); pts.push([x, y]); h -= a; }
      const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]), mnx = Math.min(...xs), mxx = Math.max(...xs), mny = Math.min(...ys), mxy = Math.max(...ys), sc = 200 / Math.max(mxx - mnx, mxy - mny, 1);
      const P = pts.map(([px, py]) => `${(10 + (px - mnx) * sc).toFixed(1)},${(10 + (mxy - py) * sc).toFixed(1)}`);
      $('tuS').innerHTML = `<svg viewBox="0 0 ${(20 + (mxx - mnx) * sc).toFixed(0)} ${(20 + (mxy - mny) * sc).toFixed(0)}" width="220"><polyline points="${P.join(' ')}" fill="none" stroke="#1b2a4a" stroke-width="2.5" stroke-linejoin="round"/><circle cx="${P[0].split(',')[0]}" cy="${P[0].split(',')[1]}" r="5" fill="#d9480f"/></svg>`;
      const tot = n * a; $('tuM').textContent = tot % 360 === 0 ? (a * n === 360 ? `Yopiq muntazam ${n}-burchak: ${n} · ${a}° = 360°.` : `Yopiq shakl (yulduz): jami burilish ${tot}° = ${tot / 360} × 360°.`) : `Shakl yopilmadi: jami burilish ${tot}°, 360° ga karrali emas.`;
    };
    $('tuNi').addEventListener('input', run); $('tuAi').addEventListener('input', run); run();
  } else if (s.w === 'ip') {
    el.innerHTML = `<label class="rng">Prefiks: <b id="ipP"></b><input type="range" id="ipR" min="8" max="30" value="${s.p0 || 26}"></label><div id="ipO"></div>`;
    const run = () => {
      const p = +$('ipR').value; $('ipP').textContent = '/' + p;
      const m = []; for (let k = 0; k < 4; k++) { const bits = Math.max(0, Math.min(8, p - 8 * k)); m.push(256 - 2 ** (8 - bits)); }
      const bin = m.map(o => o.toString(2).padStart(8, '0')).join('.');
      $('ipO').innerHTML = `<div class="lsBig" style="font-size:17px">${bin.replace(/1/g, '<span style="color:var(--acc)">1</span>')}</div><ul class="lsList"><li>Niqob: <b>${m.join('.')}</b></li><li>Tarmoq qismi: <b>${p}</b> bit, xostlar qismi: <b>${32 - p}</b> bit</li><li>Xostlar soni: 2<sup>${32 - p}</sup> − 2 = <b>${(2 ** (32 - p) - 2).toLocaleString('ru-RU')}</b></li></ul>`;
    };
    $('ipR').addEventListener('input', run); run();
  } else if (s.w === 'rgb') {
    el.innerHTML = ['R', 'G', 'B'].map((c, k) => `<label class="rng">${['Qizil', 'Yashil', "Ko'k"][k]} (${c}): <b id="cv${c}"></b><input type="range" id="cr${c}" min="0" max="255" value="${[255, 128, 0][k]}"></label>`).join('') + '<div id="cO"></div>';
    const run = () => {
      const v = ['R', 'G', 'B'].map(c => +$('cr' + c).value); ['R', 'G', 'B'].forEach((c, k) => $('cv' + c).textContent = v[k]);
      const hx = '#' + v.map(x => x.toString(16).padStart(2, '0').toUpperCase()).join('');
      $('cO').innerHTML = `<div class="rgbSw" style="background:${hx}"></div><div class="lsBig">${hx}</div><p class="note">rgb(${v.join(', ')}) → har bir son 16 likda 2 xonali: ${v.map(x => `${x} = ${x.toString(16).toUpperCase().padStart(2, '0')}`).join(', ')}</p>`;
    };
    ['R', 'G', 'B'].forEach(c => $('cr' + c).addEventListener('input', run)); run();
  } else if (s.w === 'range') {
    el.innerHTML = [['a', 'start', -5, 10, s.a ?? 1], ['b', 'stop', 0, 20, s.b ?? 10], ['c', 'step', -3, 5, s.c ?? 2]].map(([k, n, mn, mx, v]) => `<label class="rng">${n}: <b id="rg${k}v"></b><input type="range" id="rg${k}" min="${mn}" max="${mx}" value="${v}"></label>`).join('') + '<div id="rgO"></div>';
    const run = () => {
      const a = +$('rga').value, bb = +$('rgb').value, c = +$('rgc').value; $('rgav').textContent = a; $('rgbv').textContent = bb; $('rgcv').textContent = c;
      if (c === 0) { $('rgO').innerHTML = '<div class="lsFb bad"><b>step = 0 bo\'lishi mumkin emas</b> — Python ValueError beradi.</div>'; return; }
      const xs = []; for (let i = a; c > 0 ? i < bb : i > bb; i += c) { xs.push(i); if (xs.length > 40) break; }
      $('rgO').innerHTML = `<div class="lsBig" style="font-size:18px">range(${a}, ${bb}, ${c})</div><div class="rgBox">${xs.map(x => `<span>${x}</span>`).join('') || '<em>bo\'sh — birorta ham son yo\'q</em>'}</div><p class="note">${xs.length} ta son. stop = ${bb} <b>kirmaydi</b>.${xs.length ? ` Yig'indisi: ${xs.reduce((t, x) => t + x, 0)}.` : ''}</p>`;
    };
    ['rga', 'rgb', 'rgc'].forEach(k => $(k).addEventListener('input', run)); run();
  } else if (s.w === 'slice') {
    const w = s.word || 'Informatika';
    el.innerHTML = `<label class="rng">Satr: <input type="text" id="slW" value="${esc(w)}" maxlength="16" style="font:600 16px 'JetBrains Mono',monospace;width:100%;padding:8px;border-radius:10px;border:1px solid var(--line);background:var(--surface);color:var(--ink)"></label>
      ${[['a', 'boshi', 0], ['b', 'oxiri', 5], ['c', 'qadam', 1]].map(([k, n, v]) => `<label class="rng">${n}: <b id="sl${k}v"></b><input type="range" id="sl${k}" value="${v}"></label>`).join('')}<div id="slO"></div>`;
    const run = () => {
      const t = $('slW').value || ' ', n = t.length; ['a', 'b'].forEach(k => { $('sl' + k).min = -n; $('sl' + k).max = n; }); $('slc').min = -3; $('slc').max = 3;
      let a = +$('sla').value, bb = +$('slb').value, c = +$('slc').value || 1; $('slav').textContent = a; $('slbv').textContent = bb; $('slcv').textContent = c;
      const A = a < 0 ? Math.max(n + a, 0) : Math.min(a, n), Bb = bb < 0 ? Math.max(n + bb, 0) : Math.min(bb, n); const idx = [];
      if (c > 0) for (let i = A; i < Bb; i += c) idx.push(i); else for (let i = Math.min(A, n - 1); i > Bb; i += c) idx.push(i);
      $('slO').innerHTML = `<div class="slRow">${[...t].map((ch, i) => `<div class="${idx.includes(i) ? 'on' : ''}"><b>${esc(ch)}</b><small>${i}</small><small>${i - n}</small></div>`).join('')}</div>
        <div class="lsBig" style="font-size:18px">s[${a}:${bb}${c !== 1 ? ':' + c : ''}] → '${esc(idx.map(i => t[i]).join(''))}'</div><p class="note">Yuqori raqam — musbat indeks, pastki — manfiy indeks. Oxirgi chegara kirmaydi.</p>`;
    };
    ['slW', 'sla', 'slb', 'slc'].forEach(k => $(k).addEventListener('input', run)); run();
  } else if (s.w === 'sql') {
    const T = s.table, hd = T[0], rows = T.slice(1);
    el.innerHTML = `<label class="rng">WHERE sharti:<select id="sqC" style="width:100%;font:600 15px 'JetBrains Mono',monospace;padding:8px;border-radius:10px;margin-top:4px">${s.conds.map((c, k) => `<option value="${k}">${esc(c[0])}</option>`).join('')}</select></label><div id="sqO"></div>`;
    const run = () => {
      const [txt, col, op, val] = s.conds[+$('sqC').value], ci = hd.indexOf(col);
      const f = r => { const x = r[ci]; return op === '>' ? x > val : op === '<' ? x < val : op === '>=' ? x >= val : op === '=' ? x === val : op === 'like' ? String(x).startsWith(val) : op === 'between' ? x >= val[0] && x <= val[1] : true; };
      const hit = rows.filter(f);
      $('sqO').innerHTML = `<pre class="lsCode">SELECT * FROM ${esc(s.name)}\nWHERE ${esc(txt)};</pre><table class="lgTab sqT"><tr>${hd.map(h => `<th>${esc(h)}</th>`).join('')}</tr>${rows.map(r => `<tr class="${f(r) ? 'cur' : 'off'}">${r.map(v => `<td>${esc(String(v))}</td>`).join('')}</tr>`).join('')}</table><p class="note">Natija: <b>${hit.length}</b> ta yozuv. COUNT(*) = ${hit.length}${typeof rows[0][hd.length - 1] === 'number' && hit.length ? `, SUM(${hd[hd.length - 1]}) = ${hit.reduce((t, r) => t + r[hd.length - 1], 0)}` : ''}.</p>`;
    };
    $('sqC').addEventListener('change', run); run();
  } else if (s.w === 'ref') {
    const col = c => c.split('').reduce((t, ch) => t * 26 + ch.charCodeAt(0) - 64, 0), name = n => { let r = ''; while (n > 0) { const m = (n - 1) % 26; r = String.fromCharCode(65 + m) + r; n = (n - 1 - m) / 26; } return r; };
    el.innerHTML = `<label class="rng">Formula (${esc(s.src)} katakda):<select id="rfF" style="width:100%;font:600 15px 'JetBrains Mono',monospace;padding:8px;border-radius:10px;margin-top:4px">${s.forms.map((f, k) => `<option value="${k}">${esc(f)}</option>`).join('')}</select></label>
      <label class="rng">Pastga (qatorlar): <b id="rfRv"></b><input type="range" id="rfR" min="0" max="4" value="2"></label><label class="rng">O'ngga (ustunlar): <b id="rfCv"></b><input type="range" id="rfC" min="0" max="3" value="1"></label><div id="rfO"></div>`;
    const run = () => {
      const f = s.forms[+$('rfF').value], dr = +$('rfR').value, dc = +$('rfC').value; $('rfRv').textContent = dr; $('rfCv').textContent = dc;
      const m = s.src.match(/([A-Z]+)(\d+)/), tgt = name(col(m[1]) + dc) + (+m[2] + dr);
      const out = f.replace(/(\$?)([A-Z]+)(\$?)(\d+)/g, (_, d1, c, d2, r) => `<span class="${d1 && d2 ? 'fx' : d1 || d2 ? 'hf' : 'mv'}">${d1}${d1 ? c : name(col(c) + dc)}${d2}${d2 ? r : +r + dr}</span>`);
      $('rfO').innerHTML = `<div class="lsBig" style="font-size:17px">${esc(s.src)}: ${esc(f)}</div><div style="text-align:center">⬇ nusxa</div><div class="lsBig rfB" style="font-size:17px">${tgt}: ${out}</div><p class="note"><span class="mv">yashil</span> — siljidi, <span class="hf">sariq</span> — qisman qotirilgan, <span class="fx">ko'k</span> — to'liq qotirilgan ($).</p>`;
    };
    ['rfF', 'rfR', 'rfC'].forEach(k => $(k).addEventListener('input', run)); run();
  } else if (s.w === 'mask') {
    el.innerHTML = `<label class="rng">Shablon: <input type="text" id="mkP" value="${esc(s.pat || '*.docx')}" style="font:600 17px 'JetBrains Mono',monospace;width:100%;padding:8px;border-radius:10px;border:1px solid var(--line);background:var(--surface);color:var(--ink)" autocapitalize="off" spellcheck="false"></label>
      <div class="lsChipBox">${(s.ex || []).map(x => `<button type="button" class="chip" data-mk="${esc(x)}">${esc(x)}</button>`).join('')}</div><div id="mkO"></div>`;
    const run = () => {
      const pat = $('mkP').value.trim(); let re = null;
      try { re = new RegExp('^' + pat.replace(/[.+^${}()|[\]\\]/g, '\\$&').replace(/\*/g, '.*').replace(/\?/g, '.') + '$', 'i'); } catch (e) {}
      const hit = s.files.filter(f => re && re.test(f));
      $('mkO').innerHTML = `<div class="mkL">${s.files.map(f => `<span class="${re && re.test(f) ? 'on' : ''}">${esc(f)}</span>`).join('')}</div><p class="note">Mos keldi: <b>${hit.length}</b> ta. * — istalgan sondagi belgi (0 ta ham), ? — aynan bitta belgi.</p>`;
    };
    $('mkP').addEventListener('input', run); el.onclick = e => { const b = e.target.closest('[data-mk]'); if (b) { $('mkP').value = b.dataset.mk; run(); } }; run();
  } else if (s.w === 'imgvol') {
    const W0 = [64, 128, 256, 320, 512, 640, 800, 1024, 1280], N0 = [2, 4, 16, 256, 65536, 16777216];
    el.innerHTML = `<label class="rng">Kenglik: <b id="ivWv"></b> piksel<input type="range" id="ivW" min="0" max="8" value="${s.w0 ?? 5}"></label><label class="rng">Balandlik: <b id="ivHv"></b> piksel<input type="range" id="ivH" min="0" max="8" value="${s.h0 ?? 4}"></label>
      <label class="rng">Ranglar soni: <b id="ivNv"></b><input type="range" id="ivN" min="0" max="5" value="${s.n0 ?? 3}"></label><div id="ivO"></div>`;
    const run = () => {
      const w = W0[+$('ivW').value], h = W0[+$('ivH').value], n = N0[+$('ivN').value], i = Math.log2(n), bits = w * h * i;
      $('ivWv').textContent = w; $('ivHv').textContent = h; $('ivNv').textContent = n.toLocaleString('ru-RU');
      $('ivO').innerHTML = `<ul class="lsList"><li>1 piksel uchun: N = 2<sup>i</sup> → ${n.toLocaleString('ru-RU')} = 2<sup>${i}</sup> → <b>i = ${i} bit</b></li><li>Piksellar: ${w} × ${h} = <b>${(w * h).toLocaleString('ru-RU')}</b></li>
        <li>Hajm: ${(w * h).toLocaleString('ru-RU')} × ${i} = <b>${bits.toLocaleString('ru-RU')} bit</b> = ${(bits / 8).toLocaleString('ru-RU')} bayt = <b>${(bits / 8 / 1024).toLocaleString('ru-RU')} Kbayt</b></li></ul>`;
    };
    ['ivW', 'ivH', 'ivN'].forEach(k => $(k).addEventListener('input', run)); run();
  } else if (s.w === 'html') {
    el.innerHTML = `<textarea id="htC" spellcheck="false" autocapitalize="off" class="htC">${esc(s.code)}</textarea><div class="htL">Natija:</div><iframe id="htF" sandbox="" class="htF" title="natija"></iframe>${s.tip ? `<p class="note">${cmd(s.tip)}</p>` : ''}`;
    const run = () => { $('htF').srcdoc = '<meta charset="utf-8"><style>body{font:15px system-ui,sans-serif;margin:8px;color:#1b2a4a}td,th{padding:6px 14px}</style>' + $('htC').value; };
    $('htC').addEventListener('input', run); run();
  } else if (s.w === 'countif') {
    const data = s.data;
    el.innerHTML = `<div class="seg" id="twOp">${['>', '>=', '<', '<=', '='].map((o, k) => `<button type="button" data-op="${esc(o)}" class="${k === 0 ? 'on' : ''}">${esc(o)}</button>`).join('')}</div>
      <label class="rng">Chegara: <b id="twV">70</b><input type="range" id="twK" min="50" max="100" value="70"></label><div id="twOut"></div>`;
    let op = '>';
    const run = () => {
      const k = +$('twK').value; $('twV').textContent = k;
      const t = v => op === '>' ? v > k : op === '>=' ? v >= k : op === '<' ? v < k : op === '<=' ? v <= k : v === k;
      const cnt = data.filter(t).length;
      $('twOut').innerHTML = `<div class="cells">${data.map((v, i) => `<div class="${t(v) ? 'on' : ''}"><small>B${i + 2}</small>${v}</div>`).join('')}</div><div class="lsBig">=COUNTIF(B2:B${data.length + 1};"${esc(op)}${k}") = ${cnt}</div>`;
    };
    $('twK').addEventListener('input', run);
    $('twOp').addEventListener('click', e => { const b = e.target.closest('[data-op]'); if (!b) return; op = b.dataset.op; for (const x of $('twOp').children) x.classList.toggle('on', x === b); run(); });
    run();
  }
}

// --- Dars tekshiruvi (5 savol) va natija
function lessonPool(L) {
  let re = null; try { re = new RegExp(L.match, 'i'); } catch (e) {}
  return BANK.filter(q => !q.hide && lesHas(L, q) && (!re || re.test(L.mq ? q.q : lesText(q))));
}
function startLessonCheck(lid) {
  const L = COURSES.lessons[lid]; let pool = lessonPool(L);
  const seenOk = q => st.it[q.id] && st.it[q.id].c > 0;
  pool = shuffle(pool).sort((a, b) => (seenOk(a) ? 1 : 0) - (seenOk(b) ? 1 : 0));
  const items = pool.slice(0, 5);
  if (!items.length) { const x = lesMeta(lid); crs.mod = x ? x.m.id : null; renderCourses(); show('vCourse'); return; }
  quiz = { mode: 'lesson', lesson: lid, items, cur: 0, ans: items.map(() => null), perm: items.map(q => q.t === 'Y1' ? (q.os ? q.o.map((_, i) => i) : shuffle([0, 1, 2, 3].slice(0, q.o.length))) : q.t === 'Y2' ? shuffle(q.R.map((_, i) => i)) : shuffle(q.L.map((_, i) => i))),
           checked: items.map(() => false), t0: Date.now(), started: true };
  show('vQuiz'); $('qTimer').textContent = '📘 dars tekshiruvi'; $('qGridBtn').hidden = true; $('qEnd').textContent = 'Chiqish'; $('qGrid').hidden = true;
  $('qIntro').hidden = true; $('qBody').hidden = false; renderQ();
}
function finishLesson(ok, n) {
  const lid = quiz.lesson, C = CRS_ST(), prev = C.done[lid] || { best: 0, stars: 0, tries: 0 };
  const stars = starsOf(ok), was = prev.best >= 4;
  C.done[lid] = { best: Math.max(prev.best, ok), stars: Math.max(prev.stars || 0, stars), tries: (prev.tries || 0) + 1, t: Date.now() };
  let xp = 0;
  if (ok >= 4 && !was) { xp = 10; (st.cx = st.cx || []).push({ t: Date.now(), x: xp, l: lid }); }
  quiz = null; save();
  pilotLog('lesson', { lid, ok, n });
  crs.res = { lid, ok, n, stars, xp, first: ok >= 4 && !was };
  renderCourses(); show('vCourse');
}
function renderLessonResult() {
  const { lid, ok, n, stars, xp } = crs.res, L = COURSES.lessons[lid], pass = ok >= 4;
  const nx = nextLesson();
  $('crsBody').innerHTML = `<div class="crsRes ${pass ? 'ok' : ''}"><div class="stars">${[0, 1, 2].map(k => `<span class="${k < stars ? 'on' : ''}" style="animation-delay:${k * 0.25}s">★</span>`).join('')}</div>
    <h2>${pass ? 'Dars o\'zlashtirildi!' : 'Yana bir urinish kerak'}</h2>${crs.res.first ? (() => { const x = lesMeta(lid); return `<div class="badge" style="--mc:${x.m.color}"><span>${x.m.icon}</span><div><small>Yangi nishon</small><b>${esc(L.title)}</b>${modDone(x.m) ? '<small>🏆 Modul sertifikati ochildi!</small>' : `<small>${x.m.lessons.filter(l => lesOk(l.id)).length} / ${x.m.lessons.length} — «${esc(x.m.title)}»</small>`}</div></div>`; })() : ''}<p>${esc(L.title)} · ${n} tadan <b>${ok}</b> ta to'g'ri${xp ? ` · <b class="xpb">+${xp} XP</b>` : ''}</p>
    <p class="note">${pass ? 'Endi bu mavzu bo\'yicha mashq va takrorlash navbatida savollar ko\'proq chiqadi.' : 'Taqdimotdagi misollar va tuzoqlarni qayta ko\'ring, keyin tekshiruvni yana topshiring.'}</p></div>
    <div class="crsBtns">${pass && nx ? `<button class="btn" type="button" data-go="lesson" data-lid="${nx.id}">Keyingi dars: ${esc(nx.title)} ›</button>` : ''}
    ${pass ? '' : '<button class="btn" type="button" data-crs="replay">Taqdimotni qayta ko\'rish</button>'}
    <button class="btn2" type="button" data-crs="check">Tekshiruvni qayta topshirish</button><button class="btn2" type="button" data-crs="mod">Modulga qaytish</button></div>
    <div class="card" style="padding:14px 16px;margin-top:14px"><div class="kicker">chuqurroq o'qish</div><ul class="lsList" style="margin-top:6px">${L.book.map(b => `<li>${esc(b)}</li>`).join('')}</ul></div>`;
}
window.__crs = { openLesson, startLessonCheck, renderCourses, lessonFor, get C() { return COURSES; }, get ls() { return ls; }, get crs() { return crs; } };
