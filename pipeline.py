import pandas as pd, sqlite3, json, re
from openpyxl import load_workbook
from openpyxl.styles import Font
raw = pd.read_csv('raw_data.csv', sep=';', dtype=str)
def num(s):
    s = s.strip().replace(' ', '')
    if s in ('-', ''): return 0
    return -int(s[1:-1]) if s.startswith('(') else int(s)
df = raw.melt(['section','item','source'], ['FY2025','FY2024'], 'year', 'rm')
df['rm'] = df.rm.map(num)
assert not df.duplicated(['section','item','year']).any()
v = df.set_index(['section','item','year']).rm
for y in ['FY2025','FY2024']:
    for i in ['Turnover','Turnover 52w','Gross profit','Trading profit']:
        assert v['Group',i,y] == v['Pick n Pay',i,y] + v['Boxer',i,y], (i,y)
    assert v['Costs',:,y].sum() == v['Group','Trading expenses',y]
    assert v['Group','Gross profit',y]+v['Group','Other income',y]+v['Group','Trading expenses',y] == v['Group','Trading profit',y]
db = sqlite3.connect('pnp.db'); df.to_sql('results', db, index=False, if_exists='replace')
out = {}
for block in open('queries.sql').read().split('-- name: ')[1:]:
    name, q = block.split('\n',1); out[name] = pd.read_sql(q, db)
with pd.ExcelWriter('pnp_fy2025.xlsx', engine='openpyxl') as w:
    raw.to_excel(w, sheet_name='Raw', index=False); df.to_excel(w, sheet_name='Clean', index=False)
    for n,t in out.items(): t.to_excel(w, sheet_name=n.title(), index=False)
wb = load_workbook('pnp_fy2025.xlsx')
g = wb['Growth']
for r in range(2, g.max_row+1):
    g[f'E{r}'] = f'=IFERROR(ROUND((D{r}-C{r})/ABS(C{r})*100,1),0)'
g['G1'] = 'R millions. Source: Pick n Pay FY2025 annual financial statements (53 weeks to 2 March 2025).'
for s in wb:
    for row in s.iter_rows():
        for c in row: c.font = Font(name='Arial', bold=c.row==1)
    for col,wd in zip('ABCDE',[16,26,14,14,30]): s.column_dimensions[col].width = wd
    s.freeze_panes = 'A2'
wb.save('pnp_fy2025.xlsx')
data = json.dumps(df[['section','item','year','rm']].values.tolist())
open('dashboard.html','w').write(open('template.html').read().replace('/*DATA*/[]', data))
print(out['margins'].to_string()); print(out['growth'].to_string())
