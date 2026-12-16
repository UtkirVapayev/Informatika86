import sys, importlib
mod = importlib.import_module(sys.argv[1]); its = mod.items()
h = '<html><body style="font-family:Arial;width:720px">'
for n, it in enumerate(its):
    h += f'<div style="border:1px solid #ccc;margin:6px;padding:6px"><b>#{n}</b><pre style="white-space:pre-wrap">' + it['q'] + '</pre>' + it.get('svg', '')
    if it.get('os'):
        h += '<div style="display:grid;grid-template-columns:repeat(4,170px)">' + ''.join(f'<div style="border:3px solid {"green" if i == it["a"] else "#ddd"}">' + s + '</div>' for i, s in enumerate(it['os'])) + '</div>'
    else:
        h += '<p>' + ' | '.join((f'<b style="color:green">{o}</b>' if i == it['a'] else o) for i, o in enumerate(it['o'])) + '</p>'
    h += '</div>'
open(f'/tmp/vis/{sys.argv[1]}.html', 'w').write(h)
