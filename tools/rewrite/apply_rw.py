import json, random, difflib, sys
sys.path.insert(0, '/home/claude/scripts')
import rwlib, rw1, rw2, rw3, rw4, rw5
P = '/home/claude/informatika86/web/data.json'
d = json.load(open(P))
assert all(q['id'] == i for i, q in enumerate(d))
if any(q.get('rw') is not None for q in d):
    sys.exit('allaqachon qo\'llangan')
risk = {q['id'] for q in d if q['src'].startswith('Baza') or q['real']}
olds = {it['old'] for it in rwlib.ITEMS}
assert olds == risk, (len(olds), len(risk), sorted(risk - olds)[:10], sorted(olds - risk)[:10])
existing_q = {q['q'].strip() for q in d}
sims = []
for it in sorted(rwlib.ITEMS, key=lambda x: x['old']):
    old = d[it['old']]
    rnd = random.Random(1000 + it['old'])
    n = dict(sec=old['sec'], top=old['top'], t=it['t'], q=it['q'], e=it['e'], src='Qayta yozilgan (Claude)', real=False, m=old['m'])
    if 'lvl' in old: n['lvl'] = old['lvl']
    if it['t'] == 'Y1':
        opts = it['opts'][:]; order = list(range(4)); rnd.shuffle(order)
        n['o'] = [opts[k] for k in order]; n['a'] = order.index(0)
    elif it['t'] == 'Y2':
        R = it['R'][:]; order = list(range(len(R))); rnd.shuffle(order)
        n['L'] = it['L']; n['R'] = [R[k] for k in order]; n['a'] = [order.index(i) for i in range(len(R))]
    else:
        L = it['L'][:]; order = list(range(len(L))); rnd.shuffle(order)
        n['L'] = [L[k] for k in order]; n['a'] = [order.index(i) for i in range(len(L))]
    assert n['q'].strip() not in existing_q, it['old']
    n['id'] = len(d); n['rw'] = it['old']
    d.append(n); old['hide'] = True; old['by'] = n['id']
    r = difflib.SequenceMatcher(None, old['q'], n['q']).ratio()
    sims.append((r, it['old'], n['id']))
sims.sort(reverse=True)
print('eng o\'xshash 8 ta:', [(round(r, 2), o) for r, o, _ in sims[:8]])
print('o\'xshashlik >= 0.6:', sum(1 for r, *_ in sims if r >= 0.6))
json.dump(d, open(P, 'w'), ensure_ascii=False, separators=(',', ':'))
vis = [q for q in d if not q.get('hide')]
print('jami', len(d), 'ko\'rinadigan', len(vis))
import collections
print(collections.Counter(q['src'] for q in vis))
print(collections.Counter(q['sec'] for q in vis))
