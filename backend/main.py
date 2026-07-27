from __future__ import annotations

from copy import deepcopy

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .constants import CLINICAL_MOTOR, DOMAIN_META, LIKERT_OPTIONS, QUESTIONS, QUESTIONS_BY_STAGE, STAGES, WARNING_TEXT
from .schemas import EvaluateRequest, EvaluateResponse, MetadataResponse
from .services import build_default_clinical_motor, evaluate_payload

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
