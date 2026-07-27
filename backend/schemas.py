from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict, Field, field_validator


class ClinicalMotorInput(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    infancia: dict[str, int] = Field(default_factory=dict)
    sct: dict[str, int] = Field(default_factory=dict)
    consistencia: dict[str, int] = Field(default_factory=dict)
    prejuizo: dict[str, bool] = Field(default_factory=dict)
    cautelas: dict[str, bool] = Field(default_factory=dict)
    colateral: bool = False

    @field_validator("infancia", "sct", "consistencia")
    @classmethod
    def validate_likert_section(cls, value: dict[str, int]) -> dict[str, int]:
        for key, item_value in value.items():
            if not isinstance(item_value, int) or item_value < 0 or item_value > 4:
                raise ValueError(f"Valor invalido para '{key}': use inteiros de 0 a 4.")
        return value


class EvaluateRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    respostas: dict[int, int] = Field(default_factory=dict)
    motor_clinico: ClinicalMotorInput = Field(default_factory=ClinicalMotorInput, alias="motorClinico")

    @field_validator("respostas")
    @classmethod
    def validate_respostas(cls, value: dict[int, int]) -> dict[int, int]:
        for question_id, score in value.items():
            if score < 0 or score > 4:
                raise ValueError(f"Resposta invalida para a pergunta {question_id}: use inteiros de 0 a 4.")
        return value


class MetadataResponse(BaseModel):
    warning: str
    likertOptions: list[dict[str, Any]]
    stages: list[dict[str, Any]]
    domainMeta: dict[str, dict[str, Any]]
    questions: list[dict[str, Any]]
    questionsByStage: list[list[dict[str, Any]]]
    clinicalMotor: dict[str, list[dict[str, Any]]]
    defaults: dict[str, Any]


class EvaluateResponse(BaseModel):
    warning: str
    completion: dict[str, Any]
    results: dict[str, Any]
    clinicalMotor: dict[str, Any]
    clinicalReport: dict[str, Any]
    executiveSummary: dict[str, Any]
    clinicalDecision: dict[str, Any]
