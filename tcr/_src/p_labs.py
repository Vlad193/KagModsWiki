"""The chemical labs page: every reaction as a card.

The recipe list is written by hand from DrugLab.as and ChemLab.as; labs_check.py compares it with the code.
"""
import math
from gen import *

BOTH, LAB, MACHINE = 'both', 'lab', 'machine'


def R(title, kind, heat, pres, inputs, out, mout=None, chem=None, tip=None):
    """heat/pres: (min, max), None = no limit. inputs: (blob, amount, note). out: (blob, amount, chance)."""
    return dict(title=title, kind=kind, heat=heat, pres=pres, inputs=inputs, out=out,
                mout=mout, chem=chem, tip=tip, group=None)


KEEP = ('не витрачається без Crak', 'не тратится без Crak', 'kept unless Crak comes out')
PER = lambda n: (n + ' за кожну витрачену одиницю', n + ' за каждую потраченную единицу', n.replace(',', '.') + ' per unit used')
RECIPES = [
    R('Acid Drum', BOTH, (300, None), (20000, None),
      [('mat_mustard', '1', None), ('mat_fuel', '1', None)], [('mat_acid', PER('8–9'), None)],
      mout=[('mat_acid', PER('8–10'), None)],
      tip=('За один раз переробляється порція не більше тиск × 0,00015.', 'За раз перерабатывается не больше давление × 0,00015.', 'One run processes at most pressure × 0.00015.')),
    R('Babby', BOTH, (100, 500), (None, 20000),
      [('mat_acid', '20', None), ('mat_coal', '15', None)], [('babby', '2–4', None)],
      chem=('У машині верхня межа нагріву вища: <b>750</b>.', 'В машине верхний предел нагрева выше: <b>750</b>.', 'The machine allows heat up to <b>750</b>.')),
    R('Bobongo', BOTH, (500, None), (None, None),
      [('mat_dirt', '50', None), ('mat_meat', '15 (треба 16+)|15 (нужно 16+)|15 (need 16+)', None), ('mat_acid', '25', None)],
      [('bobongo', '3–7', None), ('mat_methane', '0–49', None), ('fuskpill', '2–3', '5%'), ('fusk', '1', '≈1.7%')],
      mout=[('bobongo', '3–7', None), ('mat_methane', '0–49', None), ('fusk', '2–3', '5%'), ('mat_fusk', '5–15', '5%')]),
    R('Boof', BOTH, (None, 500), (None, None),
      [('mat_ganja', '20', None), ('mat_dirt', '20', None)], [('boof', '1–2', None)]),
    R('Boof Gas + Boof', BOTH, (700, None), (None, None),
      [('ganjapod', '1', None)], [('mat_boof', '10–14', None), ('boof', '1', None)]),
    R('Carbon', BOTH, (1000, None), (100000, None),
      [('mat_coal', 'порція|порция|a batch', None), ('mat_steelingot', '6', None)], [('mat_carbon', PER('1,75'), None)],
      chem=('У машині досить <b>4</b> сталевих зливків замість 6.', 'В машине хватает <b>4</b> стальных слитков вместо 6.', 'The machine needs only <b>4</b> steel ingots instead of 6.'),
      tip=('Порція вугілля — не більше тиск × 0,0002.', 'Порция угля — не больше давление × 0,0002.', 'A coal batch is at most pressure × 0.0002.')),
    R('Crak / Coal', BOTH, (500, None), (None, 5000),
      [('fiks', '1', KEEP)], [('crak', '1', '30%'), ('mat_coal', '3–12', '70%')],
      tip=('Без газів тиск лишається нижче 5000 лише до нагріву ≈1160.', 'Без газов давление ниже 5000 лишь до нагрева ≈1160.', 'With no gas, pressure stays under 5000 only up to heat ≈1160.')),
    R('Dew', BOTH, (None, 500), (10000, None),
      [('mat_protopopov', '50', None), ('mat_acid', '50', None), ('mat_mithril', '25', None)], [('dew', '2–5', None)]),
    R('Dirt', LAB, (100, None), (None, 50000),
      [('mat_acid', '1', None)], [('mat_dirt', '≈12 за одиницю кислоти|≈12 за единицу кислоты|≈12 per unit of acid', None)],
      tip=('Спрацьовує, щойно в лабораторії є кислота й <b>немає м’яса</b> — і з’їдає її паралельно з іншими рецептами.',
           'Срабатывает, когда в лаборатории есть кислота и <b>нет мяса</b>, — и ест её параллельно с другими рецептами.',
           'Fires whenever there is acid and <b>no meat</b>, eating it alongside other recipes.')),
    R('Domino + Enriched Mithril', BOTH, (1500, None), (25000, None),
      [('mat_mithril', '50', None), ('mat_acid', '25', None)], [('domino', '2–4', None), ('mat_mithrilenriched', '0–9', None), ('mat_fuel', '0–39', None)]),
    R('Explodium', BOTH, (None, 300), (None, None),
      [('mat_dangerousmeat', '15', None)], [('mat_explodium', '1–2', None), ('mat_meat', '9–13', None)]),
    R('Fiks + Domino', BOTH, (500, 2000), (None, 25000),
      [('mat_acid', '15', None), ('mat_mithril', '5', None)], [('fiks', '0–3', None), ('domino', '0–3', None)],
      mout=[('fiks', '0–5', None), ('domino', '0–5', None)]),
    R('Foof Juice', BOTH, (1000, 2000), (20000, None),
      [('mat_acid', '25', None), ('mat_oil', '20', None), ('bobomax', '1', None)], [('foof', '3–9', None)],
      mout=[('foof', '1–2', None)]),
    R('Fuel Drum', BOTH, (750, None), (40000, None),
      [('mat_oil', '1', None), ('mat_methane', '1', None)], [('mat_fuel', PER('1,5'), None)],
      tip=('Порція — не більше тиск × 0,0002 за раз.', 'Порция — не больше давление × 0,0002 за раз.', 'A batch is at most pressure × 0.0002.')),
    R('Fuel + Acid + Dirt', BOTH, (1000, None), (10000, 50000),
      [('mat_oil', '1', None)], [('mat_fuel', PER('0,75'), None), ('mat_acid', PER('0,25'), None), ('mat_dirt', PER('0,5'), None)]),
    R('Fumes', BOTH, (500, None), (100000, None),
      [('mat_fuel', '50', None), ('mat_acid', '50', None), ('mat_coal', '50', None)], [('fumes', '2–6', None)]),
    R('Gae Gas', LAB, (499, None), (None, 100000),
      [('love', '1', None), ('mat_mustard', '50', None)], [('mat_gae', '100–149', None)]),
    R('Gooby-635', BOTH, (1000, None), (25000, None),
      [('rippio', '1', None), ('fiks', '1', None), ('mat_dangerousmeat', '45', None)],
      [('goobypill', '2–3', None), ('gooby', '1–2', '33%')], mout=[('gooby', '1–2', None)]),
    R('Love', LAB, (1199, None), (None, 50000),
      [('rippio', '1', None), ('mat_acid', '25', None)], [('love', '1', None)]),
    R('Love Gas', LAB, (1000, None), (None, None),
      [('protopopovbulb', '1', None), ('mat_rippio', '25', None)], [('mat_love', '15–25', None), ('love', '1–2', '50%')]),
    R('Methane + Acid', BOTH, (300, None), (None, None),
      [('mat_meat', '1', None)], [('mat_methane', PER('3'), None), ('mat_acid', PER('3'), None)],
      mout=[('mat_methane', PER('0,75'), None), ('mat_acid', PER('0,75'), None)],
      tip=('Ручна лабораторія дає <b>вчетверо більше</b> з того самого м’яса.', 'Ручная лаборатория даёт <b>вчетверо больше</b> из того же мяса.', 'The manual lab gets <b>four times more</b> from the same meat.')),
    R('Oil Drum', BOTH, (1300, None), (70000, None),
      [('mat_coal', 'порція|порция|a batch', None)], [('mat_oil', PER('1,75'), None)],
      chem=('У машині тиск має бути ще й <b>нижче 200000</b>.', 'В машине давление должно быть ещё и <b>ниже 200000</b>.', 'The machine also needs pressure <b>below 200000</b>.'),
      tip=('<b>Сталевих зливків</b> у лабораторії не має бути. Порція — не більше тиск × 0,0002.', '<b>Стальных слитков</b> внутри быть не должно. Порция — не больше давление × 0,0002.', 'There must be <b>no steel ingots</b> inside. A batch is at most pressure × 0.0002.')),
    R('Oil + Acid + Fusk', BOTH, (1400, None), (None, None),
      [('protopopovbulb', '1', None)], [('mat_acid', '50–124', None), ('mat_oil', '25–124', None), ('fuskpill', '1–2', '30%')],
      mout=[('mat_acid', '50–124', None), ('mat_oil', '25–124', None), ('fusk', '1–2', '30%'), ('mat_fusk', '15–35', '30%')]),
    R('Paxilon', BOTH, (500, None), (None, None),
      [('mat_oil', '25', None), ('vodka', '1', None)], [('paxilonpill', '2–3', None), ('fuskpill', '2–3', '5%')],
      mout=[('paxilon', '2–3', None), ('mat_paxilon', '15–49', None), ('fusk', '2–3', '3%'), ('mat_fusk', '5–15', '3%')]),
    R('Poot + Bobomax', BOTH, (700, None), (40000, None),
      [('mat_acid', '25 (треба 26+)|25 (нужно 26+)|25 (need 26+)', None), ('mat_methane', '25', None), ('mat_mithrilenriched', '5', None), ('mat_meat', '10', None)],
      [('poot', '1–2', None), ('bobomax', '0–1', None), ('mat_oil', '0–24', None)]),
    R('Propesko', BOTH, (500, None), (None, 100000),
      [('mat_fuel', '25', None), ('mat_sulphur', '150', None), ('mat_coal', '100', None)], [('propesko', '1', None), ('love', '2', '10%')],
      mout=[('propesko', '1–2', None)]),
    R('Rippio', BOTH, (2250, None), (None, None),
      [('mat_oil', '25', None), ('stim', '1', None)], [('rippiopill', '2–3', None), ('rippio', '1–2', '50%'), ('love', '2', '30%')],
      mout=[('rippio', '1–2', None), ('mat_rippio', '10–44', None)],
      tip=('Потрібен саме <b>шприц</b> Stim, а не пігулка.', 'Нужен именно <b>шприц</b> Stim, а не таблетка.', 'It takes the Stim <b>syringe</b>, not the pill.')),
    R('Schisk + Bobomax', BOTH, (2000, None), (40000, None),
      [('mat_oil', '15 (треба 25+)|15 (нужно 25+)|15 (need 25+)', None), ('mat_mithril', '5 (треба 25+)|5 (нужно 25+)|5 (need 25+)', None)],
      [('schisk', '2–4', None), ('bobomax', '1–3', None)], mout=[('schisk', '2–3', None), ('bobomax', '1–2', None)]),
    R('Sosek', BOTH, (1500, None), (50000, None),
      [('mat_fuel', '50', None), ('mat_coal', '50', None), ('vodka', '1', None)], [('sosek', '2–4', None)]),
    R('Stim', BOTH, (400, None), (25000, None),
      [('mat_sulphur', '50', None), ('mat_acid', '25', None)],
      [('stimpill', '1–2', None), ('stim', '0–2', '50%'), ('mat_dirt', '0–14', None), ('mat_mustard', '5–19', None)],
      mout=[('stim', '1–4', None), ('mat_dirt', '0–14', None), ('mat_mustard', '5–19', None)]),
    R('Sulphur', MACHINE, (100, None), (None, 50000),
      [('mat_acid', '1', None)], [('mat_sulphur', '2–4 за одиницю кислоти|2–4 за единицу кислоты|2–4 per unit of acid', None)],
      tip=('Лише коли всередині <b>немає ні м’яса, ні гірчичного газу</b>.', 'Только когда внутри <b>нет ни мяса, ни горчичного газа</b>.', 'Only with <b>no meat and no mustard gas</b> inside.')),
    R('Vodka', BOTH, (1000, None), (None, None),
      [('grain', '2', None)], [('vodka', '1–2', None)]),
]

# ---- drawing ----
import re
NAMES = {'mat_dangerousmeat': 'High Grade Mystery Meat', 'mat_meat': 'Low Grade Mystery Meat', 'grain': 'Grain'}


def nm(b):
    return NAMES.get(b) or name_of(b)


def words(v, lang):
    if isinstance(v, str) and '|' in v:
        v = tuple(v.split('|'))
    return t(v, lang)


CHIP = 'display:inline-flex;align-items:center;gap:7px;padding:4px 11px;border:1px solid var(--line);border-radius:999px;background:var(--panel2);margin:0 6px 6px 0;line-height:1.3'
HEAD = 'color:var(--dim);font-size:11.5px;text-transform:uppercase;letter-spacing:.09em;margin:10px 0 6px'
COLORS = {BOTH: '#e6b85c', LAB: '#6fd3a0', MACHINE: '#6fb3e6'}
BADGE = {BOTH: ('Обидві лабораторії', 'Обе лаборатории', 'Both labs'), LAB: ('Лише ручна лабораторія', 'Только ручная лаборатория', 'Manual lab only'),
         MACHINE: ('Лише хімічна машина', 'Только химическая машина', 'Chemical machine only')}
HEAT, PRES = ('Нагрів', 'Нагрев', 'Heat'), ('Тиск', 'Давление', 'Pressure')
ANY = ('будь-який', 'любой', 'any')


def span(lim, lang):
    lo, hi = lim
    # "≥500" in code is shown as such
    if lo in (499, 1199):
        lo_text = '≥ %d' % (lo + 1)
    else:
        lo_text = '&gt; %d' % lo if lo is not None else None
    hi_text = '&lt; %d' % hi if hi is not None else None
    return ' · '.join(x for x in (lo_text, hi_text) if x) or t(ANY, lang)


def chips(rows, lang):
    out = []
    for b, amount, extra in rows:
        text = '%s <b>%s</b>' % (pic(b), html.escape(nm(b)))
        a = words(amount, lang)
        out.append('<span style="%s">%s <span style="color:var(--acc)">%s</span>%s</span>' % (
            CHIP, text, a if ' ' in a and not a[0].isdigit() else ('×' if len(a) < 6 else '') + a,
            '' if extra is None else ' <span style="color:var(--dim)">%s</span>' % words(extra, lang)))
    return ''.join(out)


def clicks(r, lang):
    lo = r['heat'][0]
    if lo is None:
        return ''
    n = max(0, math.ceil((lo + 1 - 25) / 100))
    return t((' ≈%d× <i>Increase Heat</i> з холодної' % n, ' ≈%d× <i>Increase Heat</i> с холодной' % n, ' ≈%d× <i>Increase Heat</i> from cold' % n), lang)


def card(r):
    def draw(lang):
        color = COLORS[r['kind']]
        out = ['<div style="border:1px solid var(--line);border-left:4px solid %s;border-radius:14px;background:var(--panel);padding:14px 18px 8px">' % color]
        out.append('<div style="display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center">'
                   '<span style="color:%s;border:1px solid %s;border-radius:6px;padding:1px 9px;font-size:12px">%s</span>' % (color, color, t(BADGE[r['kind']], lang)))
        out.append('<span><span style="color:var(--dim)">%s</span> <b style="color:#ff8466">%s</b></span>' % (t(HEAT, lang), span(r['heat'], lang)))
        out.append('<span><span style="color:var(--dim)">%s</span> <b style="color:#6fb3e6">%s</b></span></div>' % (t(PRES, lang), span(r['pres'], lang)))
        out.append('<div style="%s">%s</div><div>%s</div>' % (HEAD, t(('Кладете', 'Кладёте', 'Put in'), lang), chips(r['inputs'], lang)))
        out.append('<div style="%s">%s</div><div>%s</div>' % (HEAD, t(('Отримуєте', 'Получаете', 'Get'), lang), chips(r['out'], lang)))
        if r['mout']:
            out.append('<div style="border-top:1px dashed var(--line);margin-top:6px"><div style="%s;color:#6fb3e6">%s</div><div>%s</div></div>' % (
                HEAD, t(('У хімічній машині натомість', 'В химической машине вместо этого', 'The chemical machine gives instead'), lang), chips(r['mout'], lang)))
        for extra in (r['chem'], r['tip']):
            if extra:
                out.append('<p style="margin:4px 0 6px;color:var(--dim);font-size:13.5px">%s</p>' % t(extra, lang))
        hint = clicks(r, lang) if r['kind'] != MACHINE else ''
        if hint and r['heat'][0] >= 300:
            out.append('<p style="margin:4px 0 6px;color:var(--dim);font-size:13.5px">🔥%s</p>' % hint)
        out.append('</div>')
        return ''.join(out)
    return draw


FIRST_RECIPE = 4        # three <h3> sections stand before the first recipe


def index(lang):
    cells = []
    for i, r in enumerate(RECIPES):
        cells.append('<a href="#s%d" style="display:flex;align-items:center;gap:8px;padding:7px 11px;border:1px solid var(--line);border-left:3px solid %s;border-radius:9px;background:var(--panel);color:var(--text)">%s<span>%s</span></a>'
                     % (FIRST_RECIPE + i, COLORS[r['kind']], pic(r['out'][0][0]), html.escape(r['title'])))
    legend = ' &nbsp; '.join('<span style="color:%s">▍</span> %s' % (COLORS[k], t(BADGE[k], lang)) for k in (BOTH, LAB, MACHINE))
    return '<p style="color:var(--dim)">%s</p><div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:8px">%s</div>' % (legend, ''.join(cells))


def fuel_needed(limit, heat):
    base = limit ** (1 / max(1, 1 + heat * 0.0002))
    return max(0, int(math.ceil((base - 1000) / 100.0 - 1e-9)))


LIMITS = (5000, 10000, 20000, 25000, 40000, 50000, 70000, 100000)
PRESSURE_TABLE = table([('Нагрів \\ тиск понад', 'Нагрев \\ давление выше', 'Heat \\ pressure above')] + [str(x) for x in LIMITS],
                       [['<b>%d</b>' % heat] + [str(fuel_needed(x, heat)) for x in LIMITS] for heat in (325, 525, 825, 1025, 1325, 1525, 2025, 2325)])

# ---- the centrifuge, read from its source when the mod is at hand ----
CENTRIFUGE = [('stimpill', 2, 'stim', 1), ('fuskpill', 2, 'fusk', 1), ('fusk', 3, 'mat_fusk', 10), ('rippiopill', 2, 'rippio', 1), ('rippio', 2, 'mat_rippio', 25),
              ('goobypill', 2, 'gooby', 1), ('paxilonpill', 2, 'paxilon', 1), ('paxilon', 2, 'mat_paxilon', 20), ('love', 2, 'mat_love', 15), ('boof', 2, 'mat_boof', 25),
              ('mat_ganja', 8, 'tea', 1), ('mat_protopopov', 1, 'mat_acid', 50), ('crak', 2, 'mat_crak', 25), ('polymorphine', 2, 'mat_polymorphine', 25)]


def side(b, n):
    return lambda lang: '<span style="white-space:nowrap">%s %d × %s</span>' % (pic(b), n, html.escape(nm(b)))


import html

blocks = [
    figures(('b_druglab.png', 'Chemical Laboratory'), ('b_chemlab.png', 'Chemical Machine'), ('b_liquificator.png', 'Centrifuge')),
    h(('Дві лабораторії', 'Две лаборатории', 'The two labs')),
    table([('', '', ''), 'Chemical Laboratory', 'Chemical Machine'], [
        [('Ціна', 'Цена', 'Cost'), lambda l: cost([['blob', 'mat_steelingot', '10'], ['blob', 'mat_copperingot', '30']], l),
         lambda l: cost([['blob', 'mat_steelingot', '20'], ['blob', 'mat_ironingot', '10'], ['blob', 'mat_copperingot', '40'], ['blob', 'bp_chemistry', '1']], l)],
        [('Запуск реакції', 'Запуск реакции', 'Reaction start'), ('кнопка <b>React</b>, не частіше ніж раз на 0,5 с', 'кнопка <b>React</b>, не чаще раза в 0,5 с', 'the <b>React</b> button, at most every 0.5 s'),
         ('сама, приблизно раз на 6 с (Gyromat прискорює)', 'сама, примерно раз в 6 с (Gyromat ускоряет)', 'on its own, about every 6 s (a Gyromat speeds it up)')],
        [('Нагрів', 'Нагрев', 'Heat'), ('<i>Increase Heat</i> +100; остигає на ≈21 за секунду', '<i>Increase Heat</i> +100; остывает на ≈21 в секунду', '<i>Increase Heat</i> +100; cools by ≈21 per second'),
         ('+100 і <i>Decrease Heat</i> −100; <b>сама не остигає</b>', '+100 и <i>Decrease Heat</i> −100; <b>сама не остывает</b>', '+100 and <i>Decrease Heat</i> −100; <b>never cools by itself</b>')],
        [('Вибухає при тиску понад', 'Взрывается при давлении выше', 'Explodes above'), '150 000', '180 000'],
        [('З Catalyzer усередині', 'С Catalyzer внутри', 'With a Catalyzer inside'), '×1,5', '×1,65'],
        [('Інвентар', 'Инвентарь', 'Inventory'), '5×3', '4×3'],
    ]),
    p(('Покращення мідними зливками (10 × рівень) додає +20 000 до межі тиску.', 'Улучшение медными слитками (10 × уровень) даёт +20 000 к пределу давления.', 'An upgrade with copper ingots (10 × level) adds +20,000 to the pressure limit.')),
    ol(('Покладіть реагенти всередину.', 'Положите реагенты внутрь.', 'Put the reagents inside.'),
       ('Наберіть тиск газами та рідинами, нагрів — кнопкою.', 'Наберите давление газами и жидкостями, нагрев — кнопкой.', 'Build pressure with gases and liquids, heat with the button.'),
       ('Натисніть <b>React</b> (ручна) або зачекайте (машина).', 'Нажмите <b>React</b> (ручная) или подождите (машина).', 'Press <b>React</b> (manual) or wait (machine).'),
       ('Заберіть продукт, доки його не з’їла наступна реакція.', 'Заберите продукт, пока его не съела следующая реакция.', 'Take the product out before the next reaction eats it.')),
    warn(('За один запуск спрацьовують <b>усі</b> рецепти, умови яких виконані, а не лише той, що вам потрібен. Не тримайте всередині зайвого.',
          'За один запуск срабатывают <b>все</b> рецепты, условия которых выполнены, а не только нужный. Не держите внутри лишнего.',
          'One run fires <b>every</b> recipe whose conditions are met, not only the one you want. Keep spare reagents out.')),
    h(('Тиск і нагрів', 'Давление и нагрев', 'Pressure and heat')),
    p(('<code>тиск = (1000 + 100×Fuel + 75×Acid + 75×Methane + 25×Mustard) ^ (1 + нагрів × 0,0002)</code>',
       '<code>давление = (1000 + 100×Fuel + 75×Acid + 75×Methane + 25×Mustard) ^ (1 + нагрев × 0,0002)</code>',
       '<code>pressure = (1000 + 100×Fuel + 75×Acid + 75×Methane + 25×Mustard) ^ (1 + heat × 0.0002)</code>')),
    p(('Тиск завжди понад 1000, тому в картках «будь-який» означає, що гази не потрібні. Таблиця показує, скільки <b>Fuel Drum</b> треба, щоб перевищити поріг (реагенти-гази вже додають свою частку; кислоти й метану потрібно в 1,33 раза більше, ніж палива).',
       'Давление всегда выше 1000, поэтому «любой» значит, что газы не нужны. Таблица показывает, сколько <b>Fuel Drum</b> нужно для порога (газы-реагенты уже дают свою долю; кислоты и метана нужно в 1,33 раза больше).',
       'Pressure is always above 1000, so “any” means no gas is needed. The table shows how much <b>Fuel Drum</b> passes each threshold (gas reagents already count; you need 1.33× more acid or methane than fuel).')),
    PRESSURE_TABLE,
    p(('<b>Мітрил гріє сам:</b> щотакту нагрів росте на (3×Mithril + 15×Enriched)² / 20000. У ручній лабораторії це перемагає охолодження приблизно від 125 мітрилу чи 25 збагаченого; машина не остигає, тож у ній росте з будь-якою кількістю. <b>Refrigerant</b> усередині зупиняє це накопичення.',
       '<b>Мифрил греет сам:</b> каждый такт нагрев растёт на (3×Mithril + 15×Enriched)² / 20000. В ручной это побеждает остывание примерно от 125 мифрила или 25 обогащённого; машина не остывает. <b>Refrigerant</b> внутри останавливает накопление.',
       '<b>Mithril heats on its own:</b> every tick heat rises by (3×Mithril + 15×Enriched)² / 20000. In the manual lab this beats cooling from about 125 mithril or 25 enriched; the machine never cools. A <b>Refrigerant</b> inside stops the build-up.')),
    h(('Покажчик рецептів A–Z', 'Указатель рецептов A–Z', 'Recipe index A–Z')),
    index,
]
for r in RECIPES:
    blocks += [h(r['title']), card(r)]

blocks += [
    h(('Центрифуга', 'Центрифуга', 'Centrifuge')),
    p(('<b>Centrifuge</b> (12 залізних зливків, 20 дроту, 8 мітрилових зливків) не потребує нагріву: кожні ≈3 с переробляє те, що в ній лежить.',
       '<b>Centrifuge</b> (12 железных слитков, 20 провода, 8 мифриловых слитков) не требует нагрева: каждые ≈3 с перерабатывает содержимое.',
       'The <b>Centrifuge</b> (12 iron ingots, 20 wire, 8 mithril ingots) needs no heat: every ≈3 s it converts what is inside.')),
    table([('Кладете', 'Кладёте', 'Put in'), ('Отримуєте', 'Получаете', 'Get')], [[side(a, n), side(b, m)] for a, n, b, m in CENTRIFUGE]),
    h(('Де взяти реагенти', 'Где взять реагенты', 'Where to get reagents')),
    table([('Реагент', 'Реагент', 'Reagent'), ('Джерело', 'Источник', 'Source')], [
        [lambda l, b=b: '%s <b>%s</b>' % (pic(b), nm(b)), src] for b, src in [
            ('mat_acid', ('рецепти Acid Drum, Methane + Acid, з насіння-бульби', 'рецепты Acid Drum, Methane + Acid, из бульбы', 'the Acid Drum, Methane + Acid and bulb recipes')),
            ('mat_fuel', ('рецепти Fuel', 'рецепты Fuel', 'the Fuel recipes')),
            ('mat_oil', ('помпа, бурова, торговці, рецепт із вугілля', 'помпа, буровая, торговцы, рецепт из угля', 'pumpjack, oil rig, merchants, the coal recipe')),
            ('mat_methane', ('збирач метану, м’ясо в лабораторії', 'сборщик метана, мясо в лаборатории', 'methane collector, meat in a lab')),
            ('mat_mustard', ('Mechanist’s Workshop, вівтар Leutnant, рецепт Stim', 'Mechanist’s Workshop, алтарь Leutnant, рецепт Stim', 'Mechanist’s Workshop, Leutnant altar, the Stim recipe')),
            ('mat_meat', ('тварини, Grinder', 'животные, Grinder', 'animals, the grinder')),
            ('mat_dangerousmeat', ('випадає замість звичайного м’яса з тіл, у яких є Explodium', 'выпадает вместо обычного мяса из тел с Explodium', 'drops instead of normal meat from bodies holding Explodium')),
            ('mat_protopopov', ('листя рослини Protopopov', 'листья растения Protopopov', 'leaves of the Protopopov plant')),
            ('protopopovbulb', ('бульба тієї ж рослини (насіння — обряди SwagLag і Foghorn)', 'бульба того же растения (семя — обряды SwagLag и Foghorn)', 'the bulb of that plant (seed from SwagLag and Foghorn rites)')),
            ('mat_ganja', ('рослина ганжі', 'растение ганжи', 'the ganja plant')), ('ganjapod', ('стручок ганжі', 'стручок ганжи', 'a ganja pod')),
            ('grain', ('зернова рослина', 'зерновое растение', 'the grain plant')),
        ]]),
    p(('Ефекти готових препаратів — на сторінці <a href="drugs.html">препаратів</a>.', 'Эффекты готовых препаратов — на странице <a href="drugs.html">препаратов</a>.', 'What each drug does is on the <a href="drugs.html">drugs</a> page.')),
    note(('Рецептів Polymorphine, Steroid і Sturd у коді обох лабораторій немає.', 'Рецептов Polymorphine, Steroid и Sturd в коде обеих лабораторий нет.', 'Neither lab’s code has a recipe for Polymorphine, Steroid or Sturd.')),
]

page('druglab', ('Хімічні лабораторії', 'Химические лаборатории', 'Chemical labs'),
     ('Усі рецепти A–Z: реагенти, нагрів, тиск, вихід', 'Все рецепты A–Z: реагенты, нагрев, давление, выход', 'Every recipe A–Z: reagents, heat, pressure, yield'), blocks)
