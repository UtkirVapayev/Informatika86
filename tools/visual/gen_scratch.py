"""Scratch: bloklar rasmi + o'zgaruvchi qiymati / sprayt aytadigan son / qalam chizgan shakl. Natijalar interpretator bilan hisoblanadi."""
import random, math, re
from vis import svg, opts4, INK, run_logo, shape_key, same_shape, logo_svg

SEC, TOP = "4. Dasturlash va ma'lumotlar", 'Scratch / LOGO'
M = "Scratch: chiziqli, tarmoqlanuvchi va takrorlanuvchi bloklar — 6-sinf (2021), 1–4-darslar, 5–20-betlar; Scratch'da shakllar yaratish (Qalam) — 5-sinf (2020), 32-dars, 104-bet"
COL = {'ev': '#ffbf00', 'ctl': '#ffab19', 'var': '#ff8c1a', 'op': '#59c059', 'mot': '#4c97ff', 'pen': '#0fbd8c', 'look': '#9966ff'}
H = 30


def tlen(s):
    return 6.6 * len(s)


def draw(prog):
    """prog: [(kind, text, color_key, body|None)]; text ichida [..] – oq oval qiymat."""
    parts = []
    maxw = [0]

    def text_parts(x, y, t):
        out = ''; cx = x
        for seg in re.split(r'(\[[^\]]*\])', t):
            if not seg:
                continue
            if seg.startswith('['):
                s = seg[1:-1]; w = tlen(s) + 14
                out += f'<rect x="{cx:.0f}" y="{y - 13}" width="{w:.0f}" height="20" rx="10" fill="#fff" stroke="#00000026"/><text x="{cx + w / 2:.0f}" y="{y + 2}" font-size="12" fill="#575e75" text-anchor="middle">{s}</text>'
                cx += w + 4
            else:
                out += f'<text x="{cx:.0f}" y="{y + 2}" font-size="12" font-weight="bold" fill="#fff">{seg.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")}</text>'
                cx += tlen(seg) + 4
        return out, cx

    def twidth(t):
        w = 0
        for seg in re.split(r'(\[[^\]]*\])', t):
            if seg:
                w += (tlen(seg[1:-1]) + 18) if seg.startswith('[') else tlen(seg) + 4
        return w + 20

    def bw(it):
        kind, text, ck, body = it
        w = max(twidth(text), 120)
        if kind == 'c':
            w = max(w, 16 + max(bw(b) for b in body))
        return w

    def block(x, y, items):
        for kind, text, ck, body in items:
            c = COL[ck]
            tp, endx = text_parts(x + 10, y + H / 2, text)
            w = bw((kind, text, ck, body))
            if kind == 'hat':
                parts.append(f'<path d="M{x} {y + 8}q30 -14 60 0h{w - 60}v{H - 8}h-{w}z" fill="{c}" stroke="#00000026"/>' + tp)
                y += H
            elif kind == 'c':
                y0 = y; yb = block(x + 16, y + H, body)
                parts.append(f'<path d="M{x} {y0}h{w}v{H}h-{w - 16}V{yb}h{w - 16}v22h-{w}z" fill="{c}" stroke="#00000026"/>' + tp)
                y = yb + 22
            else:
                parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{H}" rx="4" fill="{c}" stroke="#00000026"/>' + tp)
                y += H
            maxw[0] = max(maxw[0], x + w)
        return y

    yend = block(6, 6, prog)
    return svg(maxw[0] + 10, yend + 8, ''.join(parts))


# ---------- sonli dasturlar ----------
def numeric(rng):
    k = rng.choice(['lin', 'sum', 'digits', 'double', 'cnt', 'ifs'])
    if k == 'lin':
        a, n, b = rng.randint(1, 10), rng.randint(3, 8), rng.choice([2, 3, 4, 5, -2])
        prog = [('hat', 'yashil bayroq bosilganda', 'ev', None), ('s', 'x ni [%d] ga tenglashtir' % a, 'var', None),
                ('c', 'takrorla [%d]' % n, 'ctl', [('s', 'x ni [%d] ga o\'zgartir' % b, 'var', None)]), ('s', 'gapir [x]', 'look', None)]
        res = a + n * b; wr = [a + (n - 1) * b, n * b, a + (n + 1) * b, a * n + b]
        ex = f'x = {a}, keyin {n} marta {b} ga o\'zgaradi: {a} + {n}·{b} = {res}.'
    elif k == 'sum':
        n = rng.randint(4, 7); st = rng.choice([1, 2])
        prog = [('hat', 'yashil bayroq bosilganda', 'ev', None), ('s', 's ni [0] ga tenglashtir', 'var', None), ('s', 'i ni [%d] ga tenglashtir' % st, 'var', None),
                ('c', 'takrorla [%d]' % n, 'ctl', [('s', 's ni [i] ga o\'zgartir', 'var', None), ('s', 'i ni [2] ga o\'zgartir', 'var', None)]), ('s', 'gapir [s]', 'look', None)]
        vals = [st + 2 * j for j in range(n)]; res = sum(vals)
        wr = [sum(vals[:-1]), sum(vals) + vals[-1] + 2, sum(range(1, n + 1)), res + n]
        ex = f'i qiymatlari: {", ".join(map(str, vals))}. Ular yig\'indisi s = {res}.'
    elif k == 'digits':
        N = rng.randint(1000, 98765); mode = rng.choice(['sum', 'count'])
        body = [('s', "s ni [n mod 10] ga o'zgartir" if mode == 'sum' else "s ni [1] ga o'zgartir", 'var', None),
                ('s', 'n ni [pastga yaxlitlash (n / 10)] ga tenglashtir', 'var', None)]
        prog = [('hat', 'yashil bayroq bosilganda', 'ev', None), ('s', 'n ni [%d] ga tenglashtir' % N, 'var', None), ('s', 's ni [0] ga tenglashtir', 'var', None),
                ('c', '[n] = [0] bo\'lguncha takrorla', 'ctl', body), ('s', 'gapir [s]', 'look', None)]
        ds = [int(c) for c in str(N)]
        res = sum(ds) if mode == 'sum' else len(ds)
        wr = ([sum(ds) - ds[0], sum(ds) - ds[-1], len(ds), int(str(N)[::-1]) % 100, sum(ds) + 1] if mode == 'sum' else [len(ds) - 1, len(ds) + 1, sum(ds), 0])
        ex = (f'«mod 10» oxirgi raqamni beradi, «pastga yaxlitlash (n/10)» oxirgi raqamni olib tashlaydi. Sikl n = 0 bo\'lguncha ishlaydi: '
              + (f'raqamlar yig\'indisi {"+".join(map(str, ds))} = {res}.' if mode == 'sum' else f'har aylanishda bitta raqam sanaladi — {res} ta.'))
    elif k == 'double':
        a = rng.choice([1, 2, 3, 5]); L = rng.choice([50, 100, 200, 500])
        prog = [('hat', 'yashil bayroq bosilganda', 'ev', None), ('s', 'x ni [%d] ga tenglashtir' % a, 'var', None), ('s', 'k ni [0] ga tenglashtir', 'var', None),
                ('c', '[x] > [%d] bo\'lguncha takrorla' % L, 'ctl', [('s', 'x ni [x * 2] ga tenglashtir', 'var', None), ('s', "k ni [1] ga o'zgartir", 'var', None)]), ('s', 'gapir [k]', 'look', None)]
        x, c = a, 0
        while not x > L:
            x *= 2; c += 1
        res = c; wr = [c - 1, c + 1, x, c + 2]
        ex = f'x: {a} → ... → {x}. x > {L} bo\'lishi uchun {c} marta ikkilantirish kerak, k = {c}.'
    elif k == 'cnt':
        n = rng.randint(10, 30); d = rng.choice([3, 4, 5, 7])
        prog = [('hat', 'yashil bayroq bosilganda', 'ev', None), ('s', 'i ni [0] ga tenglashtir', 'var', None), ('s', 'k ni [0] ga tenglashtir', 'var', None),
                ('c', 'takrorla [%d]' % n, 'ctl', [("s", "i ni [1] ga o'zgartir", 'var', None),
                                                  ('c', 'agar [i mod %d] = [0] bo\'lsa' % d, 'ctl', [("s", "k ni [1] ga o'zgartir", 'var', None)])]), ('s', 'gapir [k]', 'look', None)]
        res = n // d; wr = [res + 1, res - 1, n % d, n - res]
        ex = f'i 1 dan {n} gacha o\'zgaradi; {d} ga bo\'linadiganlari {res} ta.'
    else:
        a, b = rng.randint(5, 30), rng.randint(5, 30)
        if a == b:
            return None
        prog = [('hat', 'yashil bayroq bosilganda', 'ev', None), ('s', 'a ni [%d] ga tenglashtir' % a, 'var', None), ('s', 'b ni [%d] ga tenglashtir' % b, 'var', None),
                ('c', 'agar [a] > [b] bo\'lsa', 'ctl', [('s', 'a ni [a - b] ga tenglashtir', 'var', None)]), ('s', 'b ni [a + b] ga tenglashtir', 'var', None), ('s', 'gapir [b]', 'look', None)]
        aa = a - b if a > b else a; res = aa + b; wr = [a + b, a - b + b + 1, aa, abs(a - b)]
        ex = f'a = {a}, b = {b}. Shart {a} > {b} {"rost — a = " + str(aa) if a > b else "yolg\'on — a o\'zgarmaydi"}. Keyin b = a + b = {res}.'
    return prog, res, wr, ex


# ---------- qalam ----------
def pen_progs(rng):
    a = rng.choice([40, 50, 60]); n = rng.choice([3, 4, 5, 6, 8]); k = rng.choice([3, 4, 6])
    return [
        (f'REPEAT {n} [FD {a} RT {360 // n}]', [('c', f'takrorla [{n}]', 'ctl', [('s', f'[{a}] qadam yur', 'mot', None), ('s', f'↻ [{360 // n}] gradusga buril', 'mot', None)])]),
        (f'REPEAT 5 [FD {a * 2} RT 144]', [('c', 'takrorla [5]', 'ctl', [('s', f'[{a * 2}] qadam yur', 'mot', None), ('s', '↻ [144] gradusga buril', 'mot', None)])]),
        (f'REPEAT {k} [REPEAT 4 [FD {a} RT 90] RT {360 // k}]', [('c', f'takrorla [{k}]', 'ctl', [('c', 'takrorla [4]', 'ctl', [('s', f'[{a}] qadam yur', 'mot', None), ('s', '↻ [90] gradusga buril', 'mot', None)]), ('s', f'↻ [{360 // k}] gradusga buril', 'mot', None)])]),
        (f'REPEAT {k} [FD {a} LT 90 FD {a} RT 90]', [('c', f'takrorla [{k}]', 'ctl', [('s', f'[{a}] qadam yur', 'mot', None), ('s', '↺ [90] gradusga buril', 'mot', None), ('s', f'[{a}] qadam yur', 'mot', None), ('s', '↻ [90] gradusga buril', 'mot', None)])]),
        (f'REPEAT {k + 1} [PD FD {a // 2} PU FD {a // 2}]', [('c', f'takrorla [{k + 1}]', 'ctl', [('s', 'qalamni tushir', 'pen', None), ('s', f'[{a // 2}] qadam yur', 'mot', None), ('s', "qalamni ko'tar", 'pen', None), ('s', f'[{a // 2}] qadam yur', 'mot', None)])]),
        (f'REPEAT {2 * k} [FD {a} BK {a} RT {360 // (2 * k)}]', [('c', f'takrorla [{2 * k}]', 'ctl', [('s', f'[{a}] qadam yur', 'mot', None), ('s', f'[-{a}] qadam yur', 'mot', None), ('s', f'↻ [{360 // (2 * k)}] gradusga buril', 'mot', None)])]),
        (f'REPEAT 2 [FD {a * 2} RT 90 FD {a} RT 90]', [('c', 'takrorla [2]', 'ctl', [('s', f'[{a * 2}] qadam yur', 'mot', None), ('s', '↻ [90] gradusga buril', 'mot', None), ('s', f'[{a}] qadam yur', 'mot', None), ('s', '↻ [90] gradusga buril', 'mot', None)])]),
        (f'REPEAT {k} [FD {a} RT 90 FD {a} RT 90 FD {a} RT 180]', [('c', f'takrorla [{k}]', 'ctl', [('s', f'[{a}] qadam yur', 'mot', None), ('s', '↻ [90] gradusga buril', 'mot', None), ('s', f'[{a}] qadam yur', 'mot', None), ('s', '↻ [90] gradusga buril', 'mot', None), ('s', f'[{a}] qadam yur', 'mot', None), ('s', '↻ [180] gradusga buril', 'mot', None)])]),
    ]


def scr2logo(src):
    return 'RT 90 ' + src   # Scratch'da sprayt boshida o'ngga (90°) qaraydi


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
        res.append(dict(t='Y1', q='Yashil bayroq bosilganda sprayt qanday son aytadi?', svg=draw(prog), o=o, a=a, e=ex,
                        h="«o'zgartir» – o'zgaruvchiga qo'shish; «tenglashtir» – yangi qiymat berish; mod – bo'lishdan qoldiq; «pastga yaxlitlash» – butun qism."))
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
        # yaqin variantlar: yo'nalish teskari, son o'zgargan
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
        prog = [('hat', 'yashil bayroq bosilganda', 'ev', None), ('s', 'hammasini o\'chir', 'pen', None), ('s', '[90] yo\'nalishga qara', 'mot', None), ('s', 'qalamni tushir', 'pen', None)] + blocks
        res.append(dict(t='Y1', q='Sprayt sahnada quyidagi dasturni bajardi. Qalam qaysi shaklni chizadi?', svg=draw(prog), o=['A', 'B', 'C', 'D'], a=allp.index(right),
                        os=[logo_svg(run_logo(p)[0], size=140) for p in allp],
                        h="Sprayt boshida o'ngga (90° yo'nalishga) qaraydi; ↻ – soat mili bo'yicha (o'ngga), ↺ – teskari (chapga) burilish. Qizil nuqta – boshlang'ich joy.",
                        e='Takrorlash ichidagi bloklarni ketma-ket bajaring: sprayt o\'ngga qarab boshlaydi. To\'g\'ri rasm dastur bajarilgandagi chiziqlarga mos keladi; boshqalarida burilish burchagi, yo\'nalishi yoki takrorlar soni boshqacha.'))
    for r in res:
        r.update(sec=SEC, top=TOP, m=M, lvl="Qo'llash")
    return res


if __name__ == '__main__':
    print(len(items()))
