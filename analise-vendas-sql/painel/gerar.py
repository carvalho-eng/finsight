from datetime import date
from pathlib import Path
import json, sqlite3
root=Path(__file__).resolve().parent

companies=json.loads((root/'empresas.json').read_text())
db=sqlite3.connect(':memory:')
db.execute('CREATE TABLE vendas(empresa TEXT, ano INTEGER, fim TEXT, receita INTEGER, lucro INTEGER, PRIMARY KEY(empresa,ano))')
derived=set()
for cik,name in companies.items():
    f=root/'fontes'/(cik+'.json')

    data=json.loads(f.read_text())
    assert int(cik)==int(data['cik'])
    facts=data['facts']['us-gaap']
    def annual(tags):
        out={}
        for tag in tags.split():
            for r in facts.get(tag,{}).get('units',{}).get('USD',[]):
                if r['form']!='10-K' or r.get('fp')!='FY' or not r.get('start'): continue
                end=date.fromisoformat(r['end'])
                if 355<(end-date.fromisoformat(r['start'])).days<375 and 0<(date.fromisoformat(r['filed'])-end).days<150:
                    out[end.year if name=='Salesforce' else r['fy']]=r
        return out
    rev=annual('SalesRevenueNet Revenues RevenueFromContractWithCustomerExcludingAssessedTax')
    gp=annual('GrossProfit')
    costs=annual('CostOfRevenue')
    for year in range(2020,2026):
        r=rev.get(year)
        p=gp.get(year) or costs.get(year)
        if not r or not p:
            print(name,year,'missing',bool(r),bool(p))
            continue
        assert all(r[k]==p[k] for k in ['start','end','accn'])
        profit=p['val'] if year in gp else r['val']-p['val']
        if year not in gp: derived.add(name)
        db.execute('INSERT INTO vendas VALUES(?,?,?,?,?)',(name,year,r['end'],r['val'],profit))
        if year==2025: print(name,r['end'],r['val']/1e9,profit/1e9)
rows=db.execute((root/'consulta.sql').read_text()).fetchall()
print(len(rows),derived)
assert len(rows)==5*len(companies) and all(0<r[4]<r[3] and r[6]!=None for r in rows)

links=' · '.join(f'<a href="https://data.sec.gov/api/xbrl/companyfacts/CIK{k}.json">{n}</a>' for k,n in sorted(companies.items(),key=lambda pair:pair[1].lower()))

html=(root/'modelo.html').read_text().replace('__DADOS__',json.dumps(rows)).replace('__FONTES__',links)
(root/'site').mkdir(exist_ok=True)
import shutil
shutil.copytree(root/'marcas',root/'site/marcas',dirs_exist_ok=True)
(root/'site/index.html').write_text(html,encoding='utf-8')

# Versão portátil com ícones embutidos
import base64
icons={}
for image in (root/'marcas').glob('*.png'):
    raw=image.read_bytes()
    mime='png' if raw.startswith(bytes([137])) else 'jpeg'
    icons[image.stem]='data:image/'+mime+';base64,'+base64.b64encode(raw).decode()
portable=html.replace('<script>','<script>const iconsEmbedded='+json.dumps(icons)+';').replace("marcas/'+n+'.png","'+iconsEmbedded[n]+'")
(root/'FinSight.html').write_text(portable,encoding='utf-8')
