# NetworkOS

Central de monitoramento de rede doméstica: descobre dispositivos, mede latência e avisa quando a conexão falha.

> **Status:** scaffold inicial. As funcionalidades abaixo ainda serão implementadas.

## Arquitetura

```text
Agente (PC) → API FastAPI → SQLite
                  ↑
            Site Next.js
```

| Pasta | Função |
|---|---|
| `agent/` | Coleta os dados da rede. Roda direto no PC, quando executado |
| `backend/` | API REST e acesso ao banco |
| `frontend/` | Interface web |

Tudo roda direto no PC, sem Docker. O SQLAlchemy e o Alembic facilitam migrar para PostgreSQL no futuro.

## Stack

- **Agente:** Python, httpx, psutil
- **Backend:** FastAPI, SQLAlchemy, Alembic
- **Banco:** SQLite (arquivo local)
- **Frontend:** Next.js, React, TypeScript, Tailwind CSS, Recharts
- **Qualidade:** Pytest, Ruff, ESLint

## Roadmap do MVP

- [x] Scaffold
- [ ] Descobrir dispositivos da rede
- [ ] Nomear dispositivos
- [ ] Medir latência e disponibilidade
- [ ] Histórico em gráficos
- [ ] Alertas de falha

## Como rodar (Windows / PowerShell)

Requisitos: Python 3.12+ e Node.js 22+.

**1. Backend** (na raiz)

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\python -m pip install -e ".[dev]"
.\.venv\Scripts\python -m uvicorn app.main:app --reload
```

API em <http://127.0.0.1:8000/docs>.

**2. Frontend** (outro terminal, na raiz)

```powershell
cd frontend
npm install
npm run dev
```

Site em <http://localhost:3000>.

**3. Agente** (outro terminal, na raiz)

```powershell
cd agent
py -m venv .venv
.\.venv\Scripts\python -m pip install -e ".[dev]"
.\.venv\Scripts\python -m networkos_agent
```

## Testes

Em `backend/` ou `agent/`:

```powershell
.\.venv\Scripts\python -m pytest
```

## Uso responsável

Monitore apenas redes suas ou com autorização.
