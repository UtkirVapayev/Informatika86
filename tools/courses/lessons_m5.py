"""5-modul: Grafika va veb (5 dars)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../visual'))
from vis import svg, INK
from gen_web import tsvg, code as tcode, layout
from gen_misc import ctl_svg, tool_svg

SEC = '5. Grafika va veb'
B7 = "7-sinf (Fayziyeva, Sayfurov, Atamuratov, 2021)"
B5 = "5-sinf (Kamaltdinova, Sayfurov, 2020)"


def tools_row(kinds):
    b = ''
    for i, k in enumerate(kinds):
        b += f'<g transform="translate({6 + i * 70},4)">{tool_svg(k)}</g><text x="{36 + i * 70}" y="82" font-size="12" text-anchor="middle" fill="{INK}">{i + 1}</text>'
    return svg(70 * len(kinds) + 6, 90, b)


def add(L):
    # ================= m5-1 =================
    L['m5-1'] = dict(
        title="Rastr, vektor, formatlar va ranglar", min=11, exam='1 ta savol', sec=SEC, top=['Grafika', 'Grafika (Photoshop, Paint, Corel...)'], spec=2,
        match=r"rastr|vektor|format|JPEG|JPG|PNG|GIF|SVG|BMP|TIFF|RGB|CMYK|HSB|rang modeli|#[0-9A-F]{6}|piksel",
        goal="Rastr va vektor grafikani, grafik formatlarni va rang modellarini farqlash; HEX rang kodini o'qish.",
        book=[f"{B7}, 10–11-darslar, 40–49-betlar"],
        slides=[
            dict(t='cover', icon='🎨', h="Rastr va vektor", p="Rasmni ikki xil saqlash mumkin: nuqtalar (piksellar) yoki formulalar (chiziqlar) bilan. Har birining o'z o'rni bor."),
            dict(t='match', h="Rastr yoki vektor?", pairs=[["piksellar to'ri", "Rastr"], ["geometrik obyektlar va formulalar", "Vektor"], ["kattalashtirilsa «zinapoya» bo'ladi", "Rastr — kvadratchalar ko'rinadi"], ["istalgan o'lchamda sifat saqlanadi", "Vektor — logotip uchun"]]),
            dict(t='classify', h="Qaysi turdagi?", opts=['Rastr', 'Vektor'],
                 items=[["Fotosurat", 0], ["Logotip", 1], ["Paint, Photoshop, GIMP", 0], ["CorelDRAW, Illustrator, Inkscape", 1], ["JPEG, PNG, BMP", 0], ["SVG, CDR, AI", 1]]),
            dict(t='match', h="Format ↔ xususiyat", pairs=[["JPEG", "fotolar, sifat yo'qotib kuchli siqadi"], ["PNG", "siqishda sifat yo'qotmaydi, shaffof fon"], ["GIF", "256 rang, oddiy animatsiya"], ["SVG", "vektor, veb uchun"], ["BMP", "siqilmagan rastr"], ["PSD", "Photoshop qatlamlari bilan"]]),
            dict(t='match', h="Rang modeli ↔ qo'llanishi", pairs=[["RGB", "ekran: qizil, yashil, ko'k nur qo'shiladi"], ["CMYK", "bosmaxona: ko'k, pushti, sariq, qora bo'yoq"], ["HSB", "ton, to'yinganlik, yorqinlik"]]),
            dict(t='try', w='rgb', h="RGB → HEX", p="Surgichlarni suring: har rang 0–255, HEX da 2 ta o'n oltilik raqam."),
            dict(t='input', q="#00FF00 rang kodi qaysi rang? (bir so'z)", ans=['yashil', 'green'], hint="R = 00, G = FF, B = 00.", e="Faqat yashil kanal to'liq — yashil."),
            dict(t='tf', h="Rostmi?", items=[["#FFFFFF — oq, #000000 — qora", True, "RGB da hamma nur — oq."], ["CMYK — monitor uchun rang modeli", False, "CMYK — bosma uchun; monitor — RGB."],
                                              ["Vektor rasmni kattalashtirsa, sifati yo'qolmaydi", True, ""], ["JPEG shaffof fonni saqlaydi", False, "Shaffoflik — PNG, GIF."]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="RGB da qizil + yashil = jigarrang", right="RGB da qizil + yashil = sariq (#FFFF00)", p="RGB — nur qo'shish (additiv), bo'yoq aralashtirishga o'xshamaydi."),
            dict(t='sum', h="Xulosa", list=["Rastr — piksel, vektor — formula.", "JPEG — foto, PNG — shaffof, GIF — animatsiya, SVG — vektor.", "RGB — ekran, CMYK — bosma.", "#RRGGBB: har juft 00–FF."]),
        ])

    # ================= m5-2 =================
    L['m5-2'] = dict(
        title="Grafik muharrirlar", min=10, exam='1 ta savol', sec=SEC, top=['Grafika', 'Grafika (Photoshop, Paint, Corel...)'], spec=1,
        match=r"Photoshop|Paint|GIMP|Corel|asbob|qatlam|lasso|sehrli tayoqcha|shtamp|Ctrl\+J|filtr|kanal|muharrir",
        goal="Grafik muharrir asboblarini belgisidan tanish, qatlamlar va asosiy amallarni bilish.",
        book=[f"{B5}, 20–25-darslar, 68–85-betlar", f"{B7}, 13–15-darslar, 50–65-betlar"],
        slides=[
            dict(t='cover', icon='🖌️', h="Grafik muharrir", p="Asbob belgilari barcha dasturlarda deyarli bir xil. Ularni bir marta tanib olsangiz, yetarli."),
            dict(t='text', h="Asboblar paneli", svg=tools_row(['pencil', 'brush', 'eraser', 'fill', 'picker', 'zoom']),
                 list=["1 — qalam (ingichka chiziq)", "2 — mo'yqalam", "3 — o'chirg'ich", "4 — bo'yoq chelak (yopiq sohani to'ldirish)", "5 — pipetka (rangni olish)", "6 — lupa (kattalashtirish)"]),
            dict(t='quiz', q="Rasmdagi asbob nima qiladi?", svg=tool_svg('fill'), o=["Yopiq sohani rang bilan to'ldiradi", 'Rangni namunadan oladi', "Chiziq chizadi", "Sohani o'chiradi"], a=0, e="Bo'yoq chelak (Fill / Заливка)."),
            dict(t='match', h="Photoshop asboblari", pairs=[["Lasso", "erkin shakldagi sohani belgilash"], ["Sehrli tayoqcha", "rangi o'xshash sohani belgilash"], ["Shtamp (Clone Stamp)", "bir joydan nusxa olib boshqa joyga chizish"],
                                                           ["Kesish (Crop)", "rasm chetlarini qirqish"], ["Gradient", "rangdan rangga silliq o'tish"]]),
            dict(t='text', h="Qatlamlar", p="Qatlam — ustma-ust qo'yilgan shaffof plyonka. Har biri alohida tahrirlanadi; yuqoridagi qatlam pastdagini yopadi. **Ctrl + J** — belgilangan sohani yangi qatlamga nusxalash. Qatlamlar saqlanishi uchun **PSD** formati kerak."),
            dict(t='tf', h="Rostmi?", items=[["Pastki qatlam yuqoridagi qatlamni yopadi", False, "Yuqoridagisi pastdagini yopadi."], ["JPEG ga saqlansa qatlamlar birlashib ketadi", True, ""],
                                              ["Pipetka rasmdan rang namunasini oladi", True, ""], ["CorelDRAW — rastr muharrir", False, "Vektor muharrir."]]),
            dict(t='input', q="256 rangli rasm 16 rangli formatga o'tkazilganda hajmi 30 Kbaytga kamaydi. Dastlabki hajm necha Kbayt?", ans=['60'], num=True,
                 hint="8 bit → 4 bit: hajm 2 marta kamayadi.", e="Yarmi 30 Kbayt bo'lsa, butuni 60 Kbayt.", lvl='qiyin'),
            dict(t='trap', h="Imtihon tuzog'i", wrong="Lasso va sehrli tayoqcha bir xil", right="Lasso — qo'lda chegara chizish; sehrli tayoqcha — rang bo'yicha avtomatik", p="«Bir xil rangdagi fonni bir bosishda» — sehrli tayoqcha."),
            dict(t='sum', h="Xulosa", list=["Qalam, mo'yqalam, o'chirg'ich, chelak, pipetka, lupa.", "Lasso — erkin, sehrli tayoqcha — rang bo'yicha belgilash.", "Qatlamlar: yuqorisi ustun turadi; PSD saqlaydi; Ctrl + J.", "Paint/GIMP/Photoshop — rastr, Corel/Inkscape — vektor."]),
        ])

    # ================= m5-3 =================
    L['m5-3'] = dict(
        title="HTML asoslari", min=12, exam='1 ta savol', sec=SEC, top='HTML / CSS', spec=2,
        match=r"<(html|head|body|title|h[1-6]|p|br|hr|b|i|u|strong|em|a|img|ol|ul|li|sub|sup)\b|teg|href|src|alt",
        goal="HTML hujjat tuzilishi, matn, ro'yxat, havola va rasm teglarini bilish.",
        book=[f"{B7}, 27–29-darslar, 106–127-betlar", f"{B7}, 32-dars (havolalar), 145-bet"],
        slides=[
            dict(t='cover', icon='🌐', h="HTML: sahifaning skeleti", p="HTML — belgilash tili. Teglar matnga «bu sarlavha», «bu rasm» deb yorliq yopishtiradi."),
            dict(t='order', h="Hujjat tuzilishi", p="Teglarni hujjatdagi tartibda bosing.", items=['<!DOCTYPE html>', '<html>', '<head>', '<title>…</title>', '</head>', '<body>', '</body>', '</html>'],
                 e="head — xizmat ma'lumoti (sarlavha, kodlash), body — ekranda ko'rinadigan qism."),
            dict(t='try', w='html', h="O'zingiz yozing!", code="<h1>Mening sahifam</h1>\n<p>Bu <b>qalin</b>, bu <i>kursiv</i>.</p>\n<p>H<sub>2</sub>O va x<sup>2</sup></p>\n<ol type=\"A\">\n  <li>Olma</li>\n  <li>Nok</li>\n</ol>",
                 tip="`type=\"A\"` ni `\"i\"` yoki `\"1\"` ga almashtirib ko'ring; `ol` ni `ul` qiling."),
            dict(t='match', h="Teg ↔ vazifa", pairs=[["<h1>…<h6>", "sarlavhalar (h1 — eng katta)"], ["<p>", "abzas"], ["<br>", "yangi qator (yopilmaydi)"], ["<hr>", "gorizontal chiziq"], ["<a href=\"…\">", "havola"], ["<img src=\"…\" alt=\"…\">", "rasm"]]),
            dict(t='match', h="Ro'yxat ↔ ko'rinish", pairs=[["<ol type=\"1\">", "1. 2. 3."], ["<ol type=\"A\">", "A. B. C."], ["<ol type=\"i\">", "i. ii. iii."], ["<ul type=\"square\">", "■ kvadrat belgi"], ["<ul type=\"circle\">", "○ bo'sh doira"]]),
            dict(t='input', q='<ol type="i" start="3"> ro\'yxatining birinchi bandi qanday belgi bilan boshlanadi?', ans=['iii', 'iii.'], hint="start — nechanchi raqamdan boshlash.", e="Rim raqamlari kichik harfda, 3 dan: iii."),
            dict(t='fill', h="Havola va rasm", p="Rasmni bosganda uz saytiga o'tadigan havola.", code='<a [[0]]="https://uzedu.uz">\n  <img [[1]]="logo.png" [[2]]="Logo">\n</a>',
                 opts=[['href', 'src', 'link'], ['src', 'href', 'img'], ['alt', 'title', 'name']], a=[0, 0, 0], e="a — href, img — src; alt — rasm chiqmasa ko'rinadigan matn."),
            dict(t='tf', h="Rostmi?", items=[["<br> tegining yopuvchi jufti yo'q", True, ""], ["<strong> va <b> ikkalasi qalin ko'rsatadi, lekin <strong> ma'noviy urg'u beradi", True, ""],
                                              ['target="_blank" havolani yangi oynada ochadi', True, ""], ["<h6> eng katta sarlavha", False, "h1 eng katta, h6 eng kichik."]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="<title> sahifada ko'rinadi", right="<title> — brauzer yorlig'ida; sahifadagi sarlavha — <h1>", p="head ichidagi narsalar sahifa maydonida ko'rinmaydi."),
            dict(t='sum', h="Xulosa", list=["html → head (title) → body.", "h1–h6, p, br, hr, b/i/u, sub/sup.", "ol type 1/A/a/I/i, start; ul type disc/circle/square.", "a href, target=_blank; img src, alt."]),
        ])

    # ================= m5-4 =================
    spec = [[('A', 2, 1), ('B', 1, 2)], [('C', 1, 1), ('D', 1, 1)]]
    cells, nc, nr, n = layout(spec); assert (nc, nr, n) == (3, 2, 6)
    spec2 = [[('1', 1, 2), ('2', 2, 1)], [('3', 1, 1), ('4', 1, 1)], [('5', 3, 1)]]
    c2, nc2, nr2, n2 = layout(spec2); assert (nc2, nr2, n2) == (3, 3, 9) and len(c2) == 5
    L['m5-4'] = dict(
        title="HTML jadval va forma", min=12, exam='1 ta savol', sec=SEC, top='HTML / CSS', spec=1,
        match=r"<table|<tr|<td|<th|colspan|rowspan|<form|<input|<select|<textarea|<button|type=\"(text|password|radio|checkbox|submit)|jadval|forma",
        goal="table/tr/td, colspan va rowspan bilan jadval ko'rinishini; forma elementlarini bilish.",
        book=[f"{B7}, 30-dars (jadval, 128-bet) va 31-dars (forma, 135-bet)"],
        slides=[
            dict(t='cover', icon='🧮', h="Jadval va forma", p="Jadval — tr (qator) ichida td (katak). colspan va rowspan — kataklarni cho'zadi."),
            dict(t='text', h="Jadval teglari", list=["**<table>** — jadval, **border=\"1\"** — chegara", "**<tr>** — qator (table row)", "**<td>** — katak, **<th>** — sarlavha katagi (qalin, markazda)",
                                                     "**colspan=\"2\"** — 2 ustunga cho'ziladi", "**rowspan=\"2\"** — 2 qatorga cho'ziladi"]),
            dict(t='try', w='html', h="colspan va rowspan", code=tcode(spec), tip="`colspan` va `rowspan` qiymatlarini o'zgartirib, jadval qanday «buzilishini» kuzating."),
            dict(t='input', q="Rasmdagi jadvalni HTML'da yozish uchun jami nechta <td> tegi kerak?", svg=tsvg(spec2), ans=['5'], num=True,
                 hint="Har bir ko'rinadigan katak — bitta <td>, u qancha joy egallashidan qat'i nazar.", e="5 ta katak: «1» rowspan=\"2\", «2» colspan=\"2\", «5» colspan=\"3\"; qolgan «3» va «4» — oddiy."),
            dict(t='input', q="Jadvalning 1-qatorida 3 ta <td> bor, ulardan biri colspan=\"2\". Jadvalda nechta ustun bor?", ans=['4'], num=True, hint="Oddiy kataklar 1 ta, cho'zilgani 2 ta ustun egallaydi.", e="1 + 1 + 2 = 4 ustun."),
            dict(t='text', h="Forma elementlari", svg=ctl_svg('radio'), list=['**type="text"** — matn maydoni', '**type="password"** — yashirin belgilar (•••)', '**type="radio"** — bir nechtadan **bittasini** tanlash (bir xil name)',
                                                                             '**type="checkbox"** — **bir nechtasini** belgilash', '**<select>** — ochiladigan ro\'yxat, **<textarea>** — ko\'p qatorli matn', '**type="submit"** — yuborish tugmasi']),
            dict(t='quiz', q="Rasmdagi element qaysi kod bilan yaratiladi?", svg=ctl_svg('checkbox'), o=['<input type="checkbox">', '<input type="radio">', '<select>', '<input type="text">'], a=0, e="Kvadrat katakcha — checkbox; doira — radio."),
            dict(t='tf', h="Rostmi?", items=[['Radio tugmalar bitta guruhda bo\'lishi uchun name bir xil bo\'lishi kerak', True, ""], ["<th> ichidagi matn odatda qalin va markazda", True, ""],
                                              ['type="password" ma\'lumotni shifrlab yuboradi', False, "Faqat ekranda yashiradi; shifrlash — HTTPS ishi."]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="rowspan — ustunlarni birlashtiradi", right="colspan — ustun (column) bo'ylab, rowspan — qator (row) bo'ylab", p="Keyingi qatorda rowspan egallagan joyga td yozilmaydi — u avtomatik band."),
            dict(t='sum', h="Xulosa", list=["table → tr → td/th.", "colspan — eniga, rowspan — bo'yiga cho'zish.", "input: text, password, radio, checkbox, submit; select, textarea.", "radio — bitta, checkbox — bir nechta."]),
        ])

    # ================= m5-5 =================
    L['m5-5'] = dict(
        title="CSS", min=12, exam='1 ta savol', sec=SEC, top='HTML / CSS', spec=1,
        match=r"CSS|style|font-|color|background|margin|padding|border|float|display|selektor|#\w+\s*\{|\.\w+\s*\{|text-align|width",
        goal="CSS ulanish usullari, selektorlar, asosiy xossalar va blok modelini bilish.",
        book=[f"{B7}, 28-dars (fon va matn), 113-bet", "10–11-sinf (P. Long, S. Lawrey), 19-bob, 313-bet"],
        slides=[
            dict(t='cover', icon='💅', h="CSS: sahifaning kiyimi", p="HTML — skelet, CSS — kiyim. Bitta qoida yuzlab elementni bezaydi."),
            dict(t='match', h="Ulash usullari", pairs=[['style="color:red"', "inline — teg ichida"], ["<style>…</style>", "ichki — head ichida"], ['<link rel="stylesheet" href="a.css">', "tashqi — alohida fayl"]],
                 e="Ustuvorlik: inline > ichki/tashqi (keyin yozilgani g'olib)."),
            dict(t='match', h="Selektor ↔ nimani tanlaydi", pairs=[["p { }", "barcha <p> teglarini"], [".qizil { }", 'class="qizil" bo\'lganlarni'], ["#menu { }", 'id="menu" bo\'lgan bittasini'], ["div p { }", "div ichidagi p larni"], ["* { }", "hamma elementni"]]),
            dict(t='try', w='html', h="CSS ni o'ynang", code='<style>\n  .karta { background: #e7f5ff; border: 2px solid #1c7ed6;\n          padding: 12px; margin: 10px; width: 200px; }\n  #sarlavha { color: #d9480f; text-align: center; font-size: 22px; }\n</style>\n<p id="sarlavha">Salom!</p>\n<div class="karta">Men kartaman</div>',
                 tip="padding ni 30px, margin ni 0 qiling — farqni ko'ring. Rang kodini o'zgartiring."),
            dict(t='text', h="Blok modeli", big="margin → border → padding → kontent", p="**padding** — chegara ichidagi bo'shliq, **margin** — chegaradan tashqaridagi bo'shliq. Elementning to'liq kengligi = width + 2·padding + 2·border (+ margin tashqarida)."),
            dict(t='input', q="width: 200px; padding: 10px; border: 5px; Element ekranda qancha kenglik egallaydi (margin hisobga olinmasin)?", ans=['230', '230px'], num=True,
                 hint="Padding va border ikki tomonda.", e="200 + 2·10 + 2·5 = 230 px.", lvl='qiyin'),
            dict(t='match', h="Xossa ↔ vazifa", pairs=[["font-family", "shrift turi"], ["font-size", "shrift o'lchami"], ["text-align", "matnni gorizontal tekislash"], ["background-color", "fon rangi"], ["float: left", "elementni chapga «suzdirish», matn o'raladi"]]),
            dict(t='tf', h="Rostmi?", items=[["id bir sahifada faqat bir marta ishlatiladi, class esa ko'p marta", True, ""], ["CSS qoidasi: selektor { xossa: qiymat; }", True, ""],
                                              ["color xossasi fon rangini o'zgartiradi", False, "color — matn rangi; fon — background-color."]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="#nom — class, .nom — id", right="# — id (yagona), . — class (guruh)", p="Eslash: «#» — raqam belgisi, raqam esa yagona; «.» — nuqta, ko'p bo'ladi."),
            dict(t='sum', h="Xulosa", list=["Inline, ichki <style>, tashqi <link>.", "Selektorlar: teg, .class, #id, ichma-ich, *.", "Blok modeli: margin, border, padding, kontent.", "color — matn, background-color — fon, text-align, font-size, float."]),
        ])
