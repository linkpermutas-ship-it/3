from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart, Reference
from pathlib import Path

wb = Workbook()
ws = wb.active
ws.title = "HOME"

sheets = [
    "HOME",
    "Comercial",
    "Investidores",
    "NG Incorporadora",
    "LINK",
    "Financeiro",
    "Agenda CEO",
    "Decisoes"
]

for name in sheets[1:]:
    wb.create_sheet(title=name)

dark = PatternFill("solid", fgColor="1F2937")
accent = PatternFill("solid", fgColor="DCE6F1")

def title(ws, text, row):
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=6)
    c = ws.cell(row=row, column=1, value=text)
    c.font = Font(bold=True, size=14)
    c.fill = dark

# HOME
ws = wb["HOME"]
title(ws, "PAINEL DO DIRETOR — DASHBOARD EXECUTIVO", 1)

rows = [
    ("Receita do mês", ""),
    ("Meta do mês", ""),
    ("% atingida", "=IF(B3=\"\",\"\",B2/B3)"),
    ("Pipeline total", ""),
    ("Caixa consolidado", ""),
    ("Patrimônio estimado", "")
]
r=3
for label,val in rows:
    ws[f"A{r}"]=label
    ws[f"B{r}"]=val
    r+=1

ws["D3"]="Top 3 da Semana"
for i in range(4,7):
    ws[f"D{i}"]=""

# Comercial
ws = wb["Comercial"]
title(ws, "COMERCIAL", 1)
headers=["Indicador","Meta","Realizado","%"]
for i,h in enumerate(headers,1):
    ws.cell(3,i,h).fill=accent
items=["Leads","Reuniões","Propostas","Conversão","VGV Fechado"]
for idx,it in enumerate(items,4):
    ws.cell(idx,1,it)
    ws.cell(idx,4,f'=IF(B{idx}="","",C{idx}/B{idx})')

# Investidores
ws=wb["Investidores"]
title(ws,"PIPELINE INVESTIDORES",1)
fields=["Contato","Qualificação","Apresentação","Proposta","Fechamento"]
for i,f in enumerate(fields,3):
    ws[f"A{i}"]=f
    ws[f"B{i}"]="Qtd"

# NG
ws=wb["NG Incorporadora"]
title(ws,"PIPELINE INCORPORAÇÃO",1)
labels=["Áreas prospectadas","VGV potencial","Margem prevista","Landbank","ROI"]
for i,l in enumerate(labels,3):
    ws[f"A{i}"]=l

# LINK
ws=wb["LINK"]
title(ws,"LINK - ECOSSISTEMA",1)
for i,l in enumerate(["Parceiros","Eventos","Leads","Receita recorrente","NPS"],3):
    ws[f"A{i}"]=l

# Financeiro
ws=wb["Financeiro"]
title(ws,"FAMILY OFFICE PF + PJ",1)
for i,l in enumerate(["Entradas","Saídas","Investimentos","Liquidez","Patrimônio Líquido"],3):
    ws[f"A{i}"]=l

# Agenda
ws=wb["Agenda CEO"]
title(ws,"AGENDA CEO",1)
agenda = ["Fechar negócio","Captar investidor","Construir ativo","Delegar comercial","Delegar operacional","Delegar financeiro"]
for i,a in enumerate(agenda,3):
    ws[f"A{i}"]="☐ "+a

# Decisoes
ws=wb["Decisoes"]
title(ws,"LOG DE DECISÕES",1)
for i,h in enumerate(["Data","Decisão","Impacto Esperado","Resultado"],1):
    ws.cell(3,i,h).fill=accent

for ws in wb.worksheets:
    for col in range(1,8):
        ws.column_dimensions[get_column_letter(col)].width = 28

path="/mnt/data/Painel_Diretor_Gotherra_FamilyOffice_v1.xlsx"
wb.save(path)
print(path)
