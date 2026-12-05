# -*- coding: utf-8 -*-
# CAPÍTULO VII — INFRAÇÕES, SANÇÕES E PROCESSO DISCIPLINAR
opener("VII", "Capítulo VII", "Infrações, sanções<br/>e processo",
       ["O art. 34 do Estatuto lista 30 infrações, e os artigos seguintes dizem qual sanção cabe a cada uma: censura, suspensão, "
        "exclusão e multa. Depois, o processo disciplinar diz quem julga, como e em quanto tempo.",
        "A FGV dá uma conduta e pergunta a sanção. O segredo é saber os blocos de incisos, e não decorar os 30 um por um. Cobra "
        "também a suspensão preventiva, a prescrição, a reabilitação e as regras do processo."],
       [("As sanções e os blocos de incisos", "c7-sanc"), ("As infrações que mais caem", "c7-inf"),
        ("Atenuantes, multa e reabilitação", "c7-aten"), ("Prescrição", "c7-presc"), ("O processo disciplinar", "c7-proc"),
        ("A suspensão preventiva", "c7-prev"), ("Recursos", "c7-rec"), ("Flashcards do capítulo", "fc7")],
       "gavel2", "Cap. VII · Disciplina", "cap7")

# ---------------------------------------------------------------------
H1("As sanções e os blocos de incisos", "c7-sanc", kicker="Capítulo VII · EAOAB, arts. 35 a 39")
H2("Quatro sanções", "c7-sanc-a", "altissima")
P("As sanções disciplinares são: <b>censura</b>, <b>suspensão</b>, <b>exclusão</b> e <b>multa</b> (art. 35). Elas constam dos assentamentos do "
  "inscrito depois do trânsito em julgado, mas a <b>censura não pode ser objeto de publicidade</b> (parágrafo único).")
ill("Qual sanção para qual inciso do art. 34", 150, flow_fn([
    ("Censura", "incisos I a XVI e XXIX; violação do CED", False),
    ("Suspensão", "incisos XVII a XXV e XXX; reincidência", False),
    ("Exclusão", "incisos XXVI a XXVIII; três suspensões", True)]))
table([["Sanção", "Quando se aplica", "Detalhes"],
       ["<b>Censura</b> (art. 36)", "Incisos <b>I a XVI</b> e <b>XXIX</b> do art. 34; violação do <b>Código de Ética</b>; violação do Estatuto sem sanção mais grave",
        "Pode ser convertida em <b>advertência</b>, em ofício reservado, sem registro nos assentamentos, se houver atenuante"],
       ["<b>Suspensão</b> (art. 37)", "Incisos <b>XVII a XXV</b> e <b>XXX</b>; <b>reincidência</b> em infração disciplinar",
        "De <b>30 dias a 12 meses</b>, em todo o território nacional"],
       ["<b>Exclusão</b> (art. 38)", "<b>Três suspensões</b>; incisos <b>XXVI a XXVIII</b>",
        "Exige <b>2/3 dos membros</b> do Conselho Seccional"],
       ["<b>Multa</b> (art. 39)", "Cumulada com censura ou suspensão, havendo <b>agravantes</b>",
        "De <b>1 a 10 anuidades</b>; nunca aplicada sozinha"]],
      [0.2, 0.45, 0.35])
callout("mem", [
    "Macete dos blocos do art. 34:",
    "- <b>I a XVI</b>: falhas de <b>conduta profissional</b> (captar causa, violar sigilo, abandonar a causa) → <b>censura</b>.",
    "- <b>XVII a XXV</b>: falhas com <b>dinheiro e lealdade</b> (locupletar-se, não prestar contas, reter autos, não pagar a OAB, inépcia) → <b>suspensão</b>.",
    "- <b>XXVI a XXVIII</b>: falhas de <b>caráter</b> (falsa prova para a inscrição, inidoneidade, crime infamante) → <b>exclusão</b>.",
    "- As \"sobras\": <b>XXIX</b> (estagiário) → censura; <b>XXX</b> (assédio e discriminação) → suspensão."])
callout("pal", ["- <b>Censura</b>: a mais leve; pode virar <b>advertência</b> em ofício reservado, se houver atenuante.",
    "- <b>Suspensão</b>: afastamento de <b>30 dias a 12 meses</b>.",
    "- <b>Exclusão</b>: o advogado perde a inscrição; exige o voto de <b>2/3</b> do Conselho Seccional.",
    "- <b>Multa</b>: de 1 a 10 anuidades, sempre <b>junto</b> com censura ou suspensão, quando há agravantes.",
    "Exemplo: o advogado que capta clientes leva censura; o que retém dinheiro do cliente leva suspensão."])
H2("Suspensões que não têm prazo fixo", "c7-sanc-b", "altissima")
B("Nos incisos <b>XXI</b> (não prestar contas) e <b>XXIII</b> (não pagar a OAB), a suspensão <b>perdura até a satisfação integral da dívida</b>, "
  "com correção monetária (art. 37, § 2º).")
B("No inciso <b>XXIV</b> (erros reiterados que evidenciem <b>inépcia</b> profissional), a suspensão perdura <b>até que o advogado preste novas "
  "provas de habilitação</b> (art. 37, § 3º).")
callout("stf", [
    "<b>RE 647.885, Tema 732 (2020): suspensão por anuidade não paga.</b> Um advogado foi suspenso por não pagar as anuidades da OAB "
    "(art. 34, XXIII, e art. 37, § 2º).",
    "O STF decidiu que é <b>inconstitucional</b> a suspensão do exercício profissional por <b>inadimplência</b> de anuidades, aplicada por "
    "conselho de fiscalização profissional: é uma sanção política, que usa a proibição de trabalhar como meio de cobrança. A OAB deve "
    "cobrar a dívida pelos meios próprios, como a execução."])
callout("fgv", ["Cuidado com a pergunta \"<b>segundo o Estatuto</b>\": o texto do art. 34, XXIII, continua lá e prevê suspensão. Se a "
                "pergunta for sobre a <b>jurisprudência do STF</b>, a suspensão por anuidade é inconstitucional."])
conceito("<b>Censura</b> para os incisos I a XVI e XXIX; <b>suspensão</b>, de 30 dias a 12 meses, para XVII a XXV e XXX; <b>exclusão</b>, "
         "com 2/3 do Conselho, para XXVI a XXVIII ou após três suspensões. A <b>multa</b> só vem junto, de 1 a 10 anuidades.")

# ---------------------------------------------------------------------
callout("pal", ["Algumas suspensões duram <b>enquanto o problema persistir</b>: até o advogado <b>pagar</b> o que deve à OAB ou <b>prestar contas</b> ao cliente, ou até provar nova <b>habilitação</b>, em caso de erros reiterados que mostram inépcia. Exemplo: o advogado que não presta contas ao cliente fica suspenso até prestá-las."])
H1("As infrações que mais caem", "c7-inf", kicker="Capítulo VII · EAOAB, art. 34")
H2("Censura", "c7-inf-a", "alta")
table([["Inciso", "Conduta"],
       ["I", "Exercer a profissão quando <b>impedido</b>, ou facilitar o exercício a não inscritos, proibidos ou impedidos"],
       ["II", "Manter sociedade profissional fora das normas do Estatuto"],
       ["III e IV", "Valer-se de <b>agenciador</b> de causas; <b>angariar ou captar</b> causas"],
       ["V", "Assinar escrito que <b>não fez</b> nem ajudou a fazer"],
       ["VI", "Advogar contra <b>literal disposição de lei</b> (presume-se boa-fé se fundado em inconstitucionalidade, injustiça da lei ou julgado anterior)"],
       ["VII", "Violar, sem justa causa, o <b>sigilo profissional</b>"],
       ["VIII", "Fazer acordo com a <b>parte adversa</b> sem autorização do cliente ou ciência do advogado contrário"],
       ["IX", "Prejudicar, por <b>culpa grave</b>, interesse confiado ao seu patrocínio"],
       ["XI", "<b>Abandonar a causa</b> sem justo motivo ou antes de 10 dias da comunicação da renúncia"],
       ["XII", "Recusar-se, sem justo motivo, à assistência jurídica quando <b>nomeado</b> por impossibilidade da Defensoria"],
       ["XIII", "Publicar na imprensa, desnecessária e habitualmente, alegações forenses ou relativas a causas pendentes"],
       ["XIV", "<b>Deturpar</b> lei, doutrina, julgado, depoimento ou documento para confundir o adversário ou iludir o juiz"],
       ["XV", "Imputar a terceiro, em nome do cliente e <b>sem autorização escrita</b>, fato definido como crime"],
       ["XVI", "Descumprir, no prazo, determinação da OAB, depois de notificado"]],
      [0.14, 0.86])
callout("pal", ["As infrações punidas com <b>censura</b> são as menos graves: <b>captar</b> clientes, usar <b>agenciador</b>, violar o <b>sigilo</b> sem justa causa, assinar petição que não fez nem colaborou (\"advocacia de fachada\"), publicidade irregular. Exemplo: o advogado assina, por favor, a petição escrita pelo amigo bacharel não inscrito."])
H2("Suspensão", "c7-inf-b", "alta")
table([["Inciso", "Conduta"],
       ["XVII", "Prestar concurso a clientes ou terceiros para ato <b>contrário à lei</b> ou destinado a fraudá-la"],
       ["XVIII", "Solicitar ou receber do cliente importância para <b>aplicação ilícita</b> ou desonesta"],
       ["XIX", "Receber valores da <b>parte contrária</b> ou de terceiro, ligados ao mandato, sem autorização expressa do cliente"],
       ["XX", "<b>Locupletar-se</b>, por qualquer forma, à custa do cliente ou da parte adversa"],
       ["XXI", "Recusar-se, injustificadamente, a <b>prestar contas</b> ao cliente"],
       ["XXII", "<b>Reter</b> abusivamente ou extraviar autos"],
       ["XXIII", "Deixar de <b>pagar as contribuições</b> à OAB, depois de notificado (ver Tema 732)"],
       ["XXIV", "Incidir em erros reiterados que evidenciem <b>inépcia</b> profissional"],
       ["XXV", "Manter <b>conduta incompatível</b> com a advocacia: jogo de azar reiterado, incontinência pública e escandalosa, embriaguez ou toxicomania habituais"],
       ["XXX", "Praticar <b>assédio moral, assédio sexual ou discriminação</b> (Lei 14.612/2023)"]],
      [0.14, 0.86])
callout("pal", ["Levam à <b>suspensão</b>, entre outras: <b>reter ou extraviar autos</b>; <b>locupletar-se</b> (enriquecer) às custas do cliente; <b>recusar-se a prestar contas</b>; deixar de pagar as contribuições à OAB; agir com <b>inépcia</b> profissional reiterada. Exemplo: o advogado recebe o dinheiro do acordo e não repassa ao cliente."])
H2("Exclusão", "c7-inf-c", "alta")
table([["Inciso", "Conduta"],
       ["XXVI", "Fazer <b>falsa prova</b> de qualquer dos requisitos para a inscrição"],
       ["XXVII", "Tornar-se <b>moralmente inidôneo</b> para a advocacia"],
       ["XXVIII", "Praticar <b>crime infamante</b>"]],
      [0.14, 0.86])
callout("caso", ["<b>Caso fictício.</b> O advogado Edgar recebe R$ 50 mil da empresa condenada em nome do cliente e não repassa nem presta "
                 "contas. Ele incide nos incisos XX e XXI: <b>suspensão</b>, que dura <b>até pagar tudo</b> com correção. Se ele tivesse "
                 "falsificado o diploma para se inscrever, seria <b>exclusão</b> (XXVI)."])
callout("upd", ["<b>Lei 14.612/2023: o assédio como infração.</b> O inciso XXX tornou infração praticar assédio moral, assédio sexual ou "
                "discriminação, com sanção de <b>suspensão</b>. A lei definiu as três condutas no próprio Estatuto."])
conceito("Conduta profissional falha leva à <b>censura</b>; mexer no dinheiro do cliente, fraudar ou ser inepto leva à <b>suspensão</b>; "
         "falta de caráter (falsa prova, inidoneidade, crime infamante) leva à <b>exclusão</b>.")

# ---------------------------------------------------------------------
callout("pal", ["Levam à <b>exclusão</b>: fazer <b>falsa prova</b> dos requisitos de inscrição; tornar-se <b>moralmente inidôneo</b>; praticar <b>crime infamante</b>; e receber a <b>terceira suspensão</b>. Exemplo: descobre-se que o advogado se inscreveu com um diploma falso."])
H1("Atenuantes, multa e reabilitação", "c7-aten", kicker="Capítulo VII · EAOAB, arts. 39 a 42")
H2("As atenuantes", "c7-aten-a", "media")
N(["Falta cometida na <b>defesa de prerrogativa</b> profissional.",
   "<b>Ausência de punição</b> disciplinar anterior.",
   "Exercício assíduo e proficiente de <b>mandato ou cargo na OAB</b>.",
   "Prestação de <b>relevantes serviços</b> à advocacia ou à causa pública."])
B("Os antecedentes, as atenuantes, o grau de culpa, as circunstâncias e as consequências definem se cabe <b>multa cumulada</b>, o <b>tempo de "
  "suspensão</b> e o <b>valor da multa</b> (art. 40, parágrafo único).")
H2("A reabilitação", "c7-aten-b", "alta")
P("Quem sofreu <b>qualquer</b> sanção disciplinar pode requerer a reabilitação <b>1 ano após o seu cumprimento</b>, com provas efetivas de "
  "bom comportamento (art. 41). Se a sanção resultou de <b>crime</b>, depende também da <b>reabilitação criminal</b>.")
B("Fica impedido de exercer <b>mandato</b> na OAB quem sofreu <b>suspensão ou exclusão</b> (art. 42).")
callout("fgv", ["A FGV troca o marco: o prazo de 1 ano conta do <b>cumprimento</b> da sanção, e não da decisão nem do trânsito em julgado."])
conceito("Atenuantes reduzem a pena e podem converter a censura em <b>advertência reservada</b>. A reabilitação é pedida <b>1 ano após "
         "cumprir</b> a sanção, com a reabilitação criminal se houve crime.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Reabilitação</b> é \"limpar a ficha\" disciplinar: pode ser pedida <b>1 ano</b> depois de cumprida a sanção, com provas de <b>bom comportamento</b>. Se a falta também foi crime, depende da reabilitação <b>criminal</b>. Exemplo: o advogado suspenso em 2024 cumpriu a pena em 2025; em 2026 pode pedir a reabilitação."])
H1("Prescrição", "c7-presc", kicker="Capítulo VII · EAOAB, art. 43")
H2("5 anos e 3 anos", "c7-presc-a", "altissima")
table([["Regra", "Prazo", "Marco"],
       ["<b>Prescrição da pretensão punitiva</b>", "<b>5 anos</b>", "Da <b>constatação oficial do fato</b> (não da data do fato)"],
       ["<b>Prescrição intercorrente</b>", "<b>3 anos</b>", "Processo <b>paralisado</b>, pendente de despacho ou julgamento; arquivado de ofício ou a pedido"]],
      [0.34, 0.16, 0.5])
B("A prescrição <b>interrompe-se</b>: 1) pela <b>instauração</b> do processo disciplinar ou pela <b>notificação válida</b> feita diretamente ao "
  "representado; 2) pela <b>decisão condenatória recorrível</b> de qualquer órgão julgador da OAB (art. 43, § 2º).")
callout("caso", ["<b>Caso fictício.</b> O advogado Fábio reteve autos em 2018, mas a OAB só tomou conhecimento oficial em 2022. O prazo de 5 "
                 "anos conta de <b>2022</b>. Se o processo, já instaurado, ficar parado por mais de 3 anos esperando julgamento, ocorre a "
                 "prescrição <b>intercorrente</b>."])
conceito("A punição prescreve em <b>5 anos</b> da <b>constatação oficial</b> do fato; o processo parado por mais de <b>3 anos</b> "
         "prescreve também. A instauração, a notificação e a condenação recorrível interrompem o prazo.")

# ---------------------------------------------------------------------
callout("pal", ["A punição prescreve em <b>5 anos</b>, contados da <b>constatação oficial</b> do fato pela OAB. E há a <b>prescrição intercorrente</b>: o processo parado por mais de <b>3 anos</b>, esperando despacho ou julgamento, é arquivado. Exemplo: a OAB soube da falta em 2020 e não instaurou o processo até 2025: prescreveu."])
H1("O processo disciplinar", "c7-proc", kicker="Capítulo VII · EAOAB, arts. 68 a 74; CED, arts. 55 a 69")
H2("Quem julga", "c7-proc-a", "altissima")
P("O poder de punir compete <b>exclusivamente</b> ao <b>Conselho Seccional em cuja base territorial tenha ocorrido a infração</b>, salvo se "
  "a falta for cometida perante o <b>Conselho Federal</b> (art. 70).")
B("Cabe ao <b>Tribunal de Ética e Disciplina (TED)</b> do Conselho Seccional competente <b>julgar</b>; a instrução é feita pelas Subseções ou "
  "por relatores do próprio Conselho (art. 70, § 1º).")
B("A decisão condenatória irrecorrível é comunicada à Seccional da <b>inscrição principal</b>, para constar dos assentamentos (§ 2º).")
callout("caso", ["<b>Caso fictício.</b> A advogada Gabi, inscrita em Pernambuco, comete uma infração numa audiência em São Paulo, onde tem "
                 "inscrição suplementar. Quem a julga é o <b>TED de São Paulo</b>, local da infração. A condenação é depois comunicada a "
                 "Pernambuco."])
callout("pal", ["O <b>TED</b> (Tribunal de Ética e Disciplina) julga as infrações. É competente o Conselho Seccional do <b>lugar onde a infração ocorreu</b>, e não o da inscrição do advogado. Exemplo: o advogado inscrito em Goiás comete uma falta num processo em Brasília; quem julga é o TED da OAB-DF."])
H2("Como começa e como tramita", "c7-proc-b", "altissima")
B("O processo instaura-se <b>de ofício</b> ou mediante <b>representação</b> de qualquer autoridade ou pessoa interessada (art. 72).")
B("A <b>denúncia anônima não</b> é considerada fonte de notícia de infração disciplinar (CED, art. 55, § 2º). A representação pode ser "
  "escrita ou verbal, e neste caso é reduzida a termo (CED, art. 56).")
B("O processo tramita em <b>sigilo</b> até o seu término. Só têm acesso as <b>partes</b>, seus <b>defensores</b> e a <b>autoridade judiciária</b> "
  "competente (art. 72, § 2º).")
B("O representado tem <b>amplo direito de defesa</b>: defesa prévia, razões finais e <b>defesa oral</b> perante o TED (art. 73, § 1º).")
B("Se o representado <b>não for encontrado</b> ou for <b>revel</b>, recebe <b>defensor dativo</b> (art. 73, § 4º).")
B("Cabe <b>revisão</b> do processo disciplinar por <b>erro de julgamento</b> ou condenação baseada em <b>falsa prova</b> (art. 73, § 5º).")
B("A jurisdição disciplinar <b>não exclui a comum</b>: se o fato for crime ou contravenção, é comunicado às autoridades (art. 71).")
B("Aplicam-se subsidiariamente ao processo disciplinar as regras do <b>processo penal</b> comum (art. 68).")
ill("O caminho do processo disciplinar", 128, steps([
    ("Representação", "ou de ofício"),
    ("Relator", "instrução e parecer preliminar"),
    ("Defesa", "prévia, razões finais e sustentação oral"),
    ("TED julga", "Tribunal de Ética da Seccional do fato"),
    ("Recurso", "Seccional e Federal")]))
H2("Os prazos: 15 dias", "c7-proc-c", "altissima")
P("Todos os prazos para manifestação de advogados, estagiários e terceiros nos processos da OAB são de <b>15 dias</b>, inclusive para os "
  "<b>recursos</b> (art. 69).")
B("Na notificação pessoal ou por ofício reservado, o prazo começa no primeiro dia útil seguinte ao da notificação do recebimento. Na "
  "publicação na imprensa oficial, no primeiro dia útil seguinte à publicação.")
conceito("Julga o <b>TED da Seccional onde a infração ocorreu</b>. O processo começa de ofício ou por representação (nunca anônima), corre em "
         "<b>sigilo</b>, com ampla defesa, e todos os prazos são de <b>15 dias</b>.")

# ---------------------------------------------------------------------
callout("pal", ["O processo começa <b>de ofício</b> ou por <b>representação</b> de qualquer pessoa interessada ou autoridade, mas <b>nunca anônima</b>. Corre em <b>sigilo</b> até o fim, e todos os prazos são de <b>15 dias</b>. Exemplo: o cliente prejudicado escreve à OAB, identificando-se, contando que o advogado sumiu com seu dinheiro."])
H1("A suspensão preventiva", "c7-prev", kicker="Capítulo VII · EAOAB, art. 70, § 3º")
H2("Afastar antes de julgar", "c7-prev-a", "altissima")
P("O TED do Conselho onde o acusado tenha <b>inscrição principal</b> pode suspendê-lo <b>preventivamente</b>, em caso de <b>repercussão "
  "prejudicial à dignidade da advocacia</b>, depois de <b>ouvi-lo em sessão especial</b>, para a qual deve ser notificado, salvo se não "
  "atender à notificação. Nesse caso, o processo deve ser concluído em, no máximo, <b>90 dias</b>.")
callout("fgv", [
    "Os quatro pontos que a FGV troca:",
    "- Quem decide é o TED da <b>inscrição principal</b>, e não o do local da infração.",
    "- O motivo é a <b>repercussão prejudicial à dignidade</b> da advocacia.",
    "- O advogado deve ser <b>ouvido antes</b>, em sessão especial.",
    "- O processo deve terminar em <b>90 dias</b>."])
callout("caso", ["<b>Caso fictício.</b> Um vídeo do advogado Heitor, inscrito no Paraná, combinando a compra de uma sentença em Santa Catarina, "
                 "viraliza. O TED do <b>Paraná</b> (inscrição principal) notifica Heitor, ouve-o em sessão especial e o suspende "
                 "preventivamente. O processo principal, julgado em Santa Catarina, deve acabar em <b>90 dias</b>."])
conceito("A suspensão preventiva é decidida pelo TED da <b>inscrição principal</b>, diante de <b>repercussão prejudicial</b> à dignidade "
         "da advocacia, com o advogado <b>ouvido antes</b>, e obriga a concluir o processo em <b>90 dias</b>.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Suspensão preventiva</b> é afastar o advogado <b>antes</b> do julgamento, quando o fato causa <b>repercussão prejudicial</b> à dignidade da advocacia. É decidida pelo TED da Seccional da <b>inscrição principal</b>, depois de ouvir o advogado em <b>sessão especial</b>, e o processo deve terminar em <b>90 dias</b>. Exemplo: o advogado aparece na TV recebendo propina para corromper um juiz."])
H1("Recursos", "c7-rec", kicker="Capítulo VII · EAOAB, arts. 75 a 77")
H2("Para quem se recorre", "c7-rec-a", "alta")
table([["Recurso", "Contra o quê"],
       ["<b>Ao Conselho Seccional</b> (art. 76)", "Decisões do seu <b>Presidente</b>, do <b>TED</b>, da diretoria da <b>Subseção</b> ou da <b>Caixa de Assistência</b>"],
       ["<b>Ao Conselho Federal</b> (art. 75)", "Decisões definitivas do Conselho Seccional <b>não unânimes</b>, ou unânimes que contrariem o Estatuto, decisão do "
        "Conselho Federal ou de outra Seccional, o RG, o CED ou os Provimentos"]],
      [0.3, 0.7])
B("Além dos interessados, o <b>Presidente do Conselho Seccional</b> pode recorrer ao Conselho Federal (art. 75, parágrafo único).")
H2("O efeito suspensivo", "c7-rec-b", "altissima")
P("Todos os recursos têm <b>efeito suspensivo</b>, <b>exceto</b> quando tratarem de (art. 77):")
N(["<b>Eleições</b>.",
   "<b>Suspensão preventiva</b> decidida pelo TED.",
   "<b>Cancelamento da inscrição obtida com falsa prova</b>."])
callout("mem", ["Macete das exceções: \"<b>E-S-C</b>\": <b>E</b>leições, <b>S</b>uspensão preventiva, <b>C</b>ancelamento por falsa prova. "
                "Em todo o resto, o recurso suspende a decisão."])
conceito("Recorre-se ao <b>Conselho Seccional</b> das decisões do TED e da Subseção, e ao <b>Conselho Federal</b> das decisões não unânimes da "
         "Seccional. Todo recurso suspende a decisão, salvo <b>eleições, suspensão preventiva e cancelamento por falsa prova</b>.")

callout("pal", ["Os recursos têm, em regra, <b>efeito suspensivo</b>: a punição espera o julgamento do recurso. <b>Não</b> têm esse efeito os recursos sobre <b>eleições</b>, <b>suspensão preventiva</b> e <b>cancelamento da inscrição</b> obtido com falsa prova. Exemplo: o advogado suspenso preventivamente recorre, mas continua afastado enquanto o recurso não é julgado."])
flashcards("fc7", [
    ("Que sanção cabe para os incisos I a XVI do art. 34?",
     "<b>Censura</b> (art. 36), assim como o XXIX e a violação do CED."),
    ("Qual o prazo da suspensão?",
     "De <b>30 dias a 12 meses</b>, em todo o território nacional (art. 37, § 1º)."),
    ("Quando cabe a exclusão?",
     "Após <b>três suspensões</b> ou nos incisos <b>XXVI a XXVIII</b>, com <b>2/3</b> do Conselho (art. 38)."),
    ("A multa pode ser aplicada sozinha?",
     "<b>Não</b>. É cumulada com censura ou suspensão, de <b>1 a 10 anuidades</b> (art. 39)."),
    ("A OAB pode suspender o advogado por não pagar a anuidade?",
     "O Estatuto prevê, mas o STF julgou <b>inconstitucional</b> (Tema 732)."),
    ("Quando se pode pedir a reabilitação?",
     "<b>1 ano após o cumprimento</b> da sanção (art. 41)."),
    ("Qual o prazo e o marco da prescrição disciplinar?",
     "<b>5 anos</b> da <b>constatação oficial</b> do fato; intercorrente de <b>3 anos</b> (art. 43)."),
    ("Quem julga o processo disciplinar?",
     "O <b>TED da Seccional onde ocorreu a infração</b> (art. 70)."),
    ("Quem decide a suspensão preventiva?",
     "O TED da <b>inscrição principal</b>, após ouvir o advogado; processo concluído em <b>90 dias</b>."),
    ("Quais recursos não têm efeito suspensivo?",
     "Os sobre <b>eleições</b>, <b>suspensão preventiva</b> e <b>cancelamento por falsa prova</b> (art. 77)."),
])
