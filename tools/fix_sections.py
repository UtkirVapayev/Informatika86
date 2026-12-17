"""Bazada noto'g'ri bo'limga yozilgan savollarni to'g'rilaydi (idempotent). 2026-12-17 kurslar auditida topilgan."""
import json, os
P = os.path.join(os.path.dirname(__file__), '../web/data.json')
FIX = {
    1599: ('6. Tarmoqlar', 'Tarmoqlar va Internet'),                       # IP-manzil
    1602: ('7. Xavfsizlik va raqamli xizmatlar', 'Xavfsizlik va raqamli xizmatlar'),  # ERI shifrlash turi
    1603: ('7. Xavfsizlik va raqamli xizmatlar', 'Xavfsizlik va raqamli xizmatlar'),  # RSA
    1626: ('3. Mantiq va algoritmlar', 'Mantiq'),                            # qidiruv so'rovi mantiqi (A & B)
    1627: ('6. Tarmoqlar', 'Tarmoqlar va Internet'),                       # SMTP
}
d = json.load(open(P)); n = 0
for q in d:
    if q['id'] in FIX and (q['sec'], q['top']) != FIX[q['id']]:
        q['sec'], q['top'] = FIX[q['id']]; n += 1
json.dump(d, open(P, 'w'), ensure_ascii=False, separators=(',', ':'))
print('tuzatildi', n)
