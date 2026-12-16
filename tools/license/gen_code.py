#!/usr/bin/env python3
"""Informatika 86+ — Premium aktivatsiya kodini yaratish.

Foydalanish:
  python3 gen_code.py --key license_seed.hex --id K7M3-9Q2E --plan mavsum
  python3 gen_code.py --key license_seed.hex --id K7M3-9Q2E --days 30 --plan sinov --serial 15

Yopiq kalit (license_seed.hex) — maxfiy. Uni repoga qo'ymang va hech kimga bermang:
kimda shu kalit bo'lsa, istalgancha kod yarata oladi.
Talab: pip install cryptography
"""
import argparse
import datetime as dt
import json
import os
import sys

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

B32 = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"
EPOCH = dt.date(2026, 1, 1)
PLANS = {"mavsum": (1, 92), "yil": (2, 366), "sinov": (3, 14), "cheksiz": (9, 0)}
LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "berilgan_kodlar.jsonl")


def b32enc(b: bytes) -> str:
    v = bits = 0
    out = []
    for x in b:
        v = (v << 8) | x
        bits += 8
        while bits >= 5:
            bits -= 5
            out.append(B32[(v >> bits) & 31])
    if bits:
        out.append(B32[(v << (5 - bits)) & 31])
    return "".join(out)


def parse_id(s: str) -> bytes:
    s = s.upper().replace("-", "").replace(" ", "").replace("O", "0").replace("I", "1").replace("L", "1")
    if s in ("*", ""):
        return bytes(5)
    if len(s) != 8 or any(c not in B32 for c in s):
        sys.exit(f"Ilova ID noto'g'ri: {s!r} (8 belgi bo'lishi kerak, masalan K7M3-9Q2E)")
    v = 0
    for c in s:
        v = (v << 5) | B32.index(c)
    return v.to_bytes(5, "big")


def next_serial() -> int:
    if not os.path.exists(LOG):
        return 1
    with open(LOG, encoding="utf-8") as f:
        return 1 + sum(1 for line in f if line.strip())


def main():
    ap = argparse.ArgumentParser(description="Premium aktivatsiya kodi")
    ap.add_argument("--key", required=True, help="yopiq kalit fayli (64 ta hex belgi)")
    ap.add_argument("--id", required=True, help="xaridorning Ilova ID'si (yoki * — istalgan telefon)")
    ap.add_argument("--plan", default="mavsum", choices=PLANS)
    ap.add_argument("--days", type=int, help="muddat, kun (0 = muddatsiz); berilmasa tarifdagi muddat")
    ap.add_argument("--serial", type=int, help="kod raqami; berilmasa avtomatik")
    ap.add_argument("--buyer", default="", help="xaridor (faqat jurnal uchun)")
    a = ap.parse_args()

    seed = bytes.fromhex(open(a.key).read().strip())
    key = Ed25519PrivateKey.from_private_bytes(seed)
    plan, days = PLANS[a.plan]
    if a.days is not None:
        days = a.days
    exp = 0
    if days > 0:
        exp_date = dt.date.today() + dt.timedelta(days=days)
        exp = (exp_date - EPOCH).days
    serial = a.serial or next_serial()
    payload = bytes([1, plan]) + exp.to_bytes(2, "big") + (serial & 0xFFFF).to_bytes(2, "big") + parse_id(a.id)
    sig = key.sign(b"I86L1" + payload)
    code = "I86-" + b32enc(payload + sig)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps({"serial": serial, "id": a.id, "plan": a.plan, "days": days,
                            "date": dt.date.today().isoformat(), "buyer": a.buyer}, ensure_ascii=False) + "\n")
    until = (EPOCH + dt.timedelta(days=exp)).strftime("%d.%m.%Y") if exp else "muddatsiz"
    print(f"Kod №{serial} · {a.plan} · {until}\n\n{code}\n")


if __name__ == "__main__":
    main()
