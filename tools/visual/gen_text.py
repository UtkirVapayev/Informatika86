"""Matnli generatorlar: mantiqiy masalalar, psevdokod, fayl qidirish shablonlari, rang kodlari, hajm va uzatish tezligi.
Har bir javob kod bilan hisoblanadi (masalalar uchun barcha holatlar ko'rib chiqiladi, yechim yagonaligi tekshiriladi)."""
import random, fnmatch, math, itertools
from vis import opts4
from flowlib import flowchart

NAMES = ['Anvar', 'Bobur', 'Dilshod', 'Jasur', 'Komil', 'Sardor']


# ---------- 1. Mantiqiy masalalar ----------
def logic_puzzles(rng, n):
    out = []; tries = 0
    while len(out) < n and tries < 20000:
        tries += 1
        ppl = rng.sample(NAMES, 4)
        stm = []
        for p in ppl:
            k = rng.choice(['me_not', 'x_did', 'x_not', 'me_not', 'x_did'])
            x = rng.choice([q for q in ppl if q != p])
            stm.append((p, k, x))
        mode = rng.choice([('rost', 1), ('yolg\'on', 1), ('rost', 2)])

        def truth(cul, s):
            p, k, x = s
            return {'me_not': cul != p, 'x_did': cul == x, 'x_not': cul != x}[k]
        sols = []
        for cul in ppl:
            tv = [truth(cul, s) for s in stm]
            cnt = sum(tv) if mode[0] == 'rost' else sum(not t for t in tv)
            if cnt == mode[1]:
                sols.append(cul)
        if len(sols) != 1:
            continue
        cul = sols[0]
        text = {'me_not': lambda p, x: f'{p}: «Men qilmadim».', 'x_did': lambda p, x: f'{p}: «Buni {x} qildi».', 'x_not': lambda p, x: f'{p}: «{x} qilmadi».'}
        q = ('To\'rt o\'quvchidan biri sinf derazasini sindirdi. Ular quyidagicha gapirdi:\n' + '\n'.join(text[k](p, x) for p, k, x in stm) +
             f'\nMa\'lumki, ulardan faqat {mode[1] if mode[1] > 1 else "bittasi"}{" tasi" if mode[1] > 1 else ""} {mode[0]} gapirgan. Derazani kim sindirgan?')
        tv = [truth(cul, s) for s in stm]
        o, a = opts4(rng, cul, [p for p in ppl if p != cul])
        out.append(dict(t='Y1', pre=False, q=q, o=o, a=a, top='Mantiq',
                        e=f'Har bir o\'quvchini navbat bilan «aybdor» deb faraz qilib, rost gaplar sonini sanaymiz. Faqat {cul} aybdor bo\'lganda shart bajariladi: '
                          + ', '.join(f'{s[0]} – {"rost" if t else "yolg\'on"}' for s, t in zip(stm, tv)) + '.'))
    return out


# ---------- 2. Psevdokod ----------
def pseudo(rng, n, mode='both'):
    out = []
    T = [
        lambda a, b, c: (f'n ← {a}\ns ← 0\nSIKL i ← 1 DAN n GACHA\n    AGAR i MOD {b} = 0 U HOLDA\n        s ← s + i\n    TAMOM\nSIKL TAMOM\nCHIQAR s',
                         f'n={a}\ns=0\nfor i in range(1,n+1):\n    if i%{b}==0: s+=i'),
        lambda a, b, c: (f'x ← {a}\nk ← 0\nTOKI x > {b} BAJAR\n    x ← x DIV 2\n    k ← k + 1\nTAMOM\nCHIQAR k',
                         f'x={a}\nk=0\nwhile x>{b}:\n    x//=2\n    k+=1\ns=k'),
        lambda a, b, c: (f'a ← {a}\nb ← {b}\nTOKI b ≠ 0 BAJAR\n    r ← a MOD b\n    a ← b\n    b ← r\nTAMOM\nCHIQAR a',
                         f'a={a}\nb={b}\nwhile b!=0:\n    a,b=b,a%b\ns=a'),
        lambda a, b, c: (f'p ← 1\nSIKL i ← 1 DAN {c} GACHA\n    p ← p * {b}\nSIKL TAMOM\nCHIQAR p MOD 100',
                         f'p=1\nfor i in range(1,{c}+1):\n    p*={b}\ns=p%100'),
        lambda a, b, c: (f'n ← {a}\nm ← 0\nTOKI n > 0 BAJAR\n    m ← m * 10 + n MOD 10\n    n ← n DIV 10\nTAMOM\nCHIQAR m',
                         f'n={a}\nm=0\nwhile n>0:\n    m=m*10+n%10\n    n//=10\ns=m'),
        lambda a, b, c: (f'x ← {a}\ny ← {b}\nAGAR x > y U HOLDA\n    z ← x - y\nAKS HOLDA\n    z ← y - x\nTAMOM\nAGAR z MOD 2 = 0 U HOLDA\n    z ← z DIV 2\nTAMOM\nCHIQAR z',
                         f'x={a}\ny={b}\nz=x-y if x>y else y-x\nif z%2==0: z//=2\ns=z'),
        lambda a, b, c: (f'a ← 0\nb ← 1\nSIKL i ← 1 DAN {c} GACHA\n    t ← a + b\n    a ← b\n    b ← t\nSIKL TAMOM\nCHIQAR a',
                         f'a,b=0,1\nfor i in range(1,{c}+1):\n    a,b=b,a+b\ns=a'),
        lambda a, b, c: (f'k ← 0\nSIKL i ← 1 DAN {a} GACHA\n    SIKL j ← i DAN {c} GACHA\n        k ← k + 1\n    SIKL TAMOM\nSIKL TAMOM\nCHIQAR k',
                         f'k=0\nfor i in range(1,{a}+1):\n    for j in range(i,{c}+1):\n        k+=1\ns=k'),
    ]
    used = set(); out_i = 0
    while len(out) < n:
        ti = out_i % len(T); out_i += 1
        a, b, c = rng.randint(10, 40), rng.randint(2, 7), rng.randint(3, 8)
        if ti == 1:
            a, b = rng.randint(50, 500), rng.randint(1, 5)
        if ti == 2:
            g = rng.randint(2, 12); u, v = rng.sample(range(2, 10), 2); a, b = g * u, g * v
        if ti == 4:
            a = rng.randint(120, 9870)
        if ti == 7:
            a, c = rng.randint(2, 4), rng.randint(4, 6)
        txt, py = T[ti](a, b, c)
        env = {}; exec(py, {}, env); val = env.get('s')
        if (ti, val) in used:
            continue
        used.add((ti, val))
        wr = [val + 1, val - 1, val * 2, val + b, abs(val - c), val + 10]
        try:
            o, ai = opts4(rng, str(val), [str(w) for w in wr])
        except AssertionError:
            continue
        fc = flowchart(AST[ti](a, b, c))
        if mode == 'both':
            qq = 'Algoritm psevdokod va blok-sxema ko\'rinishida berilgan. Algoritm bajarilgach qanday qiymat chiqariladi?\n' + txt
        else:
            qq = 'Blok-sxemada berilgan algoritm bajarilgach qanday qiymat chiqariladi?'
        out.append(dict(t='Y1', pre=True, q=qq, svg=fc, o=o, a=ai, top='Algoritmlar',
                        h='← – o\'zlashtirish; div (DIV) – butun bo\'lish; mod (MOD) – qoldiq; «SIKL i ← 1 DAN n GACHA» – i ning 1 dan n gacha barcha qiymatlari uchun. Rombdagi shart rost bo\'lsa «ha» tomonga o\'tiladi.',
                        e=DESC[ti](a, b, c) + f' Natija: {val}.'))
    return out



AST = [
    lambda a, b, c: [('set', f'n ← {a}'), ('set', 's ← 0'), ('for', 'i', 1, 'n', [('if', f'i mod {b} = 0?', [('set', 's ← s + i')], None)]), ('out', 's ni chiqarish')],
    lambda a, b, c: [('set', f'x ← {a}'), ('set', 'k ← 0'), ('while', f'x > {b}?', [('set', 'x ← x div 2'), ('set', 'k ← k + 1')]), ('out', 'k ni chiqarish')],
    lambda a, b, c: [('set', f'a ← {a}'), ('set', f'b ← {b}'), ('while', 'b ≠ 0?', [('set', 'r ← a mod b'), ('set', 'a ← b'), ('set', 'b ← r')]), ('out', 'a ni chiqarish')],
    lambda a, b, c: [('set', 'p ← 1'), ('for', 'i', 1, c, [('set', f'p ← p · {b}')]), ('out', 'p mod 100 ni chiqarish')],
    lambda a, b, c: [('set', f'n ← {a}'), ('set', 'm ← 0'), ('while', 'n > 0?', [('set', 'm ← m·10 + n mod 10'), ('set', 'n ← n div 10')]), ('out', 'm ni chiqarish')],
    lambda a, b, c: [('set', f'x ← {a}'), ('set', f'y ← {b}'), ('if', 'x > y?', [('set', 'z ← x − y')], [('set', 'z ← y − x')]),
                     ('if', 'z mod 2 = 0?', [('set', 'z ← z div 2')], None), ('out', 'z ni chiqarish')],
    lambda a, b, c: [('set', 'a ← 0'), ('set', 'b ← 1'), ('for', 'i', 1, c, [('set', 't ← a + b'), ('set', 'a ← b'), ('set', 'b ← t')]), ('out', 'a ni chiqarish')],
    lambda a, b, c: [('set', 'k ← 0'), ('for', 'i', 1, a, [('for', 'j', 'i', c, [('set', 'k ← k + 1')])]), ('out', 'k ni chiqarish')],
]

DESC = [lambda a, b, c: f'Algoritm 1 dan {a} gacha bo\'lgan {b} ga karrali sonlarni qo\'shadi.',
        lambda a, b, c: f'x har safar 2 ga butun bo\'linadi; k – x {b} dan katta bo\'lgan paytdagi bo\'lishlar soni.',
        lambda a, b, c: f'Bu Evklid algoritmi: a va b ning eng katta umumiy bo\'luvchisini (EKUB) topadi.',
        lambda a, b, c: f'p = {b}^{c}; MOD 100 uning oxirgi ikki raqamini beradi.',
        lambda a, b, c: f'Algoritm sonning raqamlarini teskari tartibda yozadi: {a} → {int(str(a)[::-1])}.',
        lambda a, b, c: f'Avval z = |x − y| topiladi, juft bo\'lsa 2 ga bo\'linadi.',
        lambda a, b, c: f'a va b Fibonachchi sonlari bo\'ylab siljiydi; {c} qadamdan keyin a = F({c}).',
        lambda a, b, c: f'Ichki sikl i dan {c} gacha ishlaydi, ya\'ni har i uchun {c} − i + 1 marta; i = 1..{a} bo\'yicha yig\'iladi.']


# ---------- 3. Fayl qidirish ----------
def file_masks(rng, n):
    files_pool = ['data.txt', 'date.doc', 'dars1.docx', 'dars12.docx', 'baho.xlsx', 'bal.xls', 'rasm.png', 'rasm1.jpg', 'ras.jpeg', 'test.txt', 'tasks.txt',
                  'note.md', 'nota.txt', 'list.csv', 'last.csv', 'a.txt', 'ab.txt', 'abc.txt', 'mark.doc', 'map.docx', 'main.py', 'mains.py', 'mag.pdf']
    masks = ['?a*.txt', '*.do?', 'd*.doc*', '??.txt', '*a?.*', 'ra*.jp*g', 'm*.d*', '?a??.*', '*s.*', 'l*t.csv', 'ma*.p?', '*1.*', '???.txt', 'da?a.*']
    out = []; seen = set()
    while len(out) < n:
        files = rng.sample(files_pool, 8); m = rng.choice(masks)
        hit = [f for f in files if fnmatch.fnmatchcase(f, m)]
        if not (1 <= len(hit) <= 4) or (m, tuple(files)) in seen:
            continue
        seen.add((m, tuple(files)))
        miss = [f for f in files if f not in hit]
        if len(out) % 2 == 0:
            right = str(len(hit)); wr = [str(len(hit) + 1), str(len(hit) - 1), str(len(miss)), str(len(hit) + 2)]
            q = f'Papkada quyidagi fayllar bor:\n{", ".join(files)}\n«{m}» shabloni bo\'yicha qidirilsa, nechta fayl topiladi?'
        else:
            if len(miss) < 3:
                continue
            right = hit[0]; wr = rng.sample(miss, 3)
            q = f'Quyidagi fayllardan qaysi biri «{m}» shabloniga mos keladi?'
        try:
            o, a = opts4(rng, right, wr)
        except AssertionError:
            continue
        out.append(dict(t='Y1', q=q, o=o, a=a, top="Apparat va dasturiy ta'minot, OT",
                        h='«*» – istalgan sondagi (0 ta ham) belgi; «?» – aynan bitta belgi.',
                        e=f'«{m}» shabloniga mos fayllar: {", ".join(hit)}. «?» aynan bitta belgi o\'rnini bosadi, «*» esa istalgan uzunlikdagi qismni.'))
    return out


# ---------- 4. Rang kodlari ----------
COLORS = {'qizil': (255, 0, 0), 'yashil': (0, 255, 0), "ko'k": (0, 0, 255), 'sariq': (255, 255, 0), 'zangori (cyan)': (0, 255, 255),
          'pushti (magenta)': (255, 0, 255), 'oq': (255, 255, 255), 'qora': (0, 0, 0), "to'q sariq": (255, 128, 0), 'kulrang': (128, 128, 128), 'binafsha': (128, 0, 128)}


def colors(rng, n):
    out = []; names = list(COLORS)
    for i in range(n):
        k = i % 3
        if k == 0:
            nm = [x for x in names if x != 'oq'][i % (len(names) - 1)]; r, g, b = COLORS[nm]
            hx = f'#{r:02X}{g:02X}{b:02X}'
            o, a = opts4(rng, nm, [x for x in names if x != nm])
            out.append(dict(t='Y1', q=f'HTML/CSS dagi {hx} rang kodi qaysi rangni bildiradi?', o=o, a=a,
                            e=f'{hx}: qizil = {r}, yashil = {g}, ko\'k = {b} (har bir juftlik 16 lik sanoq sistemasida, 00–FF). RGB aralashmasi — {nm}.'))
        elif k == 1:
            r, g, b = rng.choice([0, 51, 102, 128, 153, 204, 255]), rng.choice([0, 64, 128, 192, 255]), rng.choice([0, 32, 160, 200, 255])
            right = f'#{r:02X}{g:02X}{b:02X}'
            wr = [f'#{b:02X}{g:02X}{r:02X}', f'#{r:02X}{b:02X}{g:02X}', f'#{r // 2:02X}{g:02X}{b:02X}', f'#{r:02X}{g:02X}{(b + 16) % 256:02X}']
            o, a = opts4(rng, right, wr)
            out.append(dict(t='Y1', q=f'rgb({r}, {g}, {b}) rangining 16 lik (HEX) yozuvi qaysi?', o=o, a=a,
                            e=f'Har bir son 16 lik sistemaga o\'tkaziladi: {r} = {r:02X}, {g} = {g:02X}, {b} = {b:02X}. Tartib: qizil, yashil, ko\'k → {right}.'))
        else:
            bits = rng.choice([1, 2, 4, 8, 16, 24]); right = str(2 ** bits)
            wr = [str(bits * 2), str(2 ** (bits - 1) if bits > 1 else 3), str(2 ** (bits + 1)), str(bits ** 2 + 1)]
            o, a = opts4(rng, right, wr)
            out.append(dict(t='Y1', q=f'Har bir piksel rangi {bits} bit bilan kodlansa, palitrada ko\'pi bilan nechta rang bo\'lishi mumkin?', o=o, a=a,
                            e=f'N bit bilan 2^N ta turli kod yozish mumkin: 2^{bits} = {right}.'))
    for x in out:
        x['top'] = 'Grafika'; x['sec'] = '5. Grafika va veb'
    return out


# ---------- 5. Hajm va uzatish tezligi ----------
def fmt_size(bits):
    for u, f in [('Mbayt', 8 * 1024 * 1024), ('Kbayt', 8 * 1024), ('bayt', 8)]:
        if bits % f == 0 and bits // f >= 1:
            return f'{bits // f} {u}'
    return f'{bits} bit'


def volumes(rng, n):
    out = []
    for i in range(n):
        k = i % 4
        if k == 0:
            w, h = rng.choice([(64, 64), (128, 128), (256, 128), (320, 256), (512, 256), (640, 512)]); colors_ = rng.choice([2, 4, 16, 256])
            bpp = int(math.log2(colors_)); bits = w * h * bpp
            right = fmt_size(bits); wr = [fmt_size(w * h * colors_) if (w * h * colors_) % 8 == 0 else f'{w * h * colors_} bit', fmt_size(bits * 2), fmt_size(bits // 2), fmt_size(w * h * 8) if bpp != 8 else fmt_size(w * h * 16)]
            q = f'{w}×{h} pikselli rasm {colors_} rangli palitradan foydalanadi. Siqilmagan rasm xotirada qancha joy egallaydi?'
            e = f'{colors_} rang uchun log₂{colors_} = {bpp} bit kerak. {w}·{h}·{bpp} = {bits} bit = {right}.'
            top = 'Grafika'; sec = '5. Grafika va veb'
        elif k == 1:
            f_ = rng.choice([8000, 16000, 32000]); b = rng.choice([8, 16]); t = rng.choice([10, 30, 60, 64]); ch = rng.choice([1, 2])
            bits = f_ * b * t * ch; right = f'{bits // 8 // 1000} Kbayt' if (bits // 8) % 1000 == 0 else fmt_size(bits)
            right = f'{bits // 8:,} bayt'.replace(',', ' ')
            wr = [f'{bits:,} bayt'.replace(',', ' '), f'{bits // 8 // ch * (3 - ch):,} bayt'.replace(',', ' '), f'{bits // 16:,} bayt'.replace(',', ' '), f'{bits // 8 * 2:,} bayt'.replace(',', ' ')]
            q = f'Tovush {f_} Gs chastota va {b} bitli kodlash bilan {t} soniya davomida {"mono" if ch == 1 else "stereo"} rejimda yozildi. Fayl hajmi (siqilmagan) qancha?'
            e = f'Hajm = chastota × bitlar × vaqt × kanallar = {f_}·{b}·{t}·{ch} = {bits} bit = {bits // 8} bayt.'
            top = "Axborot, kodlash, o'lchov birliklari"; sec = '1. Axborot va raqamli savodxonlik'
        elif k == 2:
            size_kb = rng.choice([256, 512, 1024, 2048, 3072]); speed = rng.choice([128, 256, 512, 1024])  # Kbit/s
            t = size_kb * 8 / speed
            if t != int(t):
                continue
            right = f'{int(t)} s'; wr = [f'{int(size_kb / speed)} s' if size_kb / speed >= 1 else '1 s', f'{int(t * 2)} s', f'{int(t / 2)} s' if t >= 2 else '0,5 s', f'{int(t * 1.024)} s' if int(t * 1.024) != int(t) else f'{int(t) + 1} s']
            q = f'{size_kb} Kbayt hajmli fayl {speed} Kbit/s tezlikdagi kanal orqali uzatilmoqda. Uzatish qancha vaqt oladi?'
            e = f'Baytni bitga o\'tkazamiz: {size_kb} Kbayt = {size_kb * 8} Kbit. Vaqt = {size_kb * 8} : {speed} = {int(t)} s.'
            top = 'Tarmoqlar va Internet'; sec = '6. Tarmoqlar'
        else:
            speed = rng.choice([256, 512, 1024, 2048]); t = rng.choice([8, 16, 32, 64]); kb = speed * t // 8
            right = f'{kb} Kbayt'; wr = [f'{speed * t} Kbayt', f'{kb // 8} Kbayt', f'{kb * 2} Kbayt', f'{kb // 2} Kbayt']
            q = f'Ma\'lumot uzatish tezligi {speed} Kbit/s. {t} soniyada qancha hajmdagi fayl uzatiladi?'
            e = f'{speed}·{t} = {speed * t} Kbit = {speed * t} : 8 = {kb} Kbayt.'
            top = 'Tarmoqlar va Internet'; sec = '6. Tarmoqlar'
        try:
            o, a = opts4(rng, right, wr)
        except AssertionError:
            continue
        out.append(dict(t='Y1', q=q, o=o, a=a, e=e, top=top, sec=sec))
    return out


SRC = {'Mantiq': ('3. Mantiq va algoritmlar', "Mantiq asoslari: 9-sinf (2020), 1–4-darslar, 5–13-betlar"),
       'Algoritmlar': ('3. Mantiq va algoritmlar', "Algoritmni tasvirlash usullari (so'z, psevdokod, blok-sxema): 9-sinf (2015), 7-dars, 20-bet; spetsifikatsiya: psevdokod"),
       "Apparat va dasturiy ta'minot, OT": ('2. Kompyuter tizimlari va ofis', "Fayl va papkalar, fayllarni qidirish: 5–6-sinf darsliklari, OT bo'limi"),
       'Grafika': ('5. Grafika va veb', "Grafik axborotni kodlash, rang modellari: 7-sinf (2021), 21–38-betlar; HTML ranglari: 28-dars, 113-bet"),
       "Axborot, kodlash, o'lchov birliklari": ('1. Axborot va raqamli savodxonlik', "Axborot hajmi va kodlash: 7-sinf (2021), 21–38-betlar"),
       'Tarmoqlar va Internet': ('6. Tarmoqlar', "Axborot uzatish tezligi: 10–11-sinf, Cambridge (2023), 231–239-betlar")}


def items(seed=33):
    rng = random.Random(seed)
    res = logic_puzzles(rng, 12) + pseudo(rng, 12) + file_masks(rng, 10) + colors(rng, 9) + volumes(rng, 14) + pseudo(random.Random(7), 12, 'flow')
    for r in res:
        sec, m = SRC[r['top']]
        r.setdefault('sec', sec); r['m'] = m; r['lvl'] = "Qo'llash"
    return res


if __name__ == '__main__':
    its = items(); print(len(its))
    for it in its[::5]:
        print('---', it['q'][:300]); print(it['o'], it['o'][it['a']]); print(it['e'][:200])
