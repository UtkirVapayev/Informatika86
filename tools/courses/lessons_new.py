"""Audit natijasida qo'shilgan 4 dars: m3-9, m3-10, m5-6, m9-8. Barcha hisoblar shu yerda tekshiriladi."""
import contextlib, io, itertools, math, subprocess

S3 = '3. Mantiq va algoritmlar'
S5 = '5. Grafika va veb'
S10 = '10. Pedagogik mahorat'
B9 = "9-sinf (Fayziyeva, Sayfurov, Xaytullayeva, 2020)"
MAV = "R.A. Mavlonova va b., «Umumiy pedagogika»"


def py(code):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        exec(code, {})
    return out.getvalue().rstrip('\n')


def js(code):
    return subprocess.run(['node', '-e', code], capture_output=True, text=True, check=True).stdout.rstrip('\n')


def add(L):
    # ================= m3-9 Standart algoritmlar va murakkablik =================
    a = [5, 2, 9, 1]
    for j in range(len(a) - 1):
        if a[j] > a[j + 1]:
            a[j], a[j + 1] = a[j + 1], a[j]
    assert a == [2, 5, 1, 9]
    assert math.ceil(math.log2(1000 + 1)) == 10
    c_rev = "n = 1230\nr = 0\nwhile n > 0:\n    r = r * 10 + n % 10\n    n //= 10\nprint(r)"; assert py(c_rev) == '321'
    c_gcd = "a, b = 48, 18\nwhile b:\n    a, b = b, a % b\nprint(a)"; assert py(c_gcd) == '6'
    c_fib = "a, b = 0, 1\nfor _ in range(10):\n    a, b = b, a + b\nprint(a)"; assert py(c_fib) == '55'
    c_bin = "a = [1, 3, 5, 7, 9, 11]\nx = 7\nl, r = 0, len(a) - 1\nk = 0\nwhile l <= r:\n    m = (l + r) // 2\n    k += 1\n    if a[m] == x:\n        break\n    if a[m] < x:\n        l = m + 1\n    else:\n        r = m - 1\nprint(m, k)"
    assert py(c_bin) == '3 3'
    c_max = "a = [4, 9, 2, 9, 7]\nmx = a[0]\nk = 0\nfor x in a[1:]:\n    if x > mx:\n        mx = x\n        k += 1\nprint(k)"; assert py(c_max) == '1'
    assert sum(1 for _ in range(4) for _ in range(5)) == 20
    L['m3-9'] = dict(
        title="Standart algoritmlar va murakkablik", min=14, exam='1–2 ta savol', sec=S3, top='Algoritmlar', spec=1.5,
        match=r"Python\. Dastur natijasini|a, b = b|range\(len|saralash|pufakcha|bubble|binar qidiruv|ikkilik qidiruv|murakkablik|O\(n|tub|EKUB|Fibonachchi|raqamlari yig.indisi|teskari|swap|almashtir|ichma-ich|maksimum|max :?=|sintaktik|mantiqiy xato|rekursiya va iteratsiya|bosqichlarini|algoritm bo.la olmaydi|toki|postshart|parametrli|to.liqmas|n % 10|n //= 10|a % b",
        goal="Ko'p so'raladigan standart algoritmlar (raqamlar, EKUB, Fibonachchi, maksimum, saralash, binar qidiruv) va ularning murakkabligini bilish.",
        book=[f"{B9}, 15–24-darslar, 30–46-betlar", "10–11-sinf (P. Long, S. Lawrey), algoritmlar bo'limi"],
        slides=[
            dict(t='cover', icon='⚙️', h="Standart algoritmlar", p="Imtihondagi «dastur natijasini toping» savollarining aksariyati 7–8 ta tayyor «qolip» algoritmdan tuzilgan. Qolipni tanisangiz — yarim yo'l bosilgan."),
            dict(t='match', h="Qolip ↔ belgisi", pairs=[["n % 10 va n // 10", "raqamlar bilan ishlash (yig'indi, teskari son)"], ["a, b = b, a % b", "EKUB (Evklid algoritmi)"], ["a, b = b, a + b", "Fibonachchi sonlari"],
                                                        ["if x > mx: mx = x", "maksimumni topish"], ["(l + r) // 2", "binar qidiruv"], ["qo'shni elementlarni almashtirish", "pufakcha saralash"]],
                 e="Kodni ko'rishingiz bilan qolipni taniysiz — keyin faqat iz jadvali qoladi."),
            dict(t='input', q="Dastur nima chiqaradi?", code=c_rev, ans=['321'], num=True, hint="Har qadamda oxirgi raqam r ning oxiriga qo'shiladi.", e="1230 → r: 0, 3, 32, 321. Oxirdagi 0 «yo'qoladi» — 0321 = 321."),
            dict(t='input', q="Dastur nima chiqaradi?", code=c_gcd, ans=['6'], num=True, hint="(48, 18) → (18, 12) → …", e="(48,18) → (18,12) → (12,6) → (6,0). EKUB = 6."),
            dict(t='quiz', q="Dastur nima chiqaradi?", code=c_fib, o=['55', '34', '89', '10'], a=0, e="0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55 — 10 qadamdan keyin a = 55."),
            dict(t='steps', h="Pufakcha saralash: bitta o'tish", p="[5, 2, 9, 1] — qo'shni juftlarni solishtirib, kattasini o'ngga suramiz.", steps=[
                {'p': "5 > 2 → almashtiramiz: [2, 5, 9, 1]"}, {'p': "5 < 9 → joyida: [2, 5, 9, 1]"}, {'p': "9 > 1 → almashtiramiz: [2, 5, 1, 9]"},
                {'p': "Birinchi o'tishdan keyin eng katta element (9) oxiriga «suzib chiqdi»: **[2, 5, 1, 9]**", 'ok': True}]),
            dict(t='text', h="Binar qidiruv", p="Faqat **saralangan** massivda ishlaydi. Har qadamda o'rtadagi element bilan solishtirib, qidiruv sohasini **ikki marta** qisqartiradi. 1000 ta elementda eng ko'pi bilan **10** ta qadam (2¹⁰ = 1024)."),
            dict(t='input', q="Binar qidiruv: dastur nima chiqaradi? (ikki son, probel bilan)", code=c_bin, ans=['3 3'], hint="1-qadam: m = 2, a[2] = 5 < 7.", e="1) m = 2: 5 < 7 → l = 3; 2) m = 4: 9 > 7 → r = 3; 3) m = 3: a[3] = 7 — topildi. Natija: 3 3.", lvl='qiyin'),
            dict(t='match', h="Murakkablik", pairs=[["O(1)", "ma'lumot hajmiga bog'liq emas"], ["O(log n)", "binar qidiruv"], ["O(n)", "chiziqli qidiruv, maksimum"], ["O(n²)", "pufakcha saralash, ichma-ich sikl"]],
                 e="O(n) da ma'lumot 10 marta ko'paysa, vaqt ham 10 marta; O(n²) da — 100 marta."),
            dict(t='input', q="Massiv [4, 9, 2, 9, 7]. Dastur nima chiqaradi?", code=c_max, ans=['1'], num=True, hint="mx faqat qat'iy kattaroq son kelganda yangilanadi.", e="4 → 9 (1 marta). Ikkinchi 9 «katta emas», teng — yangilanmaydi.", lvl='qiyin'),
            dict(t='classify', h="Sikl turini tanlang", opts=['Parametrli (for)', 'Sharti oldin (toki)', 'Sharti keyin (postshart)'],
                 items=[["30 o'quvchi bahosini kiritish — son ma'lum", 0], ["Parol to'g'ri kiritilguncha so'rash — kamida 1 marta so'raladi", 2], ["n > 0 ekan, raqamlarni ajratish — 0 marta ham bo'lishi mumkin", 1]]),
            dict(t='tf', h="Rostmi?", items=[["Tashqi sikl 4, ichki sikl 5 marta bo'lsa, ichki tana jami 20 marta bajariladi", True, "4 × 5 = 20."],
                                              ["n ning tubligini tekshirish uchun bo'luvchilarni √n gacha tekshirish yetarli", True, ""], ["Binar qidiruv saralanmagan massivda ham ishlaydi", False, "Faqat saralangan massivda."],
                                              ["10 elementli massivni teskari aylantirish uchun 5 ta almashtirish kerak", True, "Juftlar: 1↔10, 2↔9, …, 5↔6."]]),
            dict(t='match', h="Xato turlari", pairs=[["Sintaktik xato", "dastur umuman ishga tushmaydi (qavs yopilmagan)"], ["Mantiqiy xato", "dastur ishlaydi, natija noto'g'ri"], ["Bajarilish xatosi", "ishlash paytida to'xtaydi (0 ga bo'lish)"]]),
            dict(t='order', h="Masalani kompyuterda yechish bosqichlari", items=["Masalaning qo'yilishi", "Matematik model", "Algoritm tuzish", "Dastur yozish", "Sinash va xatolarni tuzatish", "Natijani tahlil qilish"]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="if x >= mx — maksimum soni o'zgarmaydi", right="> va >= farqi: teng elementlarda yangilanishlar soni o'zgaradi", p="«Necha marta yangilandi?» savollarida shartdagi belgiga diqqat qiling."),
            dict(t='sum', h="Xulosa", list=["Raqamlar: n % 10, n // 10. EKUB: a, b = b, a % b. Fibonachchi: a, b = b, a + b.", "Pufakcha: bir o'tishda eng katta oxirga boradi; O(n²).",
                                             "Binar qidiruv: faqat saralanganda; O(log n); 1000 → 10 qadam.", "Ichma-ich sikl: takrorlar ko'paytiriladi."]),
        ])
    tr = []
    l, r = 0, 5
    while l <= r:
        m = (l + r) // 2; tr.append(m)
        if [1, 3, 5, 7, 9, 11][m] == 7: break
        if [1, 3, 5, 7, 9, 11][m] < 7: l = m + 1
        else: r = m - 1
    assert tr == [2, 4, 3]

    # ================= m3-10 Kombinatorika =================
    assert math.factorial(3) == 6 and math.comb(5, 2) == 10 and math.perm(5, 3) == 60
    assert len([n for n in itertools.product('012', repeat=3) if n[0] != '0']) == 18
    assert len(list(itertools.product('123', repeat=2))) == 9
    assert sum(3 ** k for k in range(1, 5)) == 120
    assert sum(1 for n in range(1, 51) if n % 15 == 0) == 3
    assert 2 ** 5 == 32 and len(list(itertools.product('01', repeat=5))) == 32
    L['m3-10'] = dict(
        title="Kombinatorika", min=11, exam='1 ta savol', sec=S3, secs=[S3, '1. Axborot va raqamli savodxonlik'], top=['Algoritmlar', "Axborot, kodlash, o'lchov birliklari"], spec=1,
        match=r"necha xil|nechta usul|nechta (turli|ikki xonali|uch xonali)|tartibda qo.yish|tanlash|raqamlaridan|raqamlari .* bo.lgan|takrorlan(ishi|maydigan)|kod yozish|bo.linadiganlari nechta",
        goal="Ko'paytirish qoidasi, o'rin almashtirish, o'rinlashtirish va guruhlashni farqlab, sanash masalalarini yechish.",
        book=["7-sinf (Boltayev, Mahkamov, 2017), kodlash va axborot miqdori darslari", "Bank savollaridagi sanash masalalari"],
        slides=[
            dict(t='cover', icon='🎲', h="Nechta usulda?", p="Parol, kod, navbatchilar jadvali — hammasi sanash masalasi. Bitta qoida va uchta formula yetadi."),
            dict(t='key', h="Ko'paytirish qoidasi", big="1-tanlov: a usul\n2-tanlov: b usul\n→ jami a × b", p="Har bir xona (o'rin) uchun nechta variant borligini yozib, ko'paytiring."),
            dict(t='steps', h="Namuna: uch xonali sonlar", p="0, 1, 2 raqamlaridan (takrorlanishi mumkin) nechta uch xonali son tuzish mumkin?", steps=[
                {'p': "1-xona (yuzlar): 0 bo'la olmaydi → **2** variant (1, 2)"}, {'p': "2-xona: **3** variant"}, {'p': "3-xona: **3** variant"}, {'p': "Jami: 2 × 3 × 3 = **18**", 'ok': True}]),
            dict(t='input', q="1, 2, 3 raqamlaridan (takrorlanishi mumkin) nechta ikki xonali son tuzish mumkin?", ans=['9'], num=True, hint="Har xonaga 3 variant.", e="3 × 3 = 9."),
            dict(t='match', h="Formula ↔ vaziyat", pairs=[["n! (o'rin almashtirish)", "hamma elementni tartiblash"], ["n·(n−1)·…(k ta) (o'rinlashtirish)", "k tasini tanlash, tartib muhim"], ["C(n, k) (guruhlash)", "k tasini tanlash, tartib muhim emas"], ["nᵏ", "takrorlanish mumkin, k ta o'rin"]]),
            dict(t='classify', h="Tartib muhimmi?", opts=["Ha — o'rinlashtirish", "Yo'q — guruhlash"],
                 items=[["5 o'quvchidan 2 tasini navbatchilikka tanlash", 1], ["5 kishidan sardor va o'rinbosar tanlash", 0], ["1–5 raqamlaridan takrorsiz uch xonali son", 0], ["Sinfdan 3 kishilik jamoa tuzish", 1]]),
            dict(t='input', q="1, 2, 3, 4, 5 raqamlaridan raqamlari takrorlanmaydigan nechta uch xonali son tuzish mumkin?", ans=['60'], num=True, hint="5 × 4 × 3.", e="Tartib muhim, takror yo'q: 5 · 4 · 3 = 60."),
            dict(t='quiz', q="5 ta o'quvchidan 2 tasini navbatchilikka tanlash nechta usulda mumkin (tartib ahamiyatsiz)?", o=['10', '20', '25', '7'], a=0, e="C(5, 2) = 5·4 / 2 = 10. 20 — tartib muhim bo'lgandagi javob."),
            dict(t='input', q="Uchta belgi (·, −, ×) yordamida uzunligi 1 dan 4 gacha bo'lgan nechta turli kod yozish mumkin?", ans=['120'], num=True, lvl='qiyin',
                 hint="Har uzunlik uchun 3ᵏ, so'ng qo'shing.", e="3 + 9 + 27 + 81 = 120."),
            dict(t='tf', h="Rostmi?", items=[["3 ta kitobni javonga 6 xil tartibda qo'yish mumkin", True, "3! = 6."], ["5 bitli ikkilik kodlar soni 25 ta", False, "2⁵ = 32."],
                                              ["1 dan 50 gacha 3 ga ham, 5 ga ham bo'linadigan sonlar 3 ta", True, "15, 30, 45 — 15 ga karralilar."]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="Sonning birinchi xonasiga ham 0 ni qo'yish", right="Ko'p xonali son 0 bilan boshlanmaydi — birinchi xonaga bitta variant kam", p="«Kod» yoki «parol» bo'lsa — 0 bilan boshlanishi mumkin; «son» bo'lsa — mumkin emas."),
            dict(t='sum', h="Xulosa", list=["Ko'paytirish qoidasi: xonalar variantlarini ko'paytiring.", "n! — hammasini tartiblash; tartib muhim bo'lsa o'rinlashtirish; muhim bo'lmasa C(n, k).", "Takror mumkin: nᵏ.", "Son 0 bilan boshlanmaydi."]),
        ])

    # ================= m5-6 Veb-sayt: JavaScript, hosting, CMS =================
    assert js('let x = "5" + 3; console.log(x)') == '53' and js('let x = "5" - 3; console.log(x)') == '2'
    L['m5-6'] = dict(
        title="Veb-sayt: JavaScript, hosting, CMS", min=11, exam='1 ta savol', sec=S5, top='HTML / CSS', spec=1,
        match=r"JavaScript|alert|getElementById|document\.|console|let |const|dinamik|statik|hosting|domen|CMS|WordPress|konstruktor|<!--|izoh|sayt yaratish|bosqich",
        goal="JavaScript'ning sahifadagi o'rni, statik va dinamik sahifa, domen va hosting, CMS va sayt yaratish bosqichlarini bilish.",
        book=["7-sinf (Fayziyeva, Sayfurov, Atamuratov, 2021), 27–33-darslar, 106–156-betlar", "8-sinf (M. Fayziyeva, Sayfurov va b.), 11–14-darslar (CMS), 37–48-betlar"],
        slides=[
            dict(t='cover', icon='🧱', h="Sayt qanday tug'iladi?", p="HTML — skelet, CSS — kiyim, JavaScript — harakat. Keyin sayt Internetga «ko'chib o'tadi»: domen va hosting."),
            dict(t='match', h="Uch til ↔ vazifa", pairs=[["HTML", "tuzilma va mazmun"], ["CSS", "ko'rinish va bezak"], ["JavaScript", "harakat va interaktivlik"]]),
            dict(t='try', w='html', h="Tugmani jonlantiring?", code='<p id="natija">Salom!</p>\n<button>Bos</button>\n<!-- Bu izoh: sahifada ko\'rinmaydi -->\n<p style="color:#868e96">Eslatma: bu trenajyorda xavfsizlik uchun skriptlar o\'chirilgan, shuning uchun tugma ishlamaydi.</p>',
                 tip="Haqiqiy saytda `<script>document.getElementById(\"natija\").textContent = \"Yangi matn\";</script>` qatori «Salom!» ni o'zgartiradi. `<!-- … -->` — HTML izohi."),
            dict(t='match', h="JS buyrug'i ↔ natija", pairs=[['alert("Salom")', "xabar oynasi chiqaradi"], ['console.log(x)', "konsolga yozadi"], ['document.getElementById("natija")', "id bo'yicha elementni topadi"], ['.textContent = "…"', "element matnini o'zgartiradi"]]),
            dict(t='input', q='let x = "5" + 3; console.log(x); — natija?', ans=['53'], hint="Satr + son = ulash.", e='"5" + 3 = "53". "5" − 3 esa 2 beradi.'),
            dict(t='classify', h="Statik yoki dinamik?", opts=['Statik', 'Dinamik'],
                 items=[["Maktab tarixi sahifasi — hamma uchun bir xil", 0], ["Elektron kundalikda o'quvchining o'z baholari", 1], ["Qidiruv natijalari sahifasi", 1], ["Rezyume sahifasi (oddiy HTML fayl)", 0]]),
            dict(t='text', h="Domen, hosting, CMS", list=["**Domen** — saytning nomi: maktab.uz. **URL** — aniq sahifa manzili: https://maktab.uz/darslar.html", "**Hosting** — sayt fayllari joylashadigan, doim ishlab turadigan server joyi.",
                                                           "**CMS** (WordPress, Joomla) va **konstruktorlar** (Google Sites, Wix) — dasturlashsiz sayt yaratish. Kamchiligi: nostandart funksiya qo'shish qiyin."]),
            dict(t='order', h="Sayt yaratish bosqichlari", items=["Maqsad va auditoriyani aniqlash", "Sayt xaritasi (tuzilma)", "Dizayn maketi", "Sahifalarni yaratish (HTML, CSS, JS)", "Sinash", "Hosting va domenga joylash"]),
            dict(t='tf', h="Rostmi?", items=[["const bilan e'lon qilingan o'zgaruvchini qayta tayinlab bo'lmaydi", True, ""], ["Hosting va domen — bir xil narsa", False, "Domen — nom, hosting — server joyi."],
                                              ["<!-- izoh --> brauzerda ko'rinmaydi", True, ""], ["JavaScript faqat serverda ishlaydi", False, "Asosan brauzerda (mijoz tomonida) ishlaydi."]], lvl='qiyin'),
            dict(t='trap', h="Imtihon tuzog'i", wrong="maktab.uz/darslar — domen", right="maktab.uz — domen; https://maktab.uz/darslar — URL", p="Domen faqat server nomi; URL — protokol, domen va yo'l birgalikda."),
            dict(t='sum', h="Xulosa", list=["HTML — tuzilma, CSS — ko'rinish, JS — harakat.", "alert, console.log, document.getElementById(…).textContent.", "Statik — hamma uchun bir xil; dinamik — so'rovga qarab yaratiladi.", "Domen — nom, hosting — joy; CMS — kodsiz sayt."]),
        ])

    # ================= m9-8 Pedagogik qobiliyat va boshqaruv uslubi =================
    L['m9-8'] = dict(
        title="Pedagogik qobiliyat va boshqaruv uslubi", min=11, exam='1–2 ta savol', sec=S10, top=['Pedagogik qobiliyat va mahorat', "Ta'lim metodlari va texnologiyalari"], spec=1,
        match=r"qobiliyat|takt|boshqaruv uslub|uslubda|uslubi|avtoritar|demokratik|liberal|empatiya|nizo|ishontirish|ijodkor|perseptiv|kommunikativ|vazmin|o.zini boshqar|do.stona|tashkilotchilik",
        goal="Pedagogik qobiliyat turlarini, pedagogik taktni, boshqaruv uslublarini va nizoni hal qilish yo'llarini vaziyatdan tanish.",
        book=[f"{MAV}, XIX bob «Pedagogik mahorat», 441–466-betlar", "«Pedagogika va kasb standarti, 1-qism» konspekti, «Pedagogik qobiliyatlar» bo'limi"],
        slides=[
            dict(t='cover', icon='🌟', h="Yaxshi o'qituvchining «superkuchlari»", p="Qobiliyatlar — tug'ma sovg'a emas, mashq qilinadigan ko'nikma. Imtihonda ular vaziyat orqali so'raladi."),
            dict(t='match', h="Qobiliyat ↔ belgisi", pairs=[["Didaktik", "murakkabni sodda va tushunarli tushuntiradi"], ["Akademik", "o'z fanini chuqur biladi, yangiliklarni kuzatadi"], ["Perseptiv", "o'quvchining ichki holatini yuz ifodasidan sezadi"],
                                                         ["Kommunikativ", "tez til topishadi, muloqotga kirisha oladi"], ["Avtoritar (irodaviy)", "so'zi va ishonchi bilan ta'sir qiladi, ilhomlantiradi"], ["Tashkilotchilik", "jamoani va ishni uyushtiradi"]]),
            dict(t='classify', h="Qaysi qobiliyat?", opts=['Didaktik', 'Perseptiv', 'Kommunikativ', 'Diqqatni taqsimlash'],
                 items=[["Rekursiyani matryoshka misolida tushuntirdi", 0], ["O'quvchilarning nigohidan charchaganini sezib, mashg'ulotni almashtirdi", 1], ["Yangi sinf bilan birinchi kundayoq iliq munosabat o'rnatdi", 2],
                        ["Bir vaqtda tushuntiradi, sinfni kuzatadi va ekranlarni nazorat qiladi", 3]]),
            dict(t='text', h="Pedagogik takt va empatiya", list=["**Pedagogik takt** — o'quvchiga ta'sir ko'rsatishda me'yor hissi: tanqidni yolg'iz qolganda, kamsitmasdan, hazil bilan aytish.", "**Empatiya** — o'quvchining his-tuyg'ularini tushunish va hamdard bo'lish.",
                                                             "**Vazminlik** — jahl chiqqanda ham o'zini tutib, xotirjam qaror qabul qilish."]),
            dict(t='match', h="Boshqaruv uslubi", pairs=[["Avtoritar", "hamma qarorni o'zi qabul qiladi, buyruq beradi"], ["Demokratik", "muhokama qiladi, fikrni hisobga oladi, mas'uliyatni o'zi oladi"], ["Liberal", "aralashmaydi, «o'zingiz qiling» deydi"]],
                 e="Eng samarali deb odatda demokratik uslub hisoblanadi."),
            dict(t='order', h="Nizoni hal qilish", p="Pedagogik nizoni hal qilishning to'g'ri tartibi.", items=["Vaziyatni tinchlantirish", "Ikkala tomonni alohida tinglash", "Sabablarni aniqlash", "Birgalikda yechim topish", "Kelishuv bajarilishini kuzatish"]),
            dict(t='quiz', q="O'quvchi darsda qo'pol gapirdi. O'qituvchi uni sinf oldida kamsitmay, darsdan keyin alohida suhbatlashdi. Bu nimaning namunasi?", o=['Pedagogik takt', 'Liberal uslub', 'Perseptiv qobiliyat', 'Avtoritar uslub'], a=0,
                 e="Me'yor hissi va o'quvchi qadr-qimmatini saqlash — pedagogik takt."),
            dict(t='tf', h="Rostmi?", items=[["Ishontirish — dalil va misollar bilan xotirjam tushuntirish orqali ta'sir qilish", True, ""], ["Liberal uslubda o'qituvchi barcha qarorni o'zi qabul qiladi", False, "Bu — avtoritar. Liberalda u aralashmaydi."],
                                              ["Ijodkorlik — original, takrorlanmas natija yaratishga qaratilgan faoliyat", True, ""]], lvl='qiyin'),
            dict(t='trap', h="Imtihon tuzog'i", wrong="Avtoritar qobiliyat = avtoritar uslub", right="Avtoritar (irodaviy) qobiliyat — ijobiy ta'sir kuchi; avtoritar uslub — buyruqbozlik", p="«Qobiliyat» so'zi bo'lsa — ijobiy sifat; «uslub» bo'lsa — boshqaruv turi."),
            dict(t='sum', h="Xulosa", list=["Qobiliyatlar: didaktik, akademik, perseptiv, kommunikativ, avtoritar, tashkilotchilik, diqqatni taqsimlash.", "Takt — me'yor hissi; empatiya — hamdardlik.",
                                             "Uslublar: avtoritar, demokratik, liberal.", "Nizo: tinglash → sabab → birgalikda yechim."]),
        ])
