# -*- coding: utf-8 -*-
# INTRODUÇÃO
opener("§", "Introdução", "Antes de abrir<br/>o dossiê",
       ["Recurso é o pedido para que a decisão seja revista, em regra por um órgão superior, dentro do mesmo processo. No processo "
        "penal, ele é a principal ferramenta da defesa contra uma condenação ou uma prisão injusta.",
        "Ao lado dos recursos, estão duas ações autônomas que a FGV adora: a revisão criminal, que desfaz a condenação já transitada "
        "em julgado, e o habeas corpus, que protege a liberdade de locomoção a qualquer tempo."],
       [("Como usar este guia", "como-usar"), ("O peso do tema na prova", "peso"), ("O mapa dos recursos", "mapa")],
       "doc", "Introdução", "intro")

H1("Como usar este guia", "como-usar", kicker="Introdução")
P("Este guia cobre o que você pediu: a <b>apelação</b>, o <b>recurso em sentido estrito (RESE)</b>, o <b>agravo em execução</b>, os "
  "<b>embargos</b>, a <b>revisão criminal</b> e o <b>habeas corpus</b>. Antes deles, um capítulo de <b>teoria geral</b>, que reúne o "
  "conteúdo dos seus dois PDFs: princípios, pressupostos, prazos e efeitos.", "lead")
P("Cada tema segue a mesma ordem: a <b>ideia simples</b>, a <b>comparação do cotidiano</b>, a <b>regra técnica</b> com o artigo, "
  "o <b>caso prático</b>, o <b>julgado</b> e, no fim, a caixa que resume tudo:")
callout("fim", ["É o <b>conceito para fechar</b>: uma ou duas frases que resumem o tema inteiro, para você ler de novo na véspera "
                "e levar para a prova."])
H3("As caixas do guia")
desc = {"ana": "a comparação do cotidiano, com cada personagem entre aspas.",
        "caso": "um caso fictício, no formato das questões da FGV.",
        "stf": "o julgado narrado: o conflito e o que o tribunal decidiu.",
        "fgv": "como o tema aparece na prova e a pegadinha mais comum.",
        "corr": "uma correção de engano comum.",
        "cor": "quando há divergência que a prova explora.",
        "upd": "mudança recente na lei ou na jurisprudência.",
        "mem": "macetes, siglas e números para decorar.",
        "low": "conteúdo que a OAB quase não cobra, explicado de forma curta."}
for k in ["ana", "caso", "stf", "fgv", "corr", "cor", "upd", "mem", "low"]:
    edge, bg, label = KIND[k]
    B('<font name="UI-SB" size="7.6" color="%s">%s</font>  —  %s' % (edge, sp(label), desc[k]))
H3("A parte interativa")
B("O <b>sumário</b> e os itens de cada abertura de capítulo são clicáveis. O link <b>SUMÁRIO ↑</b> fica no alto de toda página.")
B("Cada capítulo termina com <b>flashcards</b> em forma de carta de baralho. Toque na carta para ver o verso, no fim do guia.")
callout("key", ["Aviso honesto: os casos práticos são fictícios, criados para ensinar. Os julgados são reais e estão contados de forma "
                "simplificada. Este guia é material de estudo e não substitui a leitura do CPP (arts. 574 a 667) e da LEP (art. 197)."])

# ---------------------------------------------------------------------
H1("O peso do tema na prova", "peso", kicker="Introdução · Conferência do seu mapa")
P("Processo Penal tem cerca de <b>6 questões</b> na 1ª fase, e <b>recursos e ações autônomas</b> aparecem em praticamente toda prova, "
  "com 1 ou 2 delas. Na 2ª fase de Penal, a apelação e o RESE são as peças mais pedidas, então estudar bem agora rende duas vezes.")
table([["Tema", "Peso real", "Comentário"],
       ["Apelação (inclusive no júri)", '<font color="#7A1E2A"><b>ALTÍSSIMA</b></font>', "Cabimento, prazos de 5 e 8 dias, júri (art. 593, III), efeitos, reformatio in pejus."],
       ["Recurso em sentido estrito", '<font color="#7A1E2A"><b>ALTÍSSIMA</b></font>', "O rol do art. 581, a pronúncia, a rejeição da denúncia e o juízo de retratação."],
       ["Habeas corpus", '<font color="#7A1E2A"><b>ALTA</b></font>', "Cabimento do art. 648, legitimidade ampla, súmulas que vedam o HC, HC de ofício."],
       ["Revisão criminal", '<font color="#7A1E2A"><b>ALTA</b></font>', "Só a favor do réu, a qualquer tempo, hipóteses do art. 621, competência."],
       ["Teoria geral (princípios e efeitos)", '<font color="#7A1E2A"><b>ALTA</b></font>', "Fungibilidade, non reformatio in pejus, efeito extensivo, prazos e intimação."],
       ["Agravo em execução", '<font color="#A9874F"><b>MÉDIA</b></font>', "Prazo de 5 dias (Súmula 700), rito do RESE, sem efeito suspensivo."],
       ["Embargos (declaração e infringentes)", '<font color="#A9874F"><b>MÉDIA</b></font>', "Prazos de 2 e 10 dias; infringentes só da defesa, em acórdão não unânime."]],
      [0.33, 0.17, 0.5])
callout("corr", [
    "Seu mapa está certo. Dois ajustes:",
    "- <b>Revisão criminal e habeas corpus não são recursos</b>: são <b>ações autônomas de impugnação</b>. O CPP os coloca no título dos "
    "recursos, mas a doutrina e a FGV os tratam como ações. Isso explica, por exemplo, por que a revisão cabe depois do trânsito em julgado.",
    "- A <b>teoria geral</b> não estava na sua lista, mas é dela que vêm muitas questões: fungibilidade, proibição da reforma para pior e "
    "efeito extensivo. Está no Capítulo I.",
    "O peso vem da análise de provas recentes feita por cursos preparatórios, não de estatística oficial da FGV."])
ill("Onde estão as questões de recursos", 160, bars_fn([
    ("Apelação", 1.0, OX, "quase toda prova"),
    ("Recurso em sentido estrito", 0.9, OX, "quase toda prova"),
    ("Habeas corpus", 0.75, OX, "frequente"),
    ("Revisão criminal", 0.65, OX, "frequente"),
    ("Teoria geral", 0.65, OX, "frequente"),
    ("Agravo em execução", 0.45, GOLD_D, "reveza"),
    ("Embargos", 0.4, GOLD_D, "reveza")], total=1.0),
    caption="Estimativa a partir das provas recentes.")

# ---------------------------------------------------------------------
H1("O mapa dos recursos", "mapa", kicker="Introdução · Qual instrumento para qual decisão")
table([["Instrumento", "Contra o quê", "Prazo", "Onde está"],
       ["<b>Apelação</b>", "Sentenças definitivas (condenação, absolvição) e decisões com força de definitiva", "5 dias + 8 de razões", "CPP, arts. 593 a 603"],
       ["<b>RESE</b>", "Decisões interlocutórias listadas no art. 581 (rejeição da denúncia, pronúncia, prisão)", "5 dias + 2 de razões", "CPP, arts. 581 a 592"],
       ["<b>Agravo em execução</b>", "Decisões do juiz da execução penal", "5 dias", "LEP, art. 197"],
       ["<b>Embargos de declaração</b>", "Ambiguidade, obscuridade, contradição ou omissão", "2 dias", "CPP, arts. 382 e 619"],
       ["<b>Embargos infringentes</b>", "Acórdão não unânime desfavorável ao réu, na 2ª instância", "10 dias", "CPP, art. 609, par. único"],
       ["<b>Revisão criminal</b>", "Condenação transitada em julgado", "A qualquer tempo", "CPP, arts. 621 a 631"],
       ["<b>Habeas corpus</b>", "Ameaça ou violência à liberdade de locomoção", "A qualquer tempo", "CF, art. 5º, LXVIII; CPP, arts. 647 a 667"]],
      [0.2, 0.44, 0.16, 0.2])
callout("mem", ["Regra de bolso: <b>sentença</b> (o juiz julgou o mérito) → <b>apelação</b>. <b>Decisão no meio do caminho</b> que está no "
                "art. 581 → <b>RESE</b>. <b>Execução da pena</b> → <b>agravo</b>. Já <b>transitou em julgado</b> e o réu foi condenado → "
                "<b>revisão criminal</b>. <b>Liberdade em risco</b>, a qualquer momento → <b>habeas corpus</b>."])
