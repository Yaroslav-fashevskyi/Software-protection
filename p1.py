# -*- coding: utf-8 -*-
import argparse, sys, string

UA_LOWER = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
UA_UPPER = UA_LOWER.upper()
EN_LOWER = string.ascii_lowercase
EN_UPPER = string.ascii_uppercase

def _shift(ch, k, lo, up):
    if ch in lo:
        i = lo.index(ch); return lo[(i + k) % len(lo)]
    if ch in up:
        i = up.index(ch); return up[(i + k) % len(up)]
    return ch

def caesar(text, key, decrypt=False):
    k = -key if decrypt else key
    out = []
    for ch in text:
        if ch in UA_LOWER or ch in UA_UPPER:
            out.append(_shift(ch, k, UA_LOWER, UA_UPPER))
        elif ch in EN_LOWER or ch in EN_UPPER:
            out.append(_shift(ch, k, EN_LOWER, EN_UPPER))
        else:
            out.append(ch)
    return "".join(out)

def main():
    p = argparse.ArgumentParser(description="Caesar (UA+Latin)")
    p.add_argument("--mode", choices=["encrypt","decrypt"], default="encrypt")
    p.add_argument("--key", type=int, default=21)
    p.add_argument("--text", type=str)
    a = p.parse_args()

    text = a.text if a.text is not None else sys.stdin.read()
    res = caesar(text, a.key, decrypt=(a.mode=="decrypt"))
    print(("Зашифрований: " if a.mode=="encrypt" else "Розшифрований: ") + res, flush=True)

if __name__ == "__main__":
    main()
