from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
import json
# name: turnover growth %, gross margin %, expense growth %
S = {'Low':[1,18.1,4], 'Base':[3,18.35,3], 'High':[5,18.5,2.5]}
T0, OTHER, EXP0 = 115920, 2949/118610, 22954*52/53
wb = Workbook(); h = wb.active; h.title = 'History'
for r in [['R millions','FY2023','FY2024','FY2025'],
          ['Gross margin %',19.6,18.1,18.4],
          ['Pick n Pay trading profit (rounded)',1300,-1523,-549],
          ['Inventory',10647,10187,10598],['Cash',1998,5383,5328],
          ['Total equity',3703,-293,10965],['Total assets',42697,46910,46807],[],
          ['Sources: FY2024 integrated report (FY23 margin and trading profit); FY2025 annual financial statements (balance sheet, restated).']]:
    h.append(r)
m = wb.create_sheet('Model')
m.append(['FY2026 scenarios, R millions (52 weeks)', *S])
for i,n in enumerate(['Turnover growth %','Gross margin %','Expense growth %']):
    m.append([n, *[v[i] for v in S.values()]])
m.append(['Base turnover FY2025 (52w pro forma)', T0]); m.append(['Other income / turnover', OTHER])
m.append(['Base expenses (53w x 52/53, estimate)', EXP0])
for n in ['Turnover','Gross profit','Other income','Trading expenses','Trading profit','Trading margin %']: m.append([n])
for c in 'BCD':
    for r,f in zip(range(8,14),[f'=$B$5*(1+{c}2/100)',f'={c}8*{c}3/100',f'={c}8*$B$6',f'=$B$7*(1+{c}4/100)',f'={c}9+{c}10-{c}11',f'={c}12/{c}8*100']):
        m[f'{c}{r}'] = f; m[f'{c}{r}'].number_format = '0.0' if r==13 else '#,##0;(#,##0)'
    for r in (2,3,4): m[f'{c}{r}'].fill = PatternFill('solid', fgColor='FFFF00')
m['A15'] = 'Yellow cells are editable assumptions. These are scenarios, not forecasts.'
m['B6'].number_format = '0.00%'; m['B7'].number_format = '#,##0'
for s in wb:
    for row in s.iter_rows():
        for c in row: c.font = Font(name='Arial', bold=c.row==1)
    s.column_dimensions['A'].width = 40
    for c in 'BCD': s.column_dimensions[c].width = 14
wb.save('pnp_scenario_model.xlsx')
open('model.html','w').write(open('model_template.html').read().replace('__S__',json.dumps(S)).replace('__B__',json.dumps([T0,OTHER,EXP0])))
