# Painel Executivo do Diretor

Gerador automático de planilha Excel para monitoramento de KPIs e gestão executiva.

## 📋 Estrutura da Planilha

A planilha contém 8 abas especializadas:

### 1. **HOME** — Resumo Executivo
- Receita do mês
- Meta do mês
- % atingida (cálculo automático: Receita / Meta)
- Pipeline total
- Caixa consolidado
- Patrimônio estimado
- Top 3 da Semana

### 2. **Comercial** — Pipeline de Vendas
- Indicadores: Leads, Reuniões, Propostas, Conversão, VGV Fechado
- Colunas: Meta | Realizado | % (cálculo automático)

### 3. **Investidores** — Pipeline de Captação
- Estágios: Contato → Qualificação → Apresentação → Proposta → Fechamento
- Rastreamento quantitativo por estágio

### 4. **NG Incorporadora** — Pipeline de Desenvolvimento
- Áreas prospectadas
- VGV potencial
- Margem prevista
- Landbank
- ROI

### 5. **LINK** — Ecossistema de Parceiros
- Parceiros ativos
- Eventos realizados
- Leads gerados via ecossistema
- Receita recorrente
- Net Promoter Score (NPS)

### 6. **Financeiro** — Family Office (PF + PJ)
- Entradas
- Saídas
- Investimentos
- Liquidez
- Patrimônio Líquido

### 7. **Agenda CEO** — Checklist Executivo
- ☐ Fechar negócio
- ☐ Captar investidor
- ☐ Construir ativo
- ☐ Delegar comercial
- ☐ Delegar operacional
- ☐ Delegar financeiro

### 8. **Decisoes** — Log de Decisões
- Data
- Decisão
- Impacto Esperado
- Resultado

## 🚀 Como Usar

### Instalação de dependências
```bash
pip install openpyxl
```

### Execução padrão
```bash
python create_director_dashboard.py
```
Cria arquivo em: `output/Painel_Diretor_v1.xlsx`

### Execução com caminho customizado
```python
from create_director_dashboard import create_director_dashboard

# Especificar caminho customizado
arquivo = create_director_dashboard("/caminho/para/meu_painel.xlsx")
print(f"Painel criado em: {arquivo}")
```

## 🎨 Estilos Aplicados

- **Cabeçalhos**: Fundo escuro (#1F2937), fonte branca em negrito (tamanho 14)
- **Headers de coluna**: Fundo cinza claro (#DCE6F1)
- **Largura padrão**: 28 caracteres para todas as colunas
- **Fórmulas automáticas**: Cálculos percentuais onde aplicável

## 📊 Fórmulas Incluídas

### HOME — % atingida
```
=IF(B3="","",B2/B3)
```
Calcula: Receita / Meta (só mostra se Meta preenchida)

### Comercial — % por indicador
```
=IF(B{linha}="","",C{linha}/B{linha})
```
Calcula: Realizado / Meta (só mostra se Meta preenchida)

## 💡 Dicas de Uso

1. **Preenchimento**: Insira valores nas colunas brancas (Meta, Realizado, etc.)
2. **Fórmulas**: Não edite as colunas de %, elas calculam automaticamente
3. **Top 3 da Semana**: Use a coluna D/E da aba HOME para destaques
4. **Backup**: Mantenha versões semanais (v1, v2, v3...)
5. **Integração**: Pode ser preenchido manualmente ou alimentado por CRM/BI

## 🔧 Requisitos

- Python 3.7+
- openpyxl

## 📝 Versioning

Recomenda-se usar nomenclatura: `Painel_Diretor_Semana_XX_AAAA.xlsx`

Exemplo:
- `Painel_Diretor_Semana_26_2024.xlsx`
- `Painel_Diretor_Semana_27_2024.xlsx`
