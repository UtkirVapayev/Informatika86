"""4-modul: Dasturlash va ma'lumotlar (9 dars). Har bir kod natijasi haqiqiy ishga tushirib olinadi (Python, Node.js, SQLite)."""
import contextlib, io, os, sqlite3, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../visual'))
from gen_scratch import draw as scratch_svg, HAT, SET, CHG, SAY, N, V, OP, B, MOVE, RT, PD, REP
from gen_excel import table_svg

SEC = "4. Dasturlash va ma'lumotlar"
B9 = "9-sinf (Fayziyeva, Sayfurov, Xaytullayeva, 2020)"
B10 = "10-sinf (Fayziyeva, Sayfurov va b., 2021)"
B11 = "11-sinf (Xaytullayeva, Fayziyeva va b., 2021)"


def py(code, inp=''):
    out = io.StringIO(); it = iter(inp.split('\n'))
    g = {'input': lambda *a: next(it)}
    with contextlib.redirect_stdout(out):
        exec(code, g)
    return out.getvalue().rstrip('\n')


def js(code):
    return subprocess.run(['node', '-e', code], capture_output=True, text=True, check=True).stdout.rstrip('\n')


OQ = [('id', 'ism', 'sinf', 'shahar', 'ball'),
      (1, 'Ali', 9, 'Toshkent', 85), (2, 'Barno', 10, 'Samarqand', 72), (3, 'Dilshod', 9, 'Buxoro', 64),
      (4, 'Gulnora', 11, 'Toshkent', 93), (5, 'Jasur', 10, 'Toshkent', 58), (6, 'Laylo', 9, 'Samarqand', 77)]
DB = sqlite3.connect(':memory:')
DB.execute('CREATE TABLE oquvchi (id INTEGER, ism TEXT, sinf INTEGER, shahar TEXT, ball INTEGER)')
DB.executemany('INSERT INTO oquvchi VALUES (?,?,?,?,?)', OQ[1:])


def sql(q):
    rows = DB.execute(q).fetchall()
    return ', '.join(str(r[0]) if len(r) == 1 else '(' + ', '.join(map(str, r)) + ')' for r in rows)


def add(L):
    # ================= m4-1 =================
    c1 = "a = 17\nb = 5\nprint(a // b, a % b, a / b)"
    assert py(c1) == '3 2 3.4'
    assert py('print(2 + 3 * 2 ** 2)') == '14'
    assert py('print("5" * 3)') == '555' and py('print(int("5") + 3)') == '8'
    assert py('print(type(7 / 7))') == "<class 'float'>"
    assert py('print(True + True)') == '2'
    assert py("s = int('12')\nc = s * 2 - abs(-30)\nprint(c)") == '-6'
    L['m4-1'] = dict(
        title="Python: tiplar va operatorlar", min=12, exam='1–2 ta savol', sec=SEC, top='Python',
        match=r"type\(|int\(|float|str\(|//|%|\*\*|bool|abs\(|round\(|operator|tip",
        goal="int, float, str, bool tiplarini farqlash va //, %, **, / amallari natijasini xatosiz topish.",
        book=[f"{B9}, 30-dars (60-bet) va 38-dars (69-bet)"],
        slides=[
            dict(t='cover', icon='🐍', h="Python: qutilar va amallar", p="O'zgaruvchi — nomli quti. Qutidagi narsaning turi — tip. Bugun to'rt tip va yetti amal."),
            dict(t='match', h="Qiymat ↔ tip", pairs=[["7", "int (butun son)"], ["7.0", "float (haqiqiy son)"], ["'7'", "str (satr)"], ["True", "bool (mantiqiy)"]],
                 e="Qo'shtirnoq ichidagi har qanday narsa — satr, hatto raqam bo'lsa ham."),
            dict(t='text', h="Arifmetik amallar", list=["**/** — oddiy bo'lish, natija doim float: 6 / 3 = 2.0", "**//** — butun bo'lish: 17 // 5 = 3", "**%** — qoldiq: 17 % 5 = 2",
                                                         "**\\*\\*** — daraja: 2 \\*\\* 3 = 8", "Ustuvorlik: \\*\\* → \\*, /, //, % → +, −"]),
            dict(t='input', q="Dastur nima chiqaradi?", code=c1, ans=['3 2 3.4'], ph='natija', hint="// — butun qism, % — qoldiq, / — doim kasr.", e="17 // 5 = 3, 17 % 5 = 2, 17 / 5 = 3.4."),
            dict(t='quiz', q="print(2 + 3 * 2 ** 2) natijasi?", o=['14', '100', '50', '20'], a=0, e="Avval daraja: 2 ** 2 = 4; keyin 3 * 4 = 12; oxirida 2 + 12 = 14."),
            dict(t='tf', h="Rostmi?", items=[['print("5" * 3) → 555', True, "Satrni songa ko'paytirish — takrorlash."], ['print("5" + 3) → 8', False, "TypeError: satr va sonni qo'shib bo'lmaydi. int(\"5\") + 3 = 8."],
                                              ['type(7 / 7) → float', True, "/ har doim float qaytaradi: 1.0"], ['print(True + True) → 2', True, "True = 1, False = 0."]]),
            dict(t='key', h="Eslab qolish kaliti", big="/ → float\n// → butun\n% → qoldiq", p="n % 10 — oxirgi raqam, n // 10 — oxirgi raqamsiz son, n % 2 == 0 — juftlik."),
            dict(t='fill', h="Bo'sh joyni to'ldiring", p="Uch xonali son raqamlarini ajratamiz: n = 472.", code="yuz = n [[0]] 100\no'n = n // 10 [[1]] 10\nbir = n [[2]] 10",
                 opts=[['//', '%', '/'], ['%', '//', '*'], ['%', '//', '-']], a=[0, 0, 0], e="472 // 100 = 4; 472 // 10 % 10 = 7; 472 % 10 = 2."),
            dict(t='input', q="Kiritilgan qiymat 12 bo'lsa, natija?", code="s = int(input())\nc = s * 2 - abs(-30)\nprint(c)", ans=['-6'], num=True,
                 hint="abs — modul (ishorasiz qiymat).", e="12 · 2 − 30 = −6."),
            dict(t='trap', h="Imtihon tuzog'i", wrong="-7 // 2 = -3", right="-7 // 2 = -4 (pastga yaxlitlaydi), -7 % 2 = 1",
                 p="Python // amali har doim **kichikroq** butunga yaxlitlaydi. Shuning uchun manfiy sonlarda ehtiyot bo'ling.", lvl='qiyin'),
            dict(t='sum', h="Xulosa", list=["int, float, str, bool; type() tipini aytadi.", "/ → float, // → butun qism, % → qoldiq, ** → daraja.",
                                             "Satr * son = takror; satr + son = xato.", "Manfiy sonlarda // pastga yaxlitlaydi."]),
        ])

    # ================= m4-2 =================
    c2a = "s = 0\nfor i in range(1, 10, 2):\n    s += i\nprint(s)"; assert py(c2a) == '25'
    c2b = "k = 0\nn = 100\nwhile n > 1:\n    n //= 3\n    k += 1\nprint(k)"; assert py(c2b) == '4'
    c2c = "x = 15\nif x % 3 == 0 and x % 5 == 0:\n    print('A')\nelif x % 3 == 0:\n    print('B')\nelse:\n    print('C')"; assert py(c2c) == 'A'
    c2d = "for i in range(5):\n    if i == 3:\n        break\n    print(i, end=' ')"; assert py(c2d).strip() == '0 1 2'
    assert len(range(2, 20, 3)) == 6
    L['m4-2'] = dict(
        title="Python: shart va sikllar", min=14, exam='2–3 ta savol', sec=SEC, top='Python', spec=2,
        match=r"for |while|range\(|if |elif|break|continue",
        goal="if/elif/else, for … in range va while bilan yozilgan dasturni boshda bajarib, natijani topish.",
        book=[f"{B9}, 42–50-darslar, 74–85-betlar"],
        slides=[
            dict(t='cover', icon='🔁', h="Shart va sikl", p="Dasturning «miya»si — shart, «muskuli» — sikl. Ikkalasini iz jadvali bilan o'qiymiz."),
            dict(t='text', h="if / elif / else", p="Shartlar yuqoridan pastga tekshiriladi. **Birinchi rost** shart bajariladi, qolganlari o'tkazib yuboriladi. Bo'sh joy (4 ta probel) — blok chegarasi.",
                 big="if shart1:\n    …\nelif shart2:\n    …\nelse:\n    …"),
            dict(t='input', q="Dastur nima chiqaradi?", code=c2c, ans=['A'], hint="15 ham 3 ga, ham 5 ga bo'linadimi?", e="Birinchi shart rost — 'A'. elif tekshirilmaydi ham."),
            dict(t='try', w='range', a=1, b=10, c=2, h="range() ni o'ynang", p="start, stop va step ni o'zgartiring. stop hech qachon kirmaydi!"),
            dict(t='quiz', q="len(range(2, 20, 3)) = ?", o=['6', '7', '18', '5'], a=0, e="2, 5, 8, 11, 14, 17 — 6 ta son (20 kirmaydi)."),
            dict(t='input', q="Dastur nima chiqaradi?", code=c2a, ans=['25'], num=True, hint="range(1, 10, 2): 1, 3, 5, 7, 9.", e="1 + 3 + 5 + 7 + 9 = 25."),
            dict(t='steps', h="while: iz jadvali", p="n ni 3 ga butun bo'lib boramiz.", code=c2b, steps=[{'p': "n = 100, k = 0. 100 > 1 — ha"}, {'p': "n = 33, k = 1"}, {'p': "n = 11, k = 2"}, {'p': "n = 3, k = 3"},
                                                                                      {'p': "n = 1, k = 4. 1 > 1 — **yo'q**, sikl tugadi"}, {'p': "Natija: **4**", 'ok': True}]),
            dict(t='order', h="Parsons: dasturni yig'ing", p="1 dan n gacha juft sonlar sonini chiqaradigan dastur.", items=['n = int(input())', 'k = 0', 'for i in range(1, n + 1):', '    if i % 2 == 0:', '        k += 1', 'print(k)']),
            dict(t='tf', h="Rostmi?", items=[["range(5) — 1, 2, 3, 4, 5", False, "0, 1, 2, 3, 4 — 0 dan boshlanadi, 5 kirmaydi."], ["break siklni butunlay to'xtatadi", True, ""],
                                              ["continue joriy aylanishning qolganini tashlab, keyingisiga o'tadi", True, ""], ["while sikli kamida bir marta bajariladi", False, "Shart boshidayoq yolg'on bo'lsa, bir marta ham bajarilmaydi."]]),
            dict(t='input', q="Dastur nima chiqaradi? (probel bilan)", code=c2d, ans=['0 1 2'], hint="i == 3 bo'lganda break — 3 chiqmaydi.", e="0 1 2 chiqadi, i = 3 da sikl to'xtaydi.", lvl='qiyin'),
            dict(t='trap', h="Imtihon tuzog'i", wrong="range(1, 10) ichida 10 bor", right="range(a, b) — a dan b − 1 gacha", p="Takrorlar soni = (b − a) / step, yuqoriga yaxlitlangan."),
            dict(t='sum', h="Xulosa", list=["if/elif/else — birinchi rost shart bajariladi.", "range(start, stop, step) — stop kirmaydi.", "while — shart rost ekan; iz jadvali bilan hisoblang.",
                                             "break — siklni to'xtatadi, continue — keyingi aylanishga o'tadi."]),
        ])

    # ================= m4-3 =================
    w = 'Informatika'
    assert w[2] == 'f' and w[-1] == 'a' and w[2:6] == 'form' and w[::-1] == 'akitamrofnI' and w[:3] == 'Inf' and len(w) == 11
    assert w.count('a') == 2 and w.find('m') == 5 and w.upper() == 'INFORMATIKA'
    c3 = "s = 'salom dunyo'\nprint(s.split()[1].upper())"; assert py(c3) == 'DUNYO'
    c3b = "s = 'abracadabra'\nprint(s.replace('a', '').count('b'))"; assert py(c3b) == '2'
    L['m4-3'] = dict(
        title="Python: satrlar", min=12, exam='1–2 ta savol', sec=SEC, top='Python', spec=1,
        match=r"satr|s\[|\[::|upper\(|lower\(|replace\(|split\(|join\(|find\(|strip\(",
        goal="Satr indekslari va kesimlarini (s[a:b:c]) hamda asosiy metodlarni bilish.",
        book=[f"{B9}, 36-dars, 66-bet"],
        slides=[
            dict(t='cover', icon='🔤', h="Satrlar", p="Satr — harflar poyezdi. Har vagonning raqami bor: oldindan 0, 1, 2…, orqadan −1, −2…"),
            dict(t='try', w='slice', word='Informatika', h="Kesimni o'ynang", p="Boshi, oxiri va qadamni o'zgartiring — sariq harflar natijaga kiradi."),
            dict(t='key', h="Kesim qoidasi", big="s[boshi : oxiri : qadam]\noxiri kirmaydi", p="Bo'sh qoldirilsa: boshi = 0, oxiri = satr oxiri, qadam = 1. s[::-1] — satrni teskari aylantiradi."),
            dict(t='match', h="s = 'Informatika' bo'lsa", pairs=[["s[2]", "'f'"], ["s[-1]", "'a'"], ["s[2:6]", "'form'"], ["s[:3]", "'Inf'"], ["len(s)", "11"]],
                 e="Indeks 0 dan boshlanadi; manfiy indeks oxirdan sanaydi."),
            dict(t='input', q="s = 'Informatika' bo'lsa, s[::-1] nima?", ans=['akitamrofnI', "'akitamrofnI'"], hint="Qadam −1 — oxiridan boshiga.", e="Teskari yozuv: akitamrofnI."),
            dict(t='text', h="Eng kerakli metodlar", list=["**upper() / lower()** — katta / kichik harf", "**replace(a, b)** — almashtirish", "**count(x)** — necha marta uchraydi",
                                                          "**find(x)** — birinchi o'rni (yo'q bo'lsa −1)", "**split()** — so'zlarga bo'lib ro'yxat beradi", "**'-'.join(r)** — ro'yxatni satrga yig'adi"]),
            dict(t='input', q="Dastur nima chiqaradi?", code=c3, ans=['DUNYO'], hint="split() → ['salom', 'dunyo'].", e="[1] — ikkinchi so'z, upper() — katta harflar."),
            dict(t='quiz', q="print('abracadabra'.replace('a', '').count('b'))", o=['2', '5', '0', '1'], a=0, e="'a' lar o'chiriladi: 'brcdbr'. Unda 'b' — 2 marta."),
            dict(t='tf', h="Rostmi?", items=[["Satrni o'zgartirib bo'lmaydi: s[0] = 'X' xato beradi", True, "Satr — o'zgarmas (immutable). Yangi satr yaratish kerak."],
                                              ["'IT' in 'Informatika' → True", False, "Katta 'T' yo'q — False. Registr muhim."], ["len('a b') = 3", True, "Probel ham belgi."]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="s[2:6] — 2-dan 6-gacha 5 ta harf", right="s[2:6] — indeks 2, 3, 4, 5: 4 ta harf", p="Kesim uzunligi = oxiri − boshi (qadam 1 bo'lsa)."),
            dict(t='sum', h="Xulosa", list=["Indeks 0 dan; manfiy — oxirdan.", "s[a:b:c] — b kirmaydi; s[::-1] — teskari.", "upper, lower, replace, count, find, split, join.", "Satr o'zgarmas; registr muhim."]),
        ])

    # ================= m4-4 =================
    c4 = "a = [5, 2, 8]\na.append(1)\na.insert(0, 9)\nprint(a)"; assert py(c4) == '[9, 5, 2, 8, 1]'
    c4b = "a = [3, 1, 2]\nb = a\nb.append(4)\nprint(len(a))"; assert py(c4b) == '4'
    c4c = "d = {'olma': 3, 'nok': 5}\nd['olma'] += 2\nprint(sum(d.values()))"; assert py(c4c) == '10'
    c4d = "print([x * x for x in range(5) if x % 2 == 1])"; assert py(c4d) == '[1, 9]'
    assert py("print(len(set([1, 2, 2, 3, 3, 3])))") == '3'
    L['m4-4'] = dict(
        title="Python: ro'yxat va lug'at", min=13, exam='1–2 ta savol', sec=SEC, top='Python', spec=1,
        match=r"ro.yxat|lug.at|append|insert|pop|remove|sort|\bdict|set\(|tuple|kortej|\[\d|\{",
        goal="list, tuple, set, dict farqini bilish va ular ustidagi amallar natijasini topish.",
        book=[f"{B10}, 33-dars (111-bet) va 36-dars (123-bet)"],
        slides=[
            dict(t='cover', icon='📦', h="To'plamlar oilasi", p="Ro'yxat, kortej, to'plam va lug'at — to'rt xil «quti». Qaysi biri nimaga kerakligini bilib olamiz."),
            dict(t='match', h="Tur ↔ xususiyati", pairs=[["list [ ]", "tartibli, o'zgaruvchan"], ["tuple ( )", "tartibli, o'zgarmas"], ["set { }", "faqat noyob elementlar"], ["dict {k: v}", "kalit → qiymat juftliklari"]],
                 e="Imtihonda «to'plamning asosiy xususiyati» — takrorlanmaydigan elementlar."),
            dict(t='text', h="Ro'yxat metodlari", list=["**append(x)** — oxiriga qo'shish", "**insert(i, x)** — i-o'ringa qo'yish", "**pop()** — oxirgisini olib tashlab qaytarish",
                                                        "**remove(x)** — birinchi x ni o'chirish", "**sort()** — o'sish tartibida saralash", "**len, sum, max, min** — o'lcham va hisob"]),
            dict(t='input', q="Dastur nima chiqaradi?", code=c4, ans=['[9, 5, 2, 8, 1]', '[9,5,2,8,1]'], hint="append — oxiriga, insert(0, …) — boshiga.", e="[5, 2, 8] → [5, 2, 8, 1] → [9, 5, 2, 8, 1]."),
            dict(t='quiz', q="Dastur nima chiqaradi?", code=c4b, o=['4', '3', 'xato', '1'], a=0, lvl='qiyin', e="b = a nusxa emas — ikkala nom bitta ro'yxatga qaraydi. Nusxa kerak bo'lsa a.copy()."),
            dict(t='text', h="Lug'at", p="Lug'at kalit bo'yicha qidiradi: **d['olma']** — 3. **d.keys()**, **d.values()**, **d.items()**. Mavjud bo'lmagan kalit — KeyError; xavfsizi **d.get('kalit', 0)**."),
            dict(t='input', q="Dastur nima chiqaradi?", code=c4c, ans=['10'], num=True, hint="olma 3 dan 5 ga o'zgaradi.", e="5 + 5 = 10."),
            dict(t='fill', h="Ro'yxat generatori", p="0..4 oralig'idagi toq sonlarning kvadratlari.", code="[x * x for x in [[0]] if x [[1]] 2 == 1]   # [1, 9]",
                 opts=[['range(5)', 'range(1, 5)', '[1, 3]'], ['%', '//', '**']], a=[0, 0], e="range(5) → 0..4; toqlari 1, 3; kvadratlari 1, 9."),
            dict(t='tf', h="Rostmi?", items=[["len(set([1, 2, 2, 3, 3, 3])) = 3", True, "To'plam takrorlarni olib tashlaydi."], ["Kortejga append qilish mumkin", False, "Kortej o'zgarmas."],
                                              ["a[-1] — ro'yxatning oxirgi elementi", True, ""], ["Lug'atda ikki bir xil kalit bo'lishi mumkin", False, "Kalitlar noyob; keyingisi oldingisini almashtiradi."]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="b = a — nusxa", right="b = a — bitta ro'yxatga ikkinchi nom; nusxa: a.copy() yoki a[:]", p="Shu sababli b ni o'zgartirsangiz, a ham o'zgaradi."),
            dict(t='sum', h="Xulosa", list=["list — o'zgaruvchan, tuple — o'zgarmas, set — noyob, dict — kalit:qiymat.", "append, insert, pop, remove, sort.", "b = a nusxa emas.", "d.get(k, 0) — xavfsiz o'qish."]),
        ])

    # ================= m4-5 =================
    c5 = "def f(a, b=2):\n    return a ** b\nprint(f(3) + f(2, 3))"; assert py(c5) == '17'
    c5b = "def g(x):\n    print(x * 2)\ny = g(5)\nprint(y)"; assert py(c5b) == '10\nNone'
    c5c = "def fact(n):\n    if n <= 1:\n        return 1\n    return n * fact(n - 1)\nprint(fact(5))"; assert py(c5c) == '120'
    c5d = "x = 10\ndef h():\n    x = 3\n    return x\nh()\nprint(x)"; assert py(c5d) == '10'
    L['m4-5'] = dict(
        title="Python: funksiyalar", min=12, exam='1 ta savol', sec=SEC, top='Python', spec=1,
        match=r"def |return|lambda|funksiya|global|rekurs|math\.",
        goal="def, return, standart parametr, lokal va global o'zgaruvchi, rekursiyani tushunish.",
        book=[f"{B9}, 56–63-darslar, 92–104-betlar"],
        slides=[
            dict(t='cover', icon='🧩', h="Funksiyalar", p="Funksiya — nomi bor mini-dastur. Bir marta yozasiz, ming marta chaqirasiz."),
            dict(t='text', h="Tuzilishi", big="def nom(parametrlar):\n    …\n    return natija", p="**return** qiymatni chaqirgan joyga qaytaradi va funksiyani tugatadi. return bo'lmasa, funksiya **None** qaytaradi."),
            dict(t='input', q="Dastur nima chiqaradi?", code=c5, ans=['17'], num=True, hint="b berilmasa, b = 2.", e="f(3) = 3² = 9; f(2, 3) = 2³ = 8; 9 + 8 = 17."),
            dict(t='quiz', q="Dastur nima chiqaradi?", code=c5b, o=['10 va None', '10 va 10', 'None', 'xato'], a=0, e="print ekranga 10 chiqaradi, lekin return yo'q — y = None."),
            dict(t='match', h="Tushuncha ↔ ma'no", pairs=[["parametr", "funksiya ta'rifidagi nom (a, b)"], ["argument", "chaqirishda beriladigan qiymat (3, 2)"],
                                                         ["lokal o'zgaruvchi", "faqat funksiya ichida yashaydi"], ["lambda", "bir qatorli nomsiz funksiya"]]),
            dict(t='input', q="Dastur nima chiqaradi?", code=c5d, ans=['10'], num=True, hint="Funksiya ichidagi x — boshqa (lokal) x.", e="Tashqi x o'zgarmaydi: 10. O'zgartirish uchun global x kerak edi."),
            dict(t='steps', h="Rekursiya: funksiya o'zini chaqiradi", code=c5c, steps=[{'p': "fact(5) = 5 · fact(4)"}, {'p': "fact(4) = 4 · fact(3)"}, {'p': "fact(3) = 3 · fact(2)"},
                                                                                     {'p': "fact(2) = 2 · fact(1), fact(1) = **1** (to'xtash sharti)"}, {'p': "Orqaga: 2 → 6 → 24 → **120**", 'ok': True}]),
            dict(t='tf', h="Rostmi?", items=[["math.sqrt(16) natijasi 4.0", True, "sqrt float qaytaradi."], ["round(2.5) = 3", False, "Python «bankcha» yaxlitlaydi: round(2.5) = 2, round(3.5) = 4."],
                                              ["Rekursiyada to'xtash sharti bo'lmasa, dastur cheksiz ishlaydi (RecursionError)", True, ""]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="print va return bir xil", right="print — ekranga chiqaradi; return — qiymatni qaytaradi", p="print(f(x)) da funksiya ichidagi print ham, qaytgan qiymat ham chiqadi."),
            dict(t='sum', h="Xulosa", list=["def nom(…): … return.", "return yo'q → None.", "Standart parametr: def f(a, b=2).", "Lokal x tashqi x ga ta'sir qilmaydi.", "Rekursiyaga to'xtash sharti shart."]),
        ])

    # ================= m4-6 JavaScript =================
    j1 = 'console.log("5" + 3, "5" - 3, 5 + 3)'; assert js(j1) == '53 2 8'
    j2 = 'console.log(5 == "5", 5 === "5")'; assert js(j2) == 'true false'
    j3 = 'let k = 0; let i = 20; while (i > 1) { i = Math.floor(i / 2); k++; } console.log(k);'; assert js(j3) == '4'
    j4 = 'let a = [3, 7, 1]; a.push(4); console.log(a.length, a[1]);'; assert js(j4) == '4 7'
    j5 = 'console.log(typeof null, typeof "x", typeof 5)'; assert js(j5) == 'object string number'
    j6 = 'console.log(0.1 + 0.2 === 0.3)'; assert js(j6) == 'false'
    L['m4-6'] = dict(
        title="JavaScript asoslari", min=12, exam='1 ta savol', sec=SEC, top='JavaScript', spec=1,
        match=r".", goal="JS dagi o'zgaruvchilar, tiplar, == va ===, satr+son, massiv va sikllar natijasini topish.",
        book=["10–11-sinf (P. Long, S. Lawrey), 19-bob «Veb uchun dasturlash», 313-bet"],
        slides=[
            dict(t='cover', icon='🟨', h="JavaScript", p="Brauzerning tili. Python'ga o'xshaydi, lekin bir nechta «hiyla»si bor — ular imtihonda so'raladi."),
            dict(t='match', h="Python ↔ JavaScript", pairs=[["print(x)", "console.log(x)"], ["x = 5", "let x = 5;"], ["len(a)", "a.length"], ["a.append(4)", "a.push(4)"], ["//", "Math.floor(a / b)"]]),
            dict(t='text', h="let, const, var", list=["**let** — o'zgaradigan qiymat", "**const** — o'zgarmas (qayta tayinlab bo'lmaydi)", "**var** — eski usul"], p="Bloklar { } bilan, qator oxirida ; qo'yiladi."),
            dict(t='input', q="Konsolga nima chiqadi?", code=j1, ans=['53 2 8'], hint="+ satr bilan — ulash; − satrni songa aylantiradi.", e='"5" + 3 = "53" (ulash), "5" − 3 = 2, 5 + 3 = 8.'),
            dict(t='quiz', q='console.log(5 == "5", 5 === "5")', o=['true false', 'true true', 'false false', 'false true'], a=0,
                 e="== tipni o'zgartirib solishtiradi; === tip va qiymat ikkalasi teng bo'lishini talab qiladi."),
            dict(t='input', q="Konsolga nima chiqadi?", code=j3, ans=['4'], num=True, hint="20 → 10 → 5 → 2 → 1.", e="4 marta bo'lish kerak."),
            dict(t='input', q="Konsolga nima chiqadi?", code=j4, ans=['4 7'], hint="push oxiriga qo'shadi, indeks 0 dan.", e="Uzunlik 4, a[1] = 7."),
            dict(t='tf', h="Rostmi?", items=[["typeof null natijasi 'object'", True, "Tilning tarixiy xususiyati."], ["0.1 + 0.2 === 0.3 → true", False, "Kasrlar ikkilikda aniq saqlanmaydi: 0.30000000000000004."],
                                              ["const bilan e'lon qilingan o'zgaruvchiga yangi qiymat berib bo'lmaydi", True, ""]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong='"5" + 3 = 8', right='"5" + 3 = "53"; "5" * 3 = 15', p="Faqat **+** satrni ulaydi. Boshqa amallar (−, *, /) satrni songa aylantiradi."),
            dict(t='sum', h="Xulosa", list=["console.log, let/const, a.length, a.push.", "=== — qat'iy tenglik (tavsiya etiladi).", '"5" + 3 = "53", "5" − 3 = 2.', "Math.floor, Math.max, Math.min, Math.round."]),
        ])

    # ================= m4-7 Scratch =================
    prog7 = [HAT, SET('x', N(2)), REP(4, [CHG('x', N(3))]), SAY(V('x'))]
    x = 2
    for _ in range(4): x += 3
    assert x == 14
    prog7b = [HAT, PD, REP(6, [MOVE(50), RT(60)])]
    L['m4-7'] = dict(
        title="Scratch", min=10, exam='1 ta savol', sec=SEC, top='Scratch / LOGO', spec=2,
        match=r"Scratch|sprayt|sahna|bayroq",
        goal="Scratch blok guruhlarini tanish va blokli dastur natijasini aniqlash.",
        book=["5-sinf (Kamaltdinova, Sayfurov, 2020), 27–33-darslar, 86–107-betlar", "6-sinf (Fayziyeva, Sayfurov va b., 2021), 1–4-darslar, 5–20-betlar"],
        slides=[
            dict(t='cover', icon='🐱', h="Scratch", p="Bloklarni LEGO kabi ulab dastur tuzamiz. Imtihonda blok rasmi beriladi — uni o'qishni o'rganamiz."),
            dict(t='match', h="Rang ↔ blok guruhi", pairs=[["sariq (when ⚑ clicked)", "Events — hodisalar"], ["to'q sariq (repeat, if)", "Control — boshqaruv"], ["ko'k (move, turn)", "Motion — harakat"],
                                                          ["binafsha (say)", "Looks — ko'rinish"], ["yashil (+, mod, =)", "Operators — amallar"], ["to'q sariq (set, change)", "Variables — o'zgaruvchilar"]],
                 e="Rasmdagi blok rangi uning vazifasini aytib turadi."),
            dict(t='text', h="Asosiy atamalar", list=["**Sprayt** — sahnada harakatlanuvchi obyekt (mushuk).", "**Sahna** — 480 × 360 maydon, markazi (0, 0).", "**Kostyum** — spraytning tashqi ko'rinishi.",
                                                     "**forever** — cheksiz takror, **repeat n** — n marta, **repeat until** — shart bajarilguncha."]),
            dict(t='input', q="Yashil bayroq bosilganda sprayt qanday son aytadi?", svg=scratch_svg(prog7), ans=['14'], num=True, hint="x = 2, keyin 4 marta 3 qo'shiladi.", e="2 + 4 · 3 = 14."),
            dict(t='quiz', q="Qalam qanday shakl chizadi?", svg=scratch_svg(prog7b), o=['Muntazam oltiburchak', 'Uchburchak', 'Kvadrat', 'Yulduz'], a=0, e="6 marta 60° burilish — jami 360°, muntazam oltiburchak."),
            dict(t='classify', h="Qaysi guruh?", opts=['Events', 'Control', 'Motion', 'Variables'],
                 items=[["when ⚑ clicked", 0], ["repeat 10", 1], ["move 10 steps", 2], ["change x by 1", 3], ["if … then", 1], ["turn ↻ 15 degrees", 2]]),
            dict(t='tf', h="Rostmi?", items=[["set x to 0 — x ga 0 ni yozadi", True, ""], ["change x by 2 — x ni 2 ga tenglaydi", False, "x ga 2 ni qo'shadi."], ["Sahna markazi (0, 0)", True, ""]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="set va change bir xil", right="set — qiymat beradi; change — qo'shadi", p="Oxirgi qiymatni topishda iz jadvalidan foydalaning."),
            dict(t='sum', h="Xulosa", list=["Rang = guruh: Events, Control, Motion, Looks, Operators, Variables.", "set — berish, change — qo'shish.", "Shakl: jami burilish 360° → yopiq ko'pburchak.", "Sahna 480 × 360, markazi (0, 0)."]),
        ])

    # ================= m4-8 MBBT va Access =================
    L['m4-8'] = dict(
        title="Ma'lumotlar bazasi va Access", min=11, exam='1 ta savol', sec=SEC, top="Ma'lumotlar bazasi (Access, SQL)", spec=2,
        match=r"Access|maydon|yozuv|kalit|forma|hisobot|obyekt|munosabat|bog.lanish|MBBT|relyatsion|ma.lumotlar bazasi",
        goal="Baza, jadval, maydon, yozuv, kalit tushunchalari va Access obyektlarini farqlash.",
        book=[f"{B11}, 1–8-darslar, 3–56-betlar", "10-sinf (Taylaqov, Ahmedov, 2017), 23–30-darslar, 48–70-betlar"],
        slides=[
            dict(t='cover', icon='🗄️', h="Ma'lumotlar bazasi", p="Maktab jurnali, bank, do'kon — hammasi baza. Access — bazani boshqarish tizimi (MBBT)."),
            dict(t='text', h="Jadval tuzilishi", p="**Maydon** — ustun (ism, sinf). **Yozuv** — satr (bitta o'quvchi). **Birlamchi kalit** — har yozuvni yagona aniqlaydigan maydon (id).",
                 svg=table_svg([list(OQ[0])] + [list(r) for r in OQ[1:4]])),
            dict(t='match', h="Tushuncha ↔ ma'no", pairs=[["Maydon", "jadval ustuni"], ["Yozuv", "jadval satri"], ["Birlamchi kalit", "takrorlanmaydigan identifikator"], ["MBBT", "bazani yaratish va boshqarish dasturi"]]),
            dict(t='match', h="Access obyektlari", pairs=[["Jadval", "ma'lumotni saqlaydi"], ["So'rov", "shart bo'yicha tanlaydi va hisoblaydi"], ["Forma", "kiritish uchun qulay oyna"],
                                                       ["Hisobot", "chop etishga tayyor hujjat"], ["Makros", "amallarni avtomatlashtiradi"]],
                 e="«Chop etish uchun chiroyli hujjat» — hisobot; «ma'lumot kiritish oynasi» — forma."),
            dict(t='text', h="Bog'lanish turlari", list=["**Birga-bir (1:1)** — fuqaro ↔ pasport", "**Birga-ko'p (1:∞)** — sinf ↔ o'quvchilar", "**Ko'pga-ko'p (∞:∞)** — o'quvchilar ↔ to'garaklar (oraliq jadval orqali)"],
                 p="Bazaning turlari: **relyatsion** (jadvallar), ierarxik (daraxt), tarmoqli. Access — relyatsion."),
            dict(t='classify', h="Bog'lanish turi?", opts=['1 : 1', '1 : ∞', '∞ : ∞'],
                 items=[["Mamlakat — poytaxt", 0], ["O'qituvchi — u o'tadigan darslar", 1], ["Talabalar — fanlar", 2], ["Mijoz — buyurtmalari", 1]]),
            dict(t='tf', h="Rostmi?", items=[["Birlamchi kalit maydonida takroriy qiymat bo'lishi mumkin", False, ""], ["Hisobot ma'lumotni o'zgartirish uchun ishlatiladi", False, "Hisobot — ko'rsatish va chop etish uchun."],
                                              ["Access fayli kengaytmasi .accdb", True, ""]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="Forma — chop etish uchun", right="Forma — kiritish/ko'rish oynasi; hisobot — chop etish", p="Ikkalasi ham chiroyli ko'rinadi, lekin vazifasi har xil."),
            dict(t='sum', h="Xulosa", list=["Maydon — ustun, yozuv — satr, kalit — yagona identifikator.", "Obyektlar: jadval, so'rov, forma, hisobot, makros, modul.", "Bog'lanish: 1:1, 1:∞, ∞:∞.", "Access — relyatsion MBBT, .accdb."]),
        ])

    # ================= m4-9 SQL =================
    r1 = sql("SELECT ism FROM oquvchi WHERE ball > 75 ORDER BY ball DESC"); assert r1 == 'Gulnora, Ali, Laylo'
    r2 = sql("SELECT COUNT(*) FROM oquvchi WHERE shahar = 'Toshkent'"); assert r2 == '3'
    r3 = sql("SELECT AVG(ball) FROM oquvchi WHERE sinf = 9"); assert r3 == '75.33333333333333'
    r4 = sql("SELECT COUNT(DISTINCT shahar) FROM oquvchi"); assert r4 == '3'
    r5 = sql("SELECT COUNT(*) FROM oquvchi WHERE ball BETWEEN 70 AND 90"); assert r5 == '3'
    r6 = sql("SELECT ism FROM oquvchi WHERE ism LIKE 'D%' OR sinf = 11"); assert r6 == 'Dilshod, Gulnora'
    r7 = sql("SELECT SUM(ball) FROM oquvchi WHERE sinf = 10"); assert r7 == '130'
    tbl = [list(OQ[0])] + [list(r) for r in OQ[1:]]
    L['m4-9'] = dict(
        title="SQL so'rovlari", min=13, exam='1 ta savol', sec=SEC, top="Ma'lumotlar bazasi (Access, SQL)", spec=1,
        match=r"SELECT|INSERT|UPDATE|DELETE|WHERE|SQL|ORDER BY|COUNT|so.rov natija",
        goal="SELECT … FROM … WHERE … ORDER BY so'rovi va COUNT, SUM, AVG, DISTINCT, BETWEEN, LIKE natijasini jadvaldan topish.",
        book=[f"{B11}, 7-dars «So'rovlar yordamida saralash», 44-bet", "10–11-sinf (P. Long, S. Lawrey), 9-bob, 149-bet"],
        slides=[
            dict(t='cover', icon='🔎', h="SQL: bazaga savol beramiz", p="SQL — jadvaldan kerakli ma'lumotni so'rash tili. Ingliz tilidagi gapga o'xshaydi."),
            dict(t='text', h="So'rov skeleti", big="SELECT ustunlar\nFROM jadval\nWHERE shart\nORDER BY ustun DESC", p="«*» — barcha ustunlar. ORDER BY … ASC — o'sish (standart), DESC — kamayish.", svg=table_svg(tbl)),
            dict(t='try', w='sql', name='oquvchi', table=tbl, h="Shartni tanlang", p="Har xil WHERE shartini tanlab, qaysi yozuvlar tanlanganini ko'ring.",
                 conds=[["ball > 75", 'ball', '>', 75], ["shahar = 'Toshkent'", 'shahar', '=', 'Toshkent'], ["sinf = 9", 'sinf', '=', 9], ["ball BETWEEN 70 AND 90", 'ball', 'between', [70, 90]], ["ism LIKE 'D%'", 'ism', 'like', 'D']]),
            dict(t='order', h="So'rov tartibi", p="SQL bandlarini to'g'ri tartibda bosing.", items=['SELECT ism', 'FROM oquvchi', 'WHERE ball > 75', 'ORDER BY ball DESC'], e=f"Natija: {r1}."),
            dict(t='input', q="SELECT COUNT(*) FROM oquvchi WHERE shahar = 'Toshkent';", svg=table_svg(tbl), ans=[r2], num=True, hint="Toshkentlik o'quvchilarni sanang.", e="Ali, Gulnora, Jasur — 3 ta."),
            dict(t='match', h="Funksiya ↔ vazifa", pairs=[["COUNT", "yozuvlar soni"], ["SUM", "yig'indi"], ["AVG", "o'rta qiymat"], ["MAX / MIN", "eng katta / kichik"], ["DISTINCT", "takrorlarni olib tashlash"]]),
            dict(t='quiz', q="SELECT SUM(ball) FROM oquvchi WHERE sinf = 10;", svg=table_svg(tbl), o=[r7, '72', '58', '208'], a=0, e="10-sinf: Barno 72 + Jasur 58 = 130."),
            dict(t='input', q="SELECT COUNT(DISTINCT shahar) FROM oquvchi;", ans=[r4], num=True, hint="Har xil shaharlarni sanang.", e="Toshkent, Samarqand, Buxoro — 3 ta.", lvl='qiyin'),
            dict(t='match', h="Ma'lumotni o'zgartirish", pairs=[["INSERT INTO", "yangi yozuv qo'shish"], ["UPDATE … SET", "mavjud yozuvni o'zgartirish"], ["DELETE FROM", "yozuvni o'chirish"], ["CREATE TABLE", "yangi jadval yaratish"]],
                 e="9-sinf ballini 5 ga oshirish: UPDATE oquvchi SET ball = ball + 5 WHERE sinf = 9;"),
            dict(t='tf', h="Rostmi?", items=[["BETWEEN 70 AND 90 — 70 va 90 ham kiradi", True, ""], ["LIKE 'D%' — D bilan boshlanadigan qiymatlar", True, "% — istalgan belgilar ketma-ketligi, _ — bitta belgi."],
                                              ["WHERE siz DELETE FROM oquvchi; faqat bitta yozuvni o'chiradi", False, "Barcha yozuvlarni o'chiradi!"]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="ORDER BY ball — kamayish tartibida", right="ORDER BY ball — o'sish (ASC); kamayish uchun DESC", p="Satr qiymatlari bitta qo'shtirnoqda: shahar = 'Toshkent'."),
            dict(t='sum', h="Xulosa", list=["SELECT … FROM … WHERE … ORDER BY.", "COUNT, SUM, AVG, MAX, MIN, DISTINCT.", "BETWEEN chegaralarni o'z ichiga oladi; LIKE 'A%'.", "INSERT, UPDATE … SET, DELETE (WHERE ni unutmang!)."]),
        ])
