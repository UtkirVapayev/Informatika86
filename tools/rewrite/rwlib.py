"""Qayta yozilgan savollar uchun yordamchi funksiyalar.
Har bir yozuv eski savol id'siga bog'lanadi (old). Hisob va kod javoblari bajarib tekshiriladi."""
import io, contextlib, random

ITEMS = []


def R(old, q, right, wrongs, e, t='Y1'):
    """Yagona javobli savol: right — to'g'ri javob, wrongs — 3 ta chalg'ituvchi."""
    assert len(wrongs) == 3, (old, wrongs)
    opts = [str(right)] + [str(w) for w in wrongs]
    assert len(set(opts)) == 4, (old, opts)
    ITEMS.append(dict(old=old, t='Y1', q=q, opts=opts, e=e))


def run(code):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(code, {})
    return buf.getvalue().rstrip()


def C(old, intro, code, wrongs, e):
    """Kod natijasi savoli: javob kodni bajarib olinadi."""
    out = run(code)
    q = intro + '\n' + code.strip('\n')
    wr = [w for w in wrongs if w != out][:3]
    assert len(wr) == 3, (old, out, wrongs)
    R(old, q, out, wr, e.replace('{out}', out))


def M(old, q, left, right, e):
    """Moslashtirish: left[i] ↔ right[i] (to'g'ri juftlar). Ilovada R aralashtiriladi."""
    ITEMS.append(dict(old=old, t='Y2', q=q, L=left, R=right, e=e))


def S(old, q, steps, e):
    """Ketma-ketlik: steps — to'g'ri tartibda."""
    ITEMS.append(dict(old=old, t='Y3', q=q, L=steps, e=e))


def tobase(n, b):
    d = '0123456789ABCDEF'
    s = ''
    while n:
        s = d[n % b] + s
        n //= b
    return s or '0'
