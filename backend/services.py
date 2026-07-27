from __future__ import annotations

from copy import deepcopy
from typing import Any

from .constants import (
    ADULT_HYPERIMP_PROXY_IDS,
    ADULT_INATTENTION_PROXY_IDS,
    ASRS_PROXY_IDS,
    AUTISM_DOMAINS,
    BAARS_PROXY_IDS,
    CLINICAL_MOTOR,
    DOMAIN_META,
    QUESTIONS,
    RANGE_LABELS,
    TDAH_DOMAINS,
    TOTAL_QUESTIONS,
    WARNING_TEXT,
)


def build_default_clinical_motor() -> dict[str, Any]:
    return {
        "infancia": {item["id"]: 0 for item in CLINICAL_MOTOR["infancia"]},
        "sct": {item["id"]: 0 for item in CLINICAL_MOTOR["sct"]},
        "consistencia": {item["id"]: 0 for item in CLINICAL_MOTOR["consistencia"]},
        "prejuizo": {item["id"]: False for item in CLINICAL_MOTOR["prejuizo"]},
        "cautelas": {item["id"]: False for item in CLINICAL_MOTOR["cautelas"]},
        "colateral": False,
    }


def sanitize_answers(raw: dict[int, int] | dict[str, int] | None) -> dict[int, int]:
    valid: dict[int, int] = {}
    source = raw or {}
    valid_ids = {question["id"] for question in QUESTIONS}

    for key, value in source.items():
        try:
            question_id = int(key)
        except (TypeError, ValueError):
            continue
        try:
            numeric_value = int(value)
        except (TypeError, ValueError):
            continue
        if question_id in valid_ids and 0 <= numeric_value <= 4:
            valid[question_id] = numeric_value

    return valid


def sanitize_clinical_motor(raw: dict[str, Any] | None) -> dict[str, Any]:
    source = raw or {}
    sanitized = build_default_clinical_motor()

    for section in ("infancia", "sct", "consistencia"):
        incoming = source.get(section, {}) or {}
        for item in CLINICAL_MOTOR[section]:
            value = incoming.get(item["id"], 0)
            try:
                numeric_value = int(value)
            except (TypeError, ValueError):
                numeric_value = 0
            if 0 <= numeric_value <= 4:
                sanitized[section][item["id"]] = numeric_value

    for section in ("prejuizo", "cautelas"):
        incoming = source.get(section, {}) or {}
        for item in CLINICAL_MOTOR[section]:
            sanitized[section][item["id"]] = bool(incoming.get(item["id"], False))

    sanitized["colateral"] = bool(source.get("colateral", False))
    return sanitized


def get_range(percent: int) -> dict[str, Any]:
    for item in RANGE_LABELS:
        if item["min"] <= percent <= item["max"]:
            return item
    return RANGE_LABELS[0]


def get_results(answers: dict[int, int]) -> dict[str, Any]:
    raw: dict[str, int] = {}
    max_scores: dict[str, int] = {}
    pct: dict[str, int] = {}

    for domain in DOMAIN_META:
        items = [question for question in QUESTIONS if question["dominio"] == domain]
        raw[domain] = sum(int(answers.get(question["id"], 0)) for question in items)
        max_scores[domain] = len(items) * 4
        pct[domain] = round((raw[domain] / max_scores[domain]) * 100) if max_scores[domain] else 0

    perfil_tdah = round(sum(pct[domain] for domain in TDAH_DOMAINS) / len(TDAH_DOMAINS))
    perfil_autista = round(sum(pct[domain] for domain in AUTISM_DOMAINS) / len(AUTISM_DOMAINS))
    ranking = sorted(
        ({"domain": domain, "pct": pct[domain], "meta": DOMAIN_META[domain], "range": get_range(pct[domain])} for domain in DOMAIN_META),
        key=lambda item: item["pct"],
        reverse=True,
    )

    return {
        "raw": raw,
        "max": max_scores,
        "pct": pct,
        "perfilTDAH": perfil_tdah,
        "perfilAutista": perfil_autista,
        "ranking": ranking,
        "topThree": ranking[:3],
        "remainingDomains": ranking[3:],
        "rangeTDAH": get_range(perfil_tdah),
        "rangeAutista": get_range(perfil_autista),
        "showAudhd": perfil_tdah >= 51 and perfil_autista >= 51,
    }


def get_asrs_risk(raw_score: int) -> dict[str, str]:
    if raw_score <= 9:
        return {
            "rotulo": "Baixo risco",
            "detalhe": "Faixa compativel com descarte inicial do rastreio tipo ASRS.",
            "tone": "ok",
        }
    if raw_score <= 13:
        return {
            "rotulo": "Risco moderado",
            "detalhe": "Triagem intermediaria; exige leitura contextual antes de concluir.",
            "tone": "warn",
        }
    if raw_score <= 17:
        return {
            "rotulo": "Alto risco",
            "detalhe": "Rastreio positivo; a proxima etapa segura e uma entrevista estruturada.",
            "tone": "danger",
        }
    return {
        "rotulo": "Muito alto",
        "detalhe": "Carga sintomatica elevada no screener; ainda nao equivale a diagnostico.",
        "tone": "danger",
    }


def count_proxy_hits(answers: dict[int, int], ids: list[int], threshold: int = 3) -> int:
    return sum(1 for question_id in ids if int(answers.get(question_id, 0)) >= threshold)


def count_clinical_likert(clinical_motor: dict[str, Any], section_key: str, threshold: int = 3) -> int:
    return sum(
        1
        for item in CLINICAL_MOTOR[section_key]
        if int(clinical_motor[section_key].get(item["id"], 0)) >= threshold
    )


def sum_clinical_likert(clinical_motor: dict[str, Any], section_key: str) -> int:
    return sum(int(clinical_motor[section_key].get(item["id"], 0)) for item in CLINICAL_MOTOR[section_key])


def count_clinical_checks(clinical_motor: dict[str, Any], section_key: str) -> int:
    return sum(1 for item in CLINICAL_MOTOR[section_key] if bool(clinical_motor[section_key].get(item["id"])))


def list_clinical_checks(clinical_motor: dict[str, Any], section_key: str) -> list[dict[str, Any]]:
    return [item for item in CLINICAL_MOTOR[section_key] if bool(clinical_motor[section_key].get(item["id"]))]


def get_clinical_opinion_title(report: dict[str, Any]) -> str:
    if report["divaReady"]:
        return "Parecer orientativo: criterios de aprofundamento clinico presentes"
    if report["asrsPositive"]:
        return "Parecer orientativo: rastreio positivo com necessidade de qualificacao clinica"
    return "Parecer orientativo: rastreio atual sem sustentacao forte para TDAH"


def get_clinical_next_step(report: dict[str, Any]) -> str:
    if report["divaReady"]:
        return (
            "O conjunto de achados e compativel com encaminhamento para entrevista estruturada DIVA-5 "
            "conduzida por profissional habilitado, pois ha triagem positiva, carga sintomatica atual "
            "relevante, suporte retrospectivo anterior aos 12 anos e registro de prejuizo funcional em "
            "duas ou mais areas."
        )
    if report["asrsPositive"]:
        return (
            "Ha sinal de rastreio positivo no eixo atual, porem ainda sem robustez suficiente para "
            "inferencia orientativa mais forte. O caso pede entrevista clinica, refinamento do historico "
            "longitudinal e exclusao sistematica de explicacoes concorrentes."
        )
    return (
        "Os indicadores derivados deste modulo nao sustentam, neste momento, um padrao forte de TDAH do "
        "ponto de vista do rastreio. Persistindo sofrimento clinico, vale ampliar investigacao para "
        "comorbidades, fatores contextuais e outras hipoteses diferenciais."
    )


def get_clinical_validity_text(report: dict[str, Any]) -> str:
    if report["validityAlert"]:
        return (
            "A combinacao de carga TDAH elevada com escore SCT alto ativa uma ressalva tecnica de "
            "validade dos sintomas, recomendando entrevista mais cuidadosa, triangulacao com informantes "
            "e leitura prudente do autorrelato."
        )
    return "Nao foi observada, neste preenchimento, a combinacao classica de alerta BAARS-like entre carga TDAH elevada e SCT alto."


def get_clinical_consistency_text(report: dict[str, Any]) -> str:
    if report["negativeImpression"]:
        return (
            "Os itens de consistencia ficaram elevados, sugerindo impressao negativa, possivel "
            "dramatizacao do quadro ou descricao de sofrimento que precisa ser qualificada em entrevista."
        )
    return "Os itens de consistencia nao sugerem, por enquanto, impressao negativa marcante."


def get_clinical_caution_text(report: dict[str, Any]) -> str:
    if report["cautionFlags"]:
        return ", ".join(item["titulo"] for item in report["cautionFlags"])
    return "Nenhuma cautela adicional marcada neste modulo."


def get_clinical_caars_text(report: dict[str, Any]) -> str:
    if report["caarsProxyRuleOut"]:
        return (
            "Sem indicios fortes no proxy atual; em um fluxo normativo CAARS 2 isso favoreceria rule-out, "
            "mas T-scores reais dependem de normas por idade e sexo."
        )
    return (
        "A camada CAARS 2 fica apenas parcialmente operacional aqui: a logica de dimensao foi "
        "incorporada, mas T-scores verdadeiros exigem tabela normativa externa."
    )


def build_clinical_referral_items(report: dict[str, Any]) -> list[str]:
    if report["divaReady"]:
        return [
            "Levar este resultado para entrevista estruturada DIVA-5 com profissional habilitado.",
            "Triangular o historico com informante colateral, especialmente para sintomas anteriores aos 12 anos.",
            "Documentar exemplos concretos de prejuizo funcional em trabalho, casa e relacoes.",
            "Manter cautela com interpretacao de SCT alto e confirmar validade do autorrelato em entrevista.",
        ]
    if report["asrsPositive"]:
        return [
            "Nao concluir TDAH apenas pelo rastreio positivo; aprofundar entrevista clinica e historia longitudinal.",
            "Revisar criterios de infancia, prejuizo funcional e hipoteses diferenciais antes de qualquer inferencia.",
            "Investigar humor, ansiedade, substancias e padroes interpessoais que possam mimetizar o quadro.",
        ]
    return [
        "Interpretar o resultado atual como nao confirmatorio para TDAH no plano orientativo.",
        "Se o sofrimento funcional persistir, ampliar investigacao para comorbidades, estresse cronico, sono, humor e contexto.",
        "Considerar reavaliacao posterior caso haja mudanca clinica relevante ou nova documentacao historica.",
    ]


def get_clinical_report(results: dict[str, Any], answers: dict[int, int], clinical_motor: dict[str, Any]) -> dict[str, Any]:
    asrs_proxy_raw = sum(int(answers.get(question_id, 0)) for question_id in ASRS_PROXY_IDS)
    asrs_risk = get_asrs_risk(asrs_proxy_raw)
    adult_inattention_count = count_proxy_hits(answers, ADULT_INATTENTION_PROXY_IDS)
    adult_hyper_imp_count = count_proxy_hits(answers, ADULT_HYPERIMP_PROXY_IDS)
    childhood_count = count_clinical_likert(clinical_motor, "infancia", threshold=3)
    impairment_count = count_clinical_checks(clinical_motor, "prejuizo")
    caution_flags = list_clinical_checks(clinical_motor, "cautelas")
    sct_raw = sum_clinical_likert(clinical_motor, "sct")
    consistency_raw = sum_clinical_likert(clinical_motor, "consistencia")
    consistency_mean = consistency_raw / len(CLINICAL_MOTOR["consistencia"]) if CLINICAL_MOTOR["consistencia"] else 0
    baars_proxy_total = sum(int(answers.get(question_id, 0)) for question_id in BAARS_PROXY_IDS)
    asrs_positive = asrs_proxy_raw >= 14
    has_adult_criterion = adult_inattention_count >= 5 or adult_hyper_imp_count >= 5
    has_childhood_criterion = childhood_count >= 5
    has_impairment_criterion = impairment_count >= 2
    late_onset = bool(clinical_motor["cautelas"].get("inicio_tardio"))
    collateral = bool(clinical_motor["colateral"])
    validity_alert = baars_proxy_total >= 56 and sct_raw >= 29
    negative_impression = consistency_mean >= 3
    caution_strong = len(caution_flags) > 0
    diva_ready = (
        asrs_positive
        and has_adult_criterion
        and has_childhood_criterion
        and has_impairment_criterion
        and not late_onset
    )
    caars_proxy_rule_out = asrs_proxy_raw <= 9 and adult_inattention_count <= 2 and adult_hyper_imp_count <= 2

    report = {
        "asrsProxyRaw": asrs_proxy_raw,
        "asrsRisk": asrs_risk,
        "adultInattentionCount": adult_inattention_count,
        "adultHyperImpCount": adult_hyper_imp_count,
        "childhoodCount": childhood_count,
        "impairmentCount": impairment_count,
        "cautionFlags": caution_flags,
        "sctRaw": sct_raw,
        "consistencyMean": round(consistency_mean, 2),
        "baarsProxyTotal": baars_proxy_total,
        "asrsPositive": asrs_positive,
        "collateral": collateral,
        "validityAlert": validity_alert,
        "negativeImpression": negative_impression,
        "cautionStrong": caution_strong,
        "divaReady": diva_ready,
        "lateOnset": late_onset,
        "hasAdultCriterion": has_adult_criterion,
        "hasChildhoodCriterion": has_childhood_criterion,
        "hasImpairmentCriterion": has_impairment_criterion,
        "caarsProxyRuleOut": caars_proxy_rule_out,
        "perfilTDAH": results["perfilTDAH"],
    }
    return report


def build_executive_summary(report: dict[str, Any]) -> dict[str, str]:
    if report["divaReady"]:
        primary_conclusion = "Conjunto orientativo favoravel a aprofundamento estruturado para TDAH."
    elif report["asrsPositive"]:
        primary_conclusion = "Rastreio positivo, mas dependente de qualificacao clinica adicional."
    else:
        primary_conclusion = "Sem sustentacao orientativa forte para TDAH no rastreio atual."

    impairment_label = (
        "Prejuizo funcional relevante documentado"
        if report["hasImpairmentCriterion"]
        else "Prejuizo funcional ainda insuficientemente documentado"
    )
    validity_label = (
        "Ressalva de validade presente"
        if report["validityAlert"] or report["negativeImpression"]
        else "Sem ressalva forte de validade"
    )
    caution_label = (
        f"{len(report['cautionFlags'])} cautela(s) clinica(s)"
        if report["cautionFlags"]
        else "Sem cautelas adicionais registradas"
    )

    return {
        "conclusaoPrimaria": primary_conclusion,
        "riscoAtual": report["asrsRisk"]["rotulo"],
        "prejuizoFuncional": impairment_label,
        "validadeCautela": f"{validity_label}; {caution_label}",
        "descricao": (
            "Este resumo executivo organiza os achados mais relevantes do preenchimento atual em "
            "linguagem de passagem clinica. O objetivo e facilitar leitura rapida por voce ou por "
            "um profissional, preservando os limites metodologicos do instrumento."
        ),
    }


def build_clinical_decision(report: dict[str, Any]) -> dict[str, Any]:
    referral_title = (
        "Encaminhamento final sugerido"
        if report["divaReady"]
        else "Proximo passo clinico sugerido"
        if report["asrsPositive"]
        else "Orientacao final sugerida"
    )

    return {
        "opinionTitle": get_clinical_opinion_title(report),
        "nextStep": get_clinical_next_step(report),
        "validityText": get_clinical_validity_text(report),
        "consistencyText": get_clinical_consistency_text(report),
        "cautionText": get_clinical_caution_text(report),
        "caarsText": get_clinical_caars_text(report),
        "semanticText": "A redacao privilegia semantica PT-BR, evitando termos que podem distorcer a leitura psicometrica em contexto brasileiro.",
        "methodologicalLimit": "DIVA-5 e CAARS 2 reais dependem de entrevista e normas licenciadas; o motor apenas organiza a conversa clinica posterior.",
        "referralTitle": referral_title,
        "referralItems": build_clinical_referral_items(report),
    }


def build_completion(answers: dict[int, int]) -> dict[str, Any]:
    answered_count = len(answers)
    percent_complete = round((answered_count / TOTAL_QUESTIONS) * 100) if TOTAL_QUESTIONS else 0
    return {
        "answeredCount": answered_count,
        "totalQuestions": TOTAL_QUESTIONS,
        "percentComplete": percent_complete,
        "isComplete": answered_count == TOTAL_QUESTIONS,
    }


def evaluate_payload(
    answers_payload: dict[int, int] | dict[str, int] | None,
    clinical_motor_payload: dict[str, Any] | None = None,
) -> dict[str, Any]:
    answers = sanitize_answers(answers_payload)
    clinical_motor = sanitize_clinical_motor(clinical_motor_payload)
    results = get_results(answers)
    clinical_report = get_clinical_report(results, answers, clinical_motor)
    executive_summary = build_executive_summary(clinical_report)
    clinical_decision = build_clinical_decision(clinical_report)

    return {
        "warning": WARNING_TEXT,
        "completion": build_completion(answers),
        "results": results,
        "clinicalMotor": deepcopy(clinical_motor),
        "clinicalReport": clinical_report,
        "executiveSummary": executive_summary,
        "clinicalDecision": clinical_decision,
    }
