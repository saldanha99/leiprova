# -*- coding: utf-8 -*-
# CAPÍTULO V — SUSPENSÃO CONDICIONAL DO PROCESSO
opener("V", "Capítulo V", "Suspensão<br/>do processo",
       ["O terceiro degrau: o processo <b>começa</b>, mas fica <b>parado</b> por 2 a 4 anos. Se o acusado cumprir as condições, o juiz "
        "declara extinta a punibilidade e o caso acaba <b>sem condenação</b>.",
        "Apesar de estar na Lei 9.099, ela vale <b>fora do Juizado</b> também: o critério é a pena <b>mínima</b> de até 1 ano. É a "
        "alternativa que a FGV mais usa para confundir, inclusive ao lado do ANPP."],
       [("O que é e quando cabe", "c5-conc"), ("Os requisitos", "c5-req"), ("Condições e revogação", "c5-cond"),
        ("Fim do período de prova", "c5-fim"), ("Composição, transação, suspensão e ANPP", "c5-comp"), ("Flashcards do capítulo", "fc5")],
       "pause", "Cap. V · Suspensão do processo", "cap5")

# ---------------------------------------------------------------------
H1("O que é e quando cabe", "c5-conc", kicker="Capítulo V · Lei 9.099/1995, art. 89")
H2("O processo fica parado", "c5-conc-a", "alta")
P("Nos crimes em que a <b>pena mínima</b> cominada for <b>igual ou inferior a um ano</b>, abrangidos ou não por esta Lei, o Ministério "
  "Público, ao oferecer a denúncia, poderá propor a suspensão do processo, por <b>dois a quatro anos</b>, desde que o acusado não esteja "
  "sendo processado ou não tenha sido condenado por outro crime, presentes os demais requisitos da suspensão condicional da pena (art. 89).")
callout("pal", [
    "<b>Suspensão condicional do processo</b>, também chamada de <b>sursis processual</b>: o MP denuncia, o juiz recebe a denúncia, e o "
    "processo é <b>congelado</b>. Durante esse tempo (o <b>período de prova</b>), o acusado cumpre condições. Cumpriu tudo, o caso acaba sem "
    "condenação.",
    "- Olhe a pena <b>mínima</b>, o número da <b>esquerda</b>. \"Reclusão de 1 a 4 anos\" (furto simples): mínimo de 1 ano, cabe.",
    "- <b>\"Abrangidos ou não por esta Lei\"</b>: vale também para crimes que <b>não</b> são de menor potencial ofensivo, julgados na Vara "
    "Criminal comum."])
callout("ana", [
    "Pense numa <b>prova de recuperação</b> na escola.",
    "- <b>\"A nota fica em suspenso\"</b>: o processo fica parado.",
    "- <b>\"Durante o semestre, o aluno precisa cumprir tarefas\"</b>: são as condições do período de prova.",
    "- <b>\"Cumpriu tudo, a reprovação some do histórico\"</b>: é a extinção da punibilidade, sem condenação."])
callout("corr", ["Não confunda com a <b>suspensão condicional da pena</b> (sursis do art. 77 do CP). Nela, já houve <b>condenação</b> e o que fica "
                 "suspenso é o cumprimento da pena. Na do art. 89, <b>não há condenação</b>: suspende-se o próprio <b>processo</b>."])
conceito("Suspensão condicional do processo: cabe nos crimes com pena <b>mínima até 1 ano</b>, dentro ou fora do Juizado. O processo fica parado "
         "de <b>2 a 4 anos</b>; cumpridas as condições, extingue-se a punibilidade sem condenação.")

# ---------------------------------------------------------------------
H1("Os requisitos", "c5-req", kicker="Capítulo V · Art. 89; Súmulas 243 do STJ e 723 do STF")
H2("Os três requisitos da lei", "c5-req-a", "alta")
N(["Pena <b>mínima</b> igual ou inferior a <b>1 ano</b>.",
   "O acusado <b>não está sendo processado</b> nem foi <b>condenado</b> por outro <b>crime</b>.",
   "Estão presentes os requisitos do <b>sursis da pena</b> (CP, art. 77): não ser reincidente em crime doloso e ter circunstâncias pessoais favoráveis."])
B("<b>Inquérito</b> em curso não impede: investigado não é processado (STJ). Condenação anterior só a <b>multa</b> também não impede (CP, art. 77, § 1º).")
B("A condenação anterior deixa de impedir depois de <b>5 anos</b> do cumprimento da pena, como na reincidência (CP, art. 64, I).")
B("Pela jurisprudência do STJ, quem já recebeu suspensão do processo nos últimos 5 anos não recebe outra (aplicação analógica do art. 76, § 2º, II), "
  "posição criticada por parte da doutrina.")
H2("A conta no concurso de crimes", "c5-req-b", "alta")
P("No concurso de crimes, a pena mínima de cada um não é olhada isoladamente: somam-se as mínimas (concurso material) ou aplica-se o "
  "aumento mínimo (concurso formal e continuidade).")
table([["Súmula", "O que diz"],
       ["<b>243 do STJ</b>", "Não cabe a suspensão no concurso material, formal ou na continuidade delitiva quando a pena mínima, pela soma ou "
                             "pelo aumento, <b>passar de 1 ano</b>"],
       ["<b>723 do STF</b>", "No crime continuado, não cabe se a pena mínima da infração mais grave, com o aumento mínimo de <b>1/6</b>, passar de 1 ano"],
       ["<b>337 do STJ</b>", "Cabe a suspensão na <b>desclassificação</b> do crime e na <b>procedência parcial</b> da acusação"],
       ["<b>696 do STF</b>", "Se o MP se recusar a propor, o juiz, discordando, remete a questão ao <b>Procurador-Geral</b> (art. 28 do CPP, por analogia)"],
       ["<b>667 do STJ</b> (2024)", "Aceitar a suspensão <b>não impede</b> o pedido de trancamento da ação penal"]],
      [0.22, 0.78])
callout("caso", ["<b>Questão do 39º Exame, em resumo.</b> André furta um computador (furto: 1 a 4 anos) e dias depois é pego \"conduzindo\" o mesmo "
                 "bem; a polícia o prende por receptação (1 a 4 anos). Uma alternativa dizia que, mesmo com os dois crimes em concurso material, "
                 "cabia a suspensão do processo. <b>Errado</b>: somadas as mínimas, dá <b>2 anos</b>, acima de 1 (Súmula 243)."])
callout("caso", ["<b>Desclassificação (Súmula 337).</b> Lucas é denunciado por furto <b>qualificado</b> (mínimo de 2 anos): não cabe a suspensão. Na "
                 "instrução, a qualificadora não se prova, e o crime vira furto <b>simples</b> (mínimo de 1 ano). O juiz deve dar vista ao MP para "
                 "propor a suspensão do processo."])
H2("Quem propõe", "c5-req-c", "media")
B("Na ação pública, propõe o <b>MP</b>, junto com a denúncia; o acusado e o defensor aceitam, e o juiz recebe a denúncia e suspende o processo "
  "(art. 89, § 1º). Se o acusado não aceitar, o processo segue (§ 7º).")
B("O juiz <b>não</b> concede de ofício. Se o MP se recusar, aplica-se a Súmula 696 do STF.")
callout("cor", [
    "<b>Cabe suspensão do processo na ação penal privada?</b>",
    "- <b>Admitem</b> (STJ e julgados do STF): sim, e quem propõe é o <b>querelante</b>. O Enunciado 112 do FONAJE, isolado, atribui a proposta ao MP.",
    "- <b>Negam</b> (alguns julgados do STF): o querelante já tem outros meios de encerrar o caso, como o perdão e a perempção.",
    "Na prova, prefira a admissão, com proposta do querelante."])
conceito("Requisitos: pena <b>mínima até 1 ano</b> (no concurso, somada: Súmula 243), não estar <b>processado</b> nem <b>condenado</b> por outro crime "
         "e os requisitos do sursis da pena. Propõe o MP com a denúncia; se ele se recusar, Súmula 696.")

# ---------------------------------------------------------------------
H1("Condições e revogação", "c5-cond", kicker="Capítulo V · Art. 89, §§ 1º a 4º")
H2("As condições do período de prova", "c5-cond-a", "media")
N(["<b>Reparar o dano</b>, salvo impossibilidade de fazê-lo.",
   "<b>Proibição de frequentar</b> determinados lugares.",
   "<b>Proibição de ausentar-se da comarca</b> onde reside, sem autorização do juiz.",
   "<b>Comparecimento pessoal e obrigatório</b> a juízo, <b>mensalmente</b>, para informar e justificar suas atividades."])
B("O juiz pode impor <b>outras condições</b>, adequadas ao fato e à situação do acusado (§ 2º), como frequentar um programa de tratamento. O STJ "
  "admite inclusive prestação de serviços à comunidade e prestação pecuniária como condição (REsp 1.498.034, repetitivo, 2015). Condições "
  "vexatórias, como frequentar uma igreja, são proibidas.")
H2("Revogação obrigatória e facultativa", "c5-cond-b", "alta")
table([["", "A suspensão...", "Quando"],
       ["<b>Obrigatória</b> (§ 3º)", "<b>será</b> revogada", "O beneficiário vier a ser <b>processado por outro crime</b>; ou não reparar o dano, sem motivo justificado"],
       ["<b>Facultativa</b> (§ 4º)", "<b>poderá</b> ser revogada", "Vier a ser processado por <b>contravenção</b>; ou descumprir <b>qualquer outra condição</b>"]],
      [0.22, 0.22, 0.56])
callout("pal", ["Na revogação <b>obrigatória</b>, o juiz não tem escolha. Na <b>facultativa</b>, ele avalia o caso e pode só advertir. Revogada a "
                "suspensão, o processo <b>volta a andar</b> de onde parou."])
callout("mem", ["<b>CRIME</b> novo ou <b>dano</b> não reparado → <b>obriga</b>. <b>Contravenção</b> ou <b>outra condição</b> → <b>faculta</b>. "
                "Basta ser <b>processado</b> por outro crime; a revogação vale mesmo que depois ele seja absolvido (STJ)."])
callout("caso", ["<b>Caso fictício.</b> Marcos aceitou a suspensão por furto simples, com período de prova de 2 anos. No décimo mês, é denunciado por "
                 "estelionato. A suspensão <b>será</b> revogada (§ 3º). Se, em vez disso, ele tivesse faltado a um comparecimento mensal, a "
                 "revogação seria <b>facultativa</b> (§ 4º)."])
conceito("Condições legais: reparar o dano, não frequentar certos lugares, não sair da comarca sem autorização e comparecer todo mês. "
         "Revogação <b>obrigatória</b>: processo por outro <b>crime</b> ou dano não reparado; <b>facultativa</b>: contravenção ou outra condição.")

# ---------------------------------------------------------------------
H1("Fim do período de prova", "c5-fim", kicker="Capítulo V · Art. 89, §§ 5º e 6º")
H2("Extinção da punibilidade", "c5-fim-a", "media")
B("Expirado o prazo sem revogação, o juiz <b>declara extinta a punibilidade</b> (§ 5º). Não é automático: o juiz confere se as condições "
  "foram cumpridas.")
B("Durante a suspensão, <b>não corre a prescrição</b> (§ 6º).")
B("O STJ admite revogar a suspensão <b>mesmo depois do fim do prazo</b>, se o motivo ocorreu <b>durante</b> o período de prova e foi "
  "descoberto antes de a decisão de extinção transitar em julgado (REsp 1.498.034, repetitivo).")
B("Da decisão que declara extinta a punibilidade cabe <b>RESE</b> (CPP, art. 581, VIII).")
B("Cumprida a suspensão, ela <b>não</b> pode ser usada depois como maus antecedentes ou reincidência: não houve condenação.")
conceito("Terminado o período de prova sem revogação, o juiz declara <b>extinta a punibilidade</b>. A prescrição fica parada durante a "
         "suspensão, e o motivo de revogação ocorrido no prazo pode ser apurado depois.")

# ---------------------------------------------------------------------
H1("Composição, transação, suspensão e ANPP", "c5-comp", kicker="Capítulo V · O quadro que resolve a questão")
H2("Os quatro acordos lado a lado", "c5-comp-a", "altissima")
table([["", "Composição", "Transação", "Suspensão", "ANPP"],
       ["<b>Quem faz</b>", "Autor e vítima", "MP (ou querelante) e autor", "MP e acusado", "MP e investigado"],
       ["<b>Critério de pena</b>", "Menor potencial ofensivo", "<b>Máxima</b> até 2 anos", "<b>Mínima</b> até 1 ano", "<b>Mínima</b> menor que 4 anos"],
       ["<b>Momento</b>", "Audiência preliminar", "Antes da denúncia", "Com a denúncia", "Antes da denúncia"],
       ["<b>Exige confissão?</b>", "Não", "Não", "Não", "<b>Sim</b>, formal e circunstanciada"],
       ["<b>Violência doméstica contra a mulher</b>", "Não cabe", "Não cabe", "Não cabe", "Não cabe"],
       ["<b>Onde está</b>", "Lei 9.099, art. 74", "Lei 9.099, art. 76", "Lei 9.099, art. 89", "CPP, art. 28-A"]],
      [0.2, 0.19, 0.2, 0.21, 0.2])
B("O <b>ANPP</b> (acordo de não persecução penal) não é da Lei 9.099, mas a FGV o coloca nas mesmas questões. Cabe para crime <b>sem violência "
  "ou grave ameaça</b>, com pena mínima <b>menor que 4 anos</b>, e <b>não</b> cabe se for possível a <b>transação penal</b> (art. 28-A, § 2º, I).")
B("Não cabe ANPP para quem foi beneficiado, nos <b>5 anos</b> anteriores, por ANPP, <b>transação</b> ou <b>suspensão do processo</b> (art. 28-A, § 2º, III).")
callout("fgv", [
    "<b>Três questões das últimas provas, resolvidas pelo quadro:</b>",
    "- <b>39º Exame</b>: entre quatro acusados, Fernanda tinha cumprido uma <b>suspensão do processo</b> havia pouco tempo. Ela <b>não</b> pode "
    "fazer ANPP (5 anos). A resposta eram os outros dois, um com recurso pendente e outra absolvida.",
    "- <b>47º Exame</b>: receptação de animais, pena de <b>2 a 5 anos</b>. Suspensão do processo <b>não</b> cabe (mínima acima de 1 ano). Cabe "
    "pedir a remessa ao MP para proposta de <b>ANPP</b> (mínima menor que 4).",
    "- <b>38º Exame</b>: Luís Alberto já tinha sido <b>condenado</b> a 8 meses por lesão contra a companheira. Suspensão do processo não cabe "
    "depois da condenação, e a Lei Maria da Penha a proíbe de qualquer modo. Cabia o <b>sursis da pena</b>."])
conceito("Composição: autor e vítima. Transação: pena <b>máxima</b> até 2 anos, antes da denúncia. Suspensão: pena <b>mínima</b> até 1 ano, com a "
         "denúncia. ANPP: mínima menor que 4, sem violência, com confissão, e só se não couber transação. Na violência doméstica contra a "
         "mulher, nenhum deles.")

flashcards("fc5", [
    ("Qual o critério de pena da suspensão condicional do processo?",
     "Pena <b>mínima</b> igual ou inferior a <b>1 ano</b> (art. 89)."),
    ("A suspensão do processo só existe no Juizado?",
     "<b>Não</b>. Vale para qualquer crime com mínima até 1 ano (\"abrangidos ou não por esta Lei\")."),
    ("Por quanto tempo o processo fica suspenso?",
     "De <b>2 a 4 anos</b>."),
    ("Furto (1 a 4) e receptação (1 a 4) em concurso material: cabe a suspensão?",
     "<b>Não</b>. Somadas, as mínimas dão 2 anos (Súmula 243 do STJ)."),
    ("O MP se recusa a propor a suspensão. O que o juiz faz?",
     "Remete ao <b>Procurador-Geral</b> (Súmula 696 do STF)."),
    ("Ser processado por outro crime no período de prova gera que revogação?",
     "<b>Obrigatória</b> (§ 3º). Por contravenção, facultativa (§ 4º)."),
    ("A prescrição corre durante a suspensão do processo?",
     "<b>Não</b> (art. 89, § 6º)."),
    ("Quem cumpriu suspensão do processo há 2 anos pode fazer ANPP?",
     "<b>Não</b> (CPP, art. 28-A, § 2º, III)."),
])
