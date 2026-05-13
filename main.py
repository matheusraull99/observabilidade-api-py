import time, uuid
from fastapi import FastAPI, Request, HTTPException
from logger import log
from metrics import metrics
import structlog

app = FastAPI(title="API com Observabilidade")

@app.middleware("http")
async def observability_middleware(request: Request, call_next):
    req_id = str(uuid.uuid4())[:8]
    structlog.contextvars.clear_contextvars()
    structlog.contextvars.bind_contextvars(request_id=req_id, path=request.url.path, method=request.method)
    log.info("request_started")
    t0 = time.perf_counter()
    response = await call_next(request)
    latency = (time.perf_counter()-t0)*1000
    metrics.record(request.url.path, response.status_code, latency)
    log.info("request_finished", status=response.status_code, latency_ms=round(latency,2))
    return response

@app.get("/", tags=["App"])
def root(): return {"status":"ok"}

@app.get("/usuarios", tags=["App"])
def usuarios(): return [{"id":1,"nome":"Alice"},{"id":2,"nome":"Bob"}]

@app.get("/usuarios/{uid}", tags=["App"])
def usuario(uid: int):
    if uid > 2: raise HTTPException(404,"Usuário não encontrado")
    return {"id":uid,"nome":["Alice","Bob"][uid-1]}

@app.get("/health", tags=["Observabilidade"])
def health(): return {"status":"healthy","checks":{"db":"ok","cache":"ok"}}

@app.get("/metrics", tags=["Observabilidade"])
def get_metrics(): return metrics.summary()
