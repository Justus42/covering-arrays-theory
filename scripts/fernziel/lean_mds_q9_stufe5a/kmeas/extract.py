import re, sys
def blocks(path):
    txt = open(path).read()
    out = {}
    # top-level declarations start at column 0 with def/theorem
    parts = re.split(r'\n(?=(?:/--|def |theorem |end |namespace |open ))', txt)
    for p in parts:
        m = re.match(r'(?:/--.*?-/\n)?(def|theorem) (\S+)', p, re.S)
        if m: out[m.group(2)] = p
    return out
