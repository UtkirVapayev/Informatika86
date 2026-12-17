"""Scratch 3: bloklar rasmi (darsliklardagidek inglizcha interfeys) + sprayt aytadigan son / qalam chizgan shakl.
Natijalar Python interpretatori va toshbaqa simulyatsiyasi bilan hisoblanadi."""
import random, re
from vis import svg, opts4, run_logo, shape_key, same_shape, logo_svg

SEC, TOP = "4. Dasturlash va ma'lumotlar", 'Scratch / LOGO'
M = "Scratch: chiziqli, tarmoqlanuvchi va takrorlanuvchi bloklar, o'zgaruvchilar (Variables) — 6-sinf (2021), 1–4-darslar, 5–20-betlar; Pen (qalam) kengaytmasi — 5-sinf (2020), 32-dars, 104-bet"
COL = {'ev': '#ffbf00', 'ctl': '#ffab19', 'var': '#ff8c1a', 'op': '#59c059', 'mot': '#4c97ff', 'pen': '#0fbd8c', 'look': '#9966ff'}
DARK = {'ev': '#cc9900', 'ctl': '#cf8b17', 'var': '#db6e00', 'op': '#389438', 'mot': '#3373cc', 'pen': '#0b8e69', 'look': '#774dcb'}
H = 40
FS = 12


def tlen(s):
    return 7.6 * len(s) + 2


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


# Qismlar: str – yozuv; ('n','10') – oq oval; ('v','x') – o'zgaruvchi; ('dd','x') – ochiluvchi ro'yxat;
# ('op',[...]) – yashil operator ovali; ('b',[...]) – yashil olti burchakli shart.
def pw(p):
    if isinstance(p, str):
        return tlen(p)
    k, v = p
    if k == 'flag':
        return 20
    if k == 'n':
        return max(tlen(v) + 16, 28)
    if k == 'v':
        return tlen(v) + 20
    if k == 'dd':
        return tlen(v) + 30
    inner = sum(pw(x) for x in v) + 5 * (len(v) - 1)
    return inner + (16 if k == 'op' else 28)


def dp(p, x, yc, ck):
    if isinstance(p, str):
        return f'<text x="{x:.0f}" y="{yc + 4:.0f}" font-size="{FS}" font-weight="bold" fill="#fff">{esc(p)}</text>'
    k, v = p; w = pw(p)
    if k == 'flag':
        return f'<path d="M{x + 3:.0f} {yc + 9:.0f}V{yc - 9:.0f}c5 -3 9 3 15 0v10c-6 3 -10 -3 -15 0" fill="#4cbf56" stroke="#45993d" stroke-width="1.5"/>'
    if k == 'n':
        return (f'<rect x="{x:.0f}" y="{yc - 11:.0f}" width="{w:.0f}" height="22" rx="11" fill="#fff" stroke="#00000030"/>'
                f'<text x="{x + w / 2:.0f}" y="{yc + 4:.0f}" font-size="{FS}" fill="#575e75" text-anchor="middle">{esc(v)}</text>')
    if k == 'v':
        return (f'<rect x="{x:.0f}" y="{yc - 11:.0f}" width="{w:.0f}" height="22" rx="11" fill="{COL["var"]}" stroke="{DARK["var"]}"/>'
                f'<text x="{x + w / 2:.0f}" y="{yc + 4:.0f}" font-size="{FS}" font-weight="bold" fill="#fff" text-anchor="middle">{esc(v)}</text>')
    if k == 'dd':
        return (f'<rect x="{x:.0f}" y="{yc - 11:.0f}" width="{w:.0f}" height="22" rx="4" fill="{DARK[ck]}" stroke="#00000030"/>'
                f'<text x="{x + 8:.0f}" y="{yc + 4:.0f}" font-size="{FS}" font-weight="bold" fill="#fff">{esc(v)} ▾</text>')
    hh = 28 if k == 'op' else 30
    if k == 'op':
        out = f'<rect x="{x:.0f}" y="{yc - hh / 2:.0f}" width="{w:.0f}" height="{hh}" rx="{hh / 2:.0f}" fill="{COL["op"]}" stroke="{DARK["op"]}"/>'
        cx = x + 8
    else:
        e = 13
        out = f'<path d="M{x:.0f} {yc:.0f}l{e} -{hh / 2:.0f}h{w - 2 * e:.0f}l{e} {hh / 2:.0f}l-{e} {hh / 2:.0f}h-{w - 2 * e:.0f}z" fill="{COL["op"]}" stroke="{DARK["op"]}"/>'
        cx = x + 14
    for q in v:
        out += dp(q, cx, yc, 'op'); cx += pw(q) + 5
    return out


def line_w(parts):
    return sum(pw(p) for p in parts) + 6 * (len(parts) - 1)


def bw(it):
    kind, parts, ck, body = it
    w = max(line_w(parts) + 24, 110)
    if kind == 'c':
        w = max(w, 18 + max(bw(b) for b in body))
    return w


def draw(prog):
    """prog: [(kind, parts, color_key, body)], kind: 'hat' | 's' | 'c'."""
    shapes = []; maxw = [0]

    def text(x, yc, parts, ck):
        s = ''
        for p in parts:
            s += dp(p, x, yc, ck); x += pw(p) + 6
        return s

    def block(x, y, items, depth):
        for it in items:
            kind, parts, ck, body = it; c, dk = COL[ck], DARK[ck]; w = bw(it)
            if kind == 'hat':
                shapes.append((depth, f'<path d="M{x} {y + 14}c18 -18 54 -18 72 0h{w - 72}v{H}h-{w}z" fill="{c}" stroke="{dk}"/>' + text(x + 10, y + 14 + H / 2, parts, ck)))
                y += H + 14
            elif kind == 'c':
                y0 = y; yb = block(x + 18, y + H, body, depth + 1)
                shapes.append((depth, f'<path d="M{x} {y0}h{w}v{H}h-{w - 18}V{yb}h{w - 18}v24h-{w}z" fill="{c}" stroke="{dk}"/>' + text(x + 10, y0 + H / 2, parts, ck)))
                y = yb + 24
            else:
                shapes.append((depth, f'<rect x="{x}" y="{y}" width="{w}" height="{H}" rx="4" fill="{c}" stroke="{dk}"/>' + text(x + 10, y + H / 2, parts, ck)))
                y += H
            maxw[0] = max(maxw[0], x + w)
        return y
    yend = block(6, 6, prog, 0)
    shapes.sort(key=lambda t: t[0])   # tashqi bloklar avval, ichkilari ustidan chiziladi
    return svg(maxw[0] + 10, yend + 8, ''.join(s for _, s in shapes))


HAT = ('hat', ['when', ('flag', ''), 'clicked'], 'ev', None)
def SET(v, val): return ('s', ['set', ('dd', v), 'to', val], 'var', None)
def CHG(v, val): return ('s', ['change', ('dd', v), 'by', val], 'var', None)
def SAY(val): return ('s', ['say', val], 'look', None)
def N(x): return ('n', str(x))
def V(x): return ('v', x)
def OP(*a): return ('op', list(a))
def B(*a): return ('b', list(a))


def numeric(rng):
    k = rng.choice(['lin', 'sum', 'digits', 'double', 'cnt', 'ifs'])
    if k == 'lin':
        a, n, b = rng.randint(1, 10), rng.randint(3, 8), rng.choice([2, 3, 4, 5, -2])
        prog = [HAT, SET('x', N(a)), ('c', ['repeat', N(n)], 'ctl', [CHG('x', N(b))]), SAY(V('x'))]
        res = a + n * b; wr = [a + (n - 1) * b, n * b, a + (n + 1) * b, a * n + b]
        ex = f'x = {a}, keyin {n} marta {b} ga o\'zgaradi: {a} + {n}·{b} = {res}.'
    elif k == 'sum':
        n = rng.randint(4, 7); st = rng.choice([1, 2])
        prog = [HAT, SET('s', N(0)), SET('i', N(st)), ('c', ['repeat', N(n)], 'ctl', [CHG('s', V('i')), CHG('i', N(2))]), SAY(V('s'))]
        vals = [st + 2 * j for j in range(n)]; res = sum(vals)
        wr = [sum(vals[:-1]), sum(vals) + vals[-1] + 2, sum(range(1, n + 1)), res + n]
        ex = f'i qiymatlari: {", ".join(map(str, vals))}. Ular yig\'indisi s = {res}.'
    elif k == 'digits':
        N_ = rng.randint(1000, 98765); mode = rng.choice(['sum', 'count'])
        body = [CHG('s', OP(V('n'), 'mod', N(10))) if mode == 'sum' else CHG('s', N(1)),
                SET('n', OP(('dd', 'floor'), 'of', OP(V('n'), '/', N(10))))]
        prog = [HAT, SET('n', N(N_)), SET('s', N(0)), ('c', ['repeat until', B(V('n'), '=', N(0))], 'ctl', body), SAY(V('s'))]
        ds = [int(c) for c in str(N_)]
        res = sum(ds) if mode == 'sum' else len(ds)
        wr = ([sum(ds) - ds[0], sum(ds) - ds[-1], len(ds), int(str(N_)[::-1]) % 100, sum(ds) + 1] if mode == 'sum' else [len(ds) - 1, len(ds) + 1, sum(ds), 0])
        ex = ('«n mod 10» oxirgi raqamni beradi, «floor of (n / 10)» oxirgi raqamni olib tashlaydi. Sikl n = 0 bo\'lguncha ishlaydi: '
              + (f'raqamlar yig\'indisi {"+".join(map(str, ds))} = {res}.' if mode == 'sum' else f'har aylanishda bitta raqam sanaladi — {res} ta.'))
    elif k == 'double':
        a = rng.choice([1, 2, 3, 5]); L = rng.choice([50, 100, 200, 500])
        prog = [HAT, SET('x', N(a)), SET('k', N(0)), ('c', ['repeat until', B(V('x'), '>', N(L))], 'ctl', [SET('x', OP(V('x'), '*', N(2))), CHG('k', N(1))]), SAY(V('k'))]
        x, c = a, 0
        while not x > L:
            x *= 2; c += 1
        res = c; wr = [c - 1, c + 1, x, c + 2]
        ex = f'x: {a} → ... → {x}. x > {L} bo\'lishi uchun {c} marta ikkilantirish kerak, k = {c}.'
    elif k == 'cnt':
        n = rng.randint(10, 30); d = rng.choice([3, 4, 5, 7])
        prog = [HAT, SET('i', N(0)), SET('k', N(0)),
                ('c', ['repeat', N(n)], 'ctl', [CHG('i', N(1)), ('c', ['if', B(OP(V('i'), 'mod', N(d)), '=', N(0)), 'then'], 'ctl', [CHG('k', N(1))])]), SAY(V('k'))]
        res = n // d; wr = [res + 1, res - 1, n % d, n - res]
        ex = f'i 1 dan {n} gacha o\'zgaradi; {d} ga qoldiqsiz bo\'linadiganlari {res} ta.'
    else:
        a, b = rng.randint(5, 30), rng.randint(5, 30)
        if a == b:
            return None
        prog = [HAT, SET('a', N(a)), SET('b', N(b)), ('c', ['if', B(V('a'), '>', V('b')), 'then'], 'ctl', [SET('a', OP(V('a'), '-', V('b')))]),
                SET('b', OP(V('a'), '+', V('b'))), SAY(V('b'))]
        aa = a - b if a > b else a; res = aa + b; wr = [a + b, a - b + b + 1, aa, abs(a - b)]
        ex = f'a = {a}, b = {b}. Shart {a} > {b} ' + (f'rost — a = {aa}' if a > b else "yolg'on — a o'zgarmaydi") + f'. Keyin b = a + b = {res}.'
    return prog, res, wr, ex


# ---------- qalam ----------
def MOVE(a): return ('s', ['move', N(a), 'steps'], 'mot', None)
def RT(d): return ('s', ['turn', '↻', N(d), 'degrees'], 'mot', None)
def LT(d): return ('s', ['turn', '↺', N(d), 'degrees'], 'mot', None)
PD = ('s', ['pen down'], 'pen', None)
PU = ('s', ['pen up'], 'pen', None)
def REP(n, body): return ('c', ['repeat', N(n)], 'ctl', body)


def pen_progs(rng):
    a = rng.choice([40, 50, 60]); n = rng.choice([3, 4, 5, 6, 8]); k = rng.choice([3, 4, 6])
    return [
        (f'REPEAT {n} [FD {a} RT {360 // n}]', [REP(n, [MOVE(a), RT(360 // n)])]),
        (f'REPEAT 5 [FD {a * 2} RT 144]', [REP(5, [MOVE(a * 2), RT(144)])]),
        (f'REPEAT {k} [REPEAT 4 [FD {a} RT 90] RT {360 // k}]', [REP(k, [REP(4, [MOVE(a), RT(90)]), RT(360 // k)])]),
        (f'REPEAT {k} [FD {a} LT 90 FD {a} RT 90]', [REP(k, [MOVE(a), LT(90), MOVE(a), RT(90)])]),
        (f'REPEAT {k + 1} [PD FD {a // 2} PU FD {a // 2}]', [REP(k + 1, [PD, MOVE(a // 2), PU, MOVE(a // 2)])]),
        (f'REPEAT {2 * k} [FD {a} BK {a} RT {360 // (2 * k)}]', [REP(2 * k, [MOVE(a), MOVE(-a), RT(360 // (2 * k))])]),
        (f'REPEAT 2 [FD {a * 2} RT 90 FD {a} RT 90]', [REP(2, [MOVE(a * 2), RT(90), MOVE(a), RT(90)])]),
        (f'REPEAT {k} [FD {a} RT 90 FD {a} RT 90 FD {a} RT 180]', [REP(k, [MOVE(a), RT(90), MOVE(a), RT(90), MOVE(a), RT(180)])]),
    ]


def scr2logo(src):
    return 'RT 90 ' + src   # Scratch'da sprayt boshida o'ngga (90°) qaraydi


HN = ("Bloklar: set … to – qiymat berish; change … by – qiymatga qo'shish; repeat – n marta takrorlash; repeat until – shart rost bo'lguncha takrorlash; "
      "if … then – agar … bo'lsa; say – aytish; mod – bo'lishdan qoldiq; floor of – pastga yaxlitlash (butun qism).")
HP = ("Bloklar: move … steps – … qadam yurish; turn ↻ – soat mili bo'yicha (o'ngga), turn ↺ – teskari (chapga) burilish; pen down / pen up – qalamni tushirish / ko'tarish; "
      "point in direction 90 – o'ngga qarash. Qizil nuqta – boshlang'ich joy.")


def items(seed=6):
    rng = random.Random(seed)
    res = []
    while len(res) < 12:
        r = numeric(rng)
        if not r:
            continue
        prog, val, wr, ex = r
        try:
            o, a = opts4(rng, str(val), [str(w) for w in wr] + [str(val + 3), str(val * 2)])
        except AssertionError:
            continue
        res.append(dict(t='Y1', q='Yashil bayroq bosilganda sprayt qanday son aytadi?', svg=draw(prog), o=o, a=a, e=ex, h=HN))
    seen = set(); tries = 0
    while len(res) < 25:
        tries += 1
        cands = pen_progs(rng)
        i = rng.randrange(len(cands)); src, blocks = cands[i]
        key = re.sub(r'\d+', 'n', src) + str(len(res) % 2)
        if key in seen and tries < 200:
            continue
        seen.add(key)
        others = [scr2logo(s) for j, (s, _) in enumerate(cands) if j != i]
        others += [scr2logo(src.replace('RT', 'X').replace('LT', 'RT').replace('X', 'LT')), scr2logo(src.replace('RT 90', 'RT 60'))]
        rng.shuffle(others)
        right = scr2logo(src); kr = shape_key(run_logo(right)[0]); ks = [kr]; wr = []
        for c in others:
            sg = run_logo(c)[0]
            if not sg:
                continue
            kk = shape_key(sg)
            if any(same_shape(kk, x) for x in ks):
                continue
            ks.append(kk); wr.append(c)
            if len(wr) == 3:
                break
        if len(wr) < 3:
            continue
        allp = [right] + wr; rng.shuffle(allp)
        prog = [HAT, ('s', ['erase all'], 'pen', None), ('s', ['point in direction', N(90)], 'mot', None), PD] + blocks
        res.append(dict(t='Y1', q='Sprayt sahnada quyidagi dasturni bajardi. Qalam qaysi shaklni chizadi?', svg=draw(prog), o=['A', 'B', 'C', 'D'], a=allp.index(right),
                        os=[logo_svg(run_logo(p)[0], size=140) for p in allp], h=HP,
                        e='Takrorlash ichidagi bloklarni ketma-ket bajaring: sprayt o\'ngga qarab boshlaydi. To\'g\'ri rasm dastur bajarilgandagi chiziqlarga mos keladi; boshqalarida burilish burchagi, yo\'nalishi yoki takrorlar soni boshqacha.'))
    for r in res:
        r.update(sec=SEC, top=TOP, m=M, lvl="Qo'llash")
    return res


if __name__ == '__main__':
    print(len(items()))
