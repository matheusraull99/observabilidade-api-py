# API com Observabilidade

> 🔴 Sênior — FastAPI com logs estruturados (structlog), métricas customizadas e health check

## Diagrama

```mermaid
flowchart TD
    A([Request]) --> B[Middleware: bind request_id]
    B --> C[log.info request_started]
    C --> D[Processar rota]
    D --> E[Calcular latência]
    E --> F[metrics.record]
    F --> G[log.info request_finished]
    G --> H([Response])
    I([GET /health]) --> J[Status dos subsistemas]
    K([GET /metrics]) --> L[p50/p95/max latência + erros]
```

## Tecnologias

- Python 3.11+
- FastAPI
- structlog
- Métricas customizadas

## Como usar

```bash
pip install -r requirements.txt
uvicorn main:app --reload
# Logs JSON no stdout, métricas em /metrics
```

## Estrutura

```
observabilidade-api-py/
├── main.py
├── logger.py
├── metrics.py
└── requirements.txt
```
