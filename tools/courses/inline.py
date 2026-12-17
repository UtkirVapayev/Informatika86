"""course_ui.js va goal_ui.js ni index.html ichiga joylaydi (markerlar orasidagi blokni almashtiradi)."""
import os
D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, '../../web/index.html')
s = open(P).read()
BLOCKS = [(os.path.join(D, 'course_ui.js'), '// ===== Kurslar: xarita', 'window.__crs ='),
          (os.path.join(D, '../app/goal_ui.js'), "// ===== Maqsad va o'quv yo'li", 'window.__goal =')]
for path, start, end in BLOCKS:
    js = open(path).read().rstrip('\n') + '\n'
    if start in s:
        a = s.index(start); e = s.index('\n', s.index(end, a)) + 1
        s = s[:a] + js + s[e:]
    else:  # birinchi marta: kurslar blokidan keyin qo'yamiz
        k = s.index('\n', s.index('window.__crs =')) + 1
        s = s[:k] + js + s[k:]
    print('joylandi', os.path.basename(path), len(js))
open(P, 'w').write(s)
