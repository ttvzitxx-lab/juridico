# ⚖️ Jurídico — Gestão de Contratos

Sistema interno para leitura e rastreamento de contratos, construído com **Streamlit**.

## Funcionalidades

### Dashboard
- Métricas em tempo real: Total, Pendentes, Em Revisão, Lidos, Arquivados
- Alerta automático para contratos de **alta prioridade** pendentes
- Gráficos de distribuição por Status e por Tipo
- Tabela dos últimos contratos adicionados

### Gestão de Contratos — 5 abas

| Aba | Descrição |
|-----|-----------|
| ⏳ **Pendentes (N)** | Contratos aguardando leitura |
| 🔍 **Em Revisão (N)** | Contratos em análise |
| ✅ **Lidos (N)** | Histórico: quem leu e quando |
| 🗄️ **Arquivados (N)** | Contratos encerrados |
| 📋 **Todos (N)** | Visão completa + exportação Excel |

Cada contrato permite: filtros por tipo/prioridade/busca, observações editáveis, download do arquivo original, troca de status e exclusão.

### Novo Contrato
Formulário de cadastro com campos: nome, tipo, partes, prioridade, tags, descrição e upload de arquivo (PDF, DOCX, etc.).

## Banco de dados

Salvo automaticamente em `contratos.xlsx`. Arquivos enviados ficam em `contratos_uploads/`.

| ID | Nome | Tipo | Parte_A | Parte_B | Status | Prioridade | Adicionado_em | Lido_em | Lido_por | Arquivo | Tags |

## Como rodar localmente

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Estrutura

```
.
├── app.py                  # Aplicação Streamlit
├── contracts_backend.py    # Backend: CRUD, upload, stats
├── requirements.txt
├── contratos.xlsx          # Banco de dados (gerado automaticamente)
├── contratos_uploads/      # Arquivos dos contratos
└── README.md
```
