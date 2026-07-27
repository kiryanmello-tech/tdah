from __future__ import annotations

WARNING_TEXT = (
    "Esta e uma autoavaliacao orientativa, baseada nas suas percepcoes atuais. "
    "Nao e um teste clinico, diagnostico ou psicometrico validado. "
    "Ela mapeia tracos, nao estabelece diagnostico nem nivel/grau. "
    "TDAH e autismo frequentemente coexistem (perfil AuDHD) e so podem ser avaliados "
    "por um profissional qualificado (psiquiatra ou neuropsicologo). "
    "Se algum resultado ressoar com voce, use-o como ponto de partida para uma conversa "
    "profissional, nao como conclusao."
)

LIKERT_OPTIONS = [
    {"label": "Nunca", "value": 0},
    {"label": "Raramente", "value": 1},
    {"label": "As vezes", "value": 2},
    {"label": "Frequentemente", "value": 3},
    {"label": "Muito frequentemente", "value": 4},
]

STAGES = [
    {
        "titulo": "Etapa 1 - Atencao & Foco",
        "descricao": "Primeiro bloco dedicado a sustentacao de foco, distracao, esquecimentos e organizacao do cotidiano.",
        "dominios": ["desatencao"],
    },
    {
        "titulo": "Etapa 2 - Movimento & Inquietacao",
        "descricao": "Observe a presenca de agitacao interna, necessidade de estimulo constante e desconforto com lentidao.",
        "dominios": ["hiperatividade"],
    },
    {
        "titulo": "Etapa 3 - Impulso & Autocontrole",
        "descricao": "Aqui entram respostas precipitadas, dificuldade de espera, gastos impulsivos e acoes sem filtro suficiente.",
        "dominios": ["impulsividade"],
    },
    {
        "titulo": "Etapa 4 - Organizacao & Regulacao",
        "descricao": "Mistura planejamento, priorizacao, procrastinacao, intensidade emocional e recuperacao apos frustracoes.",
        "dominios": ["func_executiva", "desreg_emocional"],
    },
    {
        "titulo": "Etapa 5 - Interacao & Comunicacao",
        "descricao": "Abrange comunicacao social, leitura de sutilezas, small talk, reciprocidade e custo energetico social.",
        "dominios": ["com_social", "recip_social"],
    },
    {
        "titulo": "Etapa 6 - Padroes, Sensorial & Camuflagem",
        "descricao": "Fecha com interesses intensos, rotina, sensibilidades sensoriais e esforco de se adaptar socialmente.",
        "dominios": ["interesses", "sensorial", "camuflagem"],
    },
]

DOMAIN_META = {
    "desatencao": {
        "nome": "Desatencao",
        "curto": "Desatencao",
        "grupo": "TDAH",
        "cor": "#FF8C42",
        "icone": "◎",
        "descricao": "Sinais ligados a foco sustentado, organizacao, distraibilidade e esquecimentos no dia a dia.",
        "sugestoes": [
            "Divida tarefas longas em blocos curtos com inicio e fim claros.",
            "Use listas externas, alarmes e lembretes visuais para reduzir carga mental.",
            "Experimente pomodoro e reduza distratores antes de iniciar tarefas exigentes.",
        ],
    },
    "hiperatividade": {
        "nome": "Hiperatividade",
        "curto": "Hiperatividade",
        "grupo": "TDAH",
        "cor": "#E8365D",
        "icone": "↯",
        "descricao": "Relaciona inquietacao interna, necessidade de movimento, estimulo e dificuldade de desacelerar.",
        "sugestoes": [
            "Canalize energia com exercicio fisico regular e pausas ativas.",
            "Permita pequenos movimentos durante atividades de foco, como levantar ou caminhar.",
            "Planeje alternancia entre tarefas de alta exigencia e intervalos curtos.",
        ],
    },
    "impulsividade": {
        "nome": "Impulsividade",
        "curto": "Impulsividade",
        "grupo": "TDAH",
        "cor": "#F4C025",
        "icone": "!",
        "descricao": "Envolve agir antes de refletir, interromper, gastar sem planejar e responder sem filtro.",
        "sugestoes": [
            "Use a regra dos 10 segundos antes de compras, respostas ou decisoes rapidas.",
            "Anote impulsos e ideias para revisa-los depois com mais distancia.",
            "Monte listas previas para compras e tarefas que costumam sair do controle.",
        ],
    },
    "func_executiva": {
        "nome": "Funcao Executiva",
        "curto": "Funcao Executiva",
        "grupo": "TDAH",
        "cor": "#3AA0FF",
        "icone": "▣",
        "descricao": "Reune priorizacao, previsao de tempo, sequenciamento de etapas e manutencao de rotina.",
        "sugestoes": [
            "Externalize o planejamento em agenda, quadro ou checklist visivel.",
            "Estime duracoes com folga para reduzir frustracao e atrasos acumulados.",
            "Escolha de 1 a 3 prioridades reais por dia, em vez de uma lista infinita.",
        ],
    },
    "desreg_emocional": {
        "nome": "Desregulacao Emocional",
        "curto": "Desreg. Emocional",
        "grupo": "TDAH",
        "cor": "#9B5DE5",
        "icone": "◐",
        "descricao": "Aponta intensidade emocional, irritabilidade, rejeicao percebida e dificuldade de recuperar equilibrio.",
        "sugestoes": [
            "Nomeie a emocao antes de reagir e crie uma pausa curta de regulacao.",
            "Sono, rotina minima e respiracao ajudam a reduzir explosoes e sobrecarga.",
            "Mapeie gatilhos recorrentes para preparar respostas mais gentis consigo.",
        ],
    },
    "com_social": {
        "nome": "Comunicacao Social",
        "curto": "Com. Social",
        "grupo": "Autismo",
        "cor": "#2EC4B6",
        "icone": "◌",
        "descricao": "Abrange entendimento de entrelinhas, ironia, timing conversacional e conforto na troca social.",
        "sugestoes": [
            "Peca clareza quando algo parecer ambiguo ou implicito demais.",
            "Use scripts curtos para situacoes sociais recorrentes.",
            "Nao transforme small talk em prova de valor pessoal.",
        ],
    },
    "recip_social": {
        "nome": "Reciprocidade Social",
        "curto": "Reciprocidade",
        "grupo": "Autismo",
        "cor": "#43B929",
        "icone": "∞",
        "descricao": "Relaciona leitura de regras sociais, formacao de vinculos e custo de energia apos interacoes.",
        "sugestoes": [
            "Planeje tempo de recuperacao apos encontros sociais desgastantes.",
            "Prefira qualidade de vinculo a quantidade de interacoes.",
            "Observe seus limites e distribua compromissos sociais com mais margem.",
        ],
    },
    "interesses": {
        "nome": "Interesses Restritos & Padroes",
        "curto": "Interesses",
        "grupo": "Autismo",
        "cor": "#C724B1",
        "icone": "◆",
        "descricao": "Inclui interesses intensos, apego a rotina, repeticoes reguladoras e desconforto com mudancas.",
        "sugestoes": [
            "Use interesses intensos como alavanca de foco e especializacao.",
            "Antecipe mudancas de plano sempre que possivel.",
            "Crie rituais de transicao para reduzir impacto de imprevistos.",
        ],
    },
    "sensorial": {
        "nome": "Sensibilidade Sensorial",
        "curto": "Sensorial",
        "grupo": "Autismo",
        "cor": "#FF5D8F",
        "icone": "◈",
        "descricao": "Aponta sobrecarga com sons, luzes, texturas, cheiros e busca ou evitacao de determinadas sensacoes.",
        "sugestoes": [
            "Monte um kit sensorial com fones, oculos, roupas confortaveis ou objetos de regulacao.",
            "Crie pausas de descompressao em ambientes intensos.",
            "Ajuste luz, volume e contato com texturas sempre que tiver margem de escolha.",
        ],
    },
    "camuflagem": {
        "nome": "Camuflagem (Masking)",
        "curto": "Camuflagem",
        "grupo": "Autismo",
        "cor": "#6C7BFF",
        "icone": "◭",
        "descricao": "Mostra o esforco de observar, imitar, ensaiar e monitorar o proprio comportamento para se encaixar.",
        "sugestoes": [
            "Reconheca o custo energetico do masking e reserve tempo de descompressao.",
            "Identifique contextos seguros onde voce precisa mascarar menos.",
            "Perceba sinais de exaustao social antes de ultrapassar seu limite.",
        ],
    },
}

RANGE_LABELS = [
    {"min": 0, "max": 25, "rotulo": "Tracos minimos", "mensagem": "Pouca presenca deste padrao no dia a dia."},
    {"min": 26, "max": 50, "rotulo": "Tracos leves", "mensagem": "Alguns sinais presentes, sem grande impacto aparente."},
    {"min": 51, "max": 70, "rotulo": "Tracos moderados", "mensagem": "Padrao relevante - vale observar e refletir."},
    {"min": 71, "max": 100, "rotulo": "Tracos marcantes", "mensagem": "Padrao forte - vale conversar com um profissional."},
]

CLINICAL_MOTOR = {
    "infancia": [
        {"id": "inf1", "texto": "Antes dos 12 anos, eu cometia erros por falta de atencao em tarefas escolares ou recados."},
        {"id": "inf2", "texto": "Antes dos 12 anos, eu tinha dificuldade de manter foco em aula, leitura ou brincadeiras longas."},
        {"id": "inf3", "texto": "Antes dos 12 anos, adultos diziam que eu parecia nao ouvir quando falavam comigo."},
        {"id": "inf4", "texto": "Antes dos 12 anos, eu perdia materiais, casacos, brinquedos ou itens escolares com frequencia."},
        {"id": "inf5", "texto": "Antes dos 12 anos, eu evitava licao ou atividades que exigiam esforco mental sustentado."},
        {"id": "inf6", "texto": "Antes dos 12 anos, eu era visto(a) como muito agitado(a) ou ligado(a) na tomada."},
        {"id": "inf7", "texto": "Antes dos 12 anos, eu saia do lugar, corria ou me mexia demais em situacoes inapropriadas."},
        {"id": "inf8", "texto": "Antes dos 12 anos, eu respondia antes da pergunta terminar ou tinha dificuldade de esperar a vez."},
        {"id": "inf9", "texto": "Antes dos 12 anos, eu me distraia com qualquer ruido, movimento ou detalhe ao redor."},
    ],
    "sct": [
        {"id": "sct1", "texto": "Eu me perco em devaneios ou sonho acordado durante o dia."},
        {"id": "sct2", "texto": "Eu sinto minha mente confusa, nublada ou em nevoa mental."},
        {"id": "sct3", "texto": "Eu me sinto lento(a) para reagir ou processar informacoes inesperadas."},
        {"id": "sct4", "texto": "Eu me sinto passivamente desatento(a), sem agitacao motora evidente."},
        {"id": "sct5", "texto": "Eu pareco fora do ar ou olhando para o vazio sem perceber."},
        {"id": "sct6", "texto": "Eu demoro para organizar pensamentos e transformar isso em fala."},
        {"id": "sct7", "texto": "Eu sinto exaustao mental com pouco esforco cognitivo."},
        {"id": "sct8", "texto": "Eu tenho dificuldade de me manter alerta em contextos pouco estimulantes."},
        {"id": "sct9", "texto": "Eu sinto que o ritmo do mundo fica rapido demais para eu acompanhar."},
    ],
    "consistencia": [
        {"id": "cons1", "texto": "Eu nunca consegui manter atencao nem por alguns segundos, mesmo em algo prazeroso."},
        {"id": "cons2", "texto": "Meus sintomas sao tao extremos que nenhum profissional conseguiria me compreender."},
        {"id": "cons3", "texto": "E literalmente impossivel para mim ficar parado(a) por um segundo, ate dormindo."},
    ],
    "prejuizo": [
        {"id": "work", "titulo": "Trabalho ou estudo", "descricao": "Prazos, desempenho, estabilidade ou crescimento prejudicados."},
        {"id": "home", "titulo": "Vida domestica", "descricao": "Rotina, organizacao e responsabilidades da casa afetadas."},
        {"id": "relationships", "titulo": "Relacionamentos", "descricao": "Conflitos, afastamentos ou desgaste afetivo recorrente."},
        {"id": "social", "titulo": "Interacao social", "descricao": "Impulsividade conversacional, esquecimentos ou exaustao social relevante."},
        {"id": "self", "titulo": "Autoimagem / autoestima", "descricao": "Sensacao cronica de subutilizacao, culpa ou frustracao funcional."},
    ],
    "cautelas": [
        {"id": "depressao", "titulo": "Depressao maior ou humor muito rebaixado", "descricao": "Pode mimetizar concentracao ruim, lentificacao e procrastinacao."},
        {"id": "ansiedade", "titulo": "Ansiedade dominante", "descricao": "Pode elevar distracao, hiperalerta e sobrecarga sem ser TDAH primario."},
        {"id": "tpl", "titulo": "Instabilidade interpessoal / hipotese de TPL", "descricao": "Impulsividade e desregulacao podem gerar falso positivo."},
        {"id": "substancias", "titulo": "Uso ativo de alcool ou outras substancias", "descricao": "Compromete especificidade do rastreio e exige cautela extra."},
        {"id": "inicio_tardio", "titulo": "Sintomas apareceram so apos os 18 anos", "descricao": "Favorece investigacao de etiologia afetiva, clinica ou exogena."},
    ],
}

QUESTIONS = [
    {"id": 1, "etapa": 1, "dominio": "desatencao", "texto": "Cometo erros por falta de atencao em tarefas que exigem cuidado com detalhes."},
    {"id": 2, "etapa": 1, "dominio": "desatencao", "texto": "Tenho dificuldade de manter o foco em leituras, reunioes ou tarefas longas."},
    {"id": 3, "etapa": 1, "dominio": "desatencao", "texto": "Perco o fio da meada quando as pessoas falam comigo, mesmo sem distracao aparente."},
    {"id": 4, "etapa": 1, "dominio": "desatencao", "texto": "Deixo tarefas pela metade e comeco outras antes de terminar."},
    {"id": 5, "etapa": 1, "dominio": "desatencao", "texto": "Tenho dificuldade de me organizar (prazos, materiais, sequencia de passos)."},
    {"id": 6, "etapa": 1, "dominio": "desatencao", "texto": "Evito ou adio tarefas que exigem esforco mental sustentado."},
    {"id": 7, "etapa": 1, "dominio": "desatencao", "texto": "Perco ou nao encontro objetos importantes (chaves, celular, documentos)."},
    {"id": 8, "etapa": 1, "dominio": "desatencao", "texto": "Me distraio facilmente com estimulos externos ou com meus proprios pensamentos."},
    {"id": 9, "etapa": 1, "dominio": "desatencao", "texto": "Esqueco compromissos, pagamentos ou responsabilidades do dia a dia."},
    {"id": 10, "etapa": 1, "dominio": "desatencao", "texto": "Preciso reler ou refazer coisas porque 'passei batido' na primeira vez."},
    {"id": 11, "etapa": 2, "dominio": "hiperatividade", "texto": "Sinto uma inquietacao interna, como se tivesse um 'motor ligado' por dentro."},
    {"id": 12, "etapa": 2, "dominio": "hiperatividade", "texto": "Tenho dificuldade de ficar parado(a) por muito tempo (mexo pes, maos, me remexo)."},
    {"id": 13, "etapa": 2, "dominio": "hiperatividade", "texto": "Preciso me levantar em situacoes em que se espera que eu fique sentado(a)."},
    {"id": 14, "etapa": 2, "dominio": "hiperatividade", "texto": "Me sinto desconfortavel em atividades lentas ou de lazer tranquilo."},
    {"id": 15, "etapa": 2, "dominio": "hiperatividade", "texto": "Falo mais do que a maioria das pessoas em conversas ou reunioes."},
    {"id": 16, "etapa": 2, "dominio": "hiperatividade", "texto": "Tenho dificuldade de relaxar sem estar fazendo algo."},
    {"id": 17, "etapa": 2, "dominio": "hiperatividade", "texto": "Meus pensamentos parecem acelerados ou 'pulando' de um assunto para outro."},
    {"id": 18, "etapa": 2, "dominio": "hiperatividade", "texto": "Sinto necessidade constante de estimulo ou novidade."},
    {"id": 19, "etapa": 2, "dominio": "hiperatividade", "texto": "Fico impaciente quando as coisas andam devagar."},
    {"id": 20, "etapa": 2, "dominio": "hiperatividade", "texto": "Costumo fazer varias coisas ao mesmo tempo porque uma so nao me basta."},
    {"id": 21, "etapa": 3, "dominio": "impulsividade", "texto": "Respondo antes de a pessoa terminar a pergunta ou interrompo os outros."},
    {"id": 22, "etapa": 3, "dominio": "impulsividade", "texto": "Tomo decisoes por impulso e depois me arrependo."},
    {"id": 23, "etapa": 3, "dominio": "impulsividade", "texto": "Tenho dificuldade de esperar minha vez (filas, conversas, transito)."},
    {"id": 24, "etapa": 3, "dominio": "impulsividade", "texto": "Faco compras ou gastos por impulso."},
    {"id": 25, "etapa": 3, "dominio": "impulsividade", "texto": "Falo coisas sem pensar nas consequencias."},
    {"id": 26, "etapa": 3, "dominio": "impulsividade", "texto": "Ajo primeiro e penso depois em situacoes do cotidiano."},
    {"id": 27, "etapa": 3, "dominio": "impulsividade", "texto": "Tenho dificuldade de resistir a tentacoes imediatas (comida, celular, etc.)."},
    {"id": 28, "etapa": 3, "dominio": "impulsividade", "texto": "Mudo de planos de repente sem avaliar bem."},
    {"id": 29, "etapa": 3, "dominio": "impulsividade", "texto": "Me envolvo em situacoes arriscadas sem medir as consequencias."},
    {"id": 30, "etapa": 3, "dominio": "impulsividade", "texto": "Me intrometo ou 'atropelo' o que os outros estao fazendo."},
    {"id": 31, "etapa": 4, "dominio": "func_executiva", "texto": "Tenho dificuldade de estimar quanto tempo uma tarefa vai levar."},
    {"id": 32, "etapa": 4, "dominio": "func_executiva", "texto": "Comeco o dia sem conseguir priorizar o que e mais importante."},
    {"id": 33, "etapa": 4, "dominio": "func_executiva", "texto": "Procrastino tarefas importantes ate o ultimo momento (ou perco o prazo)."},
    {"id": 34, "etapa": 4, "dominio": "func_executiva", "texto": "Tenho dificuldade de manter uma rotina ou habitos de forma consistente."},
    {"id": 35, "etapa": 4, "dominio": "func_executiva", "texto": "Me sinto sobrecarregado(a) quando preciso planejar algo com muitas etapas."},
    {"id": 36, "etapa": 4, "dominio": "desreg_emocional", "texto": "Minhas emocoes mudam rapido e com intensidade."},
    {"id": 37, "etapa": 4, "dominio": "desreg_emocional", "texto": "Fico irritado(a) ou frustrado(a) com facilidade por coisas pequenas."},
    {"id": 38, "etapa": 4, "dominio": "desreg_emocional", "texto": "Tenho dificuldade de me acalmar depois de me chatear."},
    {"id": 39, "etapa": 4, "dominio": "desreg_emocional", "texto": "Sinto criticas ou rejeicoes de forma muito intensa."},
    {"id": 40, "etapa": 4, "dominio": "desreg_emocional", "texto": "Minha motivacao depende muito do meu humor no momento."},
    {"id": 41, "etapa": 5, "dominio": "com_social", "texto": "Tenho dificuldade de entender o que as pessoas 'querem dizer nas entrelinhas'."},
    {"id": 42, "etapa": 5, "dominio": "com_social", "texto": "Interpreto expressoes, ironias ou sarcasmo de forma literal."},
    {"id": 43, "etapa": 5, "dominio": "com_social", "texto": "Nao sei bem quando e minha vez de falar numa conversa."},
    {"id": 44, "etapa": 5, "dominio": "com_social", "texto": "Tenho dificuldade de manter contato visual de forma confortavel."},
    {"id": 45, "etapa": 5, "dominio": "com_social", "texto": "Acho dificil 'puxar assunto' ou manter conversas informais (small talk)."},
    {"id": 46, "etapa": 5, "dominio": "recip_social", "texto": "Prefiro fortemente estar sozinho(a) a estar em grupos sociais."},
    {"id": 47, "etapa": 5, "dominio": "recip_social", "texto": "Tenho dificuldade de perceber quando alguem esta entediado ou incomodado comigo."},
    {"id": 48, "etapa": 5, "dominio": "recip_social", "texto": "Sinto que nao entendo regras sociais que parecem obvias para os outros."},
    {"id": 49, "etapa": 5, "dominio": "recip_social", "texto": "Fico exausto(a) depois de interacoes sociais, mesmo que curtas."},
    {"id": 50, "etapa": 5, "dominio": "recip_social", "texto": "Tenho poucos amigos proximos e acho dificil formar vinculos."},
    {"id": 51, "etapa": 6, "dominio": "interesses", "texto": "Tenho interesses muito intensos e especificos que ocupam grande parte do meu tempo."},
    {"id": 52, "etapa": 6, "dominio": "interesses", "texto": "Sigo rotinas ou rituais e me incomodo quando sao quebrados."},
    {"id": 53, "etapa": 6, "dominio": "interesses", "texto": "Faco movimentos repetitivos para me acalmar ou me concentrar (balancar, mexer nas maos, etc.)."},
    {"id": 54, "etapa": 6, "dominio": "interesses", "texto": "Me incomoda muito quando planos ou ambientes mudam de forma inesperada."},
    {"id": 55, "etapa": 6, "dominio": "sensorial", "texto": "Sou muito sensivel a sons, luzes, cheiros, texturas ou etiquetas de roupa."},
    {"id": 56, "etapa": 6, "dominio": "sensorial", "texto": "Ambientes barulhentos, lotados ou muito iluminados me sobrecarregam rapidamente."},
    {"id": 57, "etapa": 6, "dominio": "sensorial", "texto": "Busco ou evito ativamente certas sensacoes (pressao, movimento, texturas)."},
    {"id": 58, "etapa": 6, "dominio": "camuflagem", "texto": "Observo e imito o comportamento social dos outros para 'me encaixar'."},
    {"id": 59, "etapa": 6, "dominio": "camuflagem", "texto": "Ensaio ou preparo conversas na cabeca antes de te-las."},
    {"id": 60, "etapa": 6, "dominio": "camuflagem", "texto": "Fico exausto(a) de 'fingir normalidade' ou monitorar como estou agindo em publico."},
]

QUESTIONS_BY_STAGE = [
    [question for question in QUESTIONS if question["etapa"] == stage_index + 1]
    for stage_index, _stage in enumerate(STAGES)
]

TDAH_DOMAINS = [key for key, value in DOMAIN_META.items() if value["grupo"] == "TDAH"]
AUTISM_DOMAINS = [key for key, value in DOMAIN_META.items() if value["grupo"] == "Autismo"]

ASRS_PROXY_IDS = [4, 5, 9, 6, 12, 11]
ADULT_INATTENTION_PROXY_IDS = [1, 2, 3, 5, 6, 7, 8, 9, 10]
ADULT_HYPERIMP_PROXY_IDS = [11, 12, 13, 15, 16, 17, 21, 23, 25]
BAARS_PROXY_IDS = list(range(1, 28))

TOTAL_QUESTIONS = len(QUESTIONS)
