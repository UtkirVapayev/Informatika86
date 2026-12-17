"""2-modul: Kompyuter tizimlari va ofis (m2-7 dan tashqari 8 dars). Matnlar yangidan yozilgan; hisoblar shu yerda tekshiriladi."""
import fnmatch, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../visual'))
from vis import svg, INK
from gen_misc import tree_svg, sa_svg, dev, para_svg, slide_svg
from gen_excel import table_svg, bar_svg

SEC = '2. Kompyuter tizimlari va ofis'
B5 = "5-sinf (Kamaltdinova, Sayfurov, 2020)"
B6 = "6-sinf (Fayziyeva, Sayfurov va b., 2021)"
B8 = "8-sinf (Boltayev, Azamatov, 2015)"
B10 = "10-sinf (Fayziyeva, Sayfurov va b., 2021)"


def devices_svg(kinds):
    b = ''; per = 3; rows = (len(kinds) + per - 1) // per
    for i, k in enumerate(kinds):
        x = 55 + (i % per) * 100; y = 40 + (i // per) * 95
        b += dev(k, x, y) + f'<text x="{x}" y="{y + 45}" font-size="14" fill="{INK}" text-anchor="middle">{i + 1}) {k}</text>'
    return svg(310, rows * 95 + 10, b)


def colnum(c):
    n = 0
    for ch in c:
        n = n * 26 + ord(ch) - 64
    return n


def colname(n):
    s = ''
    while n:
        n, m = divmod(n - 1, 26); s = chr(65 + m) + s
    return s


def shift(f, dr, dc):
    return re.sub(r'(\$?)([A-Z]+)(\$?)(\d+)', lambda m: m[1] + (m[2] if m[1] else colname(colnum(m[2]) + dc)) + m[3] + (m[4] if m[3] else str(int(m[4]) + dr)), f)


def cells(rng):
    a, b = rng.split(':'); ca, ra = re.match(r'([A-Z]+)(\d+)', a).groups(); cb, rb = re.match(r'([A-Z]+)(\d+)', b).groups()
    return (colnum(cb) - colnum(ca) + 1) * (int(rb) - int(ra) + 1)


def add(L):
    # ================= m2-1 =================
    L['m2-1'] = dict(
        title="Qurilmalar va arxitektura", min=12, exam='1–2 ta savol', sec=SEC, top="Apparat va dasturiy ta'minot, OT", spec=2,
        match=r"qurilma|protsessor|xotira|kesh|RAM|ROM|BIOS|registr|avlod|ona plata|shina|kiritish|chiqarish|Neyman|ALU|takt",
        goal="Kiritish, chiqarish va saqlash qurilmalarini, protsessor tarkibini va xotira turlarini farqlash.",
        book=[f"{B5}, 6–7-darslar, 25–32-betlar", f"{B10}, 1–4-darslar, 4–19-betlar"],
        slides=[
            dict(t='cover', icon='🖥️', h="Kompyuter ichida nima bor?", p="Kompyuter — ma'lumotni qabul qiladigan, qayta ishlaydigan, saqlaydigan va beradigan qurilma. To'rt vazifa — to'rt guruh qurilma."),
            dict(t='text', h="Qurilmalar guruhi", svg=devices_svg(['klaviatura', 'monitor', 'skaner', 'printer', 'mikrofon', 'karnay']),
                 list=["**Kiritish** — ma'lumot kompyuterga kiradi: klaviatura, sichqoncha, skaner, mikrofon, veb-kamera.", "**Chiqarish** — ma'lumot tashqariga chiqadi: monitor, printer, karnay, proyektor, naushnik.",
                       "**Saqlash** — HDD, SSD, fleshka, optik disk.", "**Ikki tomonlama** — sensorli ekran, modem, garnitura."]),
            dict(t='classify', h="Qaysi guruh?", opts=['Kiritish', 'Chiqarish', 'Saqlash'],
                 items=[["Skaner", 0], ["Proyektor", 1], ["SSD", 2], ["Veb-kamera", 0], ["Naushnik", 1], ["Fleshka", 2], ["Grafik planshet", 0], ["Plotter", 1]]),
            dict(t='text', h="Protsessor", list=["**ALU** (arifmetik-mantiqiy qurilma) — hisoblaydi.", "**Boshqaruv qurilmasi** — buyruqlarni o'qib, boshqa qismlarni boshqaradi.",
                                                 "**Registrlar** — protsessor ichidagi eng tez, eng kichik xotira.", "**Kesh** — tez-tez ishlatiladigan ma'lumot uchun tezkor bufer.", "**Takt chastotasi** — GGs da, sekundiga takt soni."]),
            dict(t='order', h="Tezlik bo'yicha", p="Xotiralarni **eng tezidan** eng sekiniga qarab bosing.", items=['Registrlar', 'Kesh', 'Operativ xotira (RAM)', 'SSD', 'HDD'],
                 e="Tez xotira qimmat va kichik, sekin xotira arzon va katta — shuning uchun «piramida» bo'ladi."),
            dict(t='match', h="RAM, ROM, BIOS", pairs=[["RAM", "tok o'chsa ma'lumot yo'qoladi"], ["ROM", "faqat o'qish uchun, tok o'chsa ham saqlanadi"], ["BIOS", "yoqilganda qurilmalarni tekshirib, OT ni yuklaydi"],
                                                     ["Ona plata", "barcha qismlarni ulaydigan asosiy plata"]]),
            dict(t='order', h="Kompyuter avlodlari", p="Element bazasi bo'yicha tartiblang.", items=['Elektron lampa', 'Tranzistor', 'Integral sxema', 'Katta integral sxema (mikroprotsessor)']),
            dict(t='tf', h="Rostmi?", items=[["Monitor — kiritish qurilmasi", False, "Chiqarish qurilmasi (sensorli ekran bundan mustasno)."], ["Fon Neyman tamoyiliga ko'ra dastur va ma'lumot bitta xotirada saqlanadi", True, ""],
                                              ["Kesh xotira RAM dan tezroq", True, ""], ["HDD defragmentatsiyasi fayl bo'laklarini ketma-ket joylab, o'qishni tezlashtiradi", True, "SSD uchun kerak emas."]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="ROM — operativ xotira", right="RAM — operativ (vaqtinchalik); ROM — doimiy (faqat o'qish)", p="Eslash: **R**AM — **R**azgovor (hozirgi ish), R**O**M — **O**'zgarmas."),
            dict(t='sum', h="Xulosa", list=["Kiritish, chiqarish, saqlash, ikki tomonlama qurilmalar.", "Protsessor: ALU + boshqaruv + registrlar; kesh — tez bufer.",
                                             "Tezlik: registr → kesh → RAM → SSD → HDD.", "RAM yo'qoladi, ROM saqlanadi; BIOS OT ni yuklaydi.", "Avlodlar: lampa → tranzistor → IS → KIS."]),
        ])

    # ================= m2-2 =================
    files = ['baho.xlsx', 'dars1.docx', 'dars12.docx', 'rasm.png', 'reja.doc', 'test.txt', 'taqdimot.pptx', 'audio.mp3']
    assert fnmatch.filter(files, '?a??.*') == ['baho.xlsx', 'rasm.png']
    assert fnmatch.filter(files, 'dars?.docx') == ['dars1.docx']
    assert fnmatch.filter(files, '*.doc*') == ['dars1.docx', 'dars12.docx', 'reja.doc']
    assert fnmatch.filter(files, 't*') == ['test.txt', 'taqdimot.pptx']
    tree = ('D:', [('Maktab', [('9-sinf', ['test.xlsx', ('Informatika', ['dars1.docx'])]), 'reja.docx']), ('Rasmlar', ['logo.png'])])
    L['m2-2'] = dict(
        title="OT, fayl yo'li, qidiruv shablonlari", min=12, exam='1 ta savol', sec=SEC, top="Apparat va dasturiy ta'minot, OT", spec=1,
        match=r"operatsion|fayl|papka|katalog|to.liq yo.l|shablon|kengaytma|«[^»]*[*?][^»]*»|Linux|drayver|utilita|tizimli dastur|amaliy dastur|dasturiy ta.minot",
        goal="OT vazifasini, dasturiy ta'minot turlarini, faylning to'liq yo'li va * / ? shablonlarini bilish.",
        book=[f"{B5}, 10–11-darslar, 39–46-betlar", f"{B8}, 10–18-darslar, 43–90-betlar", f"{B10}, 7-dars, 24-bet"],
        slides=[
            dict(t='cover', icon='🗂️', h="Operatsion tizim va fayllar", p="OT — kompyuterning «boshqaruvchisi». Fayllar esa uning «javonlari». Bugun ularda adashmaslikni o'rganamiz."),
            dict(t='classify', h="Dasturiy ta'minot turlari", opts=['Tizimli', 'Amaliy', 'Instrumental (dasturlash)'],
                 items=[["Windows, Linux, Android", 0], ["Drayver", 0], ["Antivirus, arxivator (utilita)", 0], ["Word, Excel", 1], ["Brauzer", 1], ["Python, kompilyator", 2]]),
            dict(t='text', h="Fayl va to'liq yo'l", p="Fayl nomi: **nom.kengaytma**. Kengaytma fayl turini bildiradi. **To'liq yo'l** — diskdan faylgacha bo'lgan barcha papkalar, Windows'da **\\** belgisi bilan ajratiladi.",
                 svg=tree_svg(tree), big="D:\\Maktab\\9-sinf\\Informatika\\dars1.docx"),
            dict(t='order', h="Yo'lni yig'ing", p="logo.png faylining to'liq yo'lini tartib bilan yig'ing (rasmga qarang).", items=['D:', 'Rasmlar', 'logo.png'], svg=tree_svg(tree)),
            dict(t='match', h="Kengaytma ↔ tur", pairs=[[".docx", "Word hujjati"], [".xlsx", "Excel jadvali"], [".pptx", "PowerPoint taqdimoti"], [".mp3", "audio"], [".exe", "bajariladigan dastur"], [".zip", "arxiv"]]),
            dict(t='try', w='mask', pat='?a??.*', files=files, ex=['*.doc*', 'dars?.docx', 't*', '*.?p*'], h="Shablon trenajyori", p="Shablon yozing yoki tayyorini bosing — mos fayllar yashil bo'ladi."),
            dict(t='key', h="Shablon qoidasi", big="* — istalgan sondagi belgi\n? — aynan bitta belgi",
                 p="«?a??.*»: nom aynan 4 belgi, 2-belgisi «a», kengaytma istalgan. **baho.xlsx** va **rasm.png** mos; **reja.doc** mos emas (2-harf «e»)."),
            dict(t='multi', q="«dars?.docx» shabloniga qaysi fayllar mos keladi?", o=['dars1.docx', 'dars12.docx', 'dars.docx', 'darsA.docx'], a=[0, 3],
                 e="? — aynan bitta belgi: dars1 va darsA mos. dars12 da ikki belgi, dars da hech narsa yo'q."),
            dict(t='tf', h="Rostmi?", items=[["Bitta papkada bir xil nom va kengaytmali ikkita fayl bo'lishi mumkin", False, "Bitta papkada nom takrorlanmaydi."],
                                              ["Shift + Delete faylni savatchaga tushirmay o'chiradi", True, ""], ["Drayver — qurilma bilan OT ni bog'laydigan dastur", True, ""]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="* — bitta belgi, ? — ko'p belgi", right="* — 0 tadan istalgancha; ? — aynan 1 ta", p="«*.*» — barcha fayllar; «???.txt» — nomi aynan 3 belgili matn fayllari."),
            dict(t='sum', h="Xulosa", list=["Dasturiy ta'minot: tizimli (OT, drayver, utilita), amaliy, instrumental.", "To'liq yo'l: disk\\papka\\…\\fayl.kengaytma.", "* — istalgancha belgi, ? — bitta belgi.", "Kengaytma — fayl turi."]),
        ])

    # ================= m2-3 Tezkor tugmalar =================
    L['m2-3'] = dict(
        title="Tezkor tugmalar", min=10, exam='1–2 ta savol', sec=SEC, spec=0.5,
        match=r"(Ctrl|Win|Alt|Shift)\s*\+|\bF\d{1,2}\b|tugma",
        goal="Windows, Word, Excel va PowerPoint'dagi eng ko'p so'raladigan tugmalar birikmalarini bilish.",
        book=[f"{B5}, 9-dars, 37-bet", f"{B8}, 15-dars, 68-bet"],
        slides=[
            dict(t='cover', icon='⌨️', h="Tezkor tugmalar", p="Imtihonda har yili bir-ikki savol. Yodlash shart emas — mantiqini tushunsangiz, o'zi esda qoladi."),
            dict(t='text', h="Mantiq: harf = so'z", list=["Ctrl + **S** — Save (saqlash), Ctrl + **P** — Print", "Ctrl + **C / X / V** — nusxa / kesish / qo'yish", "Ctrl + **Z** — bekor qilish, Ctrl + **Y** — qaytarish",
                                                      "Ctrl + **A** — All (hammasini belgilash), Ctrl + **F** — Find (qidirish)", "Win + **E** — Explorer, Win + **L** — Lock, Win + **D** — Desktop"]),
            dict(t='match', h="Windows", pairs=[["Win + E", "fayl boshqaruvchisi"], ["Win + D", "ish stolini ko'rsatish"], ["Win + L", "kompyuterni bloklash"], ["Alt + Tab", "oynalar orasida almashish"],
                                                ["Alt + F4", "faol oynani yopish"], ["Ctrl + Shift + Esc", "vazifalar dispetcheri"]]),
            dict(t='match', h="Windows: yana", pairs=[["F2", "qayta nomlash"], ["Shift + Delete", "savatchasiz o'chirish"], ["Win + Shift + S", "ekran qismini rasmga olish"], ["Win + V", "bufer tarixi"], ["Win + P", "proyektor rejimi"], ["Win + R", "«Bajarish» oynasi"]]),
            dict(t='match', h="Word", pairs=[["Ctrl + E", "markazga tekislash"], ["Ctrl + J", "kenglik bo'yicha tekislash"], ["Ctrl + Enter", "sahifa uzilishi"], ["Shift + Enter", "qator uzilishi (abzassiz)"],
                                             ["F7", "imlo tekshiruvi"], ["F12", "«Boshqacha saqlash»"]]),
            dict(t='tf', h="Word: rostmi?", items=[["Ctrl + = — pastki indeks (H₂O)", True, "Ctrl + Shift + = — yuqori indeks (x²)."], ["Ctrl + L — chap chet bo'yicha tekislash", True, ""],
                                                   ["Shift + F3 — harf registrini almashtiradi", True, ""], ["Ctrl + K — sahifa raqami", False, "Ctrl + K — gipermurojaat (havola)."]]),
            dict(t='match', h="Excel", pairs=[["F4", "$ — murojaatni qotirish"], ["Alt + =", "avtosumma"], ["Ctrl + ;", "joriy sana"], ["F2", "katakni tahrirlash"], ["Alt + Enter", "katak ichida yangi qator"], ["Ctrl + D", "yuqoridagini pastga to'ldirish"]]),
            dict(t='match', h="PowerPoint", pairs=[["F5", "namoyish 1-slayddan"], ["Shift + F5", "namoyish joriy slayddan"], ["Ctrl + M", "yangi slayd"], ["B (namoyishda)", "ekran qora bo'ladi"], ["Esc", "namoyishdan chiqish"]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="F2 hamma joyda «qayta nomlash»", right="Windows'da F2 — qayta nomlash; Excel'da F2 — katakni tahrirlash", p="Bitta tugma turli dasturda turlicha ishlaydi: F5 — PowerPoint'da namoyish, brauzerda yangilash."),
            dict(t='sum', h="Xulosa", list=["Ctrl + harf — inglizcha so'zning bosh harfi.", "Win + E / D / L / R / P / V.", "Word: Ctrl + E / J / L / R, Ctrl + Enter, F7, F12.", "Excel: F4, F2, Alt + =, Ctrl + ;.", "PowerPoint: F5, Shift + F5, Ctrl + M."]),
        ])

    # ================= m2-4 Word: formatlash va jadval =================
    L['m2-4'] = dict(
        title="Word: formatlash va jadval", min=11, exam='1 ta savol', sec=SEC, top='MS Word', spec=2,
        match=r"tekisla|abzas|xatboshi|shrift|interval|indeks|jadval|katak|ustun|qator|formatla|chegara|sahifa",
        goal="Belgi va abzas formatlash, tekislash turlari va Word jadvali amallarini bilish.",
        book=[f"{B5}, 13–17-darslar, 49–64-betlar"],
        slides=[
            dict(t='cover', icon='📝', h="Word: chiroyli hujjat", p="Formatlashning ikki darajasi bor: belgi (harf) va abzas. Bularni farqlasangiz, savollarning yarmi hal."),
            dict(t='classify', h="Belgi yoki abzas formati?", opts=['Belgi (shrift)', 'Abzas'],
                 items=[["Shrift o'lchami", 0], ["Qalin, kursiv, tagiga chizilgan", 0], ["Tekislash (markaz, chap…)", 1], ["Qatorlar oralig'i", 1], ["Yuqori/pastki indeks", 0], ["Birinchi qator chekinishi", 1], ["Matn rangi", 0]]),
            dict(t='text', h="Tekislash", svg=para_svg('center'), list=["**Chap** (Ctrl + L) — o'ng cheti notekis", "**Markaz** (Ctrl + E) — sarlavhalar uchun", "**O'ng** (Ctrl + R) — sana, imzo",
                                                                            "**Kenglik bo'yicha** (Ctrl + J) — ikki cheti ham tekis"], p="Rasmda — markaz bo'yicha tekislangan abzas."),
            dict(t='quiz', q="Rasmdagi abzas qanday tekislangan?", svg=para_svg('justify'), o=["Kenglik bo'yicha", 'Markaz bo\'yicha', 'Chap chet bo\'yicha', 'O\'ng chet bo\'yicha'], a=0, e="Ikki cheti ham tekis — kenglik bo'yicha (Ctrl + J)."),
            dict(t='text', h="Jadval", list=["**Qo'shish → Jadval** — qator va ustun soni beriladi.", "**Kataklarni birlashtirish** — bir nechta katak bitta bo'ladi; **bo'lish** — aksincha.",
                                             "Oxirgi katakda **Tab** — yangi qator qo'shiladi.", "Jadvalda ham **formula** bor: =SUM(ABOVE)."]),
            dict(t='input', q="Jadvalda 4 ta ustun va 6 ta qator bor. Birinchi qatordagi 4 ta katak birlashtirildi. Endi jadvalda nechta katak bor?", ans=['21'], num=True,
                 hint="Avval jami katakni toping, keyin birlashgandan so'ng nechtasi qoladi.", e="4 · 6 = 24; birinchi qatordagi 4 ta katak 1 ta bo'ldi: 24 − 4 + 1 = 21.", lvl='qiyin'),
            dict(t='tf', h="Rostmi?", items=[["Enter yangi abzas boshlaydi, Shift + Enter esa abzas ichida yangi qator", True, ""], ["Kursor abzas boshida bo'lsa, Backspace uni oldingi abzas bilan birlashtiradi", True, ""],
                                              ["Shrift o'lchami punktlarda (pt) o'lchanadi", True, ""], ["«Ikki chet bo'yicha» tekislash Ctrl + E", False, "Ctrl + J. Ctrl + E — markaz."]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="Qatorlar oralig'i — belgi formati", right="Qatorlar oralig'i, chekinish, tekislash — abzas formati", p="Bitta harfga qo'llab bo'lmaydigan narsa — abzas formati."),
            dict(t='sum', h="Xulosa", list=["Belgi: shrift, o'lcham, rang, qalin, indeks.", "Abzas: tekislash, oraliq, chekinish.", "Ctrl + L / E / R / J.", "Jadval: birlashtirish/bo'lish, Tab bilan yangi qator."]),
        ])

    # ================= m2-5 Word: SmartArt va obyektlar =================
    L['m2-5'] = dict(
        title="Word: SmartArt va obyektlar", min=10, exam='1 ta savol', sec=SEC, top='MS Word', spec=1,
        match=r"SmartArt|WordArt|obyekt|rasm joyla|matn bilan o.rash|kolontitul|snoska|izoh|mundarija|lenta|vkladka|bo.lim|Ko.rinish|Qo.shish|Maket|uslub",
        goal="SmartArt turlarini rasmdan tanish, lenta yorliqlari va Word obyektlarini (kolontitul, snoska, mundarija) bilish.",
        book=[f"{B5}, 18-dars, 65-bet", f"{B6}, 12-dars, 63-bet"],
        slides=[
            dict(t='cover', icon='🧱', h="Word: obyektlar", p="Hujjat faqat matn emas: sxema, rasm, kolontitul, mundarija… Qaysi biri qayerda turishini bilib olamiz."),
            dict(t='match', h="SmartArt turini tanlang", pairs=[["ketma-ket bosqichlar", "Jarayon (Process)"], ["takrorlanadigan sikl", "Sikl (Cycle)"], ["boshliq va bo'ysunuvchilar", "Ierarxiya"], ["umumiy va farqli qismlar", "Munosabat (Venn)"], ["darajalar, asos kengroq", "Piramida"]]),
            dict(t='quiz', q="Rasmdagi SmartArt qaysi turga kiradi?", svg=sa_svg('cycle'), o=['Sikl', 'Jarayon', 'Ierarxiya', 'Piramida'], a=0, e="Elementlar doira bo'ylab, oxirgisi birinchisiga qaytadi — sikl."),
            dict(t='quiz', q="Rasmdagi SmartArt qaysi turga kiradi?", svg=sa_svg('hier'), o=['Ierarxiya', 'Matritsa', 'Ro\'yxat', 'Sikl'], a=0, e="Yuqorida bitta, pastda bo'ysunuvchilar — ierarxiya (tashkiliy tuzilma)."),
            dict(t='match', h="Lenta yorlig'i ↔ amal", pairs=[["Bosh (Home)", "shrift, abzas, uslublar"], ["Qo'shish (Insert)", "jadval, rasm, SmartArt, kolontitul"], ["Maket (Layout)", "hoshiya, sahifa yo'nalishi, ustunlar"],
                                                            ["Havolalar (References)", "mundarija, snoska"], ["Taqriz (Review)", "imlo, izohlar, o'zgarishlarni kuzatish"]]),
            dict(t='match', h="Obyekt ↔ ma'no", pairs=[["Kolontitul", "har sahifa tepasi/pasti takrorlanadigan matn"], ["Snoska", "sahifa ostidagi izoh"], ["Mundarija", "sarlavha uslublaridan avtomatik yig'iladi"], ["WordArt", "bezakli yozuv"]]),
            dict(t='tf', h="Rostmi?", items=[["Avtomatik mundarija uchun sarlavhalarga «Sarlavha 1, 2» uslubi berilishi kerak", True, ""], ["Sahifa yo'nalishini (kitob/albom) «Maket» yorlig'ida o'zgartiramiz", True, ""],
                                              ["Kolontitul faqat birinchi sahifada chiqadi", False, "Har sahifada takrorlanadi (sozlab o'zgartirish mumkin)."]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="Mundarija — «Qo'shish» yorlig'ida", right="Mundarija va snoska — «Havolalar» (Ссылки) yorlig'ida", p="«Qo'shish» — obyektlar (rasm, jadval, shakl); «Havolalar» — hujjat ichidagi bog'lanishlar."),
            dict(t='sum', h="Xulosa", list=["SmartArt: ro'yxat, jarayon, sikl, ierarxiya, munosabat, matritsa, piramida.", "Qo'shish — obyektlar; Maket — sahifa; Havolalar — mundarija, snoska.",
                                             "Kolontitul har sahifada takrorlanadi.", "Mundarija sarlavha uslublaridan quriladi."]),
        ])

    # ================= m2-6 Excel: manzillar va formulalar =================
    assert shift('=A1*$B$1', 2, 1) == '=B3*$B$1' and shift('=A$1+$A2', 3, 2) == '=C$1+$A5' and shift('=$C3*D$2', 1, 1) == '=$C4*E$2'
    assert cells('B2:D5') == 12 and cells('A1:A10') == 10 and cells('C3:F4') == 8
    ex6 = [['', 'A', 'B', 'C'], [1, 'Narx', 'Soni', 'Summa'], [2, 1200, 3, '=A2*B2'], [3, 800, 5, ''], [4, 'QQS', 0.12, '']]
    L['m2-6'] = dict(
        title="Excel: manzillar va formulalar", min=13, exam='1–2 ta savol', sec=SEC, top='MS Excel', spec=2,
        match=r"\$|nusxa|murojaat|diapazon|manzil|#|operator|&",
        goal="Katak manzili, diapazondagi kataklar soni, nisbiy va absolyut murojaat, formula xatolarini bilish.",
        book=[f"{B10}, 10–12-darslar, 35–45-betlar", f"{B8}, 19-dars, 88-bet"],
        slides=[
            dict(t='cover', icon='📊', h="Excel: manzil va formula", p="Har katakning manzili bor: ustun harfi + qator raqami. Formulaning sehri — nusxa olganda manzillar o'zi siljiydi."),
            dict(t='text', h="Manzil va diapazon", list=["**B3** — B ustun, 3-qator.", "**B2:D5** — to'rtburchak diapazon: 3 ustun × 4 qator = 12 katak.", "**A1;C3** (yoki A1,C3) — alohida kataklar.",
                                                       "Formula **=** bilan boshlanadi: =A2*B2."]),
            dict(t='input', q="C3:F4 diapazonida nechta katak bor?", ans=['8'], num=True, hint="Ustunlar: C, D, E, F. Qatorlar: 3, 4.", e="4 ustun × 2 qator = 8."),
            dict(t='try', w='ref', src='C2', forms=['=A2*B2', '=A2*$B$2', '=$A2*B$2', '=A$2+$B2'], h="$ ni o'ynang", p="Formulani tanlang va uni necha qator pastga, necha ustun o'ngga nusxalashni belgilang."),
            dict(t='key', h="$ qoidasi", big="$ — oldidagi narsani qotiradi\n$A$1 — hammasi qotgan\nA$1 — qator qotgan\n$A1 — ustun qotgan", p="F4 tugmasi shu to'rt holat orasida almashtiradi."),
            dict(t='input', q="C2 katakdagi =A$1+$A2 formulasi E5 katakka nusxalandi. E5 da qanday formula bo'ladi?", ans=['=C$1+$A5', 'C$1+$A5'], ph='=…',
                 hint="2 ustun o'ngga, 3 qator pastga. $ bor joy o'zgarmaydi.", e="A → C (ustun siljiydi), $1 qoladi; $A qoladi, 2 → 5."),
            dict(t='match', h="Xato ↔ sabab", pairs=[["#ДЕЛ/0! (#DIV/0!)", "nolga bo'lish"], ["#ИМЯ? (#NAME?)", "funksiya nomi noto'g'ri"], ["#ЗНАЧ! (#VALUE!)", "matn bilan arifmetika"], ["#ССЫЛКА! (#REF!)", "o'chirilgan katakka murojaat"], ["#####", "ustun tor, son sig'madi"]]),
            dict(t='text', h="Amallar", list=["Arifmetik: + − * / ^ (daraja)", "Solishtirish: = < > <= >= <>", "Matn ulash: **&** — =\"Salom, \"&A1", "Foiz: =A1*12% yoki =A1*0.12"]),
            dict(t='quiz', q="C2 dagi =A2*B2 formulasi C3 ga nusxalandi. C3 da natija nechaga teng?", svg=table_svg(ex6[1:]), o=['4000', '3600', '960', '0'], a=0, e="C3 = A3 * B3 = 800 · 5 = 4000."),
            dict(t='tf', h="Rostmi?", items=[["=2^3 natijasi 8", True, ""], ["Formula nusxalanganda $A$1 o'zgaradi", False, "To'liq qotirilgan murojaat o'zgarmaydi."], ["<> — «teng emas» belgisi", True, ""],
                                              ["=\"5\"&\"3\" natijasi 8", False, "& — matnni ulaydi: 53."]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="A$1 — ustun qotirilgan", right="$ qaysi qism oldida tursa, o'shani qotiradi: A$1 — qator 1 qotgan", p="Pastga nusxalaganda faqat qator, o'ngga nusxalaganda faqat ustun o'zgaradi."),
            dict(t='sum', h="Xulosa", list=["Manzil = ustun + qator; diapazon = ustunlar × qatorlar.", "Nisbiy A1 siljiydi; $A$1 qotgan; A$1 va $A1 aralash; F4.", "Xatolar: #DIV/0!, #NAME?, #VALUE!, #REF!, ####.", "& — matn ulash, ^ — daraja, <> — teng emas."]),
        ])

    # ================= m2-8 Excel: diagramma, filtr, saralash =================
    st = [['Ism', 'Sinf', 'Ball'], ['Ali', 9, 85], ['Barno', 10, 72], ['Dilshod', 9, 64], ['Gulnora', 11, 93], ['Jasur', 10, 58], ['Laylo', 9, 77]]
    assert sum(1 for r in st[1:] if r[1] == 9 and r[2] > 70) == 2
    srt = sorted(st[1:], key=lambda r: -r[2]); assert srt[2][0] == 'Laylo'
    L['m2-8'] = dict(
        title="Excel: diagramma, filtr, saralash", min=11, exam='1 ta savol', sec=SEC, top='MS Excel', spec=1,
        match=r"diagramma|gistogramma|grafik|doiraviy|filtr|saralash|shartli format|сорт|фильтр",
        goal="Vazifaga mos diagramma turini tanlash, saralash va filtr natijasini topish.",
        book=[f"{B10}, 15–17-darslar, 53–60-betlar"],
        slides=[
            dict(t='cover', icon='📈', h="Diagramma, filtr, saralash", p="Raqamlar jadvalda jim turadi. Diagramma ularni gapirtiradi, filtr va saralash esa kerakli joyini topib beradi."),
            dict(t='match', h="Vazifa ↔ diagramma", pairs=[["kategoriyalarni solishtirish", "Gistogramma (ustunli)"], ["vaqt bo'yicha o'zgarish", "Grafik (chiziqli)"], ["butunning ulushlari (100%)", "Doiraviy"], ["ikki son orasidagi bog'liqlik", "Nuqtali (X-Y)"]],
                 e="Doiraviy diagramma faqat bitta qator ma'lumot va ulushlar uchun."),
            dict(t='quiz', q="Rasmdagi diagramma qaysi turga kiradi va nimani yaxshi ko'rsatadi?", svg=bar_svg(['Yan', 'Fev', 'Mar', 'Apr', 'May'], [12, 18, 15, 22, 27], kind='line', small=False),
                 o=["Grafik — vaqt bo'yicha o'zgarishni", "Doiraviy — ulushlarni", "Gistogramma — ulushlarni", "Nuqtali — ulushlarni"], a=0, e="Oylar bo'yicha chiziq — vaqt bo'yicha o'zgarish."),
            dict(t='text', h="Saralash va filtr", list=["**Saralash** — qatorlarni tartiblaydi: A → Z, kichikdan kattaga yoki aksincha. Qatorlar soni o'zgarmaydi.",
                                                        "**Filtr** — shartga mos qatorlarni **ko'rsatadi**, qolganini yashiradi (o'chirmaydi).", "**Shartli formatlash** — shartga mos kataklarni rang bilan ajratadi."],
                 svg=table_svg(st)),
            dict(t='input', q="Jadvalda filtr qo'yildi: Sinf = 9 va Ball > 70. Nechta qator ko'rinib qoladi?", svg=table_svg(st), ans=['2'], num=True, hint="Avval 9-sinflarni, keyin ulardan 70 dan kattalarini tanlang.", e="Ali (85), Laylo (77) — 2 ta. Dilshod 64 — tushib qoladi."),
            dict(t='input', q="Jadval «Ball» bo'yicha kamayish tartibida saralandi. 3-o'rinda kim turadi?", svg=table_svg(st), ans=['Laylo'], hint="93, 85, … keyingisi?", e="93 Gulnora, 85 Ali, 77 Laylo."),
            dict(t='classify', h="Qaysi amal kerak?", opts=['Saralash', 'Filtr', 'Shartli formatlash'],
                 items=[["Ro'yxatni familiya bo'yicha alifbo tartibida joylash", 0], ["Faqat 10-sinf o'quvchilarini ko'rsatish", 1], ["60 dan past ballarni qizil qilish", 2], ["Eng yuqori balldan boshlab joylash", 0]]),
            dict(t='tf', h="Rostmi?", items=[["Filtr shartga mos kelmagan qatorlarni o'chiradi", False, "Faqat yashiradi; filtr olinsa qaytadi."], ["F11 tanlangan ma'lumotdan alohida varaqda diagramma yaratadi", True, ""],
                                              ["Doiraviy diagramma vaqt bo'yicha o'zgarishni yaxshi ko'rsatadi", False, "Buning uchun grafik."]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="Faqat bitta ustunni saralash", right="Butun jadvalni (barcha ustunlarni) birga saralash", p="Faqat bitta ustun saralansa, ismlar va ballar aralashib ketadi."),
            dict(t='sum', h="Xulosa", list=["Gistogramma — solishtirish, grafik — vaqt, doiraviy — ulush, nuqtali — bog'liqlik.", "Saralash tartiblaydi, filtr yashiradi, shartli format bo'yaydi.", "Saralashda butun jadvalni belgilang."]),
        ])

    # ================= m2-9 PowerPoint =================
    L['m2-9'] = dict(
        title="PowerPoint", min=10, exam='1 ta savol', sec=SEC, top='MS PowerPoint', spec=1,
        match=r".", goal="Slayd maketlari, namuna (Slide Master), o'tish va animatsiya farqi hamda namoyish tugmalarini bilish.",
        book=[f"{B6}, 27–32-darslar, 129–155-betlar"],
        slides=[
            dict(t='cover', icon='🎞️', h="PowerPoint", p="Taqdimot — slaydlar ketma-ketligi. Bugun maket, namuna, effektlar va namoyish."),
            dict(t='quiz', q="Rasmdagi slayd qaysi maketda (Layout)?", svg=slide_svg('title'), o=['Titul slayd (Title Slide)', 'Sarlavha va obyekt', 'Bo\'sh slayd', 'Ikki obyekt'], a=0, e="Markazda katta sarlavha va ostida kichik sarlavha — titul slayd."),
            dict(t='quiz', q="Rasmdagi slayd qaysi maketda?", svg=slide_svg('tc'), o=['Sarlavha va obyekt (Title and Content)', 'Titul slayd', 'Faqat sarlavha', 'Bo\'sh slayd'], a=0, e="Tepada sarlavha, ostida katta obyekt joyi."),
            dict(t='match', h="Tushuncha ↔ ma'no", pairs=[["O'tish (Transition)", "slayddan slaydga o'tish effekti"], ["Animatsiya", "slayd ichidagi obyekt effekti"], ["Slaydlar namunasi (Slide Master)", "barcha slaydlar uchun umumiy dizayn"],
                                                         ["Maket (Layout)", "slayddagi joylar tuzilishi"], ["Mavzu (Theme)", "rang, shrift va fon to'plami"]]),
            dict(t='order', h="Ko'rinish rejimlari", p="Slaydlarni ko'rish rejimlarini lentadagi odatiy tartibda bosing.", items=['Oddiy (Normal)', 'Slaydlar saralovchisi', 'Izohlar sahifasi', 'O\'qish rejimi']),
            dict(t='classify', h="O'tish yoki animatsiya?", opts=["O'tish", 'Animatsiya'],
                 items=[["Keyingi slayd «parda» bo'lib ochiladi", 0], ["Sarlavha chapdan uchib kiradi", 1], ["Ro'yxat bandlari bittadan paydo bo'ladi", 1], ["Slayd almashganda «aylanish» effekti", 0]]),
            dict(t='tf', h="Rostmi?", items=[["Barcha slaydlarga bitta logotip qo'yish uchun Slide Master ishlatiladi", True, ""], ["Shift + F5 — namoyishni birinchi slayddan boshlaydi", False, "Joriy slayddan. F5 — birinchidan."],
                                              [".ppsx fayli ochilganda darhol namoyish boshlanadi", True, ""], ["Namoyishda W tugmasi ekranni oq qiladi", True, "B — qora, W — oq."]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="Animatsiya — slaydlar almashinuvi", right="O'tish (Transition) — slaydlar orasida; Animatsiya — slayd ichidagi obyektda", p="Lentada ham ular alohida yorliqlarda turadi."),
            dict(t='sum', h="Xulosa", list=["Maket — joylar tuzilishi; Slide Master — umumiy dizayn.", "O'tish — slaydlar orasida, animatsiya — obyektda.", "F5 — boshidan, Shift + F5 — joriy slayddan, B/W — qora/oq ekran.", ".pptx — tahrir, .ppsx — namoyish."]),
        ])
