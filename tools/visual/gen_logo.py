"""LOGO (toshbaqa grafikasi) savollari. Har bir javob run_logo() simulyatsiyasi bilan hisoblanadi."""
import random, re
from vis import run_logo, shape_key, same_shape, logo_svg, opts4, num

SEC, TOP = "4. Dasturlash va ma'lumotlar", 'Scratch / LOGO'
M = "LOGO ijrochisi (toshbaqa grafikasi): FD/BK – oldinga/orqaga, RT/LT – o'ngga/chapga burilish, REPEAT – takrorlash; algoritmlar, 9-sinf (2020), 18–46-betlar"
LEG = "(FD – oldinga, BK – orqaga, RT – o'ngga, LT – chapga burilish, REPEAT n [ ] – n marta takrorlash. Toshbaqa yuqoriga qarab turadi; qizil nuqta – boshlang'ich joy.)"


def fam(rng):
    """Turli oilalardagi dastur generatorlari ro'yxati."""
    a = rng.choice([30, 40, 50, 60])
    n = rng.choice([3, 4, 5, 6, 8])
    k = rng.choice([3, 4, 5, 6])
    return [
        f'REPEAT {n} [FD {a} RT {360 // n}]',
        f'REPEAT 5 [FD {a * 2} RT 144]',
        f'REPEAT 8 [FD {a * 2} RT 135]',
        f'REPEAT {k} [REPEAT 4 [FD {a} RT 90] RT {360 // k}]',
        f'REPEAT {k} [REPEAT 3 [FD {a} RT 120] RT {360 // k}]',
        f'REPEAT {k} [FD {a} RT 90 FD {a} LT 90]',
        f'REPEAT {k} [FD {a} RT 90 FD {a} RT 90 FD {a} LT 90 FD {a} LT 90]',
        f'REPEAT 2 [FD {a * 2} RT 90 FD {a} RT 90]',
        f'REPEAT {2 * k} [FD {a} BK {a} RT {360 // (2 * k)}]',
        f'REPEAT {k + 1} [PD FD {a // 2} PU FD {a // 2}]',
        f'REPEAT 4 [FD {a} REPEAT 4 [FD {a // 2} RT 90] BK {a} RT 90]',
        f'REPEAT 3 [FD {a} RT 90 FD {a} RT 90 FD {a} RT 180]',
        f'REPEAT {n - 1} [FD {a} RT {360 // n}]',
    ]


def variants(src, rng):
    """Bitta dasturning yaqin o'zgartirilgan shakllari (chalg'ituvchilar uchun)."""
    import re
    out = []
    nums = [(m.start(), m.end(), int(m.group()), src[max(0, m.start() - 3):m.start()]) for m in re.finditer(r'\d+', src)]
    for s, e, v, pre in nums:
        if pre.endswith('AT '):      # REPEAT soni
            alt = {v + 1, v - 1, v + 2, v * 2} if v < 6 else {v - 2, v + 2, v // 2}
            alt = {x for x in alt if x >= 2}
        elif pre in ('RT ', 'LT '):  # burchak
            alt = {90, 60, 120, 72, 45, 144, 135, 180}
        else:                        # uzunlik
            alt = {v * 2, max(5, v // 2)}
        for nv in alt - {v}:
            out.append(src[:s] + str(nv) + src[e:])
    out.append(src.replace('RT', 'XX').replace('LT', 'RT').replace('XX', 'LT'))
    if 'LT' in src:
        out.append(src.replace('LT', 'RT'))
    rng.shuffle(out)
    return out


def key_of(src):
    segs, *_ = run_logo(src)
    return shape_key(segs) if segs else frozenset()


def distinct_wrong(right, cands, need=3):
    kr = key_of(right); ks = [kr]; out = []
    for c in cands:
        try:
            k = key_of(c)
        except Exception:
            continue
        if not k or any(same_shape(k, x) for x in ks):
            continue
        ks.append(k); out.append(c)
        if len(out) == need:
            break
    assert len(out) == need, right
    return out


def items(seed=86):
    rng = random.Random(seed)
    res = []
    used = set()
    # K1: dastur -> rasm (rasmli variantlar)
    while sum(1 for r in res if r.get('os')) < 12:
        src = rng.choice(fam(rng))
        sk = re.sub(r'(FD|BK) \d+', r'\1 n', src)
        if sk in used:
            continue
        used.add(sk)
        cands = variants(src, rng) + fam(rng)
        wr = distinct_wrong(src, cands)
        allp = [src] + wr; rng.shuffle(allp)
        res.append(dict(t='Y1', pre=True, q='Quyidagi LOGO dasturi qaysi shaklni chizadi?\n' + src, h=LEG,
                        o=['A', 'B', 'C', 'D'], a=allp.index(src),
                        os=[logo_svg(run_logo(p)[0], size=140) for p in allp],
                        e=f'Dasturni qadamma-qadam bajaring: toshbaqa yuqoriga qarab boshlaydi. To\'g\'ri rasm – «{src}» dasturining natijasi; qolganlari boshqa sonlar yoki burilish yo\'nalishi bilan chiziladi.'))
    # K2: rasm -> dastur (matnli variantlar)
    while sum(1 for r in res if r.get('svg')) < 8:
        src = rng.choice(fam(rng))
        sk = re.sub(r'(FD|BK) \d+', r'\1 n', src)
        if sk in used:
            continue
        used.add(sk)
        wr = distinct_wrong(src, variants(src, rng) + fam(rng))
        o, a = opts4(rng, src, wr)
        res.append(dict(t='Y1', q='Rasmdagi shaklni qaysi LOGO dasturi chizadi? (qizil nuqta – toshbaqaning boshlang\'ich joyi, u yuqoriga qarab turgan)',
                        svg=logo_svg(run_logo(src)[0], size=200), o=o, a=a,
                        e=f'«{src}» dasturini bajarib ko\'ring: aynan shu shakl hosil bo\'ladi. Boshqa variantlarda tomonlar soni, burilish burchagi yoki yo\'nalishi boshqacha.'))
    # K3: sonli savollar
    for n in rng.sample([3, 5, 6, 8, 9, 10, 12], 3):
        a = rng.choice([30, 40, 50])
        right = num(360 / n)
        o, ai = opts4(rng, right, [num(180 / n * (n - 2)), num(180 - 360 / n), str(n * 10), num(360 / n + 30), '90', num(720 / n), '45', '100'])
        res.append(dict(t='Y1', q=f'Muntazam {n}-burchak chizish uchun LOGO dasturidagi «?» o\'rniga qaysi son yoziladi?\nREPEAT {n} [FD {a} RT ?]', pre=True, o=o, a=ai,
                        e=f'Toshbaqa shakl atrofini aylanib, jami 360° ga buriladi: 360 : {n} = {right}°. Bu tashqi burchak; ichki burchak ({num(180 * (n - 2) / n)}°) emas.'))
    for ang, n in rng.sample([(45, 8), (60, 6), (40, 9), (36, 10), (30, 12), (72, 5)], 3):
        a = rng.choice([20, 30, 40])
        o, ai = opts4(rng, str(n), [str(n - 1), str(n + 1), str(n * 2), str(360 // (180 - ang))])
        res.append(dict(t='Y1', q=f'Yopiq muntazam ko\'pburchak hosil bo\'lishi uchun «?» o\'rniga qaysi eng kichik son yozilishi kerak?\nREPEAT ? [FD {a} RT {ang}]', pre=True, o=o, a=ai,
                        e=f'Har burilish {ang}°; toshbaqa to\'liq aylanishi uchun 360 : {ang} = {n} marta takrorlash kerak.'))
    progs = [f'REPEAT 4 [FD 30 RT 90 FD 20 LT 90]', 'REPEAT 3 [REPEAT 4 [FD 25 RT 90] RT 120]',
             'REPEAT 2 [FD 50 RT 90 FD 30 RT 90]', 'REPEAT 6 [FD 40 BK 40 RT 60]',
             'REPEAT 5 [PD FD 10 PU FD 10]', 'REPEAT 3 [FD 30 RT 90 FD 30 RT 90 FD 30 RT 180]']
    for src in rng.sample(progs, 4):
        segs, (x, y, h), dist, _ = run_logo(src)
        ink = sum(((c - a) ** 2 + (d - b) ** 2) ** 0.5 for a, b, c, d in segs)
        if 'PU' in src:
            right = num(ink)
            o, ai = opts4(rng, right, [num(dist), num(ink / 2), num(ink + 10), num(dist + 10)])
            res.append(dict(t='Y1', q=f'Dastur bajarilgach qog\'ozda chizilgan chiziqlarning umumiy uzunligi necha qadam bo\'ladi?\n{src}', pre=True, o=o, a=ai,
                            e=f'PU (pero ko\'tarilgan) holatda toshbaqa yuradi, lekin chizmaydi. Har takrorda 10 qadam chiziladi, 10 qadam chizilmaydi: chizilgan qism {right}, jami yo\'l {num(dist)} qadam.'))
        else:
            right = num(dist)
            o, ai = opts4(rng, right, [num(dist / 2), num(dist + 30), num(dist * 2), num(dist - 20)])
            res.append(dict(t='Y1', q=f'Dastur bajarilganda toshbaqa jami necha qadam yuradi (FD va BK yig\'indisi)?\n{src}', pre=True, o=o, a=ai,
                            e=f'Ichki buyruqlardagi qadamlarni qo\'shib, takrorlar soniga ko\'paytiramiz: jami {right} qadam.'))
    for r in res:
        r.update(sec=SEC, top=TOP, m=M, lvl="Qo'llash")
    return res


if __name__ == '__main__':
    its = items()
    print(len(its))
    for it in its[:2] + its[-3:]:
        print(it['q'][:120].replace('\n', ' | '), '->', it['o'][it['a']])
