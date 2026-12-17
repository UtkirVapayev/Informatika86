"""Audit (2026-12-17) natijasida mavjud darslarga qo'shiladigan slaydlar.
Maqsad: (1) bankdagi hech bir darsga bog'lanmagan savollar mavzularini yoritish;
(2) har darsda kamida 6 ta topshiriq, 4 xil tur va bitta «Murakkabroq» topshiriq bo'lishi.
Slaydlar dars oxiridagi «tuzoq» (bo'lmasa «xulosa») slaydidan oldin qo'shiladi."""
import ipaddress, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../visual'))
from vis import run_logo, logo_svg

X = {}


def ex(lid, slides, match=None, top=None, secs=None, sum_add=None):
    X[lid] = dict(slides=slides, match=match, top=top, secs=secs, sum_add=sum_add or [])


# ---------------- 1-modul ----------------
ex('m1-1', [
    dict(t='classify', h="Analog yoki diskret?", opts=['Analog (uzluksiz)', 'Diskret (raqamli)'],
         items=[["Simob termometr ko'rsatkichi", 0], ["Elektron soat raqamlari", 1], ["Inson nutqi (tovush to'lqini)", 0], ["Kompyuterdagi matn fayli", 1], ["Strelkali soat", 0]]),
    dict(t='classify', h="Qaysi axborot jarayoni?", opts=['Yig\'ish', 'Saqlash', 'Qayta ishlash', 'Uzatish'],
         items=[["So'rovnoma o'tkazish", 0], ["Hujjatlarni bulutli diskda asrash", 1], ["Baholarni kamayish tartibida saralash", 2], ["Ota-onalarga Telegram'da e'lon yuborish", 3]]),
    dict(t='match', h="Kengaytma ↔ fayl turi", pairs=[[".pdf", "sahifa ko'rinishi saqlanadigan hujjat"], [".txt", "formatlanmagan oddiy matn"], [".exe", "Windows'da bajariladigan dastur"], [".iso", "disk obrazi"], [".py", "Python dasturi matni"], [".css", "veb-sahifa uslublari"]]),
    dict(t='multi', q="Qaysilari multimediali (aralash) axborotga misol?", o=["Rasm, matn va video joylangan taqdimot", "Faqat matndan iborat SMS", "Ovozli va animatsiyali o'quv dasturi", "Oddiy .txt fayl"], a=[0, 2], lvl='qiyin',
         e="Multimedia — bir nechta shakl (matn, tovush, tasvir, video) birgalikda."),
], match=r"analog|diskret|multimedia|aralash axborot|axborot jarayon|axborot texnologiyasi|kengaytma|akustik|qayta ishlash jarayon|saqlash|uzatish",
   sum_add=["Analog — uzluksiz, diskret — raqamli (sanoqli) axborot.", "Kengaytmalar: .pdf, .txt, .exe, .iso, .py, .css…"])

ex('m1-2', [
    dict(t='input', q="O'qituvchi 1 dan 100 gacha son o'yladi. Faqat «ha/yo'q» savollari bilan sonni eng kamida nechta savolda aniq topish mumkin?", ans=['7'], num=True, lvl='qiyin',
         hint="Har savol variantlarni ikki baravar kamaytiradi: 2ⁱ ≥ 100.", e="2⁶ = 64 < 100 ≤ 128 = 2⁷ → 7 ta savol."),
], match=r"ha/yo.q|o.yladi|nechta (turli )?kod|kod yozish")

ex('m1-3', [
    dict(t='multi', q="ASCII jadvalida qaysi kodlar to'g'ri?", o=["'A' = 65", "'a' = 97", "'0' = 0", "probel = 32"], a=[0, 1, 3], e="'0' raqamining kodi 48, 0 emas."),
])

ex('m1-4', [
    dict(t='tf', h="Rostmi?", items=[["Grayscale (256 ta kulrang tus) rasmda har piksel 8 bit", True, "256 = 2⁸."], ["Monoxrom (oq-qora) rasmda har piksel 1 bit", True, ""], ["True Color — 16 bit", False, "True Color — 24 bit (2²⁴ ≈ 16,7 mln rang)."]]),
])

ex('m1-5', [
    dict(t='input', q="Kanal orqali 3 daqiqa davomida sekundiga 40 bayt tezlikda matn yuborildi (1 belgi = 1 bayt). Matnda nechta belgi bor?", ans=['7200'], num=True, hint="3 daqiqa = 180 s.", e="180 · 40 = 7200 bayt = 7200 belgi."),
    dict(t='match', h="Tezlik birliklari", pairs=[["1 Kbit/s", "1024 bit/s"], ["1 Mbit/s", "1024 Kbit/s"], ["1 bayt/s", "8 bit/s"], ["1 Mbayt/s", "8 Mbit/s"]]),
    dict(t='multi', q="Qaysi o'zgarishlar faylni uzatish vaqtini 2 marta qisqartiradi?", o=["Kanal tezligini 2 marta oshirish", "Faylni 2 koeffitsient bilan siqish", "Tezlikni bit/s dan bayt/s ga «o'tkazish»", "Fayl hajmini 2 marta kamaytirish"], a=[0, 1, 3], lvl='qiyin',
         e="t = V / v: V ni 2 marta kamaytirish yoki v ni 2 marta oshirish. Birlik nomini almashtirish tezlikni o'zgartirmaydi."),
], match=r"sekundiga|bayt tezlik|daqiqa davomida|arxiv|siqish")

ex('m1-6', [
    dict(t='order', h="Internetdagi ma'lumotni tekshirish", items=["Manbani aniqlash", "Boshqa ishonchli manbalar bilan solishtirish", "Sana va dolzarbligini tekshirish", "Shundan keyingina tarqatish"]),
    dict(t='quiz', q="O'qituvchi darsda internetdan topilgan rasmdan foydalanmoqchi. Eng to'g'ri yo'l qaysi?", o=["CC litsenziyali yoki ruxsat berilgan rasmni muallifini ko'rsatib ishlatish", "Istalgan rasmni — darsda ishlatish tekin", "Rasmdagi suv belgisini o'chirib ishlatish", "Rasmni biroz o'zgartirib, o'zimniki deb ko'rsatish"], a=0, lvl='qiyin',
         e="Ta'lim maqsadi ham litsenziyani bekor qilmaydi; muallif va litsenziyani ko'rsatish kerak."),
])

# ---------------- 2-modul ----------------
assert round(24 * 2.54, 1) == 61.0 and int(32 * 1024 / 1.5) == 21845
ex('m2-1', [
    dict(t='match', h="Port ↔ vazifa", pairs=[["HDMI", "raqamli tasvir va ovoz (monitor, televizor)"], ["VGA", "analog tasvir, ovozsiz"], ["USB", "universal qurilmalar (fleshka, sichqoncha)"], ["RJ-45", "tarmoq kabeli"]]),
    dict(t='input', q="Monitor diagonali 24 dyuym. Taxminan necha santimetr? (1 dyuym = 2,54 sm, butungacha yaxlitlang)", ans=['61'], num=True, hint="24 × 2,54.", e="24 · 2,54 = 60,96 ≈ 61 sm."),
    dict(t='input', q="32 Gbayt fleshkaga 1,5 Mbayt li rasmlardan taxminan nechta sig'adi? (butun qismi)", ans=['21845'], num=True, lvl='qiyin', hint="Gbaytni Mbaytga o'tkazing: × 1024.", e="32 · 1024 = 32 768 Mbayt; 32 768 : 1,5 ≈ 21 845."),
    dict(t='order', h="Kompyuter yoqilganda", items=["Tok berilishi", "BIOS/UEFI qurilmalarni tekshiradi (POST)", "Yuklovchi diskni topadi", "Operatsion tizim yuklanadi", "Ish stoli chiqadi"]),
], match=r"port|HDMI|VGA|USB|dyuym|fleshka|dispetcher|qotib|yoqilgandan|ikkilik sanoq|sanoq sistemasida saqlan|POST|UEFI",
   sum_add=["HDMI — tasvir + ovoz; VGA — faqat analog tasvir; RJ-45 — tarmoq.", "Dastur qotsa — Vazifalar dispetcheri (Ctrl + Shift + Esc)."])

ex('m2-2', [
    dict(t='quiz', q="«D:\\Maktab\\9-sinf\\test.xlsx» faylini «D:\\Arxiv» papkasiga **ko'chirildi** (kesib qo'yildi). Endi faylning to'liq yo'li qanday?", o=["D:\\Arxiv\\test.xlsx", "D:\\Arxiv\\9-sinf\\test.xlsx", "D:\\Maktab\\Arxiv\\test.xlsx", "D:\\Arxiv\\Maktab\\9-sinf\\test.xlsx"], a=0, lvl='qiyin',
         e="Faqat fayl ko'chadi, papkalar emas: yangi yo'l = yangi papka + fayl nomi."),
])

ex('m2-3', [
    dict(t='classify', h="Qaysi dasturda?", opts=['Windows', 'Word', 'Excel', 'PowerPoint'],
         items=[["Ctrl + M — yangi slayd", 3], ["F4 — $ qo'yish", 2], ["Win + L — bloklash", 0], ["Ctrl + J — kenglik bo'yicha tekislash", 1], ["Shift + F5 — joriy slayddan namoyish", 3], ["Alt + = — avtosumma", 2]]),
    dict(t='input', q="Oxirgi amalni bekor qilish uchun Ctrl bilan qaysi harf bosiladi?", ans=['Z', 'z'], hint="Ingliz alifbosining oxirgi harfi.", e="Ctrl + Z — bekor qilish, Ctrl + Y — qaytarish."),
    dict(t='quiz', q="Vazifalar dispetcherini (Task Manager) **to'g'ridan-to'g'ri** ochadigan birikma qaysi?", o=["Ctrl + Shift + Esc", "Ctrl + Alt + Delete", "Alt + F4", "Win + Tab"], a=0, lvl='qiyin',
         e="Ctrl + Alt + Delete avval xavfsizlik ekranini ochadi; to'g'ridan-to'g'ri — Ctrl + Shift + Esc."),
])

ex('m2-4', [
    dict(t='order', h="Jadval yaratish", items=["Qo'shish (Insert) yorlig'i", "Jadval tugmasi", "Ustun va qator sonini tanlash", "Kataklarni to'ldirish"]),
    dict(t='quiz', q="Word jadvalining bitta qatori to'liq belgilanib, **Delete** bosildi. Nima bo'ladi?", o=["Qatordagi matn o'chadi, qatorning o'zi qoladi", "Qator butunlay o'chadi", "Butun jadval o'chadi", "Hech narsa bo'lmaydi"], a=0, lvl='qiyin',
         e="Delete — mazmunni o'chiradi. Qatorni o'chirish uchun Backspace yoki «Qatorni o'chirish» buyrug'i."),
    dict(t='multi', q="Qaysilari abzas formatiga kiradi?", o=["Qatorlar oralig'i", "Birinchi qator chekinishi", "Shrift o'lchami", "Tekislash"], a=[0, 1, 3], e="Shrift o'lchami — belgi formati."),
], match=r"Word: jadval", top=['MS Word', "Apparat va dasturiy ta'minot, OT"])

ex('m2-5', [
    dict(t='match', h="Avtoalmashtirish", pairs=[["(c)", "©"], ["(r)", "®"], ["(tm)", "™"], ["--", "— (uzun tire)"]]),
    dict(t='classify', h="Qaysi yorliqda?", opts=['Taqriz (Review)', 'Dizayn (Design)', "Qo'shish (Insert)"],
         items=[["Tuzatishlarni kuzatish (Track Changes)", 0], ["Suv belgisi (Substrat / Watermark)", 1], ["Belgi (Symbol): §, Ω", 2], ["Izoh qo'shish", 0], ["Sahifa rangi va chegarasi", 1]]),
    dict(t='quiz', q="Hamkasbingiz hujjatga kiritgan tuzatishlarni birma-bir qabul yoki rad etish uchun qaysi rejim kerak?", o=["Tuzatishlarni kuzatish (Track Changes)", "Kolontitul", "Mundarija", "Snoska"], a=0, lvl='qiyin', e="Taqriz → Tuzatishlarni kuzatish: har o'zgarish belgilanadi va qabul/rad etiladi."),
], match=r"Track|tuzatish|suv belgisi|Substrat|Watermark|avtomatik almashtirish|Symbol|Simvol|\(c\)|\(r\)|\(tm\)")

ex('m2-6', [
    dict(t='key', h="Amallar tartibi", big="( ) → ^ → * / → + − → &", p="Excel'da bir xil darajadagi amallar **chapdan o'ngga**: =2^3^2 = (2^3)^2 = 64. Diqqat: =-2^2 = 4 (unar minus darajadan oldin)."),
    dict(t='input', q="Katakka =2^3^2 formulasi kiritildi. Excel natijasi?", ans=['64'], num=True, lvl='qiyin', hint="Chapdan o'ngga: avval 2^3.", e="(2³)² = 8² = 64. Matematikada 2^(3^2) = 512 bo'lardi — Excel boshqacha!"),
    dict(t='match', h="Formula ↔ natija", pairs=[["=5+3*2", "11"], ["=(5+3)^2/4", "16"], ["=10/4", "2,5"], ["=\"5\"&\"3\"", "53"]]),
    dict(t='input', q="A1 = 2, B1 = 5. A1:B1 belgilanib, to'ldirish markeri bilan o'ngga K1 gacha tortildi. K1 da qanday son?", ans=['32'], num=True, hint="Arifmetik progressiya, qadam 3; K — 11-ustun.", e="2 + 10 · 3 = 32."),
    dict(t='tf', h="Rostmi?", items=[["25 kiritilgan katakka «Foiz» formati qo'llansa, 2500% ko'rinadi", True, "Formatlash 100 ga ko'paytirib ko'rsatadi."], ["«01.02.2026» Excel'da sana sifatida qabul qilinadi", True, ""], ["C3 dan E8 gacha blok C3-E8 deb yoziladi", False, "C3:E8."]]),
], match=r"foiz|format|sana|=\s*[\d(-]|to.ldirish markeri|tortildi|ABS|C3:E8|ko.chirildi|avtoto.ldir|kataklar bloki",
   sum_add=["Tartib: ( ) → ^ → * / → + − → &; bir xil daraja chapdan o'ngga.", "To'ldirish markeri progressiyani davom ettiradi."])
assert 2 + 10 * 3 == 32 and (2 ** 3) ** 2 == 64 and 5 + 3 * 2 == 11 and (5 + 3) ** 2 / 4 == 16

ex('m2-7', [
    dict(t='match', h="Funksiya ↔ vazifa", pairs=[["SUM (СУММ)", "yig'indi"], ["AVERAGE (СРЗНАЧ)", "o'rta qiymat"], ["COUNT (СЧЁТ)", "sonli kataklar soni"], ["COUNTA (СЧЁТЗ)", "bo'sh bo'lmagan kataklar soni"], ["IF (ЕСЛИ)", "shartga qarab ikki natijadan biri"]]),
    dict(t='input', q="=AVERAGE(4;8;9) natijasi?", ans=['7'], num=True, hint="(4 + 8 + 9) / 3.", e="21 / 3 = 7."),
    dict(t='fill', h="IF formulasini to'ldiring", p="Ball (B2) 60 va undan yuqori bo'lsa «o'tdi», aks holda «yiqildi».", code='=IF(B2 [[0]] 60; [[1]]; "yiqildi")',
         opts=[['>=', '>', '<='], ['"o\'tdi"', 'o\'tdi', '"60"']], a=[0, 0], e="Shart B2 >= 60; matn qo'shtirnoqda."),
    dict(t='tf', h="Rostmi?", items=[["=MOD(17;5) natijasi 2", True, "Qoldiq."], ["=INT(7,8) natijasi 8", False, "INT pastga yaxlitlaydi: 7."], ["=LEN(\"Salom\") natijasi 5", True, ""]]),
    dict(t='multi', q="A1:A5 da: 5, «olma», bo'sh, 0, 12. Qaysilari to'g'ri?", o=["=COUNT(A1:A5) → 3", "=COUNTA(A1:A5) → 4", "=COUNT(A1:A5) → 2", "=SUM(A1:A5) → 17"], a=[0, 1, 3], lvl='qiyin',
         e="COUNT faqat sonlarni sanaydi: 5, 0, 12 → 3. COUNTA bo'sh bo'lmaganlarni: 4. SUM = 17."),
])
assert (4 + 8 + 9) / 3 == 7 and 17 % 5 == 2 and int(7.8) == 7 and 5 + 0 + 12 == 17

ex('m2-8', [
    dict(t='quiz', q="Jadvalda 20 ta qator. «Shahar» bo'yicha filtr qo'yilib, 7 tasi ko'rinib qoldi. Keyin filtr olib tashlandi. Nechta qator ko'rinadi?", o=['20', '7', '13', '27'], a=0, lvl='qiyin', e="Filtr o'chirmaydi, faqat yashiradi — hammasi qaytadi."),
], match=r"saralandi|saralan")

ex('m2-9', [
    dict(t='quiz', q="Taqdimotdagi har bir slaydga maktab logotipini bir marta qo'yib, hammasida chiqarish uchun eng to'g'ri yo'l?", o=["Slaydlar namunasiga (Slide Master) qo'yish", "Har slaydga nusxalab qo'yish", "Birinchi slaydga qo'yish", "Fon rasmi sifatida faqat 1-slaydga"], a=0, lvl='qiyin', e="Namuna o'zgarsa, barcha slaydlar o'zgaradi."),
])

# ---------------- 3-modul ----------------
assert bin(45)[2:] == '101101' and 0o57 == 47 and 0x2F == 47 and sorted([10, 11, 12, 13]) == [int('1010', 2), 0o13, 0xC, int('1101', 2)]
ex('m3-1', [
    dict(t='input', q="45 sonini ikkilik sanoq sistemasida yozing.", ans=['101101'], num=True, hint="45 = 32 + 8 + 4 + 1.", e="101101₂."),
    dict(t='match', h="Teng sonlar", pairs=[["57₈", "47"], ["2F₁₆", "47 "], ["101101₂", "45"], ["1F₁₆", "31"]]),
    dict(t='order', h="O'sish tartibida bosing", items=["1010₂", "13₈", "C₁₆", "1101₂"], e="10, 11, 12, 13."),
    dict(t='fill', h="Triada va tetrada", p="8 likda har raqam — 3 bit, 16 likda — 4 bit.", code="5₈ = [[0]]₂\nA₁₆ = [[1]]₂", opts=[['101', '110', '0101'], ['1010', '1100', '0110']], a=[0, 0], e="5 = 101; A = 10 = 1010."),
    dict(t='tf', h="Rostmi?", items=[["Ikkilik sonning oxiri 0 bo'lsa, u juft", True, ""], ["19₈ — to'g'ri yozilgan son", False, "8 likda 9 raqami yo'q."], ["16 likda F = 15", True, ""]], lvl='qiyin'),
], match=r"o.sish tartibida|kamayish tartibida", secs=['3. Mantiq va algoritmlar', '2. Kompyuter tizimlari va ofis'])
X['m3-1']['slides'][1] = dict(t='match', h="Teng sonlar", pairs=[["57₈", "47₁₀"], ["2E₁₆", "46₁₀"], ["101101₂", "45₁₀"], ["1F₁₆", "31₁₀"]])
assert 0x2E == 46 and 0x1F == 31

ex('m3-3', [], match=None)
ex('m3-4', [
    dict(t='quiz', q="F = ¬(A ∨ B) sxemasi nechta kirish to'plamida 1 beradi (A, B — ikki kirish)?", o=['1', '2', '3', '0'], a=0, lvl='qiyin', e="Faqat A = 0, B = 0 da: ¬(0 ∨ 0) = 1."),
])
ex('m3-5', [
    dict(t='input', q="Uch do'st: A «B yolg'onchi» dedi, B «C yolg'onchi» dedi, C «A ham, B ham yolg'onchi» dedi. Faqat **bittasi** rost gapirgan bo'lsa, kim rost gapirgan? (harf)", ans=['B', 'b'], lvl='qiyin',
         hint="Har birini rostgo'y deb faraz qilib, rost gaplarni sanang.", e="B rost → C yolg'onchi → C ning gapi yolg'on, ya'ni A yoki B dan biri rostgo'y (B) ✓; A «B yolg'onchi» — yolg'on ✓. Faqat B rost."),
    dict(t='multi', q="«Agar dastur kompilyatsiya qilinsa, unda sintaktik xato yo'q. Dasturda sintaktik xato bor.» Qaysi xulosalar to'g'ri?", o=["Dastur kompilyatsiya qilinmaydi", "Dastur to'g'ri natija beradi", "Dasturda mantiqiy xato yo'q", "Xatoni tuzatmasdan dastur ishga tushmaydi"], a=[0, 3],
         e="A → ¬B va B dan ¬A: kompilyatsiya qilinmaydi. Mantiqiy xatolar haqida hech narsa deyilmagan."),
], match=r"Mulohazalarni baholang|fikri rost")
def _liars():
    sol = []
    for t in 'ABC':
        A, B, C = (t == 'A'), (t == 'B'), (t == 'C')   # kim rostgo'y
        s = [(not B) == A, (not C) == B, ((not A) and (not B)) == C]
        if all(s): sol.append(t)
    return sol
assert _liars() == ['B']

ex('m3-6', [
    dict(t='multi', q="Qaysi ko'rsatmalar algoritm bo'la olmaydi?", o=["«Oshni mazali qilib pishir»", "«Suvni 100 °C gacha qizdir»", "«Biroz kuting, keyin davom eting»", "«5 daqiqa kut, keyin chiroqni o'chir»"], a=[0, 2],
         e="«Mazali», «biroz» — noaniq; aniqlik xossasi buzilgan."),
    dict(t='match', h="Tarmoqlanish turlari", pairs=[["To'liq tarmoqlanish", "agar … u holda … aks holda …"], ["To'liqmas (qisqa) tarmoqlanish", "agar … u holda … («aks holda»siz)"], ["Tanlash (ko'p tarmoqli)", "bir nechta variantdan biri"]]),
    dict(t='quiz', q="Kvadrat tenglama ildizlarini topish algoritmi ommaviylik xossasiga ega, chunki…", o=["istalgan a, b, c qiymatlari uchun ishlaydi", "faqat bitta tenglamani yechadi", "chekli qadamda tugaydi", "har qadami aniq"], a=0, lvl='qiyin',
         e="Chekli qadam — natijaviylik; har qadam aniq — aniqlik. Ommaviylik — bir turdagi ko'p masala."),
], match=r"algoritm bo.la olmaydi|to.liqmas|qisqa tarmoqlanish|tarmoqlanish")

ex('m3-7', [
    dict(t='input', q="x ← 1; toki x < 100 bajar: x ← x · 3. Sikl tanasi necha marta bajariladi?", ans=['5'], num=True, lvl='qiyin', hint="1 → 3 → 9 → 27 → 81 → 243.", e="3, 9, 27, 81, 243 — 5 marta (81 < 100 bo'lgani uchun yana bir marta)."),
], match=r"sikl tanasi|TOKI|postshart|parametrli|ichma-ich sikl")
_x, _k = 1, 0
while _x < 100:
    _x *= 3; _k += 1
assert _k == 5

_s8 = run_logo('REPEAT 8 [FD 30 RT 45]')
assert abs(_s8[3] - 360) < 1e-6
ex('m3-8', [
    dict(t='input', q="Muntazam sakkizburchak: REPEAT 8 [FD 30 RT ?]. Burchak nechaga teng?", ans=['45'], num=True, hint="360 : 8.", e="45°.", svg=logo_svg(_s8[0], 110)),
    dict(t='quiz', q="REPEAT 5 [FD 100 RT 144] qanday shakl chizadi?", o=["Besh qirrali yulduz", "Beshburchak", "Uchburchak", "Yopilmagan siniq chiziq"], a=0, lvl='qiyin', e="Jami burilish 5 · 144 = 720° = 2 marta 360° → yulduz."),
])

# ---------------- 4-modul ----------------
ex('m4-1', [
    dict(t='multi', q="Qaysilari Python'da to'g'ri o'zgaruvchi nomi?", o=["summa_2", "2summa", "my-var", "_yosh", "for"], a=[0, 3], lvl='qiyin',
         e="Nom harf yoki _ bilan boshlanadi; tire va kalit so'zlar (for) mumkin emas."),
    dict(t='tf', h="Rostmi?", items=[["Python interpretator orqali qatorma-qator bajariladi", True, ""], ["Python muallifi — Gvido van Rossum", True, ""], ["Python'da Summa va summa — bitta o'zgaruvchi", False, "Registr muhim — ikki xil nom."]]),
], match=r"o.zgaruvchi nomi|interpretator|Rossum|muallifi")

ex('m4-3', [
    dict(t='quiz', q="s = 'informatika'. print(s[-3:] + s[:2])", o=["'ikain'", "'kain'", "'ikin'", "'tikain'"], a=0, lvl='qiyin', e="s[-3:] = 'ika', s[:2] = 'in' → 'ikain'."),
])
assert 'informatika'[-3:] + 'informatika'[:2] == 'ikain'

ex('m4-5', [
    dict(t='match', h="Fayl rejimlari", pairs=[['"r"', "o'qish"], ['"w"', "yozish (eski mazmun o'chadi)"], ['"a"', "oxiriga qo'shib yozish"]]),
    dict(t='fill', h="Faylni o'qish", code='f = open("data.txt", [[0]])\nmatn = f.[[1]]()\nf.close()', opts=[['"r"', '"w"', '"a"'], ['read', 'write', 'open']], a=[0, 0], e='"r" — o\'qish rejimi, read() — butun matnni o\'qiydi.', lvl='qiyin'),
], match=r"open\(|fayl|rejim")

ex('m4-6', [
    dict(t='quiz', q="console.log(typeof (5 + \"5\"))", o=["string", "number", "NaN", "boolean"], a=0, lvl='qiyin', e="5 + \"5\" = \"55\" — satr."),
])
ex('m4-7', [
    dict(t='quiz', q="Scratch'da «takrorla 6 marta: 50 qadam yur, ? ° buril» muntazam oltiburchak chizishi uchun burchak qancha?", o=["60°", "120°", "6°", "360°"], a=0, lvl='qiyin', e="360 : 6 = 60."),
], match=r"Scratch|sprayt|sahna|bayroq", secs=["4. Dasturlash va ma'lumotlar", '3. Mantiq va algoritmlar'], top=['Scratch / LOGO', 'Algoritmlar'])

ex('m4-8', [
    dict(t='match', h="Kalitlar", pairs=[["Birlamchi kalit", "jadvaldagi yozuvni yagona aniqlaydi"], ["Tashqi kalit", "boshqa jadvalning birlamchi kalitiga ishora qiladi"], ["Indeks", "qidiruvni tezlashtiradi"]]),
    dict(t='quiz', q="«Fuqarolar» jadvalida qaysi maydon birlamchi kalit bo'lishga eng mos?", o=["JSHSHIR (shaxsiy raqam)", "Familiya", "Tug'ilgan sana", "Shahar"], a=0, lvl='qiyin', e="Faqat JSHSHIR har bir odam uchun takrorlanmaydi."),
    dict(t='input', q="Jadvalda 5 ta maydon va 12 ta yozuv bor. Jadvalda nechta qiymat (katak) bor?", ans=['60'], num=True, hint="Maydon — ustun, yozuv — satr.", e="5 · 12 = 60."),
])
ex('m4-9', [])

# ---------------- 5-modul ----------------
ex('m5-1', [
    dict(t='match', h="Atama ↔ ma'no", pairs=[["dpi", "dyuymdagi nuqtalar soni (printer, skaner)"], ["Kadr chastotasi", "sekundiga kadrlar; silliq harakat uchun ≈24"], ["Renderlash", "3D modeldan yakuniy tasvirni hisoblash"], ["Fraktal grafika", "o'z-o'ziga o'xshash naqshlar formulasi"]]),
    dict(t='quiz', q="Logotip vizitkadan bannergacha sifat yo'qotmasdan chop etilishi kerak. Qaysi format eng mos?", o=["SVG (vektor)", "JPEG", "BMP", "GIF"], a=0, lvl='qiyin', e="Vektor format istalgan o'lchamda aniq qoladi."),
], match=r"animatsiya|kadr|render|fraktal|3D|dpi|ruxsat etish")

ex('m5-2', [
    dict(t='classify', h="Rastr yoki vektor muharrir?", opts=['Rastr', 'Vektor'], items=[["Paint", 0], ["GIMP", 0], ["CorelDRAW", 1], ["Inkscape", 1], ["Photoshop", 0], ["Illustrator", 1]]),
    dict(t='order', h="Fotoni tahrirlash", p="Odatiy ketma-ketlik.", items=["Faylni ochish", "Kesish (Crop) va to'g'rilash", "Yorqinlik va kontrastni sozlash", "Ortiqchani shtamp bilan tozalash", "Kerakli formatda saqlash"]),
])
ex('m5-3', [
    dict(t='quiz', q='<ol type="I" start="4"> ro\'yxatida uchinchi band qanday raqamlanadi?', o=["VI.", "III.", "6.", "vi."], a=0, lvl='qiyin', e="Katta rim raqamlari, 4 dan: IV, V, VI."),
])
ex('m5-4', [
    dict(t='quiz', q='1-qatorda 4 ta katak bor. 2-qatorning birinchi katagi rowspan="2". 3-qatorda nechta <td> yozilishi kerak (jadval to\'g\'ri to\'rtburchak bo\'lishi uchun)?', o=["3", "4", "2", "5"], a=0, lvl='qiyin',
         e="Ustunlar 4 ta; 3-qatorda birinchi joy rowspan bilan band — 3 ta td qoladi."),
])
ex('m5-5', [])

# ---------------- 6-modul ----------------
_n = ipaddress.ip_interface('10.0.0.130/25').network
assert str(_n.network_address) == '10.0.0.128'
ex('m6-1', [
    dict(t='match', h="Tushunchalar", pairs=[["Upload", "o'z kompyuteringizdan serverga yuklash"], ["Download", "serverdan o'z kompyuteringizga yuklab olish"], ["Bulutli saqlash", "Google Drive, OneDrive"], ["Kanallar kommutatsiyasi", "suhbat davomida alohida liniya band (an'anaviy telefon)"], ["Paketlar kommutatsiyasi", "ma'lumot paketlarga bo'linib, turli yo'llardan boradi (Internet)"]]),
    dict(t='quiz', q="Maktabning 3 binosidagi lokal tarmoqlarni bitta tarmoqqa bog'lab, Internetga chiqarish uchun asosan qaysi qurilma kerak?", o=["Marshrutizator", "Konsentrator (hub)", "Tarmoq kartasi", "Repiter"], a=0, lvl='qiyin', e="Turli tarmoqlarni bog'lash — marshrutizator vazifasi."),
], match=r"bulut|Upload|Download|yuklash|kommutatsiya|paket")
ex('m6-2', [
    dict(t='input', q="IP 10.0.0.130, prefiks /25. Tarmoq manzili qanday?", ans=['10.0.0.128'], lvl='qiyin', hint="/25 → oxirgi oktetda blok 128.", e="Bloklar 0–127 va 128–255; 130 ikkinchisida → 10.0.0.128."),
])
ex('m6-3', [
    dict(t='multi', q="https://edu.uz/kurslar/python.html manzili haqida qaysilari to'g'ri?", o=["Protokol — HTTPS", "Domen — edu.uz", "Fayl — python.html", "Yuqori darajali domen — kurslar"], a=[0, 1, 2], lvl='qiyin', e="Yuqori darajali domen — .uz; kurslar — papka."),
])

# ---------------- 7-modul ----------------
ex('m7-1', [
    dict(t='order', h="Kiberbullingga duch kelsa", p="O'quvchi ijtimoiy tarmoqda haqorat va tahdid olmoqda. To'g'ri tartib.", items=["Javob bermaslik", "Skrinshot bilan dalillarni saqlash", "Bezoritalni bloklash va platformaga shikoyat qilish", "Ota-ona yoki o'qituvchiga xabar berish"]),
    dict(t='classify', h="Profilda ochiq qo'yish xavflimi?", opts=['Xavfli', 'Odatda xavfsiz'], items=[["Uy manzili", 0], ["Telefon raqami", 0], ["Sevimli kitobi", 1], ["Maktab va sinf jadvali", 0], ["Qiziqishlari (shaxmat)", 1]]),
    dict(t='classify', h="Litsenziya", opts=["Erkin (ochiq kodli)", "Tijoriy (yopiq)"], items=[["LibreOffice", 0], ["Linux", 0], ["GIMP", 0], ["Microsoft Office", 1], ["Adobe Photoshop", 1]]),
    dict(t='tf', h="Rostmi?", items=[["Ruxsatsiz nusxalab tarqatish — dasturiy piratlik", True, ""], ["«20-20-20» qoidasi: har 20 daqiqada 20 soniya 6 metr uzoqqa qarash", True, "Ko'z charchamasligi uchun."]], lvl='qiyin'),
], match=r"ma.lumotni tekshirish|kiber|haqorat|bulling|profil|shaxsiy ma.lumot|pirat|ochiq kodli|erkin|LibreOffice|ko.z|ergonom|tahdid xabar")
X['m7-1']['slides'][0]['items'][2] = "Bezorini bloklash va platformaga shikoyat qilish"

ex('m7-2', [
    dict(t='input', q="Sezar shifri bilan (siljish 3) shifrlangan «FKDW» so'zini oching.", ans=['CHAT', 'chat'], lvl='qiyin', hint="Har harfni 3 ta orqaga suring: F → C.", e="F→C, K→H, D→A, W→T: CHAT."),
], match=r"shubhali xat|bankdan")
ex('m7-3', [
    dict(t='classify', h="Ijtimoiy tarmoq, messenjer yoki LMS?", opts=['Ijtimoiy tarmoq', 'Messenjer', 'LMS'], items=[["Instagram", 0], ["Telegram", 1], ["Moodle", 2], ["LinkedIn", 0], ["WhatsApp", 1], ["Google Classroom", 2]]),
    dict(t='quiz', q="Maktab Google Docs'da hujjatlarni brauzer orqali yaratadi, hech narsa o'rnatmaydi. Bu qaysi bulut modeli?", o=["SaaS", "IaaS", "PaaS", "LAN"], a=0, lvl='qiyin', e="Tayyor dastur brauzerda — Software as a Service."),
], match=r"ijtimoiy tarmoq|messenjer|platforma|Tizim turlari")

# ---------------- 8-modul (kasb standarti) ----------------
ex('m8-1', [
    dict(t='tf', h="Rostmi?", items=[["«Ta'lim samaradorligi» sohasiga metakognitiv strategiya kiradi", True, ""], ["«Rejalashtirish» sohasiga «Erishimli vazifa belgilash» kiradi", False, "Bu II — samaradorlik."], ["«Maqsadga mos usul» — I, «yoshga mos usul» — II", True, ""]]),
    dict(t='quiz', q="O'qituvchi ikki tez o'zlashtiruvchi o'quvchi uchun chorak rejasiga qo'shimcha topshiriqlar kiritdi. Qaysi soha?", o=["O'quv jarayonini rejalashtirish", "Ta'lim samaradorligini ta'minlash", "Baholash va qayta aloqa", "Xavfsiz muhit"], a=0, lvl='qiyin', e="Rejaga o'quvchiga qarab moslashtirish — I soha."),
])
ex('m8-2', [
    dict(t='quiz', q="«Ehtiyojlariga ko'ra ta'lim maqsad va vazifalarini belgilash» qaysi sohada?", o=["Tarbiyaviy faoliyatni tashkil etish", "Xavfsiz muhit", "Rejalashtirish", "Hamkorlik"], a=0, lvl='qiyin',
         e="IV soha. Uni III dagi «Ehtiyojlarga javob berib sinfni boshqarish» bilan adashtirmang."),
    dict(t='tf', h="Rostmi?", items=[["«Bag'rikenglik va hayotga tayyorgarlik» — IV soha", True, ""], ["«Tahdid va favqulodda vaziyatlarni tushuntirish» — IV soha", False, "III — xavfsiz muhit."], ["«O'zini-o'zi boshqarish organlarini qo'llab-quvvatlash» — IV soha", True, ""]]),
    dict(t='multi', q="Qaysilari III (xavfsiz muhit) sohasiga kiradi?", o=["Individuallashtirilgan ish", "Media xavfsizligi", "Madaniy va bo'sh vaqtni tashkil qilish", "Tenglik"], a=[0, 1, 3], e="Bo'sh vaqtni tashkil qilish — IV."),
])
ex('m8-3', [
    dict(t='tf', h="Rostmi?", items=[["«Bahoni asoslash» — V soha", True, ""], ["«Ochiq dars o'tkazish» — V soha", False, "VI — kasbiy o'sish."], ["«Tegishli soha mutaxassislari bilan maslahatlashish» — V sohada ham bor", True, "Qiyinchiliklar bo'yicha."]]),
    dict(t='quiz', q="O'qituvchi nazorat natijasini tahlil qilib, tayyor dars rejasidagi mashqlarni shunga ko'ra o'zgartirdi. Qaysi soha?", o=["Baholash va qayta aloqa (V)", "Rejalashtirish (I)", "Samaradorlik (II)", "O'z-o'zini rivojlantirish (VI)"], a=0, lvl='qiyin',
         e="Tayyor rejada tahlil natijasidan foydalanish — V. Yangi reja tuzilsa — I."),
    dict(t='order', h="V soha paroli", items=["Baholash", "Diagnostika", "Kuzatuv", "Yutuq tahlili", "Qiyinchilik", "Maslahat", "Qayta aloqa"]),
])
ex('m8-4', [
    dict(t='quiz', q="«Jamoada ishlash» qaysi sohada?", o=["Hamkorlik (VII)", "O'z-o'zini rivojlantirish (VI)", "Samaradorlik (II)", "Tarbiya (IV)"], a=0, lvl='qiyin', e="Hamkasblar bilan jamoada ishlash — VII."),
    dict(t='input', q="Kasb standartida nechta soha bor?", ans=['7'], num=True, hint="Rejadan hamkorlikkacha.", e="7 ta soha."),
])

# ---------------- 10-modul (pedagogika) ----------------
ex('m9-1', [
    dict(t='match', h="Didaktika asoslari", pairs=[["Ta'lim funksiyalari", "ta'limiy, tarbiyaviy, rivojlantiruvchi"], ["Didaktikaning savollari", "nimani? qanday? nima uchun o'qitish?"], ["Ta'lim mazmuni", "DTS, o'quv reja, o'quv dasturi, darslikda belgilanadi"], ["Ta'lim jarayonining ikki tomoni", "o'qitish (o'qituvchi) va o'qish (o'quvchi)"]]),
    dict(t='order', h="Bilim → malaka", p="O'zlashtirish bosqichlarini tartiblang.", items=["Bilim — biladi", "Ko'nikma — qo'llay oladi", "Malaka — avtomatik, o'ylamay bajaradi"], e="Klaviaturaga qaramay tez yozish — malaka."),
    dict(t='match', h="Nazoratning funksiyalari", pairs=[["Tashxis (diagnostika)", "yangi mavzudan oldin mavjud bilimni aniqlash"], ["Bashorat (prognoz)", "natijalar asosida kelgusi darajani oldindan ko'rish"], ["Korreksiya", "kamchiliklarni bartaraf etish, qo'shimcha mashq"]]),
    dict(t='quiz', q="«Turkiy guliston yoxud axloq» asari muallifi kim?", o=["Abdulla Avloniy", "Yan Amos Komenskiy", "Abu Nasr Forobiy", "K. D. Ushinskiy"], a=0, lvl='qiyin', e="Abdulla Avloniy (1913) — tarbiya haqidagi mashhur asar."),
], match=r"didaktika|funksiya|ta.lim mazmuni|ko.nikma|malaka|o.qitish va o.qish|Komenskiy|Avloniy|tashxis|bashorat|korreksiya|nazariya va amaliyot",
   top=['Didaktik tamoyillar', "Ta'lim metodlari va texnologiyalari"],
   sum_add=["Ta'lim funksiyalari: ta'limiy, tarbiyaviy, rivojlantiruvchi.", "Bilim → ko'nikma → malaka; nazorat: tashxis, bashorat, korreksiya."])

ex('m9-2', [
    dict(t='match', h="Grafik organayzerlar", pairs=[["T-jadval", "ikki qarama-qarshi tomon (afzallik / kamchilik)"], ["Venn diagrammasi", "o'xshash va farqli tomonlar"], ["Klaster", "tushunchalar tarmog'i"], ["Baliq skeleti", "muammo sabablari"]]),
    dict(t='quiz', q="O'qituvchi muammoni qo'ydi va uni yechish yo'lini o'zi fikrlab ko'rsatdi, o'quvchilar kuzatdi. Bu qaysi metod?", o=["Muammoli bayon", "Qisman izlanish", "Tadqiqot", "Reproduktiv"], a=0, lvl='qiyin',
         e="O'qituvchi o'zi yechsa — muammoli bayon; o'quvchilar bir qismini topsa — qisman izlanish."),
], match=r"organayzer|T-jadval|Debat|Laboratoriya|Ma.ruza|muammoli")

ex('m9-3', [
    dict(t='order', h="5E modeli", items=["Engage — jalb qilish", "Explore — izlanish", "Explain — tushuntirish", "Elaborate — chuqurlashtirish", "Evaluate — baholash"]),
    dict(t='classify', h="5E ning qaysi bosqichi?", opts=['Engage', 'Explore', 'Explain'], items=[["«Telefon yuzingizni qanday taniydi?» savoli bilan boshlash", 0], ["Guruhlar parollarni onlayn vositada sinab ko'rdi", 1], ["O'qituvchi kuzatuvlar asosida qoidani tushuntirdi", 2]]),
    dict(t='quiz', q="Guruh ishida har o'quvchiga rol (yozuvchi, vaqt nazoratchisi, ma'ruzachi) berilishi nimani ta'minlaydi?", o=["Har bir a'zoning mas'uliyati va ishtirokini", "Faqat kuchli o'quvchining ishlashini", "O'qituvchining dam olishini", "Vaqtni cho'zishni"], a=0, lvl='qiyin', e="Rollar «yashirinib qolish»ning oldini oladi."),
], match=r"Engage|Explore|Explain|5E|rol|aralash .*guruh|guruhlarga|inklyuziv|differensial|aralash ta.lim|blended")

ex('m9-4', [
    dict(t='order', h="Blum darajalari", p="Pastdan yuqoriga bosing.", items=["Eslab qolish", "Tushunish", "Qo'llash", "Tahlil qilish", "Baholash", "Yaratish"]),
    dict(t='match', h="Baholash turi ↔ vaqti", pairs=[["Diagnostik", "mavzu boshida — nimani biladi?"], ["Formativ (shakllantiruvchi)", "jarayonda — qayta aloqa uchun"], ["Summativ (yakuniy)", "bo'lim oxirida — natija"]]),
    dict(t='tf', h="Rostmi?", items=[["Spetsifikatsiyada 50 savoldan 35 tasi «qo'llash» darajasida", True, "Bilish — 8, qo'llash — 35, mulohaza — 7."], ["«Tushuntiring» fe'li — eslab qolish darajasi", False, "Tushunish darajasi."], ["«Loyihalang va yarating» — eng yuqori daraja", True, ""]]),
    dict(t='input', q="Spetsifikatsiyaga ko'ra 50 savoldan nechtasi «mulohaza» darajasida?", ans=['7'], num=True, lvl='qiyin', hint="50 − 8 − 35.", e="50 − 8 − 35 = 7."),
])
ex('m9-5', [
    dict(t='tf', h="Rostmi?", items=[["Ikki fan o'qituvchilari birgalikda o'tkazgan dars — binar (integratsiyalashgan) dars", True, ""], ["Laboratoriya darsi — nazorat darsining turi", False, "Amaliy ko'nikma shakllantiruvchi dars."]]),
    dict(t='quiz', q="Butun dars davomida o'quvchilar topshiriqlar asosida Excel'da mustaqil ishladi, yangi mavzu berilmadi. Bu qaysi dars?", o=["Ko'nikma va malakalarni shakllantirish darsi", "Yangi bilim darsi", "Nazorat darsi", "Aralash dars"], a=0, lvl='qiyin', e="Amaliy ko'nikmani mustahkamlash — yangi bilim yo'q."),
], match=r"binar|integratsiya|ko.nikma va malaka|aralash .*dars|frontal|guruhli")
ex('m9-6', [
    dict(t='quiz', q="Darsning bir qismi sinfda yuzma-yuz, bir qismi onlayn platformada mustaqil o'tsa, bu qanday ta'lim?", o=["Aralash ta'lim (blended learning)", "Masofaviy ta'lim", "Inklyuziv ta'lim", "Frontal ta'lim"], a=0, lvl='qiyin', e="Yuzma-yuz + onlayn = aralash."),
])
ex('m9-7', [
    dict(t='match', h="Nutq sifati", pairs=[["Tembr", "ovozning o'ziga xos rangi"], ["Nutqning sofligi", "jargon va «anaqa» kabi ortiqcha so'zlarsiz"], ["Nutqning to'g'riligi", "adabiy til me'yorlariga mos"], ["Axloqiy madaniyat", "adolat, hurmat, qadr-qimmatni saqlash"]]),
    dict(t='quiz', q="O'qituvchi muhim joylarda sekinroq, oddiy joylarda tezroq gapiradi. Bu nutqning qaysi xususiyati?", o=["Temp (sur'at)", "Tembr", "Diksiya", "Intonatsiya"], a=0, lvl='qiyin', e="Gapirish tezligi — temp."),
], match=r"tembr|soflig|to.g.riligi|axloqiy madaniyat")


def apply(L):
    for lid, x in X.items():
        d = L[lid]
        idx = next((k for k, s in enumerate(d['slides']) if s['t'] == 'trap'), None)
        if idx is None:
            idx = next(k for k, s in enumerate(d['slides']) if s['t'] == 'sum')
        d['slides'][idx:idx] = x['slides']
        d['min'] = d['min'] + round(len(x['slides']) * 0.8)
        if x['match']:
            d['match'] = d['match'] + '|' + x['match'] if d['match'] != '.' else d['match']
        if x['top']:
            d['top'] = x['top']
        if x['secs']:
            d['secs'] = x['secs']
        if x['sum_add']:
            s = d['slides'][-1]; s['list'] = s['list'] + x['sum_add']
