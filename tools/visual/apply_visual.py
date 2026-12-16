"""Rasmli savollarni web/data.json ga qo'shadi (id'lar faqat qo'shiladi; qayta ishga tushirilsa o'sha id'lar yangilanadi)."""
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import gen_logo, gen_robot, gen_logic, gen_excel, gen_scratch, gen_flow, gen_access, gen_web, gen_truth, gen_text, text_items, gen_misc
P = os.path.join(os.path.dirname(__file__), '../../web/data.json')
d = json.load(open(P))
new = [(k, it) for k, mod in [('logo', gen_logo), ('robot', gen_robot), ('logic', gen_logic), ('excel', gen_excel), ('scratch', gen_scratch), ('flow', gen_flow), ('access', gen_access), ('web', gen_web), ('truth', gen_truth), ('text', gen_text), ('hand', text_items), ('misc', gen_misc)] for it in mod.items()]
old = {}
for q in d:
    if q.get('vis'):
        old.setdefault(q['vis'], []).append(q['id'])
nid = max(q['id'] for q in d) + 1
byid = {q['id']: i for i, q in enumerate(d)}
cnt = {}
for k, it in new:
    src = {'hand': 'Original (Claude)', 'misc': 'Original (Claude, rasmli)', 'text': 'Generator (hisoblab tekshirilgan)'}.get(k, 'Generator (simulyatsiya bilan tekshirilgan)')
    it.update(src=src, real=False, vis=k)
    j = cnt.get(k, 0); cnt[k] = j + 1
    if j < len(old.get(k, [])):
        it['id'] = old[k][j]; d[byid[it['id']]] = it
    else:
        it['id'] = nid; nid += 1; d.append(it)
json.dump(d, open(P, 'w'), ensure_ascii=False, separators=(',', ':'))
print(cnt, 'jami', len(d), 'ko\'rinadigan', sum(1 for q in d if not q.get('hide')), 'hajm', os.path.getsize(P))
