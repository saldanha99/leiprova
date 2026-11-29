# -*- coding: utf-8 -*-
# INTRODUÇÃO
opener("§", "Introdução", "Antes de abrir<br/>o dossiê",
       ["Direitos fundamentais são os direitos que a Constituição coloca acima de tudo: nem a lei, nem o governo, nem a maioria "
        "podem simplesmente apagá-los. Eles estão concentrados no Título II, do art. 5º ao art. 17.",
        "É o tema mais cobrado de Direito Constitucional na OAB. A FGV gosta de casos do cotidiano: a polícia que entra numa casa "
        "de madrugada, o cidadão que quer saber o que o governo guarda sobre ele, a pessoa que precisa de um remédio caro."],
       [("Como usar este guia", "como-usar"), ("O peso de cada tema na prova", "peso"),
        ("O mapa do Título II", "mapa")],
       "doc", "Introdução", "intro")

H1("Como usar este guia", "como-usar", kicker="Introdução")
P("Este guia cobre os temas de <b>direitos fundamentais</b> que você listou (remédios constitucionais, saúde, igualdade, "
  "nacionalidade, domicílio e liberdade profissional) e os que costumam aparecer junto com eles nas provas: a teoria geral, "
  "as liberdades, a privacidade e as garantias penais e processuais.", "lead")
P("Cada tema segue a mesma ordem: a <b>ideia simples</b>, a <b>comparação do cotidiano</b>, a <b>regra técnica</b> com o artigo "
  "da Constituição, o <b>caso prático</b>, o <b>julgado</b> do STF e, no fim, uma caixa nova:")
callout("fim", ["É o <b>conceito para fechar</b>: uma ou duas frases que resumem o tema inteiro, para você ler de novo na véspera "
                "e levar para a prova."])
H3("A ordem de leitura de cada tema")
N(["<b>O conceito, em palavras simples</b>: o que é e para que serve.",
   "<b>A comparação do cotidiano</b>, na caixa <font name=\"UI-SB\" size=\"7.6\" color=\"#8A6A2F\">%s</font>, "
   "com cada personagem entre aspas." % sp("PARA ENTENDER · QUEM É QUEM"),
   "<b>A explicação técnica</b>: o inciso, a súmula, a tese e as exceções.",
   "<b>O caso prático</b>, na caixa <font name=\"UI-SB\" size=\"7.6\" color=\"#24272E\">%s</font>, em geral fictício (e avisado)." % sp("CASO PRÁTICO"),
   "<b>O julgado narrado</b>, na caixa <font name=\"UI-SB\" size=\"7.6\" color=\"#2F4858\">%s</font>: qual era o conflito e o que o STF decidiu." % sp("O STF JÁ DECIDIU"),
   "<b>O conceito para fechar</b>, na caixa <font name=\"UI-SB\" size=\"7.6\" color=\"#7A1E2A\">%s</font>." % sp("CONCEITO PARA FECHAR")])
H3("As outras caixas")
desc = {"ex": "uma situação rápida que mostra a regra funcionando.",
        "fgv": "como o tema aparece na prova e a pegadinha mais comum.",
        "corr": "uma correção do seu mapa de estudo ou de um engano comum.",
        "cor": "quando há divergência que a prova explora.",
        "upd": "mudança recente na Constituição, na lei ou na jurisprudência.",
        "mem": "macetes, siglas e números para decorar.",
        "low": "conteúdo que a OAB quase não cobra, explicado de forma curta."}
for k in ["ex", "fgv", "corr", "cor", "upd", "mem", "low"]:
    edge, bg, label = KIND[k]
    B('<font name="UI-SB" size="7.6" color="%s">%s</font>  —  %s' % (edge, sp(label), desc[k]))
H3("A parte interativa")
B("O <b>sumário</b> e os itens de cada abertura de capítulo são clicáveis. O link <b>SUMÁRIO ↑</b> fica no alto de toda página.")
B("Cada capítulo termina com <b>flashcards</b> em forma de carta de baralho. Toque na carta para ver o verso, no fim do guia.")
callout("key", ["Aviso honesto: os casos marcados como fictícios foram criados para ensinar; os julgados do STF são reais e estão "
                "contados de forma simplificada. Este guia é material de estudo e não substitui a leitura do art. 5º."])

# ---------------------------------------------------------------------
H1("O peso de cada tema na prova", "peso", kicker="Introdução · Conferência do seu mapa")
P("Direito Constitucional tem, em média, <b>6 questões</b> na 1ª fase, e os <b>direitos fundamentais</b> costumam responder por "
  "<b>1 a 2</b> delas em toda prova. Os temas que você listou estão certos e são, de fato, os mais cobrados. O quadro confere o "
  "peso de cada um e acrescenta o que faltou.")
table([["Tema", "Peso real", "Comentário"],
       ["Remédios constitucionais (HC, MS, MI, HD, ação popular)", '<font color="#7A1E2A"><b>ALTÍSSIMA</b></font>', "O campeão. A FGV dá um caso e pergunta qual remédio cabe, quem pode propor e se precisa de advogado."],
       ["Nacionalidade", '<font color="#7A1E2A"><b>ALTA</b></font>', "Natos, naturalizados, cargos privativos e perda. A EC 131/2023 mudou a perda."],
       ["Inviolabilidade do domicílio e sigilos", '<font color="#7A1E2A"><b>ALTA</b></font>', "Dia × noite, flagrante, CPI e interceptação telefônica."],
       ["Igualdade", '<font color="#7A1E2A"><b>ALTA</b></font>', "Ações afirmativas, concursos (idade, altura, tatuagem) e discriminação."],
       ["Liberdades (expressão, religião, reunião, associação)", '<font color="#7A1E2A"><b>ALTA</b></font>', "Faltou no seu mapa. Reunião e associação caem muito, pela letra do art. 5º."],
       ["Liberdade profissional", '<font color="#A9874F"><b>MÉDIA</b></font>', "Exame da OAB, jornalista, músico e anuidade de conselho."],
       ["Saúde e direitos sociais", '<font color="#A9874F"><b>MÉDIA</b></font>', "Responsabilidade dos entes e medicamentos (Temas 6, 793 e 1.234)."],
       ["Garantias penais e processuais", '<font color="#A9874F"><b>MÉDIA</b></font>', "Faltou no seu mapa. Júri, presunção de inocência, prisão civil, provas ilícitas."],
       ["Teoria geral (eficácia, tratados, dimensões)", '<font color="#A9874F"><b>MÉDIA</b></font>', "Tratados de direitos humanos (§ 3º) e eficácia horizontal."]],
      [0.4, 0.17, 0.43])
callout("corr", [
    "Seu mapa está certo, com três ajustes:",
    "- <b>Faltaram as liberdades</b> do art. 5º (expressão, religião, reunião e associação) e as <b>garantias penais e processuais</b> "
    "(júri, presunção de inocência, prisão civil). Estão nos Capítulos III e V.",
    "- <b>\"Saúde\"</b> é cobrada dentro dos <b>direitos sociais</b> (art. 6º) e, quase sempre, pela jurisprudência do STF sobre "
    "medicamentos. Ela aparece menos que os outros temas da lista.",
    "- <b>\"Domicílio\"</b> anda junto com os <b>sigilos</b> (correspondência, dados, comunicações telefônicas) e com os limites "
    "da <b>CPI</b>. Os três ficam no Capítulo IV.",
    "Os <b>direitos políticos</b> (arts. 14 a 16) também estão no Título II, mas formam um tema próprio e ficaram de fora deste guia.",
    "O peso vem da análise de provas recentes feita por cursos preparatórios, não de estatística oficial da FGV."])
ill("Onde estão as questões de direitos fundamentais", 160, bars_fn([
    ("Remédios constitucionais", 1.0, OX, "quase toda prova"),
    ("Nacionalidade", 0.75, OX, "frequente"),
    ("Domicílio e sigilos", 0.7, OX, "frequente"),
    ("Igualdade e liberdades", 0.7, OX, "frequente"),
    ("Saúde e direitos sociais", 0.45, GOLD_D, "reveza"),
    ("Liberdade profissional", 0.4, GOLD_D, "reveza"),
    ("Garantias e teoria geral", 0.45, HX("#8B8F97"), "reveza")], total=1.0),
    caption="Estimativa a partir das provas recentes. Os três últimos grupos disputam a mesma vaga.")

# ---------------------------------------------------------------------
H1("O mapa do Título II", "mapa", kicker="Introdução · Onde está cada direito")
table([["Capítulo do Título II", "Artigos", "O que contém", "Neste guia"],
       ["I · Direitos e deveres individuais e coletivos", "Art. 5º", "Vida, igualdade, liberdades, privacidade, propriedade, garantias e remédios", "Caps. I a VI"],
       ["II · Direitos sociais", "Arts. 6º a 11", "Saúde, educação, trabalho, moradia, previdência", "Cap. VII"],
       ["III · Nacionalidade", "Arts. 12 e 13", "Natos, naturalizados, perda", "Cap. VIII"],
       ["IV · Direitos políticos", "Arts. 14 a 16", "Voto, elegibilidade, inelegibilidade", "Fora deste guia"],
       ["V · Partidos políticos", "Art. 17", "Criação e autonomia dos partidos", "Fora deste guia"]],
      [0.32, 0.13, 0.37, 0.18])
callout("mem", ["O art. 5º tem <b>79 incisos</b>. Ninguém precisa decorar todos: este guia seleciona os que a FGV cobra. Uma dica "
                "de leitura: os incisos andam em blocos (liberdades, privacidade, propriedade, garantias penais, garantias processuais, "
                "remédios). Saber o <b>bloco</b> ajuda a encontrar a resposta."])
