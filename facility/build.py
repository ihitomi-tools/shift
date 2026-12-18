#!/usr/bin/env python3
"""使い方: python3 build.py 出力.html 表データ1.json [表データ2.json ...]
表データは、おしごと手帳の sheets/YYYY-MM の中身（month, rows, events）。実名が入るので、出力はリポジトリに入れないこと。"""
import json, sys, datetime
out, files = sys.argv[1], sys.argv[2:]
data = {}
for f in files:
    d = json.load(open(f, encoding='utf-8'))
    data[d['month']] = {'rows': d['rows'], 'events': d.get('events', {})}
tpl = open(__file__.rsplit('/', 1)[0] + '/view.template.html', encoding='utf-8').read()
meta = {'note': '試作です。施設の勤務表（PDF）をもとにしています。', 'built': datetime.date.today().isoformat()}
html = tpl.replace('/*DATA*/{}/*END*/', json.dumps(data, ensure_ascii=False, separators=(',', ':'))).replace('/*META*/{}/*END*/', json.dumps(meta, ensure_ascii=False))
open(out, 'w', encoding='utf-8').write(html)
print('wrote', out, len(html), 'bytes', sorted(data))
