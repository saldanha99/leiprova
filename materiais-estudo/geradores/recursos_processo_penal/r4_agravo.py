# -*- coding: utf-8 -*-
# CAPÍTULO IV — AGRAVO EM EXECUÇÃO
opener("IV", "Capítulo IV", "Agravo em<br/>execução",
       ["Depois do trânsito em julgado, a pena passa a ser administrada pelo <b>juiz da execução penal</b>: progressão de regime, "
        "remição, livramento condicional, faltas graves. Contra as decisões dele, cabe o <b>agravo em execução</b>.",
        "A LEP dedica um único artigo ao recurso. O resto vem da jurisprudência: prazo de 5 dias, rito do RESE, sem efeito suspensivo."],
       [("Cabimento", "c4-cab"), ("Prazo, rito e efeitos", "c4-rito"), ("Quem decide o quê na execução", "c4-comp"),
        ("Flashcards do capítulo", "fc4")],
       "hourglass", "Cap. IV · Agravo em execução", "cap4")

# ---------------------------------------------------------------------
H1("Cabimento", "c4-cab", kicker="Capítulo IV · LEP, art. 197")
H2("Toda decisão do juiz da execução", "c4-cab-a", "alta")
P("Das decisões proferidas pelo juiz da execução caberá <b>recurso de agravo, sem efeito suspensivo</b> (LEP, art. 197). Basta que a "
  "decisão seja do juiz da execução, sobre matéria da execução.")
table([["Decisão do juiz da execução", "Recurso"],
       ["Concede ou nega a <b>progressão</b> de regime, ou determina a <b>regressão</b>", "<b>Agravo em execução</b>"],
       ["Concede, nega ou revoga o <b>livramento condicional</b>", "<b>Agravo em execução</b>"],
       ["Reconhece a <b>remição</b> pelo trabalho ou pelo estudo, ou declara a perda de dias remidos", "<b>Agravo em execução</b>"],
       ["Reconhece <b>falta grave</b>", "<b>Agravo em execução</b>"],
       ["Decide <b>unificação ou soma</b> de penas, <b>detração</b>, indulto ou comutação", "<b>Agravo em execução</b>"],
       ["Aplica <b>lei nova mais benéfica</b> depois do trânsito em julgado", "<b>Agravo em execução</b>"],
       ["Autoriza ou nega <b>saída temporária</b>", "<b>Agravo em execução</b>"]],
      [0.72, 0.28])
callout("pal", [
    "- <b>Progressão</b>: passar para um regime mais leve (do fechado ao semiaberto). <b>Regressão</b>: voltar a um regime mais grave.",
    "- <b>Livramento condicional</b>: sair antes do fim da pena, cumprindo condições.",
    "- <b>Remição</b>: desconto na pena por trabalho ou estudo (1 dia de pena a cada 3 dias de trabalho ou 12 horas de estudo).",
    "- <b>Detração</b>: descontar da pena o tempo que a pessoa já ficou presa antes da condenação.",
    "- <b>Falta grave</b>: infração séria do preso, como fugir, que traz perdas na execução.",
    "- <b>Indulto</b>: perdão coletivo dado por decreto do Presidente. <b>Comutação</b>: redução parcial da pena pelo mesmo decreto."])
callout("ana", [
    "Pense no <b>processo como uma corrida</b> e na execução como o <b>pódio e a premiação</b>.",
    "- <b>\"Durante a corrida\"</b>, as reclamações vão por RESE ou apelação.",
    "- <b>\"Depois da linha de chegada\"</b> (trânsito em julgado), quem organiza o cumprimento da pena é o juiz da execução, e a "
    "reclamação contra ele é o <b>agravo</b>."])
callout("corr", [
    "Os incisos do art. 581 que tratam de sursis, livramento condicional, unificação de penas, medida de segurança e conversão da multa "
    "estão <b>superados</b> pela LEP quando a decisão é do juiz da execução. Mas atenção:",
    "- Se o juiz <b>da sentença</b> nega o sursis ao condenar, o recurso é a <b>apelação</b> (art. 593, § 4º), porque a decisão está na sentença."])
callout("caso", ["<b>Caso fictício.</b> Mário cumpre pena em regime fechado e pede progressão ao semiaberto. O juiz da execução nega, dizendo "
                 "que falta bom comportamento. A defesa recorre por <b>agravo em execução</b>, em <b>5 dias</b>. Se a prisão de Mário estivesse "
                 "evidentemente ilegal, por exemplo, pena já cumprida, caberia também <b>habeas corpus</b>."])
conceito("Contra <b>qualquer decisão do juiz da execução penal</b>, como a progressão, o livramento, a remição ou a falta grave, cabe "
         "<b>agravo em execução</b> (LEP, art. 197).")

# ---------------------------------------------------------------------
H1("Prazo, rito e efeitos", "c4-rito", kicker="Capítulo IV · Súmula 700 do STF; rito do RESE")
H2("Os números do agravo", "c4-rito-a", "alta")
B("<b>Prazo de 5 dias</b>: é de cinco dias o prazo para interposição de agravo contra decisão do juiz da execução penal (Súmula 700 do STF).")
B("<b>Rito</b>: a LEP não disciplinou o procedimento, e a jurisprudência aplica o rito do <b>RESE</b>: razões em 2 dias e <b>juízo de "
  "retratação</b> do juiz da execução (art. 589 do CPP).")
B("<b>Efeito</b>: apenas <b>devolutivo</b> (e regressivo). Não há efeito suspensivo (art. 197).")
B("<b>Legitimidade</b>: o MP, o condenado, o seu defensor e a Defensoria Pública, órgão da execução penal.")
ill("O agravo em execução em quatro passos", 120, steps([
    ("Decisão", "juiz da execução"),
    ("5 dias", "interposição"),
    ("2 dias", "razões"),
    ("Retratação", "o juiz revê"),
    ("Tribunal", "julgamento")]),
    caption="O mesmo caminho do RESE, aplicado à execução penal.")
H2("O MP e o efeito suspensivo", "c4-rito-b", "media")
P("Como o agravo não suspende a decisão, o MP às vezes tentava impetrar <b>mandado de segurança</b> para impedir, por exemplo, a "
  "soltura do preso que obteve a progressão. O STJ fechou essa porta:")
B("<b>Súmula 604 do STJ</b>: o mandado de segurança não se presta para atribuir efeito suspensivo a recurso criminal interposto pelo "
  "Ministério Público.")
callout("fgv", ["Os três números que a FGV cobra: agravo em execução tem prazo de <b>5 dias</b> (Súmula 700), segue o rito do <b>RESE</b> "
                "(com retratação) e <b>não tem efeito suspensivo</b>. Não confunda com o agravo do processo civil (15 dias úteis)."])
conceito("Agravo em execução: <b>5 dias</b> (Súmula 700), rito do <b>RESE</b>, com retratação e razões em 2 dias, e <b>sem efeito suspensivo</b>. "
         "O MP não pode usar mandado de segurança para dar efeito suspensivo ao seu recurso (Súmula 604 do STJ).")

# ---------------------------------------------------------------------
H1("Quem decide o quê na execução", "c4-comp", kicker="Capítulo IV · Competência do juízo da execução")
H2("O juízo da execução e a lei mais benéfica", "c4-comp-a", "media")
B("Transitada em julgado a sentença, compete ao <b>juízo das execuções</b> a aplicação de <b>lei mais benigna</b> (Súmula 611 do STF). "
  "Não é caso de revisão criminal, que é ação de competência do tribunal.")
B("Compete ao juízo das execuções do Estado a execução das penas de sentenciados pela Justiça Federal, Militar ou Eleitoral, quando "
  "recolhidos a estabelecimentos sujeitos à administração estadual (Súmula 192 do STJ).")
callout("caso", ["<b>Caso fictício.</b> Nina foi condenada definitivamente por um crime cuja pena foi reduzida por lei posterior. Quem aplica a "
                 "nova lei é o <b>juiz da execução</b> (Súmula 611). Se ele negar, o recurso é o <b>agravo em execução</b>, e não a revisão criminal."])
H2("Agravo ou habeas corpus?", "c4-comp-b", "media")
B("O agravo é o recurso próprio. Mas, havendo <b>ilegalidade flagrante</b> que atinge a liberdade (pena já cumprida, regime mais grave "
  "do que o fixado), o <b>habeas corpus</b> é admitido, por ser mais rápido.")
callout("low", ["O STJ não conhece de habeas corpus usado como <b>substituto</b> do agravo em execução, mas concede a ordem de ofício quando "
                "há ilegalidade flagrante. Veja o Capítulo VII."])
conceito("O juízo da execução aplica a <b>lei mais benéfica</b> depois do trânsito (Súmula 611), e contra a decisão dele cabe <b>agravo</b>. "
         "O habeas corpus fica para a ilegalidade flagrante.")

flashcards("fc4", [
    ("Qual recurso contra a decisão que nega a progressão de regime?",
     "<b>Agravo em execução</b> (LEP, art. 197)."),
    ("Qual o prazo do agravo em execução?",
     "<b>5 dias</b> (Súmula 700 do STF)."),
    ("Que rito segue o agravo em execução?",
     "O do <b>RESE</b>, com juízo de <b>retratação</b>."),
    ("O agravo em execução tem efeito suspensivo?",
     "<b>Não</b> (art. 197 da LEP)."),
    ("O MP pode usar mandado de segurança para dar efeito suspensivo ao seu recurso?",
     "<b>Não</b> (Súmula 604 do STJ)."),
    ("Quem aplica a lei penal mais benéfica depois do trânsito em julgado?",
     "O <b>juízo das execuções</b> (Súmula 611 do STF)."),
])
