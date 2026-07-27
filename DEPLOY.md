# Deploy recomendado

## Caminho escolhido

- Um unico servico `FastAPI`
- O backend serve a API e tambem entrega o `index.html`
- Isso elimina problema de CORS e o erro `Failed to fetch`

## Plataforma sugerida

- Render

## O que ja esta pronto no projeto

- `render.yaml`
- `uvicorn backend.main:app --host 0.0.0.0 --port $PORT`
- rota `/` servindo `index.html`
- rota `/client-minimo.html` servindo o cliente de teste

## Passos no Render

1. Entrar em [https://render.com](https://render.com)
2. Escolher `New +`
3. Escolher `Blueprint`
4. Conectar o repositório `kiryanmello-tech/tdah`
5. Confirmar o deploy usando o arquivo `render.yaml`

## Resultado esperado

- site: `https://SEU-SERVICO.onrender.com/`
- docs da API: `https://SEU-SERVICO.onrender.com/docs`
- cliente minimo: `https://SEU-SERVICO.onrender.com/client-minimo.html`

## Observacao

- Em producao o frontend passa a usar a mesma origem do servidor, entao nao precisa informar `?api=...`
