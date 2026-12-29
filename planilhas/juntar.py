from pathlib import Path
import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill
import pandas as pd

pasta = Path(__file__).resolve().parent
entrada = pasta / "entrada"

arquivos = sorted(
    p for p in entrada.iterdir()
    if p.is_file()
    and p.suffix.lower() in {".xlsx", ".csv"}
    and not p.name.startswith("~$")
    and p.name != "total.xlsx"
)

tabelas = []
for arq in arquivos:
    if arq.suffix.lower() == ".csv":
        df = pd.read_csv(arq)
    else:
        df = pd.read_excel(arq)
    df["origem"] = arq.stem
    tabelas.append(df)

total = pd.concat(tabelas, ignore_index=True)

# Normalização data e valor😎
total["data"] = pd.to_datetime(total["data"], errors="coerce")
total["valor"] = (
    total["valor"]
    .astype(str)
    .str.replace(",", ".", regex=False)
    .pipe(pd.to_numeric, errors="coerce")
)

# Ordena cronologicamente e por cliente.
total = total.sort_values(["data", "cliente"], na_position="last").reset_index(drop=True)

saida = pasta / "total.xlsx"
total.to_excel(saida, index=False)

# Formatação visual no Excel(fica bem esquisito se não estiver aqui.)
wb = openpyxl.load_workbook(saida)
ws = wb.active
ws.title = "Consolidado"

header_fill = PatternFill("solid", fgColor="1F4E78")
header_font = Font(color="FFFFFF", bold=True)

for col in range(1, ws.max_column + 1):
    cell = ws.cell(row=1, column=col)
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal="center", vertical="center")

col_map = {ws.cell(row=1, column=c).value: c for c in range(1, ws.max_column + 1)}

for row in range(2, ws.max_row + 1):
    if "data" in col_map:
        c_data = ws.cell(row=row, column=col_map["data"])
        c_data.number_format = "DD/MM/AAAA"
    if "valor" in col_map:
        c_val = ws.cell(row=row, column=col_map["valor"])
        c_val.number_format = "#,##0.00"

ws.freeze_panes = "A2"
ws.auto_filter.ref = ws.dimensions

for col in ws.columns:
    max_len = max(len(str(cell.value or "")) for cell in col)
    ws.column_dimensions[col[0].column_letter].width = min(max(max_len + 4, 12), 35)

wb.save(saida)
print(f"{len(tabelas)} planilhas, {len(total)} linhas -> {saida.name}")