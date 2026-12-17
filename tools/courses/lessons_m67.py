"""6-modul: Tarmoqlar (3 dars) va 7-modul: Xavfsizlik va raqamli xizmatlar (3 dars)."""
import ipaddress, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../visual'))
from gen_misc import topo_svg

S6 = '6. Tarmoqlar'
S7 = '7. Xavfsizlik va raqamli xizmatlar'
B11 = "11-sinf (Xaytullayeva, Fayziyeva va b., 2021)"
B8 = "8-sinf (M. Fayziyeva, Sayfurov va b.)"


def caesar(t, k):
    A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    return ''.join(A[(A.index(c) + k) % 26] if c in A else c for c in t)


def add(L):
    # ================= m6-1 =================
    L['m6-1'] = dict(
        title="Tarmoq turlari, topologiya va uskunalar", min=11, exam='1 ta savol', sec=S6, top='Tarmoqlar va Internet', spec=2,
        match=r"topologiya|yulduz|halqa|shina|to.r|LAN|MAN|WAN|PAN|lokal|global|kommutator|switch|marshrutizator|router|modem|konsentrator|hub|kabel|optik|Wi-?Fi|Bluetooth|kirish nuqtasi|mijoz-server|peer",
        goal="Tarmoq turlarini, topologiyalarni rasmdan va tarmoq uskunalari vazifasini bilish.",
        book=[f"{B11}, 19–25-darslar, 129–171-betlar", "10–11-sinf (P. Long, S. Lawrey), 13-bob, 227-bet"],
        slides=[
            dict(t='cover', icon='🕸️', h="Tarmoqlar", p="Ikki kompyuter sim bilan ulandi — bu allaqachon tarmoq. Qanday ulanishi va nima bilan ulanishini o'rganamiz."),
            dict(t='order', h="Qamrov bo'yicha", p="Kichikdan kattaga bosing.", items=['PAN — shaxsiy (Bluetooth)', 'LAN — lokal (sinf, maktab)', 'MAN — shahar', 'WAN — global (Internet)']),
            dict(t='text', h="Topologiyalar", svg=topo_svg('star'), list=["**Yulduz** — hammasi markaziy qurilmaga (kommutator). Bitta kabel uzilsa, faqat o'sha kompyuter uziladi.", "**Halqa** — har biri ikki qo'shnisiga, aylana bo'ylab.",
                                                                       "**Shina** — hammasi bitta umumiy kabelga.", "**To'r (mesh)** — ko'p yo'lli, eng ishonchli."]),
            dict(t='quiz', q="Rasmdagi topologiya qanday ataladi?", svg=topo_svg('ring'), o=['Halqa', 'Yulduz', 'Shina', 'Daraxt'], a=0, e="Kompyuterlar aylana bo'ylab ketma-ket ulangan — halqa."),
            dict(t='quiz', q="Rasmdagi topologiya qanday ataladi?", svg=topo_svg('bus'), o=['Shina', 'Halqa', "To'r", 'Yulduz'], a=0, e="Barchasi bitta umumiy kabelga ulangan — shina."),
            dict(t='match', h="Uskuna ↔ vazifa", pairs=[["Kommutator (switch)", "lokal tarmoqda kompyuterlarni ulaydi, paketni kerakli portga yuboradi"], ["Marshrutizator (router)", "turli tarmoqlarni bog'laydi, yo'l tanlaydi"],
                                                     ["Modem", "raqamli signalni analog signalga va aksincha o'giradi"], ["Kirish nuqtasi", "simsiz (Wi-Fi) ulanish beradi"], ["Tarmoq kartasi", "kompyuterni tarmoqqa ulaydi (MAC-manzil)"]]),
            dict(t='match', h="Uzatish muhiti", pairs=[["O'ralgan juft (UTP)", "eng keng tarqalgan lokal tarmoq kabeli"], ["Optik tola", "yorug'lik, eng tez va shovqinga chidamli"], ["Koaksial kabel", "markaziy simli, eski tarmoq va TV"], ["Radio (Wi-Fi)", "simsiz"]]),
            dict(t='tf', h="Rostmi?", items=[["Mijoz-server arxitekturasida brauzer — mijoz", True, ""], ["Bir rangli tarmoqda (peer-to-peer) maxsus server bo'lmaydi", True, ""],
                                              ["Shina topologiyasida asosiy kabel uzilsa, tarmoq ishlashda davom etadi", False, "Butun tarmoq ishdan chiqadi."]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="Kommutator va marshrutizator bir xil", right="Kommutator — bitta tarmoq ichida; marshrutizator — tarmoqlar orasida", p="Uydagi «Wi-Fi router» aslida router + kommutator + kirish nuqtasi birlashmasi."),
            dict(t='sum', h="Xulosa", list=["PAN < LAN < MAN < WAN.", "Yulduz, halqa, shina, to'r, daraxt.", "Switch — ichkarida, router — tarmoqlar orasida, modem — signal o'giradi.", "Optik tola — eng tez va ishonchli."]),
        ])

    # ================= m6-2 =================
    n1 = ipaddress.ip_interface('192.168.10.77/26'); assert str(n1.network.network_address) == '192.168.10.64' and str(n1.network.broadcast_address) == '192.168.10.127' and n1.network.num_addresses - 2 == 62
    assert str(ipaddress.ip_interface('172.16.40.10/16').network.network_address) == '172.16.0.0'
    assert str(ipaddress.ip_network('0.0.0.0/27').netmask) == '255.255.255.224' and 2 ** 5 - 2 == 30
    L['m6-2'] = dict(
        title="IP-manzil va niqob", min=13, exam='1 ta savol', sec=S6, top='Tarmoqlar va Internet', spec=1,
        match=r"IP|niqob|maska|/\d\d|xost|255\.|192\.168|IPv|oktet|tarmoq manzili|MAC|NAT|DHCP",
        goal="IPv4 manzil tuzilishi, niqob, prefiks, xostlar soni va tarmoq manzilini topish.",
        book=[f"{B11}, 27–28-darslar «IP-manzillash», 172-bet"],
        slides=[
            dict(t='cover', icon='🔢', h="IP-manzil", p="Har bir qurilmaning tarmoqdagi «uy manzili». 4 ta son, 32 bit — va bitta niqob."),
            dict(t='text', h="Tuzilishi", big="192.168.10.77\n4 oktet × 8 bit = 32 bit", p="Har bir son (oktet) **0–255**. 256 yoki undan katta son bo'lsa — manzil noto'g'ri. **IPv6** — 128 bit, o'n oltilik yozuvda."),
            dict(t='multi', q="Qaysilari to'g'ri IPv4 manzil?", o=['10.0.0.1', '192.168.1.256', '172.16.254.3', '8.8.8', '255.255.255.0'], a=[0, 2, 4], e="256 > 255 — noto'g'ri; 8.8.8 — 3 ta oktet. 255.255.255.0 — yozuv jihatidan to'g'ri (u niqob sifatida ishlatiladi)."),
            dict(t='try', w='ip', p0=26, h="Prefiks trenajyori", p="Surgichni suring: niqobdagi 1 lar soni = prefiks. Xostlar soni qanday o'zgaradi?"),
            dict(t='key', h="Formulalar", big="xostlar = 2^(32 − prefiks) − 2", p="−2: tarmoq manzili (hamma xost bitlari 0) va keng uzatish manzili (hammasi 1) qurilmaga berilmaydi."),
            dict(t='input', q="/27 tarmoqda qurilmalarga nechta manzil berish mumkin?", ans=['30'], num=True, hint="32 − 27 = 5 bit.", e="2⁵ − 2 = 30."),
            dict(t='match', h="Prefiks ↔ niqob", pairs=[["/8", "255.0.0.0"], ["/16", "255.255.0.0"], ["/24", "255.255.255.0"], ["/26", "255.255.255.192"], ["/27", "255.255.255.224"]]),
            dict(t='steps', h="Tarmoq manzilini topish", p="IP 192.168.10.77, niqob /26 (255.255.255.192).", steps=[
                {'p': "Oxirgi oktetda blok o'lchami: 256 − 192 = **64**"}, {'p': "77 qaysi blokda? 0–63, **64–127**, 128–191…"},
                {'p': "Tarmoq manzili: **192.168.10.64**, keng uzatish: 192.168.10.127"}, {'p': "Xostlar: .65 dan .126 gacha — **62 ta**", 'ok': True}]),
            dict(t='input', q="IP 172.16.40.10, niqob 255.255.0.0. Tarmoq manzili qanday?", ans=['172.16.0.0'], hint="255 turgan oktetlar saqlanadi, 0 turganlari 0 bo'ladi.", e="172.16.0.0."),
            dict(t='tf', h="Rostmi?", items=[["192.168.x.x — xususiy (lokal) manzil, Internetda to'g'ridan-to'g'ri ishlatilmaydi", True, ""], ["DHCP qurilmalarga IP-manzilni avtomatik beradi", True, ""],
                                              ["MAC-manzil IP-manzil bilan bir xil narsa", False, "MAC — tarmoq kartasining jismoniy manzili (48 bit)."]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="/24 tarmoqda 256 ta qurilma", right="/24 da 2⁸ − 2 = 254 ta qurilma", p="Tarmoq va keng uzatish manzillarini ayirishni unutmang."),
            dict(t='sum', h="Xulosa", list=["IPv4: 4 oktet, 0–255, 32 bit; IPv6: 128 bit.", "Prefiks = niqobdagi 1 lar.", "Xostlar = 2^(32−p) − 2.", "Tarmoq manzili: blok o'lchami 256 − niqob okteti."]),
        ])

    # ================= m6-3 =================
    L['m6-3'] = dict(
        title="URL, DNS, protokollar, e-pochta", min=11, exam='1 ta savol', sec=S6, top='Tarmoqlar va Internet', spec=1,
        match=r"URL|DNS|domen|HTTP|FTP|SMTP|POP3|IMAP|TCP|port|protokol|e-?pochta|elektron pochta|brauzer|qidiruv|@|\.uz|\.com",
        goal="URL qismlarini, DNS vazifasini, asosiy protokollar va portlarni, e-pochta manzilini bilish.",
        book=[f"{B11}, 30–31-darslar, 186-bet", "6-sinf (Fayziyeva, Sayfurov va b., 2021), 17–21-darslar, 77–101-betlar"],
        slides=[
            dict(t='cover', icon='📨', h="URL, DNS va protokollar", p="Brauzerga manzil yozganingizda bir soniyada nimalar bo'ladi? Shuni bosqichma-bosqich ko'ramiz."),
            dict(t='order', h="URL qismlari", p="https://www.uzedu.uz/kurslar/index.html — qismlarini tartib bilan bosing.", items=['https — protokol', 'www.uzedu.uz — domen (server)', '/kurslar/ — papka (yo\'l)', 'index.html — fayl']),
            dict(t='text', h="DNS", p="**DNS** — Internetning «telefon kitobi»: domen nomini (uzedu.uz) IP-manzilga aylantiradi. Domen o'ngdan chapga o'qiladi: **.uz** — yuqori daraja (O'zbekiston), uzedu — ikkinchi daraja."),
            dict(t='match', h="Domen ↔ ma'no", pairs=[[".uz", "O'zbekiston milliy domeni"], [".edu", "ta'lim muassasalari"], [".gov", "davlat tashkilotlari"], [".com", "tijoriy"], [".org", "notijoriy tashkilotlar"]]),
            dict(t='match', h="Protokol ↔ port", pairs=[["HTTP", "80"], ["HTTPS", "443"], ["FTP", "21"], ["SMTP (xat yuborish)", "25"], ["POP3 (xat olish)", "110"], ["DNS", "53"]]),
            dict(t='match', h="Protokol ↔ vazifa", pairs=[["HTTP/HTTPS", "veb-sahifalar"], ["FTP", "fayl uzatish"], ["SMTP", "xat yuborish"], ["POP3 / IMAP", "xatni qabul qilish"], ["TCP/IP", "Internetning asosiy protokollar to'plami"]]),
            dict(t='input', q="ali.valiyev@maktab.uz manzilida pochta serverining domeni qaysi?", ans=['maktab.uz'], hint="@ dan keyingi qism.", e="@ dan oldin — foydalanuvchi nomi (login), keyin — server domeni."),
            dict(t='tf', h="Rostmi?", items=[["HTTPS da ma'lumot shifrlanadi", True, ""], ["E-pochta manzilida probel bo'lishi mumkin", False, ""], ["IMAP xatlarni serverda saqlab, bir necha qurilmada sinxron ko'rsatadi", True, ""],
                                              ["Qidiruv tizimi va brauzer — bir xil narsa", False, "Brauzer — dastur (Chrome); qidiruv tizimi — sayt (Google)."]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="SMTP — xat olish, POP3 — yuborish", right="SMTP — yuborish (Send), POP3/IMAP — olish", p="Eslash: **S**MTP — **S**end."),
            dict(t='sum', h="Xulosa", list=["URL: protokol://domen/yo'l/fayl.", "DNS: domen → IP.", "HTTP 80, HTTPS 443, FTP 21, SMTP 25, POP3 110, DNS 53.", "login@domen."]),
        ])

    # ================= m7-1 =================
    L['m7-1'] = dict(
        title="Zararli dasturlar va himoya", min=10, exam='1 ta savol', sec=S7, top='Xavfsizlik va raqamli xizmatlar', spec=2,
        match=r"virus|troyan|chuvalchang|qurt|worm|ransomware|spyware|josus|adware|reklama dasturi|rootkit|botnet|antivirus|brandmauer|firewall|zaxira|zararli",
        goal="Zararli dastur turlarini belgisidan tanish va himoya choralarini bilish.",
        book=[f"{B11}, 53–56-darslar, 256–275-betlar"],
        slides=[
            dict(t='cover', icon='🦠', h="Zararli dasturlar", p="Har bir zararli dasturning «xarakteri» bor. Xarakterni bilsangiz, nomini topasiz."),
            dict(t='match', h="Tur ↔ belgisi", pairs=[["Virus", "boshqa faylga yopishib, u ishga tushganda ko'payadi"], ["Chuvalchang (worm)", "tarmoq orqali o'zi tarqaladi"], ["Troyan", "foydali dastur niqobida kiradi"],
                                                     ["Ransomware", "fayllarni shifrlab, to'lov talab qiladi"], ["Josus dastur (spyware)", "yashirincha ma'lumot yig'adi"], ["Adware", "majburiy reklama ko'rsatadi"]]),
            dict(t='classify', h="Qaysi zararli dastur?", opts=['Ransomware', 'Troyan', 'Chuvalchang', 'Spyware'],
                 items=[["Fayllar .locked bo'lib qoldi, «bitkoin to'lang» oynasi chiqdi", 0], ["«Bepul o'yin» o'rnatilgach, kompyuter boshqa birov tomonidan boshqarila boshladi", 1],
                        ["Maktab tarmog'idagi 30 ta kompyuterga bir soatda o'zi tarqaldi", 2], ["Klaviaturada bosilgan parollar sezdirmay yuborilyapti", 3]]),
            dict(t='text', h="Himoya", list=["**Antivirus** — zararli dasturni topadi va zararsizlantiradi (Defender, Kaspersky, ESET, Avast).", "**Brandmauer (firewall)** — tarmoq ulanishlarini filtrlaydi.",
                                             "**Yangilanishlar** — OT va dasturlardagi «teshiklar»ni yopadi.", "**Zaxira nusxa** — alohida (oflayn) diskda; ransomware'ga qarshi eng ishonchli usul."]),
            dict(t='order', h="Infeksiya shubhasi bo'lsa", p="To'g'ri harakatlar tartibi.", items=["Kompyuterni tarmoqdan uzish", "Antivirus bilan to'liq tekshirish", "Zararlangan fayllarni karantinga/o'chirish", "Parollarni boshqa qurilmadan almashtirish", "Zaxira nusxadan tiklash"]),
            dict(t='tf', h="Rostmi?", items=[["Antivirus bazasini muntazam yangilash kerak", True, ""], ["Troyan o'zini o'zi ko'paytiradi", False, "Troyan ko'paymaydi — u niqoblanib kiradi."],
                                              ["Fleshkadan «autorun» orqali virus tushishi mumkin", True, ""]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="Virus va chuvalchang bir xil", right="Virusga «xo'jayin» fayl kerak; chuvalchang mustaqil, tarmoqda o'zi tarqaladi", p="«Tarmoq orqali o'zi» — chuvalchang; «faylga yopishadi» — virus."),
            dict(t='sum', h="Xulosa", list=["Virus, chuvalchang, troyan, ransomware, spyware, adware, rootkit.", "Antivirus + firewall + yangilanish + zaxira.", "Ransomware'ga qarshi — oflayn zaxira."]),
        ])

    # ================= m7-2 =================
    assert caesar('ALI', 3) == 'DOL' and caesar('KOD', 3) == 'NRG' and caesar('FKDW', -3) == 'CHAT'
    L['m7-2'] = dict(
        title="Fishing, parol, shifrlash", min=11, exam='1 ta savol', sec=S7, top='Xavfsizlik va raqamli xizmatlar', spec=1,
        match=r"fishing|phishing|parol|autentifikatsiya|avtorizatsiya|identifikatsiya|shifr|kalit|kriptograf|ijtimoiy muhandislik|2FA|ikki (bosqichli|faktorli)|VPN|HTTPS|imzo|SMS",
        goal="Fishing belgilarini, kuchli parol va 2FA ni, simmetrik va asimmetrik shifrlashni bilish.",
        book=[f"{B11}, 53–54-darslar «Axborot xavfsizligi va uni ta'minlash», 256-bet"],
        slides=[
            dict(t='cover', icon='🎣', h="Fishing va shifrlash", p="Eng ko'p hujum texnikaga emas, insonga qilinadi. Aldovni tanish — eng kuchli himoya."),
            dict(t='multi', q="Qaysilari fishing (soxta xat yoki sayt) belgisi?", o=["Domen asl saytga o'xshash, lekin bitta harf farq qiladi (uzcard-pay.uz)", "«24 soat ichida kirmasangiz, hisob o'chadi!»", "Parol yoki SMS kodni so'raydi", "Manzil https bilan, rasmiy domenda", "Grammatik xatolar va noma'lum jo'natuvchi"], a=[0, 1, 2, 4],
                 e="Shoshiltirish, kod so'rash, o'xshash domen, xatolar — fishing belgilari. Rasmiy domendagi https — o'z holicha normal belgi."),
            dict(t='match', h="Uch «A»", pairs=[["Identifikatsiya", "«Kimsiz?» — login kiritish"], ["Autentifikatsiya", "«Isbotlang» — parol, kod, barmoq izi"], ["Avtorizatsiya", "«Nima qilishga ruxsatingiz bor?» — huquqlar"]]),
            dict(t='classify', h="Parol kuchlimi?", opts=['Kuchli', 'Kuchsiz'],
                 items=[["123456", 1], ["Toshkent2024", 1], ["k7#Qm!v2Lp9", 0], ["tug'ilgan sana", 1], ["Olma$Yomg'ir7Daraxt!", 0]]),
            dict(t='text', h="Ikki bosqichli autentifikatsiya (2FA)", p="Parol (**bilgan narsangiz**) + telefon kodi yoki ilova (**egalik qilgan narsangiz**). Parol o'g'irlansa ham, kodsiz kirib bo'lmaydi. SMS kodni **hech kimga** aytmang — bank xodimi ham so'ramaydi."),
            dict(t='match', h="Shifrlash turlari", pairs=[["Simmetrik", "shifrlash va ochish uchun bitta kalit"], ["Asimmetrik", "ochiq va yopiq kalit juftligi"], ["Elektron raqamli imzo", "yopiq kalit bilan imzolab, ochiq kalit bilan tekshiriladi"], ["HTTPS", "brauzer va sayt orasidagi shifrlangan ulanish"]]),
            dict(t='input', q="Sezar shifri (har harf alifboda 3 ta o'ngga suriladi): «KOD» so'zi qanday shifrlanadi?", ans=['NRG'], hint="K→N, O→R, D→G.", e="K + 3 = N, O + 3 = R, D + 3 = G → NRG."),
            dict(t='tf', h="Rostmi?", items=[["VPN Internet orqali shifrlangan «tunnel» yaratadi", True, ""], ["Bir xil parolni barcha saytlarda ishlatish xavfsiz", False, "Bitta sayt buzilsa, hammasi ochiladi."],
                                              ["Ijtimoiy muhandislik — insonni aldab, maxfiy ma'lumot olish", True, ""]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="Autentifikatsiya — huquqlarni tekshirish", right="Autentifikatsiya — shaxsni tasdiqlash; avtorizatsiya — huquq berish", p="Elektron jurnalda «faqat o'z sinfini tahrirlay oladi» — avtorizatsiya."),
            dict(t='sum', h="Xulosa", list=["Fishing: shoshiltirish, kod so'rash, o'xshash domen.", "Identifikatsiya → autentifikatsiya → avtorizatsiya.", "Kuchli parol + 2FA.", "Simmetrik — 1 kalit, asimmetrik — 2 kalit; ERI asimmetrik."]),
        ])

    # ================= m7-3 =================
    L['m7-3'] = dict(
        title="E-hukumat, bulut, SMM/CMS/LMS", min=11, exam='1 ta savol', sec=S7, top='Xavfsizlik va raqamli xizmatlar', spec=1,
        match=r"my\.gov|e-?hukumat|davlat xizmat|bulut|IaaS|PaaS|SaaS|SMM|CMS|LMS|MOOC|Moodle|Classroom|WordPress|frilans|freelance|kontent|Coursera|edX|onlayn kurs|masofaviy",
        goal="Raqamli davlat xizmatlari, bulut xizmat modellari va SMM, CMS, LMS, MOOC ni farqlash.",
        book=[f"{B8}, 1–33-darslar (SMM 5-bet, CMS 37-bet, LMS 60-bet, MOOC 77-bet, frilans 94-bet)", f"{B11}, 33-dars «Bulutli hisoblash texnologiyalari», 198-bet"],
        slides=[
            dict(t='cover', icon='☁️', h="Raqamli xizmatlar", p="Qisqartmalar ko'p, lekin har birining bitta asosiy vazifasi bor. Shu vazifani eslab qolamiz."),
            dict(t='match', h="Qisqartma ↔ vazifa", pairs=[["SMM", "ijtimoiy tarmoqlarda targ'ibot"], ["CMS", "dasturlashsiz sayt kontentini boshqarish (WordPress)"], ["LMS", "o'quv jarayonini boshqarish (Moodle, Google Classroom)"],
                                                         ["MOOC", "ommaviy ochiq onlayn kurslar (Coursera, edX)"], ["Frilans", "masofadan buyurtma asosida ishlash"]]),
            dict(t='classify', h="SMM, CMS yoki LMS?", opts=['SMM', 'CMS', 'LMS'],
                 items=[["Maktab Telegram kanalini rejali yuritish", 0], ["Maktab saytiga yangilikni kod yozmasdan qo'shish", 1], ["Topshiriq berib, baholarni kuzatish", 2], ["Instagram postlari statistikasini tahlil qilish", 0], ["WordPress", 1], ["Moodle", 2]]),
            dict(t='match', h="Bulut modellari", pairs=[["SaaS", "tayyor dastur brauzerda (Google Docs)"], ["PaaS", "ilovalarni ishlab chiqish platformasi"], ["IaaS", "virtual server, disk, tarmoq ijarasi"]],
                 e="Eslash: Software — dastur, Platform — platforma, Infrastructure — infratuzilma."),
            dict(t='text', h="E-hukumat", list=["**my.gov.uz** — Yagona interaktiv davlat xizmatlari portali.", "**ID-karta** va **elektron raqamli imzo (ERI)** — onlayn shaxsni tasdiqlash.", "Afzalligi: navbatsiz, istalgan vaqtda, korrupsiya xavfi kam."]),
            dict(t='tf', h="Rostmi?", items=[["Google Drive — bulutli saqlash xizmati", True, ""], ["LMS faqat video ko'rish uchun", False, "Kurs, topshiriq, test, baholash — hammasi."], ["MOOC kurslari odatda keng ommaga ochiq", True, ""]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="CMS — ta'lim tizimi", right="CMS — sayt kontenti; LMS — ta'lim (Learning)", p="L — Learning, C — Content, S — Social."),
            dict(t='sum', h="Xulosa", list=["SMM — ijtimoiy tarmoq, CMS — sayt, LMS — ta'lim, MOOC — ochiq kurslar.", "SaaS — dastur, PaaS — platforma, IaaS — infratuzilma.", "my.gov.uz, ID-karta, ERI."]),
        ])
