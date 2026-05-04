# 🏦 BPO Financeiro

Sistema completo de **conciliação bancária automatizada** para escritórios de contabilidade e BPOs financeiros. Desenvolvido em Python (Flask) com interface web moderna.

---

## ✨ Funcionalidades

| Módulo | O que faz |
|---|---|
| 📥 **Importação** | Lê arquivos OFX, CSV e Excel do banco automaticamente |
| ⇄ **Conciliação** | Compara extratos com lançamentos usando fuzzy matching |
| 📊 **Dashboard** | Resumo financeiro com gráficos por período |
| 🏷️ **Categorias** | Sugestão automática baseada no histórico |
| 📋 **Relatórios** | Conciliação e financeiro mensal |
| 🏢 **Multiempresa** | Dados isolados por cliente |

---

## 🚀 Como rodar localmente

### 1. Clone o repositório

```bash
git clone https://github.com/SEU_USUARIO/bpo-financeiro.git
cd bpo-financeiro
```

### 2. Crie o ambiente virtual e instale as dependências

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac / Linux
python3 -m venv venv
source venv/bin/activate
```

```bash
pip install -r requirements.txt
```

### 3. Inicie o sistema

```bash
python run.py
```

Acesse: **http://localhost:5000**

| Campo | Valor |
|---|---|
| Login | `admin@bpo.com` |
| Senha | `admin123` |

> Na **primeira execução**, o banco de dados é criado automaticamente com dados de demonstração.

---

## 📁 Estrutura do Projeto

```
bpo_financeiro/
│
├── run.py                          # ▶ Ponto de entrada — execute este arquivo
│
├── backend/
│   ├── app.py                      # Servidor Flask + todas as rotas da API
│   └── services/
│       ├── conciliacao_service.py  # ⭐ Algoritmo de conciliação bancária
│       ├── importacao_service.py   # Parsers OFX, CSV, Excel
│       └── dashboard_service.py   # Dados para dashboard e relatórios
│
├── frontend/
│   └── templates/
│       ├── base.html               # Layout base (sidebar + navegação)
│       ├── login.html              # Tela de login
│       ├── dashboard.html          # Dashboard financeiro
│       ├── importar.html           # Upload de extratos
│       ├── conciliacao.html        # Tela de conciliação
│       └── lancamentos.html        # Lançamentos internos
│
└── database/
    ├── schema.sql                  # Modelagem completa do banco de dados
    └── db.py                       # Conexão e inicialização do SQLite
```

---

## ⚙️ Como funciona a conciliação

O algoritmo analisa cada transação do extrato bancário em **3 etapas**:

```
Extrato bancário          Lançamentos internos
─────────────────         ────────────────────
  Valor: R$ 1.500    →    Filtra por valor (±1%)
  Data: 15/01        →    Filtra por data (±5 dias)
  "PGTO FORNEC ABC"  →    Calcula similaridade do texto
                                    ↓
                          Score final (0 a 100%)
                          ≥ 80% → Conciliado automaticamente
                          ≥ 50% → Sugestão para o usuário
                          < 50% → Requer atenção manual
```

---

## 🗃️ Banco de Dados

Modelagem com 9 tabelas:

- `empresas` — clientes do BPO
- `usuarios` — acesso com perfis
- `contas_bancarias` — contas por empresa
- `categorias` — classificação financeira
- `extratos_bancarios` — transações importadas
- `lancamentos_internos` — lançamentos contábeis
- `conciliacoes` — vínculos criados
- `regras_conciliacao` — aprendizado automático
- `historico_categorias` — base para sugestão de categorias

---

## 🔧 Tecnologias

- **Backend:** Python 3.10+ · Flask 3.0
- **Banco de dados:** SQLite (desenvolvimento) · pronto para PostgreSQL
- **Frontend:** HTML5 · CSS3 · JavaScript vanilla · Chart.js
- **Algoritmo:** `difflib.SequenceMatcher` (fuzzy matching nativo do Python)

---

## 🗺️ Roadmap

- [ ] Exportação de relatórios em PDF e Excel
- [ ] API REST completa com autenticação JWT
- [ ] Suporte a PostgreSQL em produção
- [ ] Dashboard multiempresa (visão consolidada)
- [ ] Regras de conciliação configuráveis por empresa
- [ ] Notificações por e-mail
- [ ] Deploy com Docker

---

## 📄 Licença

MIT — use livremente para projetos pessoais e comerciais.
