# API FastAPI - Autoavaliacao TDAH / Autismo

## O que esta pronto

- `GET /health`: healthcheck simples.
- `GET /api/v1/metadata`: entrega perguntas, etapas, dominios, escala Likert e estrutura do motor clinico.
- `POST /api/v1/evaluate`: recebe respostas e devolve resultados agregados, leitura clinica complementar e encaminhamento orientativo.

## Instalar

```bash
python -m pip install -r requirements.txt
```

## Rodar localmente

```bash
python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

## Swagger

- `http://127.0.0.1:8000/docs`

## Exemplo de payload

```json
{
  "respostas": {
    "1": 3,
    "2": 4,
    "3": 2
  },
  "motorClinico": {
    "infancia": {
      "inf1": 3,
      "inf2": 4
    },
    "sct": {
      "sct1": 2
    },
    "consistencia": {
      "cons1": 1
    },
    "prejuizo": {
      "work": true,
      "home": true
    },
    "cautelas": {
      "ansiedade": true
    },
    "colateral": true
  }
}
```

## Observacao

- Esta API preserva o motor orientativo do `index.html`, mas desacoplado para um frontend novo consumir.
- O parecer continua orientativo e nao substitui diagnostico profissional.
