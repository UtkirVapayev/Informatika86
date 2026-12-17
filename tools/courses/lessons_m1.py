"""1-modul: Axborot va raqamli savodxonlik (6 dars). Hisoblar shu yerda tekshiriladi."""
import math

SEC = '1. Axborot va raqamli savodxonlik'
B5 = "5-sinf (Kamaltdinova, Sayfurov, 2020)"
B7 = "7-sinf (Fayziyeva, Sayfurov, Atamuratov, 2021)"
B7b = "7-sinf (Boltayev, Mahkamov, 2017)"
B6 = "6-sinf (Fayziyeva, Sayfurov va b., 2021)"


def add(L):
    # ================= m1-1 =================
    L['m1-1'] = dict(
        title="Axborot va uning xossalari", min=10, exam='1 ta savol', sec=SEC, top="Axborot, kodlash, o'lchov birliklari", spec=3,
        match=r"axborot(ning)? (xossa|turi|turlari)|xossa|ishonchli|dolzarb|to.liq|aniq|foydali|tushunarli|ma.lumot|bilim|informatika fani|amallar",
        goal="Axborot, ma'lumot va bilim farqini, axborot xossalari va ustidagi amallarni bilish.",
        book=[f"{B5}, 2–3-darslar, 10–17-betlar", f"{B7b}, 1–2-darslar, 4–16-betlar", "10–11-sinf (P. Long, S. Lawrey), 1-bob, 7-bet"],
        slides=[
            dict(t='cover', icon='💡', h="Axborot nima?", p="«25» — bu shunchaki son. «Ertaga havo +25°» — bu axborot. Farqni topamiz."),
            dict(t='text', h="Ma'lumot → axborot → bilim", list=["**Ma'lumot** — ma'nosi berilmagan faktlar, belgilar: 25, «Toshkent».", "**Axborot** — ma'no berilgan, kontekstga qo'yilgan ma'lumot: «Toshkentda ertaga +25°».",
                                                                   "**Bilim** — tushunilgan, qo'llay oladigan axborot: «+25° — yengil kiyinaman»."]),
            dict(t='match', h="Xossa ↔ misol", pairs=[["Ishonchli", "rasmiy manbadan, tekshirilgan"], ["Dolzarb", "hozirgi vaqtga mos, eskirmagan"], ["To'liq", "qaror qabul qilish uchun yetarli"],
                                                     ["Aniq", "noaniq so'zlarsiz, raqamlar bilan"], ["Tushunarli", "qabul qiluvchi tilida, sodda"], ["Foydali (qimmatli)", "vazifani hal qilishga yordam beradi"]],
                 e="Imtihonda xossa doim vaziyat orqali so'raladi."),
            dict(t='classify', h="Qaysi xossa buzilgan?", opts=['Dolzarblik', "To'liqlik", 'Tushunarlilik', 'Ishonchlilik'],
                 items=[["O'tgan yilgi dars jadvali bo'yicha darsga keldi", 0], ["E'londa yig'ilish kuni bor, soati yo'q", 1], ["5-sinfga yo'riqnoma ingliz tilida berildi", 2], ["Noma'lum kanaldagi «imtihon bekor» xabari", 3]]),
            dict(t='text', h="Axborot ustidagi amallar", list=["**Yig'ish** — kuzatish, so'rovnoma, qidirish", "**Saqlash** — daftar, disk, bulut", "**Qayta ishlash** — hisoblash, saralash, tahlil",
                                                                "**Uzatish** — manba → kanal → qabul qiluvchi", "**Himoyalash** — parol, zaxira nusxa"]),
            dict(t='order', h="Uzatish sxemasi", p="Axborot uzatish zanjirini tartiblang.", items=['Manba', 'Kodlovchi', 'Aloqa kanali', 'Dekodlovchi', 'Qabul qiluvchi'],
                 e="Masalan: o'qituvchi → telefon (kodlash) → mobil tarmoq → telefon → o'quvchi."),
            dict(t='tf', h="Rostmi?", items=[["Axborotni qabul qilish usuli bo'yicha turlari: ko'rish, eshitish, hid, ta'm, sezish orqali", True, ""], ["Bit — axborotning eng kichik o'lchov birligi", True, ""],
                                              ["Ma'lumot va axborot har doim bir xil narsa", False, "Ma'lumot ma'no berilgandagina axborotga aylanadi."]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="Eski, lekin to'g'ri axborot — ishonchsiz", right="Eski axborot — dolzarb emas; noto'g'ri yoki manbasi shubhali — ishonchsiz", p="«Vaqt» so'zi bo'lsa — dolzarblik; «manba» yoki «yolg'on» bo'lsa — ishonchlilik."),
            dict(t='sum', h="Xulosa", list=["Ma'lumot + ma'no = axborot; tushunilgan axborot = bilim.", "Xossalar: ishonchli, dolzarb, to'liq, aniq, tushunarli, foydali.", "Amallar: yig'ish, saqlash, qayta ishlash, uzatish, himoyalash.", "Uzatish: manba → kanal → qabul qiluvchi."]),
        ])

    # ================= m1-2 =================
    assert 3 * 1024 * 8 == 24576 and 2 ** 13 // 8 // 1024 == 1 and 16 * 1024 * 1024 * 8 == 2 ** 27
    assert math.ceil(math.log2(33)) == 6 and math.ceil(math.log2(100)) == 7 and 2 ** 5 == 32
    assert 512 * 1024 // 8 == 65536
    L['m1-2'] = dict(
        title="O'lchov birliklari", min=11, exam='1 ta savol', sec=SEC, top="Axborot, kodlash, o'lchov birliklari", spec=2,
        match=r"bayt|bit\b|Kbayt|Mbayt|Gbayt|Tbayt|2\^|2⁽|nechta (bit|bayt)|alifbo|Xartli|N\s*=\s*2",
        goal="bit, bayt, Kbayt… o'rtasida o'tkazish va N = 2ⁱ (Xartli) formulasini qo'llash.",
        book=[f"{B5}, 4-dars, 18-bet", f"{B7}, 5-dars, 21-bet"],
        slides=[
            dict(t='cover', icon='📏', h="Bitdan terabaytgacha", p="Butun qoida bitta zinapoyada: 8 dan keyin hamma joyda 1024."),
            dict(t='key', h="Zinapoya", big="1 bayt = 8 bit\n1 Kbayt = 1024 bayt\n1 Mbayt = 1024 Kbayt\n1 Gbayt = 1024 Mbayt\n1 Tbayt = 1024 Gbayt", p="Kattaga o'tish — bo'lish, kichikka o'tish — ko'paytirish. 1024 = 2¹⁰."),
            dict(t='order', h="Kichikdan kattaga", items=['bit', 'bayt', 'Kbayt', 'Mbayt', 'Gbayt', 'Tbayt']),
            dict(t='input', q="3 Kbayt necha bit?", ans=['24576'], num=True, hint="Avval baytga (×1024), keyin bitga (×8).", e="3 · 1024 · 8 = 24 576 bit."),
            dict(t='match', h="Daraja ko'rinishida", pairs=[["1 Kbayt", "2¹³ bit"], ["1 Mbayt", "2²³ bit"], ["16 Mbayt", "2²⁷ bit"], ["1 Gbayt", "2³⁰ bayt"]],
                 e="1 Kbayt = 2¹⁰ bayt = 2¹⁰ · 2³ bit = 2¹³ bit. Darajalar qo'shiladi."),
            dict(t='text', h="Xartli formulasi: N = 2ⁱ", p="**N** — mumkin bo'lgan belgilar (hodisalar) soni, **i** — bitta belgi uchun bitlar soni. N ikkining darajasi bo'lmasa, **yuqoriga yaxlitlaymiz**: 33 harf uchun 2⁵ = 32 yetmaydi → i = 6 bit."),
            dict(t='input', q="Alifboda 100 ta belgi bor. Bitta belgi necha bit bilan kodlanadi?", ans=['7'], num=True, hint="2⁶ = 64 — yetmaydi, 2⁷ = 128.", e="i = 7 bit (64 < 100 ≤ 128)."),
            dict(t='quiz', q="32 belgili alifboda yozilgan 200 belgili xabar hajmi qancha?", o=['1000 bit', '6400 bit', '200 bayt', '125 bayt'], a=0, e="32 = 2⁵ → i = 5 bit; 200 · 5 = 1000 bit (= 125 bayt). 125 bayt ham to'g'ri qiymat, lekin variantlarda birinchisi bitda — ikkisi teng!", lvl='qiyin'),
            dict(t='tf', h="Rostmi?", items=[["1 Kbayt = 1000 bayt", False, "Informatikada 1024 bayt."], ["512 Kbit = 64 Kbayt", True, "512 : 8 = 64."], ["Ikki belgili alifboda bitta belgi 1 bit", True, "2 = 2¹."]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="bit → bayt uchun 1024 ga bo'lish", right="bit → bayt: 8 ga; qolgan barcha qadamlar: 1024 ga", p="Bit va bayt orasida 8, qolganlarida 1024."),
            dict(t='sum', h="Xulosa", list=["1 bayt = 8 bit; keyingilar 1024 dan.", "Kattaga — bo'lish, kichikka — ko'paytirish.", "N = 2ⁱ; N darajadan katta bo'lsa — yuqoriga yaxlitlash.", "Xabar hajmi = belgilar soni × i."]),
        ])
    # 125 bayt variant ham to'g'ri bo'lib qolmasligi uchun o'zgartiramiz
    L['m1-2']['slides'][7] = dict(t='quiz', q="32 belgili alifboda yozilgan 200 belgili xabar hajmi qancha?", o=['1000 bit', '6400 bit', '200 bayt', '32 bayt'], a=0,
                                  e="32 = 2⁵ → i = 5 bit; 200 · 5 = 1000 bit (125 bayt).", lvl='qiyin')
    assert 200 * 5 == 1000

    # ================= m1-3 =================
    w = 'Informatika'
    assert len(w) * 8 == 88 and len('Salom dunyo') * 16 == 176
    assert ord('A') == 65 and ord('a') == 97 and ord('0') == 48 and chr(ord('D') + 32) == 'd'
    L['m1-3'] = dict(
        title="Kodlash: ASCII va Unicode", min=10, exam='1 ta savol', sec=SEC, top="Axborot, kodlash, o'lchov birliklari", spec=1,
        match=r"ASCII|Unicode|UTF|kodla|kod jadval|KOI|Windows-1251|belgi kodi",
        goal="Matn hajmini kodlash jadvaliga qarab hisoblash va ASCII kodlari qonuniyatini bilish.",
        book=[f"{B7}, 6-dars «Matnli axborotlarni kodlash», 26-bet", f"{B7b}, 3-dars, 17-bet"],
        slides=[
            dict(t='cover', icon='🔣', h="Harflar qanday son bo'ladi?", p="Kompyuter faqat sonni biladi. Har bir harfga son beradigan jadval — kodlash jadvali."),
            dict(t='match', h="Jadval ↔ bir belgi", pairs=[["ASCII", "8 bit (1 bayt)"], ["Unicode (UTF-16)", "16 bit (2 bayt)"], ["UTF-32", "32 bit (4 bayt)"]],
                 e="ASCII ning asosiy qismi 7 bitli (128 belgi), kengaytirilgani — 8 bit (256 belgi)."),
            dict(t='input', q="«Informatika» so'zi ASCII da necha bit joy egallaydi?", ans=['88'], num=True, hint="11 harf × 8 bit.", e="11 · 8 = 88 bit."),
            dict(t='input', q="«Salom dunyo» (probel bilan) Unicode'da (16 bit) necha bit?", ans=['176'], num=True, hint="Probel ham belgi: 11 belgi.", e="11 · 16 = 176 bit = 22 bayt."),
            dict(t='key', h="ASCII qonuniyati", big="'0' = 48   'A' = 65   'a' = 97\nkichik = katta + 32", p="Harflar alifbo tartibida ketma-ket: 'B' = 66, 'C' = 67… Raqamlar ham ketma-ket: '5' = 53."),
            dict(t='input', q="'D' harfining ASCII kodi 68. 'd' ning kodi nechaga teng?", ans=['100'], num=True, hint="Kichik harf = katta + 32.", e="68 + 32 = 100."),
            dict(t='quiz', q="Matn KOI-8 (8 bit) dan Unicode (16 bit) ga o'tkazilganda hajmi 480 bitga oshdi. Matnda nechta belgi bor?", o=['60', '30', '480', '240'], a=0, e="Har belgi 8 bitga oshadi: 480 : 8 = 60 belgi.", lvl='qiyin'),
            dict(t='tf', h="Rostmi?", items=[["Unicode dunyodagi deyarli barcha yozuvlarni (lotin, kirill, arab, xitoy) sig'diradi", True, ""], ["Probel kodlashda hisobga olinmaydi", False, "Probel ham belgi, uning ham kodi bor (ASCII da 32)."],
                                              ["ASCII'da 'a' kodi 'A' kodidan katta", True, "97 > 65."]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="Faqat harflarni sanash", right="Probel, tinish belgilari va qo'shtirnoqlar ham belgi", p="Belgilarni sanagandan keyin bir marta qayta tekshiring."),
            dict(t='sum', h="Xulosa", list=["ASCII — 8 bit, Unicode (UTF-16) — 16 bit.", "Matn hajmi = belgilar (probellar bilan) × bit.", "'0'=48, 'A'=65, 'a'=97; kichik = katta + 32.", "Kodlash almashsa: farq × belgilar soni."]),
        ])

    # ================= m1-4 =================
    v1 = 256 * 128 * 8 // 8 // 1024; assert v1 == 32
    v2 = 640 * 480 * 24 // 8 // 1024; assert v2 == 900
    snd = 44100 * 16 * 2 * 10 // 8; assert snd == 1764000
    assert 2 ** (16 // 2) == 256  # ranglar 16 bitdan 8 bitga
    L['m1-4'] = dict(
        title="Grafik va tovush hajmi", min=12, exam='1 ta savol', sec=SEC, top=["Axborot, kodlash, o'lchov birliklari", 'Grafika', 'Grafika (Photoshop, Paint, Corel...)'],
        secs=[SEC, '5. Grafika va veb'], spec=1,
        match=r"piksel|rang(li)? palitra|\d+ rang|ranglar soni|chastota|diskretlash|stereo|mono|razryad|kGs|Gts|tovush fayl|audio",
        goal="Rastr rasm va tovush fayli hajmini formulalar bilan hisoblash.",
        book=[f"{B7}, 7-dars (29-bet) va 8-dars (34-bet)"],
        slides=[
            dict(t='cover', icon='🖼️', h="Rasm va tovush necha bayt?", p="Ikki formula — o'nlab imtihon savoli. Trenajyorda o'zingiz sinab ko'rasiz."),
            dict(t='key', h="Rasm formulasi", big="V = kenglik × balandlik × i\nranglar soni N = 2ⁱ", p="i — bitta piksel uchun bitlar (rang chuqurligi). 256 rang → 8 bit, 2²⁴ rang (True Color) → 24 bit."),
            dict(t='try', w='imgvol', w0=2, h0=1, n0=3, h="Rasm hajmi trenajyori", p="O'lcham va ranglar sonini o'zgartiring. Ranglar 2 baravar oshsa, hajm qanchaga o'zgaradi?"),
            dict(t='input', q="256 × 128 piksel, 256 rangli rasm hajmi necha Kbayt?", ans=['32'], num=True, hint="256 rang → 8 bit = 1 bayt piksel uchun.", e="256 · 128 · 1 bayt = 32 768 bayt = 32 Kbayt."),
            dict(t='input', q="640 × 480 piksel, 24 bitli rasm hajmi necha Kbayt?", ans=['900'], num=True, hint="24 bit = 3 bayt.", e="640 · 480 · 3 = 921 600 bayt = 900 Kbayt."),
            dict(t='quiz', q="Rasm 65 536 rangdan 256 rangga o'tkazildi. Hajmi necha marta kamayadi?", o=['2', '256', '8', '16'], a=0, e="65 536 = 2¹⁶ → 16 bit; 256 = 2⁸ → 8 bit. 16 : 8 = 2 marta.", lvl='qiyin'),
            dict(t='key', h="Tovush formulasi", big="V = chastota × razryad × kanallar × vaqt", p="Chastota — sekundiga o'lchovlar (Gs), razryad — bitta o'lchov bitlari, kanallar: mono = 1, stereo = 2."),
            dict(t='input', q="10 sekundlik stereo yozuv: 44 100 Gs, 16 bit. Hajmi necha bayt?", ans=['1764000', '1 764 000'], num=True, hint="44 100 · 16 · 2 · 10, so'ng 8 ga bo'ling.", e="44 100 · 16 · 2 · 10 = 14 112 000 bit = 1 764 000 bayt."),
            dict(t='tf', h="Rostmi?", items=[["Stereo yozuv mono yozuvdan 2 marta katta", True, ""], ["Ranglar soni 2 marta ortsa, hajm ham 2 marta ortadi", False, "i atigi 1 bitga ortadi: 8 → 9 bit."],
                                              ["Diskretlash chastotasi ortsa, ovoz sifati va hajmi ortadi", True, ""]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="256 rang → 256 bit piksel uchun", right="256 rang → log₂256 = 8 bit", p="Formulaga ranglar soni emas, uning darajasi (i) qo'yiladi."),
            dict(t='sum', h="Xulosa", list=["Rasm: V = W × H × i, N = 2ⁱ.", "Tovush: V = chastota × razryad × kanal × vaqt.", "Avval bitda hisoblang, oxirida baytga (: 8) va Kbaytga (: 1024)."]),
        ])

    # ================= m1-5 =================
    assert 512 * 1024 * 8 / (512 * 1024) == 8
    assert 640 * 480 * 24 / 57600 == 128
    assert 2 * 1024 * 8 / 256 == 64
    L['m1-5'] = dict(
        title="Uzatish tezligi", min=10, exam='1 ta savol', sec=SEC, top=["Axborot, kodlash, o'lchov birliklari", 'Tarmoqlar va Internet', 'Grafika (Photoshop, Paint, Corel...)'],
        secs=[SEC, '6. Tarmoqlar', '5. Grafika va veb'], spec=1,
        match=r"bit/s|bit/sek|Kbit/s|Mbit/s|uzatish (vaqti|tezligi)|uzatil|modem|siqish koeffitsient",
        goal="t = V / v formulasi bilan uzatish vaqti, hajmi yoki tezligini birliklarni to'g'ri moslab hisoblash.",
        book=[f"{B7}, 5-dars, 21-bet", "11-sinf (Xaytullayeva, Fayziyeva va b., 2021), 22–23-darslar, 146-bet"],
        slides=[
            dict(t='cover', icon='🚀', h="Qancha vaqtda yuklanadi?", p="Fizikadagi «yo'l = tezlik × vaqt» ning o'zi. Faqat birliklarga ehtiyot bo'lamiz."),
            dict(t='key', h="Formula", big="V = v × t\nt = V / v", p="**V** — hajm (bit), **v** — tezlik (bit/s), **t** — vaqt (s). Eng muhim qadam: hajm va tezlikni **bir xil birlikka** keltirish."),
            dict(t='steps', h="Namuna", p="512 Kbayt fayl 512 Kbit/s kanal orqali uzatiladi. Qancha vaqt ketadi?", steps=[
                {'p': "Hajmni Kbit ga o'tkazamiz: 512 Kbayt × 8 = 4096 Kbit"}, {'p': "t = 4096 Kbit : 512 Kbit/s = **8 s**"}, {'p': "Javob: 8 sekund. Bayt va bit farqi — 8 marta!", 'ok': True}]),
            dict(t='input', q="2 Kbayt fayl 256 bit/s tezlikda necha sekundda uzatiladi?", ans=['64'], num=True, hint="2 Kbayt = 2 · 1024 · 8 bit.", e="16 384 bit : 256 = 64 s."),
            dict(t='input', q="57 600 bit/s modem 640 × 480, 2²⁴ rangli rasmni necha sekundda uzatadi?", ans=['128'], num=True, hint="Avval rasm hajmi bitda: 640 · 480 · 24.", e="7 372 800 : 57 600 = 128 s.", lvl='qiyin'),
            dict(t='quiz', q="Tezlik 1 Mbit/s. 1 daqiqada necha Mbayt uzatiladi?", o=['7,5 Mbayt', '60 Mbayt', '8 Mbayt', '480 Mbayt'], a=0, e="60 s · 1 Mbit/s = 60 Mbit = 60 : 8 = 7,5 Mbayt."),
            dict(t='text', h="Siqish (arxivlash)", p="**Siqish koeffitsienti** = asl hajm : siqilgan hajm. Koeffitsient 4, arxiv 300 Kbayt bo'lsa, asl fayl 1200 Kbayt. Siqilgan faylni uzatish tezroq."),
            dict(t='tf', h="Rostmi?", items=[["Tezlik 2 marta ortsa, vaqt 2 marta kamayadi", True, ""], ["Mbit/s va Mbayt/s bir xil", False, "1 Mbayt/s = 8 Mbit/s."], ["Siqish koeffitsienti qancha katta bo'lsa, arxiv shuncha kichik", True, ""]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="Kbayt hajmni Kbit/s tezlikka to'g'ridan-to'g'ri bo'lish", right="Avval ikkalasini bitga (yoki bir xil birlikka) keltirish", p="Javob 8 marta xato chiqsa — aynan shu tuzoq."),
            dict(t='sum', h="Xulosa", list=["t = V / v.", "Birliklarni tenglang: bayt × 8 = bit.", "Rasm hajmini avval hisoblab, keyin vaqtni toping.", "Siqish koeffitsienti = asl : siqilgan."]),
        ])

    # ================= m1-6 =================
    L['m1-6'] = dict(
        title="Raqamli madaniyat va mualliflik huquqi", min=10, exam='1 ta savol', sec=SEC, top="Axborot, kodlash, o'lchov birliklari", spec=1,
        match=r"mualliflik|litsenziya|Creative|plagiat|raqamli (savodxonlik|madaniyat|iz|tengsizlik)|elektron raqamli imzo|ERI|axloq|etiket|pirat|ochiq kodli|freeware|shareware",
        goal="Mualliflik huquqi, litsenziya turlari, raqamli iz va raqamli etiketni bilish.",
        book=[f"{B6}, 22-dars «Axborot bilan ishlash madaniyati va mualliflik huquqi», 102-bet", "10–11-sinf (P. Long, S. Lawrey), 5-bob (77-bet) va 12-bob (216-bet)"],
        slides=[
            dict(t='cover', icon='©️', h="Raqamli dunyoda odob", p="Internetdagi narsa «hammaniki» emas. Qachon olish mumkin, qachon yo'q — shuni o'rganamiz."),
            dict(t='match', h="Dastur litsenziyasi", pairs=[["Tijoriy (proprietary)", "pullik, kodi yopiq"], ["Freeware", "bepul, lekin kodi yopiq"], ["Shareware", "sinov muddati, keyin to'lov"], ["Ochiq kodli (open source)", "kodi ochiq, o'zgartirish mumkin"]]),
            dict(t='match', h="Creative Commons belgilari", pairs=[["BY", "muallifni ko'rsatish shart"], ["NC", "tijoriy maqsadda emas"], ["ND", "o'zgartirmasdan"], ["SA", "xuddi shu litsenziya bilan tarqatish"]],
                 e="CC BY-NC — muallif ko'rsatilsa, notijoriy foydalanish mumkin."),
            dict(t='classify', h="Ruxsat bormi?", opts=['Mumkin', 'Mumkin emas'],
                 items=[["CC BY rasmni muallifini yozib taqdimotga qo'yish", 0], ["Pullik dasturni «crack» qilib o'rnatish", 1], ["Boshqa maqoladan manbasiz paragraf ko'chirish", 1],
                        ["Kitobdan qisqa iqtibosni manba bilan keltirish", 0], ["CC BY-NC rasmni sotiladigan mahsulotga qo'yish", 1]]),
            dict(t='text', h="Raqamli iz va etiket", list=["**Raqamli iz** — internetda qoldirgan barcha harakatlar (postlar, izohlar, qidiruvlar). Uni o'chirish qiyin.", "**Raqamli etiket** — onlayn muloqot odobi: hurmat, KATTA HARF bilan «baqirmaslik», shaxsiy ma'lumotni so'ramaslik.",
                                                         "**Raqamli tengsizlik** — texnologiyaga ega bo'lganlar va bo'lmaganlar o'rtasidagi farq.", "**Elektron raqamli imzo (ERI)** — elektron hujjatni qog'oz hujjat bilan teng kuchli qiladi."]),
            dict(t='tf', h="Rostmi?", items=[["Mualliflik huquqi asar yaratilgan paytdan paydo bo'ladi, ro'yxatdan o'tish shart emas", True, ""], ["Internetda ochiq turgan har qanday rasm erkin foydalanish uchun", False, "Ochiq turishi — ruxsat degani emas."],
                                              ["Plagiat — boshqa birovning ishini o'ziniki qilib ko'rsatish", True, ""]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="Freeware = ochiq kodli", right="Freeware — faqat bepul; ochiq kodli — kodi ochiq (bepul bo'lishi ham shart emas)", p="«Bepul» va «ochiq» — turli tushunchalar."),
            dict(t='sum', h="Xulosa", list=["Litsenziyalar: tijoriy, freeware, shareware, ochiq kodli.", "CC: BY — muallif, NC — notijoriy, ND — o'zgartirmaslik, SA — xuddi shunday tarqatish.", "Raqamli iz, etiket, tengsizlik, ERI.", "Iqtibos — manba bilan; plagiat — taqiqlangan."]),
        ])
