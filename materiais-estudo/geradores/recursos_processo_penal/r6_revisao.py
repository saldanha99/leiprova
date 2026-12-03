# -*- coding: utf-8 -*-
# CAPÍTULO VI — REVISÃO CRIMINAL
opener("VI", "Capítulo VI", "Revisão<br/>criminal",
       ["A revisão criminal é a única forma de desfazer uma <b>condenação já transitada em julgado</b>. Não é recurso: é uma ação "
        "autônoma, proposta diretamente no tribunal, e só existe <b>a favor do réu</b>.",
        "A FGV cobra as três hipóteses do art. 621, a legitimidade (inclusive depois da morte do condenado), a falta de prazo, a "
        "proibição de agravar a pena e a indenização pelo erro judiciário."],
       [("Natureza e cabimento", "c6-nat"), ("As hipóteses do art. 621", "c6-hip"), ("Legitimidade, prazo e competência", "c6-leg"),
        ("O julgamento e a indenização", "c6-julg"), ("Flashcards do capítulo", "fc6")],
       "temple", "Cap. VI · Revisão criminal", "cap6")

# ---------------------------------------------------------------------
H1("Natureza e cabimento", "c6-nat", kicker="Capítulo VI · CPP, arts. 621 a 631")
H2("Uma ação só a favor do réu", "c6-nat-a", "alta")
P("A coisa julgada penal é protegida, mas <b>cede diante do erro judiciário</b> contra o condenado. Por isso, a revisão criminal só existe "
  "<b>pro reo</b>: não há revisão contra o réu absolvido, ainda que surjam provas novas e fortes contra ele.")
callout("ana", [
    "Pense numa <b>porta de saída de emergência</b>.",
    "- <b>\"Ela só abre para fora\"</b>: a revisão só serve para tirar o réu da condenação, nunca para colocá-lo nela.",
    "- <b>\"Ela não tem horário\"</b>: pode ser usada a qualquer tempo, mesmo depois de cumprida a pena.",
    "- <b>\"Só existe no prédio já fechado\"</b>: pressupõe o trânsito em julgado."])
table([["Requisito", "O que significa"],
       ["<b>Sentença condenatória</b>", "Ou absolutória <b>imprópria</b> (que aplica medida de segurança), porque também impõe sanção"],
       ["<b>Trânsito em julgado</b>", "Se ainda cabe recurso, usa-se o recurso, não a revisão"],
       ["<b>Hipótese do art. 621</b>", "Uma das três situações da lei"],
       ["<b>A favor do réu</b>", "Não existe revisão pro societate"]],
      [0.3, 0.7])
callout("pal", [
    "- <b>Pro reo</b>: a favor do réu. <b>Pro societate</b>: a favor da sociedade, isto é, contra o réu.",
    "- <b>Coisa julgada</b>: a decisão que não pode mais ser mudada por recurso.",
    "- <b>Absolvição imprópria</b>: o juiz reconhece que o réu, por doença mental, não entendia o que fazia. Ele é \"absolvido\", mas recebe "
    "<b>medida de segurança</b> (internação ou tratamento). Como sofre uma sanção, pode pedir revisão."])
callout("fgv", ["A FGV costuma dizer que \"o MP pode propor revisão criminal para condenar réu absolvido diante de prova nova\". <b>Errado.</b> "
                "A revisão é exclusivamente pro reo. E, mesmo depois da extinção da pena, a revisão continua cabível (art. 622), porque "
                "o condenado tem interesse em limpar o nome e afastar os efeitos secundários."])
conceito("Revisão criminal é <b>ação autônoma</b>, só <b>a favor do réu</b>, contra condenação (ou absolvição imprópria) <b>transitada em julgado</b>, "
         "nas hipóteses do art. 621. Não existe revisão contra o absolvido.")

# ---------------------------------------------------------------------
H1("As hipóteses do art. 621", "c6-hip", kicker="Capítulo VI · CPP, art. 621, I a III")
H2("As três portas da revisão", "c6-hip-a", "alta")
table([["Inciso", "Cabe revisão quando a condenação...", "Exemplo"],
       ["<b>I</b>", "For <b>contrária ao texto expresso da lei penal</b> ou à <b>evidência dos autos</b>", "Condenação por fato que a lei não define como crime; condenação sem nenhuma prova"],
       ["<b>II</b>", "Se fundar em <b>depoimentos, exames ou documentos comprovadamente falsos</b>", "A testemunha-chave é condenada por falso testemunho"],
       ["<b>III</b>", "For desmentida por <b>novas provas de inocência</b>, ou de circunstância que determine ou autorize <b>diminuição especial da pena</b>", "Exame de DNA posterior exclui o condenado"]],
      [0.12, 0.48, 0.4])
B("\"Contrária à evidência dos autos\" é a condenação que <b>não tem apoio</b> em nenhuma prova, e não a que escolheu uma das versões "
  "possíveis. Revisão não é uma segunda apelação.")
B("A prova nova costuma ser produzida antes, numa <b>justificação criminal</b> (produção antecipada de prova), para instruir a revisão. "
  "Exemplo: a testemunha que mentiu no processo é ouvida de novo perante o juiz e confessa a mentira; esse depoimento acompanha o pedido.")
callout("caso", ["<b>Caso fictício.</b> Rafael foi condenado por estupro com base no reconhecimento da vítima. Anos depois, um exame de DNA "
                 "aponta outro autor. A defesa ajuíza <b>revisão criminal</b> com base no art. 621, <b>III</b> (prova nova de inocência). Pouco "
                 "importa que Rafael já tenha cumprido a pena."])
callout("corr", ["Lei nova mais benéfica depois do trânsito em julgado <b>não</b> é hipótese de revisão criminal: quem aplica é o <b>juiz da "
                 "execução</b> (Súmula 611 do STF), e o recurso é o agravo em execução."])
conceito("Cabe revisão quando a condenação contraria a <b>lei</b> ou a <b>evidência dos autos</b>, se funda em <b>prova falsa</b>, ou é desmentida "
         "por <b>prova nova</b> de inocência ou de diminuição especial da pena.")

# ---------------------------------------------------------------------
H1("Legitimidade, prazo e competência", "c6-leg", kicker="Capítulo VI · CPP, arts. 622 a 624")
H2("Quem pode pedir e quando", "c6-leg-a", "alta")
B("<b>Legitimidade</b> (art. 623): o <b>próprio réu</b> ou procurador legalmente habilitado; se o réu <b>morreu</b>, o <b>cônjuge, ascendente, "
  "descendente ou irmão</b> (o CADI).")
B("<b>Prazo</b>: nenhum. A revisão pode ser requerida <b>a qualquer tempo</b>, antes ou depois da extinção da pena (art. 622).")
B("<b>Reiteração</b>: não se admite novo pedido, <b>salvo se fundado em novas provas</b> (art. 622, par. único).")
B("<b>Prisão</b>: o condenado não precisa se recolher à prisão para requerer a revisão (Súmula 393 do STF).")
callout("mem", ["Revisão criminal = <b>\"qualquer tempo, só pró-réu, réu ou CADI\"</b>. O mesmo CADI aparece na queixa-crime e na apelação "
                "supletiva: <b>C</b>ônjuge, <b>A</b>scendente, <b>D</b>escendente, <b>I</b>rmão."])
callout("cor", [
    "<b>O réu pode ajuizar a revisão sem advogado?</b> O art. 623 diz que a revisão pode ser pedida \"pelo próprio réu\".",
    "- <b>Corrente da letra da lei (majoritária nos tribunais)</b>: sim, o réu tem capacidade postulatória para a revisão; o tribunal pode "
    "nomear defensor para acompanhá-la.",
    "- <b>Corrente restritiva</b>: com o Estatuto da OAB, seria necessária a assinatura de advogado.",
    "<b>E o MP?</b> A maioria entende que o MP <b>não</b> tem legitimidade, porque não está no rol do art. 623; uma corrente minoritária "
    "admite, como fiscal da ordem jurídica. Na prova, siga a letra da lei."])
H2("Competência", "c6-leg-b", "alta")
B("A revisão é sempre julgada por <b>tribunal</b>, nunca pelo juiz de 1º grau (art. 624).")
B("O <b>STF</b> e o <b>STJ</b> julgam a revisão dos seus próprios julgados; os <b>TJs</b> e <b>TRFs</b>, a dos seus julgados e das sentenças "
  "dos juízes a eles vinculados.")
B("O relator deve ser um desembargador que <b>não</b> tenha participado do julgamento revisto (art. 625).")
callout("caso", ["<b>Caso fictício.</b> Sérgio foi condenado por um juiz estadual, sem recurso, e morreu cumprindo a pena. Sua filha descobre "
                 "que o laudo usado na condenação era falso. Ela pode ajuizar <b>revisão criminal</b> no <b>Tribunal de Justiça</b>, com base no "
                 "art. 621, II, e obter a absolvição póstuma."])
conceito("Pedem revisão o <b>réu</b>, seu procurador ou, se morto, o <b>CADI</b>, a qualquer tempo e sem precisar estar preso (Súmula 393). "
         "A competência é sempre de <b>tribunal</b>; um novo pedido só com <b>novas provas</b>.")

# ---------------------------------------------------------------------
H1("O julgamento e a indenização", "c6-julg", kicker="Capítulo VI · CPP, arts. 626 a 631")
H2("O que o tribunal pode fazer", "c6-julg-a", "alta")
P("Julgando procedente a revisão, o tribunal pode <b>alterar a classificação</b> da infração, <b>absolver</b> o réu, <b>modificar a pena</b> ou "
  "<b>anular o processo</b> (art. 626). Em nenhum caso pode <b>agravar</b> a pena imposta (art. 626, par. único).")
B("A absolvição restabelece <b>todos os direitos</b> perdidos em virtude da condenação (art. 627).")
B("Se o réu morre durante a revisão, o presidente do tribunal nomeia <b>curador</b> para a defesa (art. 631).")
callout("cor", [
    "<b>Revisão de condenação do júri: o tribunal pode absolver diretamente?</b> De um lado, a soberania dos veredictos; de outro, a "
    "liberdade do inocente.",
    "- <b>Corrente majoritária (STJ)</b>: pode. A soberania dos veredictos é garantia do réu e não pode ser usada contra ele; o tribunal "
    "absolve diretamente.",
    "- <b>Corrente minoritária</b>: o tribunal só pode anular e mandar a novo júri."])
H2("A indenização pelo erro judiciário", "c6-julg-b", "alta")
B("O tribunal, se o interessado requerer, pode reconhecer o direito a uma <b>justa indenização</b> pelos prejuízos sofridos (art. 630). A "
  "Constituição também garante indenização ao condenado por erro judiciário (art. 5º, LXXV).")
B("A indenização <b>não</b> é devida se o erro decorreu de ato ou falta do próprio condenado, como a <b>confissão</b> falsa ou a ocultação "
  "de prova em seu poder (art. 630, § 2º, \"a\").")
callout("low", ["O art. 630, § 2º, \"b\", também nega indenização quando a acusação foi \"meramente privada\". A doutrina majoritária entende "
                "que essa alínea <b>não foi recepcionada</b> pela Constituição, porque o erro é do Estado-juiz, que condenou."])
conceito("Procedente a revisão, o tribunal absolve, reclassifica, reduz a pena ou anula o processo, mas <b>nunca agrava</b>. O condenado pode "
         "pedir <b>indenização</b> pelo erro judiciário, salvo se ele mesmo deu causa ao erro.")

flashcards("fc6", [
    ("Existe revisão criminal contra o réu absolvido?",
     "<b>Não</b>. A revisão é só <b>pro reo</b>."),
    ("Qual o prazo para a revisão criminal?",
     "<b>Nenhum</b>: a qualquer tempo, mesmo após extinta a pena (art. 622)."),
    ("Quem pode pedir a revisão se o condenado morreu?",
     "O <b>cônjuge, ascendente, descendente ou irmão</b> (art. 623)."),
    ("O condenado precisa estar preso para pedir revisão?",
     "<b>Não</b> (Súmula 393 do STF)."),
    ("Quais as três hipóteses da revisão criminal?",
     "Contrariedade à <b>lei</b> ou à <b>evidência dos autos</b>, <b>prova falsa</b> e <b>prova nova</b> (art. 621)."),
    ("O juiz de 1º grau pode julgar revisão criminal?",
     "<b>Não</b>. A competência é sempre de <b>tribunal</b>."),
    ("Na revisão, o tribunal pode agravar a pena?",
     "<b>Não</b> (art. 626, par. único)."),
    ("Cabe revisão de sentença absolutória imprópria?",
     "<b>Sim</b>, porque ela impõe medida de segurança."),
])
