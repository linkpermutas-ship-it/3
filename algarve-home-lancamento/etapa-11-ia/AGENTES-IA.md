# ETAPA 11 — AGENTES DE INTELIGÊNCIA ARTIFICIAL
## Algarve Home | Müller & Marquardt

---

## 11.1 VISÃO GERAL DO ECOSSISTEMA DE IA

```
ECOSSISTEMA DE IA — ALGARVE HOME

ENTRADA DE LEADS
      │
      ▼
┌─────────────┐
│  AGENTE SDR │ ← WhatsApp, Instagram DM, Site
│  (Triagem)  │
└──────┬──────┘
       │
       ▼
┌─────────────────┐    ┌──────────────────┐
│ AGENTE FOLLOW-UP│    │ AGENTE INVESTIDOR │
│ (Nurturing)     │    │ (Pitch + Dados)  │
└──────┬──────────┘    └──────────────────┘
       │
       ▼
┌──────────────┐
│ AGENTE CRM   │ → Atualiza Pipedrive/RD
│ (Integração) │
└──────┬───────┘
       │
       ▼
┌──────────────────┐
│ AGENTE MARKETING │ → Gera posts, copies, relatórios
│ (Conteúdo)       │
└──────────────────┘
```

---

## 11.2 AGENTE SDR — TRIAGEM E QUALIFICAÇÃO

### Objetivo
Qualificar leads automaticamente 24/7, identificar perfil (investidor, família, 2ª residência), agendar reuniões com Inside Sales.

### Plataforma
- WhatsApp Business API + ChatGPT-4 ou Claude
- Integração via Typebot, ManyChat ou N8N

### Fluxo de Conversa

```
LEAD: "Oi, vi o anúncio do Algarve Home"

IA SDR: "Olá, [Nome]! Seja bem-vindo ao Algarve Home 🌊
Estou aqui para te ajudar. 

Me conta: você está pensando em usar o apartamento 
para morar, investir ou segunda residência?"

LEAD: "Investir"

IA SDR: "Perfeito! Temos ótimas notícias para investidores.

Só me diz: qual faixa de investimento você considera?
(a) Até R$ 500K
(b) R$ 500K a R$ 1M  
(c) Acima de R$ 1M"

LEAD: "B"

IA SDR: "[Nome], excelente! Temos unidades nessa faixa 
com projeção de 30-40% de valorização até a entrega.

Para te passar as informações completas com a simulação 
de retorno, posso agendar 20 minutos com nosso consultor?

📅 Qual horário fica melhor para você?"

[Integra com Google Calendar do Inside Sales]
```

### Perguntas de Qualificação do Agente SDR

1. "Qual é o seu principal objetivo? [morar/investir/2ª residência]"
2. "Qual cidade você mora atualmente?"
3. "Qual faixa de investimento você considera?"
4. "Você tem disponibilidade para uma conversa de 20 minutos?"
5. "Prefere falar por telefone, videochamada ou presencialmente?"

### Critérios de Qualificação

| Critério | Qualificado (SQL) | Nutrir (MQL) | Descartar |
|----------|-----------------|--------------|-----------|
| Faixa de renda | >R$ 500K disponível | R$ 300-500K | <R$ 200K |
| Urgência | 0-3 meses | 3-12 meses | >12 meses |
| Localização | SC, PR, SP, Sul/CO | Outros estados | Exterior sem interesse |
| Engajamento | Respondeu tudo | Respondeu parcial | Não respondeu |

---

## 11.3 AGENTE WHATSAPP — ATENDIMENTO 24/7

### Objetivo
Responder perguntas frequentes, enviar materiais, agendar visitas, nunca deixar lead sem resposta.

### Base de Conhecimento do Agente

O agente deve conhecer profundamente:
- Localização: Rua Rosa Cordeiro, 455, Praia de Armação, Penha-SC
- Produto: 35 pavimentos, plantas disponíveis, áreas de lazer
- Construtora: M&M, 20 anos, Guilherme Marquardt Muller
- Regularidade: SPE, CNPJ, RI matrícula 85.117
- Preços: Tabela de lançamento (atualizada no sistema)
- Condições: Entrada + obra + banco
- Prazos: Cronograma de obra e entrega

### Respostas Automáticas — Exemplos

**Pergunta: "Qual é o preço?"**
```
"O Algarve Home tem apartamentos a partir de R$ [VALOR] 
no preço de lançamento, com condições especiais de entrada.

Para te passar a tabela completa com plantas e valores 
por andar/orientação, posso enviar o nosso book de apresentação? 

Basta confirmar seu nome completo. 📄"
```

**Pergunta: "Quando entrega?"**
```
"O Algarve Home tem previsão de entrega para [ANO].
O cronograma completo está disponível no book do empreendimento.

Gostaria que eu enviasse o book agora? 📱"
```

**Pergunta: "A construtora é confiável?"**
```
"Ótima pergunta! A Müller & Marquardt está no mercado 
desde 2006 — são 20 anos de história em Santa Catarina.

O Algarve Home tem:
✅ SPE constituída (CNPJ 58.062.646/0001-83)
✅ Terreno registrado (Matrícula 85.117 — Cartório Balneário Piçarras)
✅ Certidões negativas em dia
✅ Responsáveis técnicos com registro CREA/CAU

Posso enviar a documentação completa para você analisar?"
```

---

## 11.4 AGENTE FOLLOW-UP — NURTURING AUTOMÁTICO

### Objetivo
Manter contato com leads não convertidos através de sequência de mensagens programadas.

### Sequência Padrão (30 dias)

| Dia | Canal | Conteúdo |
|-----|-------|---------|
| D+1 | WhatsApp | "Olá [Nome]! Conseguiu ver o material que enviei?" |
| D+3 | WhatsApp | Artigo: "Por que Penha será o próximo BC" |
| D+5 | E-mail | Book de investimento em PDF |
| D+7 | WhatsApp | Video drone do terreno (60 seg) |
| D+10 | WhatsApp | "Quero te mostrar uma simulação de retorno personalizada" |
| D+14 | E-mail | "Novidades do Algarve Home + unidades disponíveis" |
| D+21 | WhatsApp | Depoimento de comprador recente |
| D+30 | WhatsApp | "Última oportunidade no preço de lançamento?" |

### Personalização do Agente Follow-up

O agente usa dados do CRM para personalizar:
- Nome do lead
- Cidade de origem
- Perfil identificado (investidor/família/2ª residência)
- Última interação
- Objeção registrada

Exemplo de mensagem personalizada:
```
"Oi Marcelo! Lembrei que você é de Curitiba e que 
estava pesquisando opções para investimento no litoral SC.

Olha esse dado que saiu esta semana: [DADO DE VALORIZAÇÃO]

Isso confirma exatamente o que conversamos sobre Penha.
Você teve tempo de falar com sua esposa sobre o Algarve?"
```

---

## 11.5 AGENTE CRM — INTEGRAÇÃO E AUTOMAÇÃO

### Objetivo
Manter CRM atualizado automaticamente, alertar equipe sobre leads quentes, gerar relatórios.

### Integrações

```
WhatsApp API ──→ N8N / Zapier ──→ CRM (Pipedrive/RD)
                                    │
                              ┌─────┴─────┐
                              │ Funil     │
                              │ Lead Score│
                              │ Tarefas   │
                              │ Relatórios│
                              └───────────┘
```

### Automações do Agente CRM

1. **Lead entra no WhatsApp** → CRM cria contato automaticamente
2. **Lead responde qualificação** → CRM atualiza perfil + score
3. **Agendamento confirmado** → CRM cria tarefa para Inside Sales
4. **Lead não responde em 48h** → CRM aciona sequência de follow-up
5. **Contrato assinado** → CRM move para "Cliente" + dispara boas-vindas
6. **Lead inativo 30 dias** → CRM aciona campanha de reengajamento

### Lead Scoring (Pontuação Automática)

| Ação | Pontos |
|------|--------|
| Cadastrou no site | +10 |
| Abriu e-mail | +5 |
| Clicou em link do e-mail | +15 |
| Assistiu vídeo >50% | +20 |
| Respondeu WhatsApp | +25 |
| Agendou reunião | +40 |
| Compareceu à reunião | +50 |
| Solicitou proposta | +70 |
| Score ≥ 100 | → SQL: avisa SDR para ligar imediatamente |

---

## 11.6 AGENTE DE MARKETING — GERAÇÃO DE CONTEÚDO

### Objetivo
Assistir na criação de posts, copies de anúncios, roteiros de vídeo, e-mails e relatórios.

### Casos de Uso

**1. Geração de Copies para Anúncios**
```
PROMPT: "Crie 5 variações de copy para Meta Ads 
do Algarve Home, foco em investidores, 
tom sofisticado, CTA para WhatsApp."
```

**2. Roteiro de Reel (15 seg)**
```
PROMPT: "Crie um roteiro de Reel de 15 segundos 
mostrando o contraste entre o estresse da cidade 
e a tranquilidade da praia de Penha, 
com CTA sutil para o Algarve Home."
```

**3. Análise de Performance**
```
O agente lê os dados do Google Analytics + Meta Ads 
e gera relatório semanal com:
- O que funcionou
- O que não funcionou
- Recomendações para a próxima semana
```

**4. E-mail Marketing**
```
PROMPT: "Crie um e-mail para leads que visitaram 
o site mas não se cadastraram. 
Tom: urgência suave, sofisticado, com dado de mercado."
```

---

## 11.7 AGENTE INVESTIDOR — PITCH E DADOS

### Objetivo
Preparar e personalizar pitches para investidores, gerar simulações financeiras, responder perguntas técnicas.

### Funcionalidades

**Simulação de ROI automatizada:**
```
Input: Unidade X | Andar Y | Tipologia Z | Entrada R$ W

Output:
- Fluxo de pagamento durante a obra
- Projeção de preço na entrega (3 cenários)
- Retorno em % e em R$
- Comparativo com CDI / LCI / FIIs
- Projeção de renda com locação por temporada
```

**Resposta a perguntas técnicas:**
- "Qual a estrutura jurídica da SPE?"
- "Como funciona o contrato de permuta?"
- "Qual o índice de reajuste das parcelas?"
- "Há seguro de conclusão de obra?"

### Stack Tecnológica Recomendada para os Agentes

| Componente | Ferramenta | Função |
|-----------|-----------|--------|
| LLM base | Claude claude-sonnet-4-6 (Anthropic) | Raciocínio + redação |
| WhatsApp | Typebot + WpMeta | Interface de conversa |
| Automação | N8N (self-hosted) | Integração entre sistemas |
| CRM | Pipedrive ou RD Station | Gestão de leads |
| Análise | Google Looker Studio | Dashboard |
| Embeddings | pgvector + Supabase | Base de conhecimento |
| Hospedagem | VPS + Docker | Infraestrutura |

### Custo Estimado da Stack

| Item | Custo/mês |
|------|-----------|
| Claude API (Anthropic) | R$ 300-800 |
| WhatsApp API | R$ 300-600 |
| N8N self-hosted | R$ 100-200 |
| Pipedrive | R$ 400-800 |
| Infraestrutura (VPS) | R$ 200-400 |
| **Total estimado** | **R$ 1.300-2.800/mês** |
