"""course_ui.js ni index.html ichiga joylaydi (markerlar orasidagi blokni almashtiradi)."""
import os
D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, '../../web/index.html')
s = open(P).read(); js = open(os.path.join(D, 'course_ui.js')).read().rstrip('\n') + '\n'
a = s.index('// ===== Kurslar: xarita'); e = s.index('\n', s.index('window.__crs =', a)) + 1
s = s[:a] + js + s[e:]
open(P, 'w').write(s); print('joylandi', len(js))
