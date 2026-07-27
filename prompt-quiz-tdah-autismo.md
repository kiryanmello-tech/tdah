# PROMPT PARA IDE — App de Autoavaliação de Traços de TDAH e Autismo

> **Como usar:** cole este arquivo inteiro no seu agente de IDE (Claude Code, Cursor, etc.) e diga: *"Construa exatamente esta aplicação conforme a spec, sem pular nenhum requisito. Comece pela estrutura, depois preencha o banco de perguntas, a pontuação, o resultado e o PDF."*

---

## 0. Contexto e objetivo

Aplicação **single-page, uso pessoal, não comercial**. Uma autoavaliação orientativa que mapeia **traços** de TDAH e de autismo em adultos, organizada em 6 etapas de 10 perguntas (60 no total), com tela de resultado rica (radar, ranking, cards, recomendações) e **exportação em PDF**.

**Fundamentação:** os itens são **originais**, ancorados nos domínios de sintoma do DSM-5 medidos por ASRS v1.1, CAARS, BAARS-IV e DIVA-5 (TDAH) e por AQ, RAADS-R e CAT-Q (autismo). **Não reproduza os itens originais desses instrumentos — eles são proprietários.** Use o banco fornecido abaixo tal como está.

---

## 1. Avisos obrigatórios (não remover, não suavizar)

Exibir com destaque em **dois momentos**: tela inicial (antes de começar) e topo do resultado.

> **⚠️ Aviso importante**
> Esta é uma autoavaliação **orientativa**, baseada nas suas percepções atuais. **Não é um teste clínico, diagnóstico ou psicométrico validado.** Ela mapeia *traços*, não estabelece diagnóstico nem "nível/grau". TDAH e autismo frequentemente coexistem (perfil AuDHD) e só podem ser avaliados por um profissional qualificado (psiquiatra ou neuropsicólogo). Se algum resultado ressoar com você, use-o como ponto de partida para uma conversa profissional — não como conclusão.

---

## 2. Stack técnica (recomendada)

Priorize **portabilidade e zero build**:

- **1 arquivo `index.html`** com HTML + CSS + JS vanilla (ou separe em `style.css` / `app.js` se preferir).
- **Chart.js** (CDN) → gráfico radar + gráfico de barras horizontais.
- **html2canvas** + **jsPDF** (CDN) → captura da tela de resultado e geração do PDF.
- **localStorage** → persistir respostas e último resultado (retomar de onde parou).
- Sem framework/backend. Deve abrir com duplo clique no navegador.

*Alternativa se quiser componentização:* React + Vite + Recharts + jspdf. Mantenha o mesmo comportamento.

---

## 3. Fluxo da aplicação

1. **Tela inicial:** título, breve explicação, o aviso da seção 1, botão "Iniciar".
2. **6 etapas** de 10 perguntas cada. Uma etapa por tela (ou uma pergunta por tela — sua escolha, mas mantenha o agrupamento por etapa).
   - Barra de progresso (etapa atual / total e % geral).
   - Navegação "Voltar" / "Próximo". "Próximo" só habilita quando todas as perguntas da etapa forem respondidas.
   - Auto-save no `localStorage` a cada resposta.
3. **Tela de resultado** (seção 6).
4. Botão **"Exportar PDF"** e botão **"Refazer teste"** (limpa o `localStorage`).

---

## 4. Escala de resposta

Likert de frequência, 5 pontos, valor 0–4:

| Rótulo | Valor |
|---|---|
| Nunca | 0 |
| Raramente | 1 |
| Às vezes | 2 |
| Frequentemente | 3 |
| Muito frequentemente | 4 |

Todos os itens são de pontuação direta (maior valor = mais traço). *(Melhoria opcional futura: incluir alguns itens de pontuação reversa para reduzir viés de aquiescência. Por ora mantenha direto para simplicidade.)*

---

## 5. Banco de perguntas (60 itens)

Cada item tem: `id`, `etapa`, `dominio`, `texto`. Modele como array de objetos.

Domínios (código → nome → grupo):
- `desatencao` → Desatenção → TDAH
- `hiperatividade` → Hiperatividade → TDAH
- `impulsividade` → Impulsividade → TDAH
- `func_executiva` → Função Executiva → TDAH
- `desreg_emocional` → Desregulação Emocional → TDAH
- `com_social` → Comunicação Social → Autismo
- `recip_social` → Reciprocidade Social → Autismo
- `interesses` → Interesses Restritos & Padrões → Autismo
- `sensorial` → Sensibilidade Sensorial → Autismo
- `camuflagem` → Camuflagem (Masking) → Autismo

### Etapa 1 — Atenção & Foco (domínio: `desatencao`)
1. Cometo erros por falta de atenção em tarefas que exigem cuidado com detalhes.
2. Tenho dificuldade de manter o foco em leituras, reuniões ou tarefas longas.
3. Perco o fio da meada quando as pessoas falam comigo, mesmo sem distração aparente.
4. Deixo tarefas pela metade e começo outras antes de terminar.
5. Tenho dificuldade de me organizar (prazos, materiais, sequência de passos).
6. Evito ou adio tarefas que exigem esforço mental sustentado.
7. Perco ou não encontro objetos importantes (chaves, celular, documentos).
8. Me distraio facilmente com estímulos externos ou com meus próprios pensamentos.
9. Esqueço compromissos, pagamentos ou responsabilidades do dia a dia.
10. Preciso reler ou refazer coisas porque "passei batido" na primeira vez.

### Etapa 2 — Movimento & Inquietação (domínio: `hiperatividade`)
11. Sinto uma inquietação interna, como se tivesse um "motor ligado" por dentro.
12. Tenho dificuldade de ficar parado(a) por muito tempo (mexo pés, mãos, me remexo).
13. Preciso me levantar em situações em que se espera que eu fique sentado(a).
14. Me sinto desconfortável em atividades lentas ou de lazer tranquilo.
15. Falo mais do que a maioria das pessoas em conversas ou reuniões.
16. Tenho dificuldade de relaxar sem estar fazendo algo.
17. Meus pensamentos parecem acelerados ou "pulando" de um assunto para outro.
18. Sinto necessidade constante de estímulo ou novidade.
19. Fico impaciente quando as coisas andam devagar.
20. Costumo fazer várias coisas ao mesmo tempo porque uma só não me basta.

### Etapa 3 — Impulso & Autocontrole (domínio: `impulsividade`)
21. Respondo antes de a pessoa terminar a pergunta ou interrompo os outros.
22. Tomo decisões por impulso e depois me arrependo.
23. Tenho dificuldade de esperar minha vez (filas, conversas, trânsito).
24. Faço compras ou gastos por impulso.
25. Falo coisas sem pensar nas consequências.
26. Ajo primeiro e penso depois em situações do cotidiano.
27. Tenho dificuldade de resistir a tentações imediatas (comida, celular, etc.).
28. Mudo de planos de repente sem avaliar bem.
29. Me envolvo em situações arriscadas sem medir as consequências.
30. Me intrometo ou "atropelo" o que os outros estão fazendo.

### Etapa 4 — Organização & Regulação
Domínio `func_executiva` (itens 31–35):
31. Tenho dificuldade de estimar quanto tempo uma tarefa vai levar.
32. Começo o dia sem conseguir priorizar o que é mais importante.
33. Procrastino tarefas importantes até o último momento (ou perco o prazo).
34. Tenho dificuldade de manter uma rotina ou hábitos de forma consistente.
35. Me sinto sobrecarregado(a) quando preciso planejar algo com muitas etapas.

Domínio `desreg_emocional` (itens 36–40):
36. Minhas emoções mudam rápido e com intensidade.
37. Fico irritado(a) ou frustrado(a) com facilidade por coisas pequenas.
38. Tenho dificuldade de me acalmar depois de me chatear.
39. Sinto críticas ou rejeições de forma muito intensa.
40. Minha motivação depende muito do meu humor no momento.

### Etapa 5 — Interação & Comunicação
Domínio `com_social` (itens 41–45):
41. Tenho dificuldade de entender o que as pessoas "querem dizer nas entrelinhas".
42. Interpreto expressões, ironias ou sarcasmo de forma literal.
43. Não sei bem quando é minha vez de falar numa conversa.
44. Tenho dificuldade de manter contato visual de forma confortável.
45. Acho difícil "puxar assunto" ou manter conversas informais (small talk).

Domínio `recip_social` (itens 46–50):
46. Prefiro fortemente estar sozinho(a) a estar em grupos sociais.
47. Tenho dificuldade de perceber quando alguém está entediado ou incomodado comigo.
48. Sinto que não entendo regras sociais que parecem óbvias para os outros.
49. Fico exausto(a) depois de interações sociais, mesmo que curtas.
50. Tenho poucos amigos próximos e acho difícil formar vínculos.

### Etapa 6 — Padrões, Sensorial & Camuflagem
Domínio `interesses` (itens 51–54):
51. Tenho interesses muito intensos e específicos que ocupam grande parte do meu tempo.
52. Sigo rotinas ou rituais e me incomodo quando são quebrados.
53. Faço movimentos repetitivos para me acalmar ou me concentrar (balançar, mexer nas mãos, etc.).
54. Me incomoda muito quando planos ou ambientes mudam de forma inesperada.

Domínio `sensorial` (itens 55–57):
55. Sou muito sensível a sons, luzes, cheiros, texturas ou etiquetas de roupa.
56. Ambientes barulhentos, lotados ou muito iluminados me sobrecarregam rapidamente.
57. Busco ou evito ativamente certas sensações (pressão, movimento, texturas).

Domínio `camuflagem` (itens 58–60):
58. Observo e imito o comportamento social dos outros para "me encaixar".
59. Ensaio ou preparo conversas na cabeça antes de tê-las.
60. Fico exausto(a) de "fingir normalidade" ou monitorar como estou agindo em público.

---

## 6. Lógica de pontuação

```
Para cada domínio D:
  raw[D]      = soma dos valores dos itens de D
  max[D]      = (nº de itens de D) × 4
  pct[D]      = round( raw[D] / max[D] × 100 )   // 0–100, alimenta radar e ranking

perfilTDAH    = média de pct dos 5 domínios TDAH
perfilAutista = média de pct dos 5 domínios de autismo
```

**Faixas interpretativas (heurísticas, NÃO clínicas):**

| Faixa (%) | Rótulo | Mensagem |
|---|---|---|
| 0–25 | Traços mínimos | Pouca presença deste padrão no dia a dia. |
| 26–50 | Traços leves | Alguns sinais presentes, sem grande impacto aparente. |
| 51–70 | Traços moderados | Padrão relevante — vale observar e refletir. |
| 71–100 | Traços marcantes | Padrão forte — vale conversar com um profissional. |

Aplique a mesma tabela aos indicadores agregados (perfilTDAH / perfilAutista) e a cada domínio.

**Sinalização adicional:** se `perfilTDAH ≥ 51` **e** `perfilAutista ≥ 51`, mostrar um aviso extra sobre a possibilidade de **perfil combinado (AuDHD)** e a importância de avaliação profissional.

---

## 7. Tela de resultado (replicar o layout de referência)

Ordem dos blocos:

1. **Aviso importante** (seção 1) no topo, em caixa de destaque âmbar.
2. **Dois medidores agregados** lado a lado: "Perfil TDAH — XX%" e "Perfil Autista — XX%", cada um com o rótulo da faixa.
3. **Gráfico Radar** (Chart.js `radar`) com os 10 domínios como eixos, valores em `pct[D]`. Preenchimento translúcido. Rótulos curtos nos eixos.
4. **Ranking** (Chart.js `bar` horizontal): 10 domínios ordenados do maior para o menor `pct`, cada barra com a cor do domínio (seção 8). Escala 0–100.
5. **Top 3 domínios** (cards grandes com badge "Top 1/2/3"): ícone, nome, % grande, rótulo da faixa, descrição curta do domínio e 2–3 **sugestões práticas** (ver seção 7.1).
6. **Demais domínios** (grid de cards menores): nome, %, faixa e 1 sugestão.
7. Botões **Exportar PDF** e **Refazer teste**.

### 7.1 Descrições e sugestões por domínio

Inclua um objeto de metadados por domínio com `descricao` e `sugestoes[]`. Sugestões de conteúdo (ajuste o texto):

- **Desatenção** — dividir tarefas em blocos curtos; usar listas e lembretes externos; técnica pomodoro; reduzir distratores do ambiente.
- **Hiperatividade** — canalizar energia com exercício regular; pausas ativas; permitir movimento durante o foco (mexer, andar).
- **Impulsividade** — regra dos "10 segundos" antes de decidir/comprar; anotar ideias em vez de agir na hora; listas de compras.
- **Função Executiva** — externalizar o planejamento (agenda, quadros); estimar tempo com folga; priorizar 1–3 tarefas por dia.
- **Desregulação Emocional** — nomear a emoção antes de reagir; pausas para regular; sono e rotina como base; respiração.
- **Comunicação Social** — pedir clareza quando algo for ambíguo; não se cobrar por small talk; scripts para situações recorrentes.
- **Reciprocidade Social** — respeitar seu limite social e planejar recuperação; qualidade de vínculos acima de quantidade.
- **Interesses Restritos & Padrões** — usar interesses intensos como força (foco, especialização); avisar-se sobre mudanças com antecedência.
- **Sensibilidade Sensorial** — kit sensorial (fones, óculos, roupas confortáveis); pausas em ambientes sobrecarregantes; ajustar iluminação/som.
- **Camuflagem (Masking)** — reconhecer o custo energético do masking; reservar tempo de descompressão; ambientes seguros para não mascarar.

---

## 8. Design system (baseado nas referências fornecidas)

Tema **dark**, cartões quase pretos, cantos bem arredondados, bordas sutis.

```
--bg:            #0a0a0c
--card:          #131316
--card-2:        #1a1a1f
--border:        rgba(255,255,255,0.08)
--text:          #f2f2f5
--text-muted:    #9a9aa5
--warning-bg:    rgba(245,192,37,0.10)
--warning-brd:   #f5c025
raio dos cards:  18px
tipografia:      sans-serif (Inter, system-ui); títulos em peso 700
```

**Cores por domínio (barras/radar/cards):**
```
desatencao      #FF8C42   (laranja)
hiperatividade  #E8365D   (rosa/vermelho)
impulsividade   #F4C025   (amarelo)
func_executiva  #3AA0FF   (azul)
desreg_emocional#9B5DE5   (roxo)
com_social      #2EC4B6   (teal)
recip_social    #43B929   (verde)
interesses      #C724B1   (magenta)
sensorial       #FF5D8F   (rosa)
camuflagem      #6C7BFF   (índigo)
```

Cards Top-3: badge "Top N" no canto, ícone, % em fonte grande na cor do domínio. Grid responsivo (3 colunas desktop, 1 no mobile).

---

## 9. Exportar PDF

- Botão "Exportar PDF" captura a seção de resultado com **html2canvas** e monta o documento com **jsPDF** (A4 retrato, paginando se ultrapassar a altura).
- Incluir no PDF: título, data/hora, os dois indicadores agregados, o radar, o ranking e a lista de domínios com % e faixa, **mais o aviso da seção 1 no rodapé**.
- Nome do arquivo: `autoavaliacao-tdah-autismo-YYYYMMDD.pdf`.
- Garantir que o fundo escuro renderize corretamente (definir `backgroundColor` no html2canvas).

---

## 10. Persistência (localStorage)

- Chave `respostas` → objeto `{ [id]: valor }`.
- Chave `etapaAtual` → índice da etapa.
- Ao abrir, se houver progresso salvo, oferecer "Continuar" ou "Recomeçar".
- "Refazer teste" limpa tudo.

---

## 11. Acessibilidade & responsividade

- Navegável por teclado; foco visível; `aria-label` nos botões de opção.
- Contraste adequado no tema escuro.
- Layout responsivo (mobile-first); gráficos com `maintainAspectRatio:false` em contêiner de altura fixa.

---

## 12. Nota de honestidade metodológica (deixe como comentário no código)

Este instrumento **não é validado**. Os pontos de corte são heurísticos, não thresholds clínicos. Todos os itens são de pontuação direta, o que introduz algum viés de aquiescência. O objetivo é reflexão pessoal e ponto de partida para avaliação profissional — nunca autodiagnóstico conclusivo.

---

## 13. Critérios de aceite

- [ ] 60 perguntas nas 6 etapas, com os domínios corretos.
- [ ] Escala 0–4 e cálculo de `pct` por domínio conforme seção 6.
- [ ] Indicadores agregados TDAH e Autista + faixas.
- [ ] Radar de 10 eixos + ranking de barras coloridas.
- [ ] Cards Top-3 + grid dos demais domínios com sugestões.
- [ ] Aviso da seção 1 na tela inicial e no resultado.
- [ ] Aviso AuDHD quando ambos os perfis ≥ 51%.
- [ ] Exportar PDF funcional.
- [ ] Progresso salvo em localStorage com opção de continuar/recomeçar.
- [ ] Responsivo e sem build (abre no navegador).
