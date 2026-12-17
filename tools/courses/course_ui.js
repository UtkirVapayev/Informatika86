// ===== Kurslar: xarita, modul, taqdimot (slaydlar) va dars tekshiruvi =====
let COURSES = null, crs = { mod: null, res: null }, ls = null;
const CRS_ST = () => (st.course = st.course || { done: {}, pos: {} });
const cmd = s => esc(String(s || '')).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/`(.+?)`/g, '<code>$1</code>').replace(/\n/g, '<br>');
const lesMeta = lid => { if (!COURSES) return null; for (const m of COURSES.modules) for (const l of m.lessons) if (l.id === lid) return { m, l }; return null; };
const lesDone = lid => (CRS_ST().done[lid] || null);
const lesOk = lid => { const d = lesDone(lid); return !!(d && d.best >= 4); };
const lesFree = lid => { const x = lesMeta(lid); return !!(x && x.l.free); };
const starsOf = ok => ok >= 5 ? 3 : ok >= 4 ? 2 : ok >= 3 ? 1 : 0;
const starStr = n => '★'.repeat(n) + '☆'.repeat(3 - n);
function lessonFor(q) {
  if (!COURSES || !q || !q.q) return null;
  const text = q.q + ' ' + (q.o || []).join(' ');
  for (const [lid, L] of Object.entries(COURSES.lessons)) {
    if (q.sec !== L.sec || (L.top && q.top !== L.top)) continue;
    try { if (new RegExp(L.match, 'i').test(text)) return lid; } catch (e) {}
  }
  return null;
}
function nextLesson() {
  if (!COURSES) return null;
  // zaif bo'limlar (diagnostika/Elo) birinchi navbatda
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
  const nx = nextLesson();
  el.innerHTML = `<div class="kicker">avval tushun → keyin yech</div><h2 class="s">Kurslar</h2>
    <div class="card crsHead"><div><b>${okN}</b><small>/ ${all} dars o'zlashtirildi</small></div><div><b>${stars}</b><small>★ yulduz</small></div><div class="tr"><i style="width:${Math.max(2, okN / all * 100)}%"></i></div></div>
    ${nx ? `<button type="button" class="crsNext" data-go="lesson" data-lid="${nx.id}"><span class="ic">▶</span><span><small>${lesDone(nx.id) ? 'Davom ettirish' : 'Keyingi dars'}</small>${esc(nx.title)}<small>≈${nx.min} daqiqa · ${nx.slides.length} slayd · imtihonda ${esc(nx.exam)}</small></span></button>` : ''}
    <div class="crsMods">${COURSES.modules.map(m => {
      const ready = m.lessons.filter(l => l.ready).length, ok = m.lessons.filter(l => lesOk(l.id)).length;
      return `<button type="button" class="crsMod" data-mod="${m.id}" style="--mc:${m.color}"><span class="mi">${m.icon}</span><span><b>${esc(m.title)}</b><small>imtihonda ${m.q} ta savol · ${m.lessons.length} dars${ready < m.lessons.length ? ` · ${ready} tasi tayyor` : ''}</small><span class="tr"><i style="width:${Math.max(2, ok / m.lessons.length * 100)}%"></i></span></span><span class="cnt">${ok}/${m.lessons.length}</span></button>`;
    }).join('')}</div>
    <p class="note" style="margin-top:14px">Darslar ilova uchun yangidan yozilgan va ekspert tomonidan tekshiriladi. Qolgan darslar bosqichma-bosqich qo'shiladi.</p>`;
}
function renderModule(mid) {
  const m = COURSES.modules.find(x => x.id === mid); if (!m) { crs.mod = null; return renderCourses(); }
  const prem = isPrem();
  $('crsBody').innerHTML = `<button type="button" class="crsBack" data-crs="back">‹ Kurslar</button>
    <div class="crsMH" style="--mc:${m.color}"><span class="mi">${m.icon}</span><div><div class="kicker" style="color:inherit">modul ${esc(m.sec.split('.')[0])} · imtihonda ${m.q} ta savol</div><h2>${esc(m.title)}</h2></div></div>
    ${m.id === 'm4' ? `<button type="button" class="crsTool" data-go="code"><span>⌨️</span><span><b>Kod trenajyori</b><small>Kodni qadamba-qadam bajarib, o'zgaruvchilarni kuzating</small></span><b>›</b></button>` : ''}
    <ol class="crsPath" style="--mc:${m.color}">${m.lessons.map((l, i) => {
      const d = lesDone(l.id), ok = lesOk(l.id), L = COURSES.lessons[l.id], lock = l.ready && !l.free && !prem;
      const state = !l.ready ? 'soon' : ok ? 'ok' : lock ? 'lock' : 'open';
      const sub = !l.ready ? 'Tez orada' : lock ? '🔒 Premium' : `≈${L.min} daqiqa · ${L.slides.length} slayd${d ? ` · <span class="st">${starStr(d.stars || 0)}</span>` : ''}${l.free && !prem ? ' · bepul' : ''}`;
      return `<li class="${state}"><button type="button" ${l.ready ? `data-go="lesson" data-lid="${l.id}"` : 'disabled'}><span class="nd">${ok ? '✓' : !l.ready ? '·' : i + 1}</span><span><b>${esc(l.title)}</b><small>${sub}</small></span></button></li>`;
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
  ls = { lid, L, i: pos, rev: {}, ans: {}, cls: {}, perm: {}, dir: 1 };
  L.slides.forEach((s, k) => { if (s.t === 'quiz') ls.perm[k] = shuffle(s.o.map((_, j) => j)); });
  show('vLesson'); renderSlide();
}
function slideReady(s, k) {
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
    h = `<h2>${cmd(s.h)}</h2>${s.p ? `<p>${cmd(s.p)}</p>` : ''}${fig(s.svg)}<ol class="lsSteps">${s.steps.slice(0, r).map((x, k) => `<li class="${x.ok ? 'ok' : ''}${k === r - 1 ? ' new' : ''}">${cmd(x.p)}</li>`).join('')}</ol>
      ${r < s.steps.length ? `<p class="note lsHint">«Keyingi qadam» tugmasini bosing — ${s.steps.length - r} ta qadam qoldi.</p>` : ''}`;
  } else if (s.t === 'quiz') {
    const a = ls.ans[i], perm = ls.perm[i];
    h = `<div class="lsQk">❓ mini-savol</div><h2>${cmd(s.q)}</h2>${fig(s.svg)}<div class="lsOpts">${perm.map((oi, k) => {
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
  } else if (s.t === 'try') {
    h = `<div class="lsQk" style="color:var(--ok)">🧪 ${cmd(s.h)}</div><p>${cmd(s.p)}</p><div class="lsTry" id="lsTry"></div>`;
  }
  const st_ = $('lsStage'), changed = ls.shown !== i; ls.shown = i; st_.className = 'lsStage' + (changed ? ' enter' + (ls.dir < 0 ? ' back' : '') : ''); st_.innerHTML = `<div class="lsSlide">${h}</div>`;
  void st_.offsetWidth;
  if (s.t === 'try') tryWidget(s);
  const ready = slideReady(s, i), last = i === n - 1;
  $('lsPrev').disabled = i === 0;
  $('lsNext').textContent = s.t === 'steps' && !ready ? 'Keyingi qadam ›' : s.t === 'quiz' && !ready ? 'Javobni tanlang' : s.t === 'classify' && !ready ? 'Hammasini belgilang' : last ? 'Tekshiruv: 5 savol ›' : 'Keyingi ›';
  $('lsNext').disabled = (s.t === 'quiz' || s.t === 'classify') && !ready;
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
  const c = e.target.closest('[data-ci]');
  if (c) { const k = +c.dataset.ci; (ls.cls[ls.i] = ls.cls[ls.i] || {})[k] = +c.dataset.cj; if (+c.dataset.cj !== ls.L.slides[ls.i].items[k][1]) vib(); renderSlide(); }
});
let tX = null, tY = null;
$('lsStage').addEventListener('touchstart', e => { const t = e.touches[0]; tX = t.clientX; tY = t.clientY; }, { passive: true });
$('lsStage').addEventListener('touchend', e => {
  if (tX == null) return; const t = e.changedTouches[0], dx = t.clientX - tX, dy = t.clientY - tY; tX = null;
  if (Math.abs(dx) > 60 && Math.abs(dx) > Math.abs(dy) * 1.5 && !e.target.closest('input,.lsTry')) lsGo(dx < 0 ? 1 : -1);
});
document.addEventListener('keydown', e => { if (!ls || $('vLesson').hidden) return; if (e.key === 'ArrowRight') lsGo(1); if (e.key === 'ArrowLeft') lsGo(-1); });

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
  return BANK.filter(q => !q.hide && q.sec === L.sec && (!L.top || q.top === L.top) && (!re || re.test(q.q + ' ' + (q.o || []).join(' '))));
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
    <h2>${pass ? 'Dars o\'zlashtirildi!' : 'Yana bir urinish kerak'}</h2><p>${esc(L.title)} · ${n} tadan <b>${ok}</b> ta to'g'ri${xp ? ` · <b class="xpb">+${xp} XP</b>` : ''}</p>
    <p class="note">${pass ? 'Endi bu mavzu bo\'yicha mashq va takrorlash navbatida savollar ko\'proq chiqadi.' : 'Taqdimotdagi misollar va tuzoqlarni qayta ko\'ring, keyin tekshiruvni yana topshiring.'}</p></div>
    <div class="crsBtns">${pass && nx ? `<button class="btn" type="button" data-go="lesson" data-lid="${nx.id}">Keyingi dars: ${esc(nx.title)} ›</button>` : ''}
    ${pass ? '' : '<button class="btn" type="button" data-crs="replay">Taqdimotni qayta ko\'rish</button>'}
    <button class="btn2" type="button" data-crs="check">Tekshiruvni qayta topshirish</button><button class="btn2" type="button" data-crs="mod">Modulga qaytish</button></div>
    <div class="card" style="padding:14px 16px;margin-top:14px"><div class="kicker">chuqurroq o'qish</div><ul class="lsList" style="margin-top:6px">${L.book.map(b => `<li>${esc(b)}</li>`).join('')}</ul></div>`;
}
window.__crs = { openLesson, startLessonCheck, renderCourses, lessonFor, get C() { return COURSES; }, get ls() { return ls; }, get crs() { return crs; } };
