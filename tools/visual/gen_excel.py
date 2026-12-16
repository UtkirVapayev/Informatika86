"""Excel: jadval rasmi + formula natijasi, formulani ko'chirish, filtr, diagrammalar. Natijalar Python'da hisoblanadi."""
import random, math, datetime
from vis import svg, opts4, INK, ACC, FILL, num

SEC, TOP = '2. Kompyuter tizimlari va ofis', 'MS Excel'
M = "Elektron jadvallarda formulalar va funksiyalar: 10-sinf (2021), 12–14-darslar, 43–53-betlar; 8-sinf (2015), 21-, 31–32-darslar"
MD = "Diagramma va grafiklar: 10-sinf (2021), 15–16-darslar, 53–60-betlar; 8-sinf (2015), 27-dars, 120-bet"
COLS = 'ABCDEFG'
NAMES = ['Aziz', 'Barno', 'Dilshod', 'Gulnora', 'Jasur', 'Kamola', 'Laylo', 'Malika', 'Nodir', 'Otabek', 'Sardor', 'Zarina']
GOODS = ['Daftar', 'Ruchka', 'Qalam', 'Chizg\'ich', 'O\'chirg\'ich', 'Kitob', 'Papka', 'Bo\'yoq']


def tw(s):
    return 7.2 * len(str(s)) + 14


def table_svg(rows, hl=None, formula=None):
    """rows: 1-qatordan boshlab qatorlar ro'yxati (har biri ro'yxat). hl: (r,c) belgilanadigan katak."""
    nc = max(len(r) for r in rows)
    widths = [max(46, max(tw(r[c]) if c < len(r) else 0 for r in rows)) for c in range(nc)]
    rh = 24; lx = 30; ty = 22 + (26 if formula else 0)
    W = lx + sum(widths) + 2; H = ty + rh * len(rows) + 2
    b = []
    if formula:
        b.append(f'<rect x="1" y="1" width="{W - 2}" height="22" fill="#fff" stroke="#adb5bd"/><text x="8" y="16" font-size="12" font-style="italic" fill="{INK}">fx</text><text x="30" y="16" font-size="12" fill="{INK}">{formula}</text>')
    y0 = ty - 22
    b.append(f'<rect x="0" y="{y0}" width="{W}" height="22" fill="#e9ecef"/><rect x="0" y="{y0}" width="{lx}" height="{H - y0}" fill="#e9ecef"/>')
    x = lx
    for c in range(nc):
        b.append(f'<text x="{x + widths[c] / 2}" y="{y0 + 15}" font-size="12" fill="{INK}" text-anchor="middle">{COLS[c]}</text>'); x += widths[c]
    for r, row in enumerate(rows):
        y = ty + r * rh
        b.append(f'<text x="{lx / 2}" y="{y + 16}" font-size="12" fill="{INK}" text-anchor="middle">{r + 1}</text>')
        x = lx
        for c in range(nc):
            v = row[c] if c < len(row) else ''
            if hl == (r + 1, c):
                b.append(f'<rect x="{x}" y="{y}" width="{widths[c]}" height="{rh}" fill="#fff4e6" stroke="{ACC}" stroke-width="2"/>')
            isnum = isinstance(v, (int, float)) and not isinstance(v, bool)
            bold = ' font-weight="bold"' if r == 0 and not isnum else ''
            tx = x + widths[c] - 6 if isnum else x + 6
            anc = 'end' if isnum else 'start'
            b.append(f'<text x="{tx}" y="{y + 16}" font-size="12"{bold} fill="{INK}" text-anchor="{anc}">{num(v) if isnum else esc(v)}</text>')
            x += widths[c]
    # setka
    g = ''.join(f'M{lx} {ty + r * rh}H{W}' for r in range(len(rows) + 1))
    x = lx
    for c in range(nc + 1):
        g += f'M{x} {y0}V{H}'
        if c < nc:
            x += widths[c]
    g += f'M0 {y0}V{H}M0 {ty}H{lx}'
    b.append(f'<path d="{g}" stroke="#adb5bd" stroke-width="1" fill="none"/>')
    return svg(W, H, ''.join(b))


def esc(s):
    return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def fmt(v):
    if isinstance(v, float):
        return num(round(v, 2))
    return str(v)


def grades(rng, n=5):
    hdr = ['Ism', 'Matematika', 'Fizika', 'Informatika']
    names = rng.sample(NAMES, n)
    return [hdr] + [[nm] + [rng.randint(40, 100) for _ in range(3)] for nm in names]


def shop(rng, n=5):
    hdr = ['Mahsulot', 'Narxi', 'Soni']
    gs = rng.sample(GOODS, n)
    return [hdr] + [[g, rng.choice([1500, 2000, 2500, 3000, 4000, 5000, 6000, 8000]), rng.randint(2, 30)] for g in gs]


def col(rows, c, r1, r2):  # r1..r2 – Excel qator raqamlari
    return [rows[r - 1][c] for r in range(r1, r2 + 1)]


def countif(vals, op, k):
    return sum(1 for v in vals if {'>': v > k, '<': v < k, '>=': v >= k, '<=': v <= k, '=': v == k}[op])


def excel_round(x, n):
    q = 10 ** n
    return math.floor(abs(x) * q + 0.5) / q * (1 if x >= 0 else -1)


def formula_items(rng, count):
    out = []
    while len(out) < count:
        kind = rng.choice(['sum', 'avg', 'max', 'countif', 'sumif', 'if', 'round', 'mix', 'count', 'text', 'month'])
        if kind in ('sumif',):
            T = shop(rng, 6); c = rng.choice([1, 2]); L = COLS[c]; n = len(T)
            k = rng.choice([3000, 4000, 5000]) if c == 1 else rng.choice([10, 15, 20])
            vals = col(T, c, 2, n); q2 = col(T, 2, 2, n)
            f = f'=SUMIF(B2:B{n};">{k}";C2:C{n})'; c = 1; vals = col(T, 1, 2, n)
            right = sum(q for v, q in zip(vals, q2) if v > k)
            wr = [sum(q for v, q in zip(vals, q2) if v >= k), sum(q for v, q in zip(vals, q2) if v < k), sum(q2), countif(vals, '>', k), sum(v for v in vals if v > k)]
            ex = f'SUMIF B ustunida narxi {k} dan katta bo\'lgan qatorlarni tanlaydi va ularning C ustunidagi sonlarini qo\'shadi: {right}.'
        elif kind == 'month':
            hdr = ['Ism', 'Tug\'ilgan sana']
            T = [hdr] + [[nm, datetime.date(rng.randint(1985, 2000), rng.randint(1, 12), rng.randint(1, 28))] for nm in rng.sample(NAMES, 5)]
            r = rng.randint(2, 6); d = T[r - 1][1]
            T = [T[0]] + [[a, b.strftime('%d.%m.%Y')] for a, b in T[1:]]
            fn = rng.choice(['MONTH', 'YEAR', 'DAY'])
            right = {'MONTH': d.month, 'YEAR': d.year, 'DAY': d.day}[fn]
            f = f'={fn}(B{r})'
            wr = [d.month, d.day, d.year, d.year % 100, (d.month % 12) + 1]
            ex = f'Sana {T[r - 1][1]} (kun.oy.yil). {fn} funksiyasi {"oyni" if fn == "MONTH" else "yilni" if fn == "YEAR" else "kunni"} qaytaradi: {right}.'
            out.append(mk_item(T, f, right, wr, ex)); continue
        elif kind == 'text':
            T = grades(rng); r = rng.randint(2, 6); s = T[r - 1][0]; k = rng.randint(2, 4)
            fn = rng.choice(['UPPER(LEFT', 'LEN', 'RIGHT', 'LOWER(LEFT'])
            if fn == 'LEN':
                f = f'=LEN(A{r})'; right = len(s); wr = [len(s) + 1, len(s) - 1, len(T[r][0]) if r < len(T) else len(s) + 2, len(s) + 2]
            elif fn == 'RIGHT':
                f = f'=RIGHT(A{r};{k})'; right = s[-k:]; wr = [s[:k], s[-k - 1:], s[-k:].upper(), s[1:k + 1]]
            else:
                up = fn.startswith('UPPER')
                f = f'={fn}(A{r};{k}))'; right = s[:k].upper() if up else s[:k].lower(); wr = [s[:k], s[-k:].upper(), s.upper(), s[:k + 1].upper() if up else s[:k + 1].lower(), s[:k].lower() if up else s[:k].upper()]
            ex = f'A{r} katagida «{s}». {f[1:]} natijasi: «{right}».'
            out.append(mk_item(T, f, right, wr, ex)); continue
        else:
            T = grades(rng); c = rng.choice([1, 2, 3]); L = COLS[c]; n = len(T)
            r1, r2 = 2, n
            if rng.random() < 0.4:
                r1, r2 = 2, n - 1
            vals = col(T, c, r1, r2); allv = col(T, c, 2, n)
            rng_s = f'{L}{r1}:{L}{r2}'
            if kind == 'sum':
                f = f'=SUM({rng_s})'; right = sum(vals); wr = [sum(allv), sum(vals) - vals[0], sum(vals) / len(vals), max(vals) * 2, sum(col(T, (c % 3) + 1, r1, r2))]
                ex = f'{rng_s} oralig\'idagi sonlar yig\'indisi: {" + ".join(map(str, vals))} = {right}.'
            elif kind == 'avg':
                f = f'=AVERAGE({rng_s})'; right = sum(vals) / len(vals); wr = [sum(vals) / (len(vals) + 1), sum(allv) / len(allv), (max(vals) + min(vals)) / 2, sum(vals) / (len(vals) - 1)]
                ex = f'O\'rtacha = ({" + ".join(map(str, vals))}) : {len(vals)} = {fmt(right)}.'
            elif kind == 'max':
                fn = rng.choice(['MAX', 'MIN']); f = f'={fn}({rng_s})'; right = max(vals) if fn == 'MAX' else min(vals)
                wr = [min(vals) if fn == 'MAX' else max(vals), max(allv) if fn == 'MAX' else min(allv), sorted(vals)[-2] if fn == 'MAX' else sorted(vals)[1], sum(vals) // len(vals)]
                ex = f'{rng_s} dagi {"eng katta" if fn == "MAX" else "eng kichik"} qiymat: {right}.'
            elif kind == 'countif':
                op = rng.choice(['>', '>=', '<']); k = rng.choice([50, 60, 70, 75, 80, 90])
                f = f'=COUNTIF({rng_s};"{op}{k}")'; right = countif(vals, op, k)
                alt = {'>': '>=', '>=': '>', '<': '<='}[op]
                wr = [countif(vals, alt, k), len(vals) - right, countif(allv, op, k), sum(v for v in vals if countif([v], op, k)), right + 1, right - 1]
                ex = f'Shartga ({op}{k}) mos qiymatlar soni: {right}. «>» va «>=» farqiga e\'tibor bering.'
            elif kind == 'count':
                f = f'=COUNT(A1:{L}{n})'
                right = sum(1 for rr in T for x in rr[:c + 1] if isinstance(x, (int, float)))
                wr = [sum(len(rr[:c + 1]) for rr in T), sum(len(rr[:c + 1]) for rr in T) - right, right + n - 1, (n - 1) * (c + 1)]
                ex = f'COUNT faqat son yozilgan kataklarni sanaydi (matnni emas): {right} ta. Barcha bo\'sh bo\'lmagan kataklarni COUNTA sanaydi.'
            elif kind == 'if':
                r = rng.randint(2, n); a, b = T[r - 1][1], T[r - 1][2]
                if a == b:
                    continue
                f = f'=IF(B{r}>C{r};"Ha";"Yo\'q")'; right = 'Ha' if a > b else "Yo'q"
                wr = ["Yo'q" if right == 'Ha' else 'Ha', 'FALSE', 'TRUE', '#NAME?']
                ex = f'B{r} = {a}, C{r} = {b}. Shart {a} > {b} — {"rost" if a > b else "yolg\'on"}, shuning uchun natija «{right}».'
            elif kind == 'round':
                k = rng.choice([0, 1]); f = f'=ROUND(AVERAGE({rng_s});{k})'; av = sum(vals) / len(vals); right = excel_round(av, k)
                if abs(av - right) < 1e-9:
                    continue
                wr = [math.floor(av * 10 ** k) / 10 ** k, math.ceil(av * 10 ** k) / 10 ** k, round(av, 2), excel_round(av, 1 - k), excel_round(av, k) + 1]
                ex = f'O\'rtacha {fmt(av)}; ROUND(...;{k}) uni {k} xona aniqlikda yaxlitlaydi: {fmt(right)}.'
            else:  # mix
                r = rng.randint(2, n); a, b, c2 = T[r - 1][1:4]
                f = f'=IF(AVERAGE(B{r}:D{r})>=70;"a\'lo";IF(MIN(B{r}:D{r})<50;"qoniqarsiz";"yaxshi"))'
                av = (a + b + c2) / 3; right = "a'lo" if av >= 70 else ('qoniqarsiz' if min(a, b, c2) < 50 else 'yaxshi')
                wr = ["a'lo", 'qoniqarsiz', 'yaxshi', 'FALSE', '#VALUE!']
                ex = f'O\'rtacha = {fmt(av)}; eng kichik = {min(a, b, c2)}. Ichma-ich IF chapdan o\'ngga tekshiriladi: natija «{right}».'
        try:
            out.append(mk_item(T, f, right, wr, ex))
        except AssertionError:
            continue
    return out


def mk_item(T, f, right, wr, ex, hl=None, q=None):
    o, a = opts4(random.Random(f + fmt(right) + str(T)), fmt(right), [fmt(w) for w in wr if fmt(w) != fmt(right)])
    return dict(t='Y1', q=q or f'Jadvalning bo\'sh katagiga {f} formulasi kiritildi. Natija qanday bo\'ladi?', svg=table_svg(T, hl), o=o, a=a, e=ex, m=M,
                h="Funksiya argumentlari «;» bilan ajratilgan (rus/o'zbek mintaqa sozlamasi). Ingliz nomlari: SUM=СУММ, AVERAGE=СРЗНАЧ, IF=ЕСЛИ, COUNTIF=СЧЁТЕСЛИ.")


def copy_items(rng, count):
    out = []
    while len(out) < count:
        T = shop(rng, 5); n = len(T)
        k = rng.choice([0.1, 0.2, 0.15])
        # E1 da chegirma koeffitsienti
        rows = [r[:3] + [''] for r in T]; rows[0] = ['Mahsulot', 'Narxi', 'Soni', 'Summa', 'Chegirma']
        rows[1].append(k)
        for r in rows[2:]:
            r.append('')
        kind = rng.choice(['abs', 'rel'])
        tr = rng.randint(3, n)
        if kind == 'abs':
            f = 'B2*C2*(1-$E$2)'; right = rows[tr - 1][1] * rows[tr - 1][2] * (1 - k)
            pq = rows[tr - 1][1] * rows[tr - 1][2]; wr = [pq, pq * k, rows[1][1] * rows[1][2] * (1 - k), pq * (1 + k)]
            ex = f'Nisbiy manzillar (B2, C2) qatorga qarab o\'zgaradi: D{tr} da =B{tr}*C{tr}*(1-$E$2). $E$2 absolyut — o\'zgarmaydi. {rows[tr - 1][1]}·{rows[tr - 1][2]}·{1 - k:g} = {fmt(right)}.'
        else:
            f = 'B2*C2*(1-E2)'; right = rows[tr - 1][1] * rows[tr - 1][2]  # E{tr} bo'sh => 0
            wr = [rows[tr - 1][1] * rows[tr - 1][2] * (1 - k), rows[1][1] * rows[1][2] * (1 - k), 0, rows[tr - 1][1] * rows[tr - 1][2] * k]
            ex = f'E2 nisbiy manzil bo\'lgani uchun D{tr} ga ko\'chirilganda E{tr} ga aylanadi. E{tr} bo\'sh (0), shuning uchun natija {rows[tr - 1][1]}·{rows[tr - 1][2]}·(1−0) = {fmt(right)}. Chegirma saqlanishi uchun $E$2 yozish kerak edi.'
        q = f'D2 katagiga ={f} formulasi yozildi va D2 dan D{n} gacha pastga ko\'chirildi (avtoto\'ldirish). D{tr} katagida qanday qiymat hosil bo\'ladi?'
        try:
            it = mk_item(rows, '=' + f, right, wr + [right * 2, right + 1000], ex, hl=(tr, 3), q=q)
        except AssertionError:
            continue
        out.append(it)
    return out


def filter_items(rng, count):
    out = []
    while len(out) < count:
        T = grades(rng, 7); c = rng.choice([1, 2, 3]); L = COLS[c]; hdr = T[0][c]
        kind = rng.choice(['gt', 'top', 'sort'])
        vals = [r[c] for r in T[1:]]
        if kind == 'gt':
            k = rng.choice([60, 70, 75, 80]); right = sum(v > k for v in vals)
            q = f'Jadvalga avtofiltr qo\'yildi va «{hdr}» ustunida «{k} dan katta» sharti tanlandi. Nechta o\'quvchi qatori ko\'rinib qoladi?'
            wr = [sum(v >= k for v in vals), len(vals) - right, right + 1, len(vals)]
            ex = f'{hdr} ustunidagi qiymatlar: {", ".join(map(str, vals))}. {k} dan kattalari {right} ta. Filtr qolgan qatorlarni o\'chirmaydi, faqat yashiradi.'
            right_s = str(right); wr = [str(w) for w in wr]
        elif kind == 'top':
            if len(set(vals)) < len(vals):
                continue
            k = 3; top = sorted(T[1:], key=lambda r: -r[c])[:k]
            right_s = ', '.join(sorted(r[0] for r in top))
            q = f'«{hdr}» ustuniga «Birinchi 10 ta» filtri qo\'yilib, eng katta 3 ta element tanlandi. Qaysi o\'quvchilar ko\'rinadi?'
            bot = sorted(T[1:], key=lambda r: r[c])[:k]
            other = sorted(T[1:], key=lambda r: -r[(c % 3) + 1])[:k]
            wr = [', '.join(sorted(r[0] for r in bot)), ', '.join(sorted(r[0] for r in other)), ', '.join(sorted(r[0] for r in T[1:4])), ', '.join(sorted(r[0] for r in sorted(T[1:], key=lambda r: -r[c])[1:4]))]
            ex = f'{hdr} bo\'yicha eng katta uchta qiymat: {", ".join(f"{r[0]} ({r[c]})" for r in top)}.'
        else:
            if len(set(vals)) < len(vals):
                continue
            desc = rng.random() < 0.5; srt = sorted(T[1:], key=lambda r: -r[c] if desc else r[c]); pos = rng.randint(2, 4)
            right_s = srt[pos - 1][0]
            q = f'Jadval «{hdr}» ustuni bo\'yicha {"kamayish" if desc else "o\'sish"} tartibida saralandi (sarlavha qatori joyida qoladi). {pos + 1}-qatorda kimning ismi turadi?'
            rev = sorted(T[1:], key=lambda r: r[c] if desc else -r[c])
            wr = [rev[pos - 1][0], T[pos][0], srt[pos][0], srt[pos - 2][0]]
            ex = f'Saralangan tartib: {", ".join(f"{r[0]} ({r[c]})" for r in srt)}. Ma\'lumotlar 2-qatordan boshlanadi, shuning uchun {pos + 1}-qatorda {pos}-o\'rindagi — {right_s}.'
        try:
            o, a = opts4(rng, right_s, wr)
        except AssertionError:
            continue
        out.append(dict(t='Y1', q=q, svg=table_svg(T), o=o, a=a, e=ex, m=M))
    return out


# ---------- diagrammalar ----------
def bar_svg(labels, vals, W=200, H=130, kind='bar', small=True):
    m = max(vals); b = []
    x0, y0, w, h = 10, 8, W - 20, H - 30
    b.append(f'<path d="M{x0} {y0}V{y0 + h}H{x0 + w}" stroke="#868e96" fill="none"/>')
    n = len(vals); bw = w / n
    pal = ['#4dabf7', '#ff922b', '#51cf66', '#f06595', '#845ef7', '#fcc419']
    if kind == 'bar':
        for i, v in enumerate(vals):
            bh = v / m * (h - 8)
            b.append(f'<rect x="{num(x0 + i * bw + bw * 0.2)}" y="{num(y0 + h - bh)}" width="{num(bw * 0.6)}" height="{num(bh)}" fill="{FILL}"/>')
            b.append(f'<text x="{num(x0 + i * bw + bw / 2)}" y="{y0 + h + 14}" font-size="10" fill="{INK}" text-anchor="middle">{labels[i]}</text>')
    elif kind == 'line':
        pts = [(x0 + i * bw + bw / 2, y0 + h - v / m * (h - 8)) for i, v in enumerate(vals)]
        b.append(f'<path d="M{"L".join(f"{num(x)} {num(y)}" for x, y in pts)}" stroke="{ACC}" stroke-width="2" fill="none"/>')
        b += [f'<circle cx="{num(x)}" cy="{num(y)}" r="3" fill="{ACC}"/>' for x, y in pts]
        b += [f'<text x="{num(x0 + i * bw + bw / 2)}" y="{y0 + h + 14}" font-size="10" fill="{INK}" text-anchor="middle">{labels[i]}</text>' for i in range(n)]
    elif kind == 'pie':
        b = []; cx, cy, r = W / 2 - 30, H / 2, min(W, H) / 2 - 10; tot = sum(vals); a0 = -math.pi / 2
        for i, v in enumerate(vals):
            a1 = a0 + 2 * math.pi * v / tot
            large = 1 if a1 - a0 > math.pi else 0
            b.append(f'<path d="M{num(cx)} {num(cy)}L{num(cx + r * math.cos(a0))} {num(cy + r * math.sin(a0))}A{num(r)} {num(r)} 0 {large} 1 {num(cx + r * math.cos(a1))} {num(cy + r * math.sin(a1))}Z" fill="{pal[i % 6]}" stroke="#fff"/>')
            a0 = a1
        b += [f'<rect x="{num(W - 62)}" y="{14 + i * 16}" width="10" height="10" fill="{pal[i % 6]}"/><text x="{num(W - 48)}" y="{23 + i * 16}" font-size="10" fill="{INK}">{labels[i]}</text>' for i in range(n)]
    elif kind == 'hbar':
        b = [f'<path d="M{x0 + 30} {y0}V{y0 + h}" stroke="#868e96"/>']; bh = h / n
        for i, v in enumerate(vals):
            L = v / m * (w - 40)
            b.append(f'<rect x="{x0 + 30}" y="{num(y0 + i * bh + bh * 0.2)}" width="{num(L)}" height="{num(bh * 0.6)}" fill="{FILL}"/><text x="{x0 + 26}" y="{num(y0 + i * bh + bh / 2 + 4)}" font-size="10" fill="{INK}" text-anchor="end">{labels[i]}</text>')
    return svg(W, H, ''.join(b))


def chart_items(rng, count_match, count_type):
    out = []
    months = ['Yan', 'Fev', 'Mar', 'Apr', 'May', 'Iyun']
    for _ in range(count_match):
        n = rng.choice([4, 5]); labs = months[rng.randint(0, 6 - n):][:n]
        while True:
            vals = rng.sample(range(10, 100, 5), n)
            if max(vals) / min(vals) < 6:
                break
        T = [['Nomi', 'Soni']] + [[l, v] for l, v in zip(labs, vals)]
        cands = [vals[::-1], vals[1:] + vals[:1], sorted(vals), sorted(vals, reverse=True), [vals[1], vals[0]] + vals[2:], vals[:-2] + [vals[-1], vals[-2]]]
        wr = []; seen = {tuple(vals)}
        for c in cands:
            if tuple(c) not in seen:
                seen.add(tuple(c)); wr.append(c)
            if len(wr) == 3:
                break
        allv = [vals] + wr; rng.shuffle(allv)
        kind = rng.choice(['bar', 'bar', 'line'])
        out.append(dict(t='Y1', q=f'Jadvaldagi ma\'lumotlar asosida {"gistogramma" if kind == "bar" else "grafik (chiziqli diagramma)"} qurildi. Qaysi diagramma jadvalga mos keladi?',
                        svg=table_svg(T), o=['A', 'B', 'C', 'D'], a=allv.index(vals), os=[bar_svg(labs, v, kind=kind) for v in allv], m=MD,
                        e=f'Har bir ustun balandligini jadval bilan solishtiring: eng baland — {labs[vals.index(max(vals))]} ({max(vals)}), eng past — {labs[vals.index(min(vals))]} ({min(vals)}).'))
    names = {'bar': 'Gistogramma', 'line': 'Grafik', 'pie': 'Doiraviy', 'hbar': 'Chiziqli (yotiq ustunli)'}
    purpose = {'bar': 'kategoriyalar bo\'yicha qiymatlarni solishtirish', 'line': 'qiymatning vaqt bo\'yicha o\'zgarishini ko\'rsatish', 'pie': 'butunning qismlari (ulushlar) ni ko\'rsatish', 'hbar': 'uzun nomli kategoriyalarni solishtirish'}
    kinds = ['bar', 'line', 'pie', 'hbar'] * 3
    for i in range(count_type):
        k = kinds[i]; n = 5; labs = months[:n]; vals = rng.sample(range(10, 100, 5), n)
        if i % 2 == 0:
            o, a = opts4(rng, names[k], [v for kk, v in names.items() if kk != k] + ['Nuqtali'])
            out.append(dict(t='Y1', q='Rasmdagi diagramma MS Excel\'dagi qaysi diagramma turiga kiradi?', svg=bar_svg(labs, vals, W=260, H=150, kind=k), o=o, a=a, m=MD,
                            e=f'Bu — {names[k]} diagramma. U {purpose[k]} uchun ishlatiladi.'))
        else:
            if k == 'hbar':
                k = 'bar'
            o, a = opts4(rng, purpose[k], [v for kk, v in purpose.items() if kk not in (k, 'hbar', 'bar')] + ['jadvaldagi formulalarni tekshirish', 'ma\'lumotlarni alifbo bo\'yicha saralash'])
            out.append(dict(t='Y1', q='Rasmdagi turdagi diagramma qaysi maqsad uchun eng mos keladi?', svg=bar_svg(labs, vals, W=260, H=150, kind=k), o=o, a=a, m=MD,
                            e=f'{names[k]} diagramma {purpose[k]} uchun mo\'ljallangan.'))
    return out


def items(seed=10):
    rng = random.Random(seed); random.seed(seed)
    res = formula_items(rng, 25) + copy_items(rng, 8) + filter_items(rng, 7) + chart_items(rng, 10, 6)
    for r in res:
        r.update(sec=SEC, top=TOP, lvl="Qo'llash")
    return res


if __name__ == '__main__':
    its = items(); print(len(its))
