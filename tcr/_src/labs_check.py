#!/usr/bin/env python3
"""Compare the hand-written recipe list in p_labs.py with the lab scripts of the mod.

    python labs_check.py <mod>
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import p_labs

FILES = {'lab': 'Structures/Industrial/Other/DrugLab/DrugLab.as',
         'machine': 'Structures/Industrial/Factories/Production/AutoChemLab/ChemLab.as'}


def reactions(path):
    """[(heat limits, pressure limits, outputs, reagents tested)] for every top level `if` of React()."""
    text = open(path, encoding='utf-8-sig', errors='replace').read()
    text = re.sub(r'/\*.*?\*/', '', text, flags=re.S)
    text = '\n'.join(re.sub(r'//.*$', '', line) for line in text.split('\n'))
    start = text.index('void React(')
    text = text[start:text.index('"next_react", getGameTime() + 15', start)]
    starts = [m for m in re.finditer(r'if\s*\(((?:pressure|heat)\b[^\n]*)\)', text)]
    out = []
    for i, m in enumerate(starts):
        cond = m.group(1)
        body = text[m.end():starts[i + 1].start() if i + 1 < len(starts) else len(text)]
        made = set(re.findall(r'createFor\(this,\s*"(\w+)"', body))
        if not made:
            continue

        def limits(word):
            lo = hi = None
            for op, value in re.findall(word + r'\s*([<>]=?)\s*(\d+)', cond):
                value = int(value)
                if op[0] == '>':
                    lo = value - 1 if op == '>=' and word == 'heat' else value
                else:
                    hi = value
            return lo, hi

        lo, hi = limits('pressure')
        if lo == 1000:          # always true: heat is never below 25
            lo = None
        out.append((limits('heat'), (lo, hi), made))
    return out


def expected(kind):
    for r in p_labs.RECIPES:
        if r['kind'] not in (kind, 'both'):
            continue
        out = r['mout'] if kind == 'machine' and r['mout'] else r['out']
        yield r['title'], r['heat'], r['pres'], {b for b, _, _ in out}


# differences that the cards explain in words
NOTED = {('machine', 'Babby'): 'heat up to 750', ('machine', 'Oil Drum'): 'pressure below 200000'}

bad = 0
for kind, rel in FILES.items():
    code = reactions(os.path.join(sys.argv[1], rel))
    wiki = list(expected(kind))
    for title, heat, pres, out in wiki:
        same = [c for c in code if c[2] == out]
        if not any(c[0] == heat and c[1] == pres for c in same):
            if (kind, title) in NOTED and same:
                continue
            bad += 1
            print('%s: %s heat %s pressure %s %s | code: %s' % (kind, title, heat, pres, sorted(out), [c[:2] for c in same]))
    print('%s: %d recipes in code, %d in the wiki' % (kind, len(code), len(wiki)))
    bad += abs(len(code) - len(wiki))
print('mismatches:', bad)
sys.exit(1 if bad else 0)
