# -*- coding: utf-8 -*-
# CAPÍTULO V — EMBARGOS
opener("V", "Capítulo V", "Embargos",
       ["No processo penal há dois tipos de embargos, e a FGV adora trocar um pelo outro. Os <b>embargos de declaração</b> pedem que a "
        "decisão seja esclarecida ou completada. Os <b>embargos infringentes e de nulidade</b> pedem que prevaleça o voto vencido, "
        "favorável ao réu.",
        "Os números são a chave: <b>2 dias</b> para os de declaração (5 no Juizado) e <b>10 dias</b> para os infringentes."],
       [("Embargos de declaração", "c5-ed"), ("Embargos infringentes e de nulidade", "c5-inf"), ("Os outros recursos, em poucas linhas", "c5-out"),
        ("Flashcards do capítulo", "fc5")],
       "seal", "Cap. V · Embargos", "cap5")

# ---------------------------------------------------------------------
H1("Embargos de declaração", "c5-ed", kicker="Capítulo V · CPP, arts. 382 e 619; Lei 9.099, art. 83")
H2("Para que servem", "c5-ed-a", "alta")
P("Os embargos de declaração servem para corrigir <b>ambiguidade, obscuridade, contradição ou omissão</b> da sentença (art. 382) ou do "
  "acórdão (art. 619). Não servem para rediscutir o mérito.")
callout("ana", [
    "Pense numa <b>receita de bolo</b> mal escrita.",
    "- <b>\"Diz 2 ovos numa linha e 3 em outra\"</b>: é a <b>contradição</b>.",
    "- <b>\"Não diz o tempo de forno\"</b>: é a <b>omissão</b>.",
    "- <b>\"Diz 'asse bem' sem explicar\"</b>: é a <b>obscuridade</b>.",
    "Os embargos de declaração pedem ao autor que <b>conserte a receita</b>, não que invente outro bolo."])
table([["", "Rito comum (CPP)", "Juizado (Lei 9.099)"],
       ["<b>Prazo</b>", "<b>2 dias</b>", "<b>5 dias</b>"],
       ["<b>Vícios</b>", "Ambiguidade, obscuridade, contradição ou omissão", "Obscuridade, contradição ou omissão"],
       ["<b>Efeito no prazo dos outros recursos</b>", "Interrompe (aplicação do CPC por analogia)", "<b>Interrompe</b> (art. 83, § 2º)"],
       ["<b>Quem julga</b>", "O próprio juiz ou órgão que decidiu", "O próprio juiz ou turma"]],
      [0.3, 0.37, 0.33])
callout("pal", [
    "- <b>Ambiguidade</b>: uma frase que permite dois sentidos. <b>Obscuridade</b>: texto que não dá para entender. <b>Contradição</b>: a "
    "decisão diz uma coisa e depois o contrário. <b>Omissão</b>: deixou de decidir algo que foi pedido.",
    "- <b>Interromper o prazo</b>: o prazo dos outros recursos <b>volta a zero</b> e recomeça inteiro depois do julgamento dos embargos. "
    "(Suspender seria só pausar e continuar de onde parou.)"])
B("<b>Efeito infringente</b>: excepcionalmente, corrigir a omissão ou a contradição muda o resultado. Nesse caso, a parte contrária deve "
  "ser ouvida antes.")
B("<b>Prequestionamento</b>: os embargos servem para obrigar o tribunal a se manifestar sobre a lei federal ou a Constituição, requisito "
  "do recurso especial e do extraordinário. Embargos com esse propósito não são protelatórios (Súmula 98 do STJ).")
callout("pal", ["<b>Prequestionamento</b>: o STJ e o STF só analisam um artigo de lei se o tribunal de baixo tiver <b>falado sobre ele</b> no "
                "acórdão. Se o tribunal ficou em silêncio, os embargos de declaração servem para obrigá-lo a se manifestar. "
                "<b>Protelatório</b> é o recurso usado só para ganhar tempo."])
callout("caso", ["<b>Caso fictício.</b> A sentença condena Otávio, mas não diz qual é o regime inicial de cumprimento da pena. A defesa opõe "
                 "<b>embargos de declaração</b> por <b>omissão</b>, em <b>2 dias</b>. O prazo da apelação fica interrompido e recomeça do zero "
                 "depois do julgamento dos embargos."])
conceito("Embargos de declaração: corrigem <b>ambiguidade, obscuridade, contradição ou omissão</b>, em <b>2 dias</b> (5 no Juizado), julgados "
         "por quem decidiu. Interrompem o prazo dos outros recursos.")

# ---------------------------------------------------------------------
H1("Embargos infringentes e de nulidade", "c5-inf", kicker="Capítulo V · CPP, art. 609, par. único")
H2("Os requisitos", "c5-inf-a", "altissima")
P("Quando não for unânime a decisão de segunda instância, <b>desfavorável ao réu</b>, admitem-se embargos infringentes e de nulidade, no "
  "prazo de <b>10 dias</b>. Se o desacordo for parcial, os embargos ficam <b>restritos à matéria da divergência</b>.")
callout("pal", [
    "Na apelação, o caso é julgado por <b>três</b> desembargadores. Se o placar fica <b>2 a 1</b> contra o réu, a decisão é <b>não unânime</b>, "
    "e o voto que perdeu é o <b>voto vencido</b>.",
    "Os embargos infringentes pedem, em resumo: <b>\"façam valer o voto que perdeu\"</b>. O caso é julgado de novo por um grupo maior de "
    "desembargadores, mas só no ponto em que houve divergência."])
ill("Os quatro requisitos dos infringentes", 128, steps([
    ("Acórdão", "de 2º grau"),
    ("Não unânime", "há voto vencido"),
    ("Pró-réu", "vencido favorável"),
    ("10 dias", "da publicação")]),
    caption="Faltando qualquer um deles, os embargos infringentes não são admitidos.")
table([["Pergunta", "Resposta"],
       ["Quem pode opor?", "<b>Só a defesa</b>. É recurso exclusivo do réu"],
       ["Contra quais acórdãos?", "De <b>apelação</b>, <b>RESE</b> e, pela jurisprudência, de <b>agravo em execução</b>"],
       ["Cabem em habeas corpus ou revisão criminal?", "<b>Não</b>"],
       ["Cabem no Juizado (turma recursal)?", "<b>Não</b>"],
       ["O que se discute?", "Só o ponto em que houve <b>divergência</b>; o voto vencido delimita o recurso"],
       ["Infringentes × de nulidade", "<b>Infringentes</b>, se a divergência é de mérito; <b>de nulidade</b>, se é sobre nulidade processual"]],
      [0.4, 0.6])
callout("caso", ["<b>Caso fictício.</b> O tribunal mantém a condenação de Paula por 2 votos a 1. O voto vencido absolvia. A defesa opõe "
                 "<b>embargos infringentes</b> em <b>10 dias</b>, pedindo que prevaleça o voto vencido. Se o voto vencido apenas reduzia a pena, "
                 "os embargos ficariam <b>restritos à pena</b>."])
callout("fgv", ["Três pegadinhas recorrentes: (1) o MP <b>não</b> opõe embargos infringentes; (2) o voto vencido precisa ser <b>favorável ao "
                "réu</b>; (3) o acórdão precisa ser de <b>2ª instância</b> em apelação ou RESE, não de habeas corpus."])
H2("O empate favorece o réu", "c5-inf-b", "media")
callout("upd", ["A Lei 14.836/2024 deu nova redação ao art. 615, § 1º, do CPP: em todos os julgamentos colegiados em matéria penal ou "
                "processual penal, havendo <b>empate</b>, prevalece a decisão <b>mais favorável</b> ao acusado."])
conceito("Embargos infringentes e de nulidade: só da <b>defesa</b>, contra acórdão <b>não unânime</b> de 2º grau em apelação, RESE ou agravo, "
         "com voto vencido <b>favorável ao réu</b>, em <b>10 dias</b>, limitados à divergência.")

# ---------------------------------------------------------------------
H1("Os outros recursos, em poucas linhas", "c5-out", kicker="Capítulo V · Baixa incidência na 1ª fase")
H2("Carta testemunhável, recursos especial e extraordinário", "c5-out-a", "baixa")
callout("low", [
    "<b>Carta testemunhável</b> (arts. 639 a 646): cabe da decisão que <b>denegar o recurso</b> ou que, admitido, <b>obstar o seu seguimento</b> "
    "ao tribunal, quando não houver outro recurso específico. É requerida ao <b>escrivão</b> em <b>48 horas</b>. Exemplo: o juiz nega "
    "seguimento a um RESE. Contra a denegação da <b>apelação</b>, porém, cabe <b>RESE</b> (art. 581, XV).",
    "<b>Recurso especial e extraordinário</b>: contra acórdãos de tribunais, para discutir só <b>direito</b> (lei federal no STJ; "
    "Constituição no STF), com <b>prequestionamento</b>. Não servem para reexaminar provas (Súmula 7 do STJ; Súmula 279 do STF). Prazo de "
    "<b>15 dias</b>.",
    "<b>Correição parcial</b>: contra atos do juiz que causam <b>tumulto processual</b> (inversão tumultuária), sem recurso próprio. Segue, "
    "em regra, o rito do agravo ou do RESE, conforme o regimento de cada tribunal."])
conceito("Carta testemunhável: contra a decisão que nega seguimento a recurso sem outro meio próprio, em <b>48 horas</b>. REsp e RE discutem "
         "só direito, com prequestionamento e sem reexame de provas.")

flashcards("fc5", [
    ("Qual o prazo dos embargos de declaração no CPP? E no Juizado?",
     "<b>2 dias</b> no CPP; <b>5 dias</b> no Juizado."),
    ("Quais vícios os embargos de declaração corrigem?",
     "<b>Ambiguidade, obscuridade, contradição ou omissão</b>."),
    ("Os embargos de declaração interrompem o prazo de outros recursos?",
     "<b>Sim</b>."),
    ("Qual o prazo dos embargos infringentes e de nulidade?",
     "<b>10 dias</b> (art. 609, par. único)."),
    ("O MP pode opor embargos infringentes?",
     "<b>Não</b>. São exclusivos da <b>defesa</b>."),
    ("Cabem embargos infringentes em habeas corpus?",
     "<b>Não</b>. Só em apelação, RESE e agravo em execução."),
    ("No empate em julgamento colegiado penal, qual decisão prevalece?",
     "A <b>mais favorável ao réu</b> (art. 615, § 1º)."),
])
