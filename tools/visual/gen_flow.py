"""Blok-sxemalar: sikl va tarmoqlanish. Natija algoritmni bajarib hisoblanadi."""
import random
from vis import svg, opts4, INK, ACC

SEC, TOP = '3. Mantiq va algoritmlar', 'Algoritmlar'
M = "Algoritmni tasvirlash usullari, blok-sxemalar: 9-sinf (2015), 7–10-darslar, 20–28-betlar; tarmoqlanuvchi va takrorlanuvchi algoritmlar: 9-sinf (2020), 20–22-darslar, 38–41-betlar"
W = 340; CX = 110


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def T(x, y, s, size=13, anchor='middle', fill=INK):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}">{esc(s)}</text>'


def oval(y, s):
    return f'<rect x="{CX - 50}" y="{y}" width="100" height="28" rx="14" fill="#fff" stroke="{INK}" stroke-width="1.6"/>' + T(CX, y + 19, s)


def rect(y, s, w=150):
    return f'<rect x="{CX - w / 2}" y="{y}" width="{w}" height="30" fill="#fff" stroke="{INK}" stroke-width="1.6"/>' + T(CX, y + 20, s)


def para(y, s, w=130):
    return f'<path d="M{CX - w / 2 + 12} {y}h{w}l-12 30h-{w}z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>' + T(CX, y + 20, s)


def rhomb(y, s, cx=CX):
    return f'<path d="M{cx} {y}l70 24l-70 24l-70 -24z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>' + T(cx, y + 28, s, 12)


def arrow(x1, y1, x2, y2, pts=()):
    d = f'M{x1} {y1}' + ''.join(f'L{x} {y}' for x, y in pts) + f'L{x2} {y2}'
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.4" marker-end="url(#ah)"/>'


DEFS = f'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>'


def loop_svg(inp, init, cond, body, out):
    b = [DEFS]; y = 6
    b.append(oval(y, 'Boshlash')); b.append(arrow(CX, y + 28, CX, y + 42)); y += 42
    b.append(para(y, inp)); b.append(arrow(CX, y + 30, CX, y + 44)); y += 44
    b.append(rect(y, init)); b.append(arrow(CX, y + 30, CX, y + 46)); y += 46
    yc = y; b.append(rhomb(y, cond)); y += 48
    b.append(T(CX + 8, y + 12, 'ha', 11, 'start', ACC)); b.append(arrow(CX, y, CX, y + 16)); y += 16
    for s in body:
        b.append(rect(y, s)); y += 30
        b.append(arrow(CX, y, CX, y + 14)); y += 14
    y -= 14
    # orqaga qaytish
    b.append(arrow(CX, y, CX, yc - 8, pts=[(CX, y + 12), (CX - 100, y + 12), (CX - 100, yc - 8)]))
    # «yo'q» o'ngga
    b.append(T(CX + 76, yc + 18, "yo'q", 11, 'start', ACC))
    b.append(arrow(CX + 70, yc + 24, CX + 155, yc + 60, pts=[(CX + 155, yc + 24)]))
    b.append(f'<path d="M{CX + 155 - 55 + 12} {yc + 60}h110l-12 30h-110z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>' + T(CX + 155, yc + 80, out))
    b.append(arrow(CX + 155, yc + 90, CX + 155, yc + 112))
    b.append(f'<rect x="{CX + 105}" y="{yc + 112}" width="100" height="28" rx="14" fill="#fff" stroke="{INK}" stroke-width="1.6"/>' + T(CX + 155, yc + 131, 'Tugash'))
    H = max(y + 24, yc + 146)
    return svg(W, H, ''.join(b))


def branch_svg(inp, cond, yes, no, out):
    b = [DEFS]; y = 6
    b.append(oval(y, 'Boshlash')); b.append(arrow(CX, y + 28, CX, y + 42)); y += 42
    b.append(para(y, inp)); b.append(arrow(CX, y + 30, CX, y + 44)); y += 44
    b.append(rhomb(y, cond)); yc = y
    b.append(T(CX - 80, y + 18, 'ha', 11, 'end', ACC)); b.append(T(CX + 80, y + 18, "yo'q", 11, 'start', ACC))
    b.append(arrow(CX - 70, y + 24, CX - 70, y + 60, pts=[(CX - 70, y + 24)]))
    b.append(arrow(CX + 70, y + 24, CX + 70, y + 60, pts=[(CX + 70, y + 24)]))
    b.append(f'<rect x="{CX - 125}" y="{y + 60}" width="110" height="30" fill="#fff" stroke="{INK}" stroke-width="1.6"/>' + T(CX - 70, y + 80, yes))
    b.append(f'<rect x="{CX + 15}" y="{y + 60}" width="110" height="30" fill="#fff" stroke="{INK}" stroke-width="1.6"/>' + T(CX + 70, y + 80, no))
    b.append(f'<path d="M{CX - 70} {y + 90}V{y + 106}H{CX + 70}V{y + 90}M{CX} {y + 106}" fill="none" stroke="{INK}" stroke-width="1.4"/>')
    b.append(arrow(CX, y + 106, CX, y + 122)); y += 122
    b.append(para(y, out)); b.append(arrow(CX, y + 30, CX, y + 44)); y += 44
    b.append(oval(y, 'Tugash'))
    return svg(W, y + 34, ''.join(b))


def run_loop(n, init, cond, body):
    env = dict(n=n); exec(init, {}, env)
    steps = 0
    while eval(cond, {}, env):
        for s in body:
            exec(s, {}, env)
        steps += 1
        if steps > 1000:
            raise RuntimeError
    return env


LOOPS = [
    # (init, cond, body, out, display)
    ('s=0; i=1', 'i<=n', ['s=s+i', 'i=i+1'], 's'),
    ('s=0; i=1', 'i<=n', ['s=s+i*i', 'i=i+1'], 's'),
    ('p=1; i=1', 'i<=n', ['p=p*2', 'i=i+1'], 'p'),
    ('s=0; i=1', 'i<n', ['s=s+i', 'i=i+2'], 's'),
    ('k=0', 'n>0', ['k=k+n%10', 'n=n//10'], 'k'),
    ('k=0', 'n>1', ['n=n//2', 'k=k+1'], 'k'),
    ('p=1; i=2', 'i<=n', ['p=p*i', 'i=i+1'], 'p'),
    ('a=0; b=1; i=1', 'i<n', ['c=a+b', 'a=b', 'b=c', 'i=i+1'], 'b'),
]


def disp(s):
    return s.replace('==', '=').replace('!=', '≠').replace('<=', '≤').replace('>=', '≥').replace('//', ' div ').replace('%', ' mod ').replace('=', ' := ').replace(' :=  := ', ' = ').replace('*', '·')


def dcond(c):
    return c.replace('<=', ' ≤ ').replace('>=', ' ≥ ').replace('!=', ' ≠ ').replace('<', ' < ').replace('>', ' > ').replace('  ', ' ').replace('= =', '=').replace(' ≤ ', ' ≤ ') + '?'


def items(seed=16):
    rng = random.Random(seed); res = []
    # 1) natija
    used = set()
    while len(res) < 6:
        li = rng.randrange(len(LOOPS))
        init, cond, body, out = LOOPS[li]
        n = rng.randint(4, 7) if li not in (4, 5) else (rng.randint(100, 9999) if li == 4 else rng.randint(20, 300))
        if (li, n) in used:
            continue
        used.add((li, n))
        env = run_loop(n, init, cond, body); val = env[out]
        wrong = [run_loop(n + 1, init, cond, body)[out], run_loop(max(n - 1, 1), init, cond, body)[out]]
        alt = cond.replace('<=', '<') if '<=' in cond else cond.replace('<', '<=') if '<' in cond else cond.replace('>', '>=')
        try:
            wrong.append(run_loop(n, init, alt, body)[out])
        except RuntimeError:
            pass
        wrong += [val + 1, val * 2, val - 1]
        try:
            o, a = opts4(rng, str(val), [str(w) for w in wrong])
        except AssertionError:
            continue
        res.append(dict(t='Y1', q=f'Blok-sxemadagi algoritmga n = {n} kiritildi. Natijada qanday son chiqariladi?',
                        svg=loop_svg('n ni kiritish', disp(init).replace(';', ','), dcond(cond), [disp(s) for s in body], f'{out} ni chiqarish'), o=o, a=a,
                        h="«:=» – o'zlashtirish; div – butun bo'lish, mod – qoldiq. Romb ichidagi shart rost bo'lsa «ha» tomonga o'tiladi.",
                        e=f'Sikl shart rost bo\'lguncha takrorlanadi. Qadamma-qadam bajarilganda {out} = {val} bo\'ladi. Oxirgi takrorda shartni tekshirishga e\'tibor bering (≤ yoki <).'))
    # 2) «?» o'rniga shart
    while len(res) < 11:
        li = rng.choice([0, 1, 2, 3, 6]); init, cond, body, out = LOOPS[li]; n = rng.randint(4, 7)
        target = run_loop(n, init, cond, body)[out]
        cands = ['i<=n', 'i<n', 'i>n', 'i>=n', 'i<=n+1', 'i<n-1']
        outs = {}
        for c in cands:
            try:
                outs[c] = run_loop(n, init, c, body)[out]
            except RuntimeError:
                outs[c] = None
        good = [c for c in cands if outs[c] == target]
        if len(good) != 1:
            continue
        right = dcond(good[0])[:-1]
        wr = [dcond(c)[:-1] for c in cands if outs[c] != target]
        try:
            o, a = opts4(rng, right, wr)
        except AssertionError:
            continue
        res.append(dict(t='Y1', q=f'Blok-sxemaga n = {n} kiritilganda {out} = {target} chiqishi kerak. Romb ichidagi «?» o\'rniga qaysi shart yozilishi kerak?',
                        svg=loop_svg('n ni kiritish', disp(init).replace(';', ','), '?', [disp(s) for s in body], f'{out} ni chiqarish'), o=o, a=a,
                        h="«:=» – o'zlashtirish. Shart rost bo'lsa «ha» tomonga (sikl tanasiga) o'tiladi.",
                        e=f'Har bir shart bilan algoritmni bajarib ko\'ring: faqat «{right}» bo\'lganda {out} = {target} chiqadi. Masalan, n = {n} da boshqa shartlar takrorlar sonini o\'zgartiradi.'))
    # 3) tarmoqlanish
    BR = [('a > b', 'c := a - b', 'c := b - a', lambda a, b: a > b, lambda a, b: a - b, lambda a, b: b - a),
          ('a mod 2 = 0', 'c := a div 2', 'c := 3·a + 1', lambda a, b: a % 2 == 0, lambda a, b: a // 2, lambda a, b: 3 * a + 1),
          ('a > b', 'c := a·2', 'c := a + b', lambda a, b: a > b, lambda a, b: a * 2, lambda a, b: a + b),
          ('a + b > 10', 'c := a·b', 'c := a - b', lambda a, b: a + b > 10, lambda a, b: a * b, lambda a, b: a - b)]
    k = 0
    while len(res) < 15:
        cnd, yes, no, C, F1, F2 = BR[k % 4]; k += 1
        a_, b_ = rng.randint(2, 12), rng.randint(2, 12)
        if a_ == b_:
            continue
        ok = C(a_, b_); val = F1(a_, b_) if ok else F2(a_, b_); alt = F2(a_, b_) if ok else F1(a_, b_)
        try:
            o, a = opts4(rng, str(val), [str(alt), str(val + 1), str(-val), str(a_ + b_), str(a_ * b_)])
        except AssertionError:
            continue
        res.append(dict(t='Y1', q=f'Blok-sxemaga a = {a_}, b = {b_} kiritildi. Qanday natija chiqadi?', svg=branch_svg('a, b ni kiritish', cnd + '?', yes, no, 'c ni chiqarish'), o=o, a=a,
                        h="«:=» – o'zlashtirish; div – butun bo'lish, mod – qoldiq.",
                        e=f'Shart «{cnd}» a = {a_}, b = {b_} uchun ' + ("rost — «ha» tarmog'i" if ok else "yolg'on — «yo'q» tarmog'i") + f' bajariladi: c = {val}.'))
    for r in res:
        r.update(sec=SEC, top=TOP, m=M, lvl="Qo'llash")
    return res


if __name__ == '__main__':
    print(len(items()))
