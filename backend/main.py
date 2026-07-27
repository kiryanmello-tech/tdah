from __future__ import annotations

from copy import deepcopy
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from .constants import CLINICAL_MOTOR, DOMAIN_META, LIKERT_OPTIONS, QUESTIONS, QUESTIONS_BY_STAGE, STAGES, WARNING_TEXT
from .schemas import EvaluateRequest, EvaluateResponse, MetadataResponse
from .services import build_default_clinical_motor, evaluate_payload

PROJECT_ROOT = Path(__file__).resolve().parent.parent
INDEX_HTML = PROJECT_ROOT / "index.html"
CLIENT_MINIMO_HTML = PROJECT_ROOT / "client-minimo.html"

app = FastAPI(
    title="TDAH / Autismo Assessment API",
    version="1.0.0",
    description=(
        "API FastAPI para autoavaliacao orientativa de tracos de TDAH e Autismo, "
        "incluindo motor complementar de TDAH inspirado em ASRS, DIVA-5, BAARS-IV e CAARS 2."
    ),
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def healthcheck() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/v1/metadata", response_model=MetadataResponse)
def get_metadata() -> MetadataResponse:
    return MetadataResponse(
        warning=WARNING_TEXT,
        likertOptions=LIKERT_OPTIONS,
        stages=STAGES,
        domainMeta=DOMAIN_META,
        questions=QUESTIONS,
        questionsByStage=QUESTIONS_BY_STAGE,
        clinicalMotor=CLINICAL_MOTOR,
        defaults={"respostas": {}, "motorClinico": build_default_clinical_motor()},
    )


@app.post("/api/v1/evaluate", response_model=EvaluateResponse)
def evaluate(request: EvaluateRequest) -> EvaluateResponse:
    payload = evaluate_payload(request.respostas, request.motor_clinico.model_dump(by_alias=True))
    return EvaluateResponse(**deepcopy(payload))


@app.get("/", include_in_schema=False)
def serve_index() -> FileResponse:
    if not INDEX_HTML.exists():
        raise HTTPException(status_code=404, detail="index.html nao encontrado.")
    return FileResponse(INDEX_HTML)


@app.get("/client-minimo.html", include_in_schema=False)
def serve_client_minimo() -> FileResponse:
    if not CLIENT_MINIMO_HTML.exists():
        raise HTTPException(status_code=404, detail="client-minimo.html nao encontrado.")
    return FileResponse(CLIENT_MINIMO_HTML)
