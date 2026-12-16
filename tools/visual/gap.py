"""Bo'shliqlar xaritasi: kitoblar (darslar indeksi) + real imtihon savollari + baza -> har mavzu bo'yicha holat.
Kalit so'zlar bo'yicha avtomatik sanash (taxminiy)."""
import json, re, sys, openpyxl
from collections import OrderedDict

BOOKS = '/home/claude/out/Adabiyotlar indeksi.xlsx'
BANK = '/home/claude/informatika86/web/data.json'
ORIG = '/home/claude/keys/data.with_hidden_originals.json'   # maxfiy: faqat sanash uchun

SEC_SLOTS = {'1': 3, '2': 7, '3': 8, '4': 8, '5': 5, '6': 2, '7': 2, '9': 5, '10': 10}

# (bo'lim, mavzu, baza regex, darslar sarlavhasi regex, rasm turi yoki '', 2026 rasmli namunada bormi)
S = [
 ('1', "Axborot tushunchasi va xossalari", r"axborot(ning)? (xossa|turlari|tushuncha)|ma.lumot.*bilim|axborotning qaysi xossa|axborot jarayon|qaysi jarayon", r"axborot va|informatika fani|axborot tushun", '', 0),
 ('1', "O'lchov birliklari, hajmni hisoblash", r"\bbayt|kilobayt|megabayt|\bkb\b|\bmb\b|gigabayt|bit\b", r"o.lchov birlik", '', 0),
 ('1', "Kodlash: ASCII/Unicode, matn hajmi", r"ascii|unicode|utf|kodlash|kodlan", r"kodlash", '', 0),
 ('1', "Grafik/tovush axboroti hajmi (piksel, palitra)", r"piksel|palitra|rang chuqurligi|diskretlash|chastota.*(gs|hz)|tovush", r"grafik axborot|tovush", '', 0),
 ('1', "Axborot uzatish tezligi", r"uzatish tezligi|bit/s|bod|kbit/s|mbit/s", r"uzatish", '', 0),
 ('1', "Mualliflik huquqi, raqamli madaniyat", r"mualliflik|litsenzi|plagiat|raqamli madaniyat|etika|axloq", r"mualliflik|madaniyat|axloq", '', 0),

 ('2', "Kompyuter qurilmalari (tizim bloki, kiritish/chiqarish)", r"tizim(li)? bloki|kiritish qurilma|chiqarish qurilma|printer|skaner|monitor|klaviatura|sichqoncha", r"qurilma|kompyuter tuzil", 'qurilmalar rasmi', 1),
 ('2', "Arxitektura, protsessor, xotira turlari", r"protsessor|operativ xotira|\bram\b|\brom\b|kesh|fon neyman|arxitektura|registr", r"protsessor|xotira|arxitektura", '', 0),
 ('2', "OT, fayl tizimi, fayl yo'li, papkalar daraxti", r"operatsion tizim|fayl tizimi|papka|kengaytma|fayl yo.li|\\\\|katalog", r"operatsion|fayl|papka", 'papkalar daraxti', 0),
 ('2', "Fayl qidirish shablonlari (*, ?)", r"\*\.\w+|\?\.\w+|niqob.*fayl|fayl.*niqob|shablon.*fayl", r"$^", '', 1),
 ('2', "Tezkor tugmalar", r"ctrl|alt\+|shift\+|tezkor tugma|f\d\b", r"$^", '', 0),
 ('2', "Word: formatlash, jadval, stil, sahifa", r"\bword|matn protsessor|kolontitul|abzas|shrift", r"word|matn(li)? hujjat|matn muharrir", 'Word oynasi/lenta', 0),
 ('2', "Word: SmartArt, shakllar, obyektlar", r"smartart|wordart|shakl(lar)? qo.y", r"smartart|grafik obyekt", 'SmartArt turlari', 1),
 ('2', "Excel: nisbiy/absolyut manzil, ko'chirish", r"\$[a-z]\$?\d|absolyut|nisbiy manzil|aralash manzil|ko.chirilsa", r"$^", 'jadval', 0),
 ('2', "Excel: funksiyalar (IF, SUM, COUNTIF, ROUND...)", r"=\s*(sum|average|if|count|round|max|min|month|upper|len|left|right|sumif|countif|vlookup)|funksiya.*excel|excel.*funksiya|(сумм|срзнач|если|счет)", r"funksiya|formula", 'jadval bilan', 1),
 ('2', "Excel: diagrammalar", r"diagramma|gistogramma|grafik turi", r"diagramma", 'diagramma rasmi', 0),
 ('2', "Excel: filtr, saralash, formatlash", r"filtr|saralash|shartli format", r"filtr|saralash", 'jadval', 0),
 ('2', "PowerPoint: animatsiya, o'tish, rejimlar", r"powerpoint|slayd|taqdimot|animatsiya", r"taqdimot|powerpoint", 'interfeys', 0),

 ('3', "Rostlik jadvali, formulalar", r"rostlik jadval|kon.yunksiya|diz.yunksiya|inversiya|implikatsiya|ekvivalens", r"mantiq|rostlik", 'rostlik jadvali', 1),
 ('3', "Mantiqiy sxemalar (ventillar)", r"ventil|mantiqiy sxema|mantiqiy element", r"mantiqiy sxema|mantiqiy element", 'sxema', 1),
 ('3', "Mantiqiy masalalar (kim rost gapiryapti...)", r"yolg.on gapir|rost gapir|kim .*(rost|to.g.ri)|mantiqiy masala", r"$^", '', 0),
 ('3', "Sanoq sistemalari: o'tkazish", r"sanoq sistema|\(2\)|\(8\)|\(16\)|₂|₈|₁₆|ikkilik|o.n oltilik|sakkizlik", r"sanoq", '', 0),
 ('3', "Algoritm xossalari va turlari", r"algoritm(ning)? (xossa|turi|tur|tushuncha)|chiziqli algoritm|tarmoqlanuvchi|takrorlanuvchi|diskretlik|natijaviylik|ommaviylik|tushunarlilik|algoritm nima|algoritmning", r"algoritm", '', 0),
 ('3', "Blok-sxemalar", r"blok.sxema", r"blok.sxema", 'blok-sxema', 1),
 ('3', "Ijrochilar (Robot, Chizmachi)", r"robot|chizmachi|ijrochi", r"ijrochi|robot", 'katakli maydon', 1),
 ('3', "Psevdokod, algoritm trassirovkasi", r"psevdokod|algoritm bajarilgandan keyin|qiymati nechaga teng", r"psevdokod", '', 0),

 ('4', "Python: tiplar, operatorlar, kiritish-chiqarish", r"python.*(int|float|//|%|\*\*|input|print)|print\(", r"python|o.zgaruvchi", '', 0),
 ('4', "Python: shart va sikllar", r"\bfor\b.*range|while |if .*:", r"shart|sikl|takrorla", '', 0),
 ('4', "Python: satrlar", r"\[\s*-?\d*:\s*-?\d*\]|\.upper|\.lower|\.split|\.replace|satr", r"satr", '', 0),
 ('4', "Python: ro'yxat, lug'at, kortej", r"ro.yxat|\.append|\blist\b|lug.at|dict|kortej|tuple", r"ro.yxat|lug.at|massiv", '', 0),
 ('4', "Python: funksiyalar", r"\bdef |lambda|return", r"funksiya", '', 0),
 ('4', "JavaScript", r"javascript|console\.log|\blet |document\.|\bvar ", r"javascript", '', 0),
 ('4', "Scratch: bloklar, harakat, koordinata", r"scratch|sprayt|sahna", r"scratch", 'Scratch bloklari', 1),
 ('4', "Scratch: Pen (qalam) bilan chizish", r"scratch.*(qalam|pen|chiz)|pen.*scratch|sprayt.*qalam.*chiz", r"pen|qalam", 'chizilgan shakl', 1),
 ('4', "LOGO (toshbaqa)", r"\blogo\b|repeat\s*\d|\bfd\s*\d", r"logo", 'chizilgan shakl', 1),
 ('4', "MBBT tushunchalari, kalit maydon, bog'lanish", r"mbbt|ma.lumotlar bazasi|kalit maydon|birlamchi kalit|relyatsion|yozuv|bog.lanish", r"ma.lumotlar bazasi|mbbt", 'jadvallar bog\'lanishi', 0),
 ('4', "Access: obyektlar, maydon turlari", r"access|forma|hisobot|maydon turi|accdb", r"access", 'Access oynasi', 0),
 ('4', "Access: so'rov konstruktori (Like, shartlar)", r"like\s*\"|so.rov konstruktor|shart(lar)? qatori|criteria|query", r"so.rov", "so'rov oynasi + jadval", 1),
 ('4', "SQL", r"\bselect\b|\bwhere\b|\binsert\b|\bupdate\b|\bsql\b", r"sql", '', 0),

 ('5', "Rastr va vektor grafika, formatlar", r"rastr|vektor|\.png|\.jpe?g|\.bmp|\.svg|\.gif|grafik format", r"grafika|rastr|vektor", '', 0),
 ('5', "Rang modellari (RGB, CMYK, hex)", r"\brgb\b|cmyk|#[0-9a-f]{6}|rang model", r"rang", '', 0),
 ('5', "Paint, Photoshop, Corel asboblari", r"photoshop|paint|corel|qatlam|asbob", r"photoshop|paint|corel|gimp|inkscape", 'asboblar paneli', 0),
 ('5', "HTML: asosiy teglar, havola, rasm", r"<a |href|<img|<p>|<h\d|<br|teg", r"html|veb.sahifa|teg", 'sahifa ko\'rinishi', 0),
 ('5', "HTML: jadval (colspan/rowspan)", r"<table|<tr|<td|colspan|rowspan", r"jadval", 'jadval ko\'rinishi', 1),
 ('5', "HTML: forma va ro'yxatlar", r"<form|<input|<ul|<ol|<li|<select|<textarea", r"forma|ro.yxat", 'forma ko\'rinishi', 0),
 ('5', "CSS: selektorlar va xossalar", r"\bcss\b|color\s*:|font-|selektor|\{.*:.*;", r"css|stil", '', 0),
 ('5', "CSS: box model, float, joylashuv", r"float|margin|padding|border|position|display", r"$^", 'sahifa joylashuvi', 1),

 ('6', "Tarmoq turlari, topologiyalar", r"\blan\b|\bwan\b|\bman\b|topologiya|yulduz|shina|halqa|rasmdagi tarmoqda", r"tarmoq turlari|topologiya|lokal tarmoq", 'topologiya sxemasi', 1),
 ('6', "IP manzil, niqob, quyi tarmoq", r"\bip\b|niqob|maska|255\.255|/2\d\b|ipv", r"ip manzil|ip.adres", '', 1),
 ('6', "URL, DNS, protokollar", r"\burl\b|\bdns\b|http|ftp|smtp|protokol|domen", r"protokol|internet", '', 0),
 ('6', "Elektron pochta, internet xizmatlari", r"elektron pochta|e-mail|email|pochta", r"elektron pochta", '', 0),
 ('6', "Tarmoq uskunalari, kommutatsiya", r"router|marshrutizator|kommutator|switch|hab\b|modem|kommutatsiya", r"uskuna|kommutatsiya", '', 0),

 ('7', "Viruslar, antivirus", r"virus|troyan|cherv|antivirus|zararli dastur", r"virus", '', 0),
 ('7', "Ijtimoiy muhandislik: fishing, vishing", r"fishing|vishing|smishing|ijtimoiy muhandislik|phishing", r"fishing|firibgar", '', 0),
 ('7', "Shifrlash, parol, autentifikatsiya", r"shifr|kriptograf|parol|autentifikatsiya|sezar|ikki bosqichli", r"shifr|parol", '', 0),
 ('7', "E-hukumat, bulut, raqamli xizmatlar", r"e.hukumat|my\.gov|bulut|davlat xizmat|raqamli xizmat", r"hukumat|bulut", '', 0),
 ('7', "SMM, CMS, LMS, MOOC, frilans", r"\bsmm\b|\bcms\b|\blms\b|mooc|frilans|freelance|wordpress|moodle", r"smm|cms|lms|mooc|frilans|freelance", '', 0),
]

PED = [('9', 'Kasb standarti'), ('10', 'Blum taksonomiyasi va baholash'), ('10', "Ta'lim metodlari va texnologiyalari"),
       ('10', "Informatika o'qitish metodikasi"), ('10', 'Pedagogik qobiliyat va mahorat'), ('10', 'Didaktik tamoyillar'),
       ('10', "Ta'lim texnologiyalari"), ('10', 'Nutq texnikasi va madaniyati'), ('10', 'Refleksiya'), ('10', 'Dars turlari va shakllari')]


def text(q):
    return (q['q'] + ' ' + q.get('h', '') + ' ' + ' '.join(q.get('o') or []) + ' ' + ' '.join(q.get('L') or []) + ' ' + ' '.join(q.get('R') or [])).lower()


def secn(s):
    return s.split('.')[0]


def run():
    bank = [q for q in json.load(open(BANK)) if not q.get('hide')]
    orig = [q for q in json.load(open(ORIG)) if q.get('hide')]
    wb = openpyxl.load_workbook(BOOKS, read_only=True)
    lessons = [r for r in list(wb['Darslar'].iter_rows(values_only=True))[1:] if r[5] and not str(r[5]).startswith('Spets')]
    rows = []
    for sec, name, rb, rl, vis, s26 in S:
        ok = {'3', '4'} if sec in ('3', '4') else {sec}
        b = [q for q in bank if secn(q['sec']) in ok and re.search(rb, text(q))]
        o = [q for q in orig if secn(q['sec']) in ok and re.search(rb, text(q))]
        l = [r for r in lessons if str(r[5]).startswith(sec + '.') and re.search(rl, str(r[3]).lower())]
        rows.append(dict(sec=sec, name=name, bank=len(b), vis_bank=sum(1 for q in b if q.get('svg') or q.get('os')),
                         lvl_app=sum(1 for q in b if q.get('lvl') in ("Qo'llash", 'Tahlil')), real=len(o), lessons=len(l), vis=vis, s26=s26))
    for sec, top in PED:
        b = [q for q in bank if q['top'] == top]; o = [q for q in orig if q['top'] == top]
        rows.append(dict(sec=sec, name=top, bank=len(b), vis_bank=0, lvl_app=sum(1 for q in b if q.get('lvl') in ("Qo'llash", 'Tahlil')), real=len(o), lessons=0, vis='', s26=0))
    # maqsad: bo'lim slotlari * 30 savol, bo'lim ichida (real chastota + darslar) ulushiga qarab; kamida 12
    for sec in SEC_SLOTS:
        rs = [r for r in rows if r['sec'] == sec]
        R = sum(r['real'] for r in rs) or 1; L = sum(r['lessons'] for r in rs) or 1
        for r in rs:
            share = 0.6 * r['real'] / R + 0.4 * r['lessons'] / L if L > 1 else r['real'] / R
            r['target'] = min(60, max(12, round(SEC_SLOTS[sec] * 30 * share / 5) * 5))
            r['vis_target'] = (max(10, round(r['target'] * (0.5 if r['s26'] else 0.3)))) if r['vis'] else 0
            gap = max(0, r['target'] - r['bank']); vgap = max(0, r['vis_target'] - r['vis_bank'])
            r['need'] = max(gap, vgap)
            r['status'] = ('yaxshi' if r['need'] == 0 else 'kam' if r['bank'] >= r['target'] * 0.5 and vgap < 10 else 'jiddiy')
    return rows


if __name__ == '__main__':
    rows = run()
    for r in rows:
        print(f"{r['sec']:>2} {r['name'][:48]:48} baza {r['bank']:4} (rasmli {r['vis_bank']:3}) real {r['real']:3} dars {r['lessons']:3} maqsad {r['target']:4}/{r['vis_target']:3} kerak {r['need']:4} {r['status']} {r['vis']}")
    print('jami kerak', sum(r['need'] for r in rows))
