"""8-modul: Kasb standarti (4 dars). Asos: foydalanuvchi bergan «Pedagogika va kasb standarti, 1-qism» konspekti (7 soha)."""
SEC = '9. Kasb standarti'
KS = "«Pedagogika va kasb standarti, 1-qism» konspekti (foydalanuvchi materiali)"
SOHA = ["O'quv jarayonini rejalashtirish", "Ta'lim samaradorligini ta'minlash", "Xavfsiz va rivojlantiruvchi ta'lim muhitini yaratish", "Tarbiyaviy faoliyatni tashkil etish",
        "O'zlashtirishni baholash va qayta aloqa", "O'z-o'zini rivojlantirish va kasbiy o'sish", "Hamkasblar va ota-onalar bilan hamkorlik"]


def add(L):
    common = dict(sec=SEC, top='Kasb standarti', mq=True)
    # ================= m8-1 =================
    L['m8-1'] = dict(
        title="Kasb standarti: 1–2-sohalar", min=12, exam='1–2 ta savol', spec=1, **common,
        match=r"rejalashtir|samaradorlik|erishimli|tarqatma|integratsiya|AKT|vaqtdan|motivatsiya|metakognitiv|loyiha ishi",
        goal="Kasb standartining 7 sohasini tartib bilan bilish; I (rejalashtirish) va II (samaradorlik) sohalarni farqlash.",
        book=[KS],
        slides=[
            dict(t='cover', icon='📋', h="Kasb standarti: 7 soha", p="Imtihonda 5 ta savol. Har biri bitta savol: «bu harakat qaysi sohaga tegishli?». Kalit — fe'lga qarash."),
            dict(t='order', h="7 soha tartibi", p="Sohalarni raqami bo'yicha bosing.", items=SOHA, e="Eslash: Reja → Samara → Xavfsiz → Tarbiya → Baho → O'sish → Hamkorlik."),
            dict(t='text', h="I. O'quv jarayonini rejalashtirish", list=["DTS asosida reja ishlab chiqish", "O'quvchiga qarab moslashtirish", "Fanlarni integratsiya qilib rejalashtirish", "Baholash natijasida dars rejasini ishlab chiqish",
                                                                         "Maqsadga mos usul va shaklni rejalashtirish", "Tarqatmani rejalashtirish", "Axborot texnologiyalarini (AKT) rejalashtirish"], p="Kalit fe'l: **rejalashtiradi, ishlab chiqadi** — hali dars boshlanmagan."),
            dict(t='text', h="II. Ta'lim samaradorligini ta'minlash", list=["Erishimli vazifa belgilash", "Mavzuga mos tarqatmadan **foydalanish**", "Vaqtdan oqilona foydalanish", "Ta'limiy muammoni hal qilishda AKTdan **foydalanish**",
                                                                         "Baholash natijasida samaradorlikni tahlil qilish", "Yoshga mos va faol usullar", "Hayotiy ko'nikma, loyiha ishi, metakognitiv strategiya, differensial yordam, motivatsiya"],
                 p="Kalit fe'l: **foydalanadi, qo'llaydi** — dars jarayonida."),
            dict(t='classify', h="Bir so'z — ikki soha", p="Tarqatma va AKT ikkala sohada ham bor. Farqi — fe'lda.", opts=['I-soha', 'II-soha'],
                 items=[["Tarqatmani rejalashtirish", 0], ["Mavzuga mos tarqatmadan foydalanish", 1], ["AKTni rejalashtirish", 0], ["Ta'limiy muammoni hal qilishda AKTdan foydalanish", 1]],
                 e="I — rejalashtirish, II — foydalanish."),
            dict(t='classify', h="Qaysi soha?", opts=['I. Rejalashtirish', 'II. Samaradorlik'],
                 items=[["Chorak rejasini ikki tez o'zlashtiruvchi o'quvchiga moslab tuzdi", 0], ["Darsda vaqtni taymer bilan oqilona taqsimladi", 1], ["Matematika bilan integratsiyalashgan dars rejaladi", 0],
                        ["O'quvchilarga erishimli aniq vazifalar qo'ydi", 1], ["Nazorat natijasiga qarab keyingi haftaning rejasini o'zgartirdi", 0], ["O'quvchilar qiziqishidan foydalanib motivatsiya qildi", 1]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="«Darsda vaqtdan oqilona foydalanish» — rejalashtirish", right="Vaqtdan foydalanish — II (samaradorlik) sohasining belgisi", p="Bazadagi savol: «Rejalashtirish sohasiga KIRMAYDI?» → «Darsda vaqtdan oqilona foydalanish»."),
            dict(t='quiz', q="O'qituvchi chorak boshida har mavzu uchun o'quvchilar erisha oladigan aniq vazifalarni belgiladi. Qaysi soha?", o=[SOHA[1], SOHA[0], SOHA[4], SOHA[5]], a=0, e="«Erishimli vazifa belgilash» — II soha ro'yxatida birinchi."),
            dict(t='sum', h="Xulosa", list=["7 soha: Reja, Samaradorlik, Xavfsiz muhit, Tarbiya, Baholash, O'sish, Hamkorlik.", "I — rejalashtiradi; II — foydalanadi, qo'llaydi.", "Tarqatma va AKT: I — reja, II — foydalanish.", "Vaqtdan foydalanish — II."]),
        ])

    # ================= m8-2 =================
    L['m8-2'] = dict(
        title="Kasb standarti: 3–4-sohalar", min=11, exam='1 ta savol', spec=1, **common,
        match=r"xavfsiz|tarbiya|nizo|teng imkoniyat|odob|qadriyat|o.zini-o.zi boshqarish|bag.rikenglik|masxara|favqulodda|media|ustav|bo.sh vaqt",
        goal="III (xavfsiz muhit) va IV (tarbiyaviy faoliyat) sohalarning tarkibini farqlash.",
        book=[KS],
        slides=[
            dict(t='cover', icon='🛡️', h="Xavfsiz muhit va tarbiya", p="Ikkalasi ham «o'quvchi uchun yaxshi muhit» haqida. Farqi — himoya va tarbiya."),
            dict(t='text', h="III. Xavfsiz va rivojlantiruvchi muhit", list=["Hurmat muhitini yaratish", "Jinsi, millati, dinidan qat'i nazar teng imkoniyat", "Nizoni hal qilish", "Xavfsizlik qoidalariga rioya qilishga yordam",
                                                                                  "Sinfdagi odob-axloq qoidalarini yaratish", "Tahdid va favqulodda vaziyatlarni tushuntirish", "Ehtiyojlarga javob berib sinfni boshqarish", "Individuallashtirilgan ish", "Axborot dunyosida (media) xavfsiz ishlash"]),
            dict(t='text', h="IV. Tarbiyaviy faoliyatni tashkil etish", list=["Ehtiyojlarga ko'ra tarbiya maqsadlarini belgilash", "Tarbiyaning zamonaviy shakllari", "Madaniyat va qadriyatlarni rivojlantirish", "Ustavga muvofiq qoidalarni belgilash",
                                                                                  "O'zini-o'zi boshqarish organlarini qo'llab-quvvatlash", "Madaniy va bo'sh vaqtni tashkil qilish", "Bag'rikenglik va hayotga tayyorgarlik", "Xavfsiz turmush tarzi madaniyati"]),
            dict(t='classify', h="III yoki IV?", opts=['III. Xavfsiz muhit', 'IV. Tarbiya'],
                 items=[["Bir bolani masxara qilish holatiga darhol aralashib, hurmat qoidasini muhokama qildi", 0], ["Sinf o'quvchilar kengashi (o'zini-o'zi boshqarish) faoliyatini qo'llab-quvvatladi", 1],
                        ["Yong'in xavfsizligi bo'yicha evakuatsiya mashqini tushuntirdi", 0], ["Milliy qadriyatlar haftaligini tashkil qildi", 1], ["Ijtimoiy tarmoqda shaxsiy ma'lumot himoyasini o'rgatdi", 0], ["Bo'sh vaqt uchun to'garak va tadbirlar uyushtirdi", 1]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="«Sinfdagi odob-axloq qoidalarini yaratish» — tarbiya", right="Odob-axloq qoidalarini yaratish — III (xavfsiz muhit)", p="Bazadagi savol: «Baholash sohasiga KIRMAYDI?» → odob-axloq qoidalari. Ular — III soha. IV da esa «ustavga muvofiq qoidalar»."),
            dict(t='tf', h="Rostmi?", items=[["Nizoni hal qilish — III soha", True, ""], ["Madaniy va bo'sh vaqtni tashkil qilish — III soha", False, "IV — tarbiyaviy faoliyat."], ["Media xavfsizligi — III soha", True, ""]]),
            dict(t='quiz', q="O'qituvchi turli millat o'quvchilariga guruh ishida teng imkoniyat yaratdi. Qaysi soha?", o=[SOHA[2], SOHA[3], SOHA[1], SOHA[6]], a=0, e="Teng imkoniyat — III soha."),
            dict(t='sum', h="Xulosa", list=["III — himoya: hurmat, tenglik, nizo, xavfsizlik, odob qoidalari, favqulodda, media.", "IV — tarbiya: qadriyat, ustav, o'zini-o'zi boshqarish, bo'sh vaqt, bag'rikenglik.", "Odob-axloq qoidalari — III; ustav qoidalari — IV."]),
        ])

    # ================= m8-3 =================
    L['m8-3'] = dict(
        title="Kasb standarti: 5–6-sohalar", min=11, exam='1 ta savol', spec=1, **common,
        match=r"baho|qayta aloqa|diagnostika|kuzat|qiyinchilik|rivojlantirish va kasbiy|kasbiy o.sish|malaka|ochiq dars|seminar|trening|uslubiy kengash|o.z faoliyat|adabiyot",
        goal="V (baholash va qayta aloqa) va VI (o'z-o'zini rivojlantirish) sohalarni farqlash.",
        book=[KS],
        slides=[
            dict(t='cover', icon='📈', h="Baholash va kasbiy o'sish", p="V soha — o'quvchining o'sishi, VI soha — o'qituvchining o'zining o'sishi."),
            dict(t='text', h="V. Baholash va qayta aloqa", list=["Turli baholash va diagnostika usullari", "Bilimlarni muntazam kuzatish", "Yutuqlarni tahlil qilish", "**Dars rejasida tahlil natijasidan foydalanish**", "Bahoni asoslash",
                                                                   "Baholash orqali o'qishga qiziqtirish", "Qiyinchiliklarni kuzatish va qayd etish", "Hamkasblar va mutaxassislar bilan qiyinchilik haqida maslahatlashish"]),
            dict(t='text', h="VI. O'z-o'zini rivojlantirish", list=["Malaka oshirish", "Fanga oid adabiyot", "Seminar va treninglar", "Uslubiy kengash", "Darslar tahlili", "Ochiq dars o'tkazish", "O'z faoliyatini baholash", "O'z ishida o'zgarish qilish"]),
            dict(t='classify', h="O'xshash jumlalar", p="Uchalasi ham «baholash natijasi» haqida. Sohasini toping.", opts=['I-soha', 'II-soha', 'V-soha'],
                 items=[["Baholash natijasida dars rejasini ishlab chiqish", 0], ["Dars rejasida tahlil natijasidan foydalanish", 2], ["Baholash natijasida samaradorlikni tahlil qilish", 1], ["Qiyinchilik haqida hamkasb bilan maslahatlashish", 2]],
                 e="I — natijadan YANGI reja tuziladi; V — natija TAYYOR rejada qo'llanadi; II — samaradorlik tahlil qilinadi."),
            dict(t='classify', h="V yoki VI?", opts=['V. Baholash', "VI. O'z-o'zini rivojlantirish"],
                 items=[["Har o'quvchiga yozma izoh va keyingi qadam bo'yicha tavsiya berdi", 0], ["Malaka oshirish kursini tamomladi", 1], ["Ochiq dars o'tkazib, hamkasblar fikrini oldi", 1],
                        ["Bahoni mezonlar asosida tushuntirib berdi", 0], ["O'z darsini videoga olib tahlil qildi", 1], ["Diagnostik test bilan bo'shliqlarni aniqladi", 0]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="«Hamkasblar bilan maslahatlashish» — doim VII soha", right="O'quvchi qiyinchiligi haqida maslahat — V; jamoada ishlash, ota-ona bilan hamkorlik — VII", p="Kim haqida va nima uchun maslahatlashilayotganiga qarang."),
            dict(t='quiz', q="«Baholash orqali o'qishga qiziqtirish» va «Motivatsiyalashda qiziqishlardan foydalanish» qaysi sohalarga tegishli?", o=["Birinchisi — V, ikkinchisi — II", "Ikkalasi — II", "Ikkalasi — V", "Birinchisi — II, ikkinchisi — V"], a=0, lvl='qiyin',
                 e="Baholash orqali — V (baholash); motivatsiya — II (samaradorlik)."),
            dict(t='sum', h="Xulosa", list=["V — o'quvchini baholash, kuzatish, tahlil, bahoni asoslash, qayta aloqa.", "VI — o'qituvchining o'zi: malaka, adabiyot, seminar, ochiq dars, o'zini baholash.", "I yangi reja tuzadi, V tayyor rejada natijadan foydalanadi."]),
        ])

    # ================= m8-4 =================
    L['m8-4'] = dict(
        title="Kasb standarti: 7-soha va takrorlash", min=11, exam='1 ta savol', spec=9, **common,
        match=r".", goal="VII (hamkorlik) sohasini bilish va barcha 7 sohani aralash vaziyatlarda farqlash.",
        book=[KS],
        slides=[
            dict(t='cover', icon='🤝', h="Hamkorlik va yakuniy takrorlash", p="Oxirgi soha — va barcha yetti sohani aralash mashq."),
            dict(t='text', h="VII. Hamkasblar va ota-onalar bilan hamkorlik", list=["Ota-onalarni ta'lim jarayoniga jalb qilish", "Ota-onalarni sinf va maktab hayotiga jalb qilish", "Ta'lim muhiti haqida qaror qabul qilishga jalb qilish",
                                                                                     "Ta'lim trayektoriyasini mutaxassislar bilan loyihalash", "Tarbiyaviy muammolarni pedagog va mutaxassislar bilan hal qilish", "Jamoada ishlash", "Mahalliy hamjamiyat (mahalla) bilan hamkorlik"]),
            dict(t='order', h="VII soha paroli", p="Konspektdagi tartibda bosing.", items=['Ota-ona', 'Sinf', 'Qaror', 'Mutaxassis', 'Tarbiya', 'Jamoa', 'Mahalla']),
            dict(t='classify', h="Aralash: qaysi soha?", opts=['I', 'II', 'III', 'IV', 'V', 'VI', 'VII'],
                 items=[["Mahalla bilan birga «Kitobxonlik kuni» o'tkazdi", 6], ["Ochiq dars o'tkazdi", 5], ["Nizoni hal qildi", 2], ["Tarqatmani rejalashtirdi", 0], ["Bahoni asoslab berdi", 4],
                        ["O'quvchilar kengashini qo'llab-quvvatladi", 3], ["Darsda faol usul qo'lladi", 1], ["Ota-onalarni sinf tadbiriga jalb qildi", 6]]),
            dict(t='match', h="«KIRMAYDI» savollari", pairs=[["Rejalashtirishga kirmaydi", "Darsda vaqtdan oqilona foydalanish"], ["Xavfsiz muhitga kirmaydi", "Ochiq dars o'tkazish"], ["Hamkorlikka kirmaydi", "Bahoni asoslash"],
                                                          ["Tarbiyaga kirmaydi", "Malaka oshirishdan o'tish"], ["Baholashga kirmaydi", "Sinfdagi odob-axloq qoidalarini yaratish"], ["O'sishga kirmaydi", "Ota-onalarni sinf tadbirlariga jalb qilish"]],
                 e="Har bir «begona» band boshqa sohaning tipik belgisi."),
            dict(t='tf', h="Rostmi?", items=[["Ota-onalarni sinf tadbirlariga jalb qilish — VII soha", True, ""], ["Jamoada ishlash — VI soha", False, "VII — hamkorlik."], ["Uslubiy kengashda qatnashish — VI soha", True, ""]]),
            dict(t='key', h="Yakuniy kalit", big="rejalashtiradi → I\nfoydalanadi → II\nhimoya qiladi → III\ntarbiyalaydi → IV\nbaholaydi → V\no'zini o'stiradi → VI\nbirga ishlaydi → VII", p="Vaziyatdagi asosiy fe'lni toping."),
            dict(t='sum', h="Xulosa", list=["VII: ota-ona, sinf, qaror, mutaxassis, tarbiya, jamoa, mahalla.", "Har sohaning kalit fe'li bor.", "«Kirmaydi» savolida begona bandning o'z sohasini toping."]),
        ])
