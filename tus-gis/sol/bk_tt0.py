# -*- coding: utf-8 -*-
# 2026 sonbahar biyokimya: önceki pakette (sol/gis.py) yazılan çözümler
import importlib.util, os
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gis.py')
_sp = importlib.util.spec_from_file_location('gis_old', _p); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
SOL = {}
for n in (29, 30, 32, 33, 35, 36, 37, 38, 42, 44, 46):
    s = dict(_m.SOL[n]); d = dict(exp=s['exp'], oe=s['oe'], kod=s.get('kod'))
    ss = s.get('ss')
    if ss and ss.get('book'):
        d['ss'] = (ss['book'].replace('.pdf', ''), ss['p'], ss['find'])
    if s.get('schema'):
        d['schema'] = s['schema']
    SOL[f'2026_sonbahar#{n}'] = d
