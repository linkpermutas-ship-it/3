"""
Gerador de Painel Executivo do Diretor.

Cria uma planilha Excel com múltiplas abas para monitoramento de KPIs
e gestão executiva do empreendimento.
"""

import sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter


def create_director_dashboard(output_path: str = None) -> str:
    """
    Cria a planilha de painel do diretor.

    Args:
        output_path: Caminho para salvar o arquivo. Se None, usa diretório padrão.

    Returns:
        Caminho do arquivo criado.

    Raises:
        IOError: Se não conseguir salvar o arquivo.
    """
    if output_path is None:
        output_dir = Path(__file__).parent / "output"
        output_dir.mkdir(exist_ok=True)
        output_path = output_dir / "Painel_Diretor_v1.xlsx"

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    try:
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
        r = 3
        for label, val in rows:
            ws[f"A{r}"] = label
            ws[f"B{r}"] = val
            r += 1

        ws["D3"] = "Top 3 da Semana"
        for i in range(4, 7):
            ws[f"D{i}"] = ""

        # Comercial
        ws = wb["Comercial"]
        title(ws, "COMERCIAL", 1)
        headers = ["Indicador", "Meta", "Realizado", "%"]
        for i, h in enumerate(headers, 1):
            ws.cell(3, i, h).fill = accent
        items = ["Leads", "Reuniões", "Propostas", "Conversão", "VGV Fechado"]
        for idx, it in enumerate(items, 4):
            ws.cell(idx, 1, it)
            ws.cell(idx, 4, f'=IF(B{idx}="","",C{idx}/B{idx})')

        # Investidores
        ws = wb["Investidores"]
        title(ws, "PIPELINE INVESTIDORES", 1)
        fields = ["Contato", "Qualificação", "Apresentação", "Proposta", "Fechamento"]
        for i, f in enumerate(fields, 3):
            ws[f"A{i}"] = f
            ws[f"B{i}"] = "Qtd"

        # NG Incorporadora
        ws = wb["NG Incorporadora"]
        title(ws, "PIPELINE INCORPORAÇÃO", 1)
        labels = ["Áreas prospectadas", "VGV potencial", "Margem prevista", "Landbank", "ROI"]
        for i, l in enumerate(labels, 3):
            ws[f"A{i}"] = l

        # LINK
        ws = wb["LINK"]
        title(ws, "LINK - ECOSSISTEMA", 1)
        for i, l in enumerate(["Parceiros", "Eventos", "Leads", "Receita recorrente", "NPS"], 3):
            ws[f"A{i}"] = l

        # Financeiro
        ws = wb["Financeiro"]
        title(ws, "FAMILY OFFICE PF + PJ", 1)
        for i, l in enumerate(["Entradas", "Saídas", "Investimentos", "Liquidez", "Patrimônio Líquido"], 3):
            ws[f"A{i}"] = l

        # Agenda CEO
        ws = wb["Agenda CEO"]
        title(ws, "AGENDA CEO", 1)
        agenda = [
            "Fechar negócio",
            "Captar investidor",
            "Construir ativo",
            "Delegar comercial",
            "Delegar operacional",
            "Delegar financeiro"
        ]
        for i, a in enumerate(agenda, 3):
            ws[f"A{i}"] = "☐ " + a

        # Decisões
        ws = wb["Decisoes"]
        title(ws, "LOG DE DECISÕES", 1)
        for i, h in enumerate(["Data", "Decisão", "Impacto Esperado", "Resultado"], 1):
            ws.cell(3, i, h).fill = accent

        # Formato padrão para todas as abas
        for ws in wb.worksheets:
            for col in range(1, 8):
                ws.column_dimensions[get_column_letter(col)].width = 28

        wb.save(str(output_path))
        return str(output_path)

    except Exception as e:
        raise IOError(f"Erro ao criar painel do diretor: {e}") from e


if __name__ == "__main__":
    try:
        output = create_director_dashboard()
        print(f"✓ Painel criado com sucesso: {output}")
        sys.exit(0)
    except IOError as e:
        print(f"✗ Erro: {e}", file=sys.stderr)
        sys.exit(1)
