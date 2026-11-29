# -*- coding: utf-8 -*-
# INTRODUÇÃO
opener("§", "Introdução", "Antes de abrir<br/>o dossiê",
       ["O Direito do Trabalho diz quais são os direitos. O Processo do Trabalho diz como cobrá-los: onde entrar com a ação, "
        "o que acontece na audiência, quem prova o quê, como recorrer e como transformar a sentença em dinheiro.",
        "É uma matéria de prazos e de regras próprias. A FGV gosta de misturar a regra da CLT com a do CPC para ver se você "
        "sabe qual vale na Justiça do Trabalho."],
       [("Como usar este guia", "como-usar"), ("O peso de cada tema na prova", "peso"),
        ("As três ideias que explicam a matéria", "ideias")],
       "doc", "Introdução", "intro")

H1("Como usar este guia", "como-usar", kicker="Introdução")
P("Este guia cobre os temas de <b>Processo do Trabalho</b> que você listou, na ordem em que eles aparecem na vida de uma "
  "reclamação trabalhista: primeiro, <b>onde</b> e <b>por qual rito</b> a ação corre; depois, os <b>atos</b> e as <b>despesas</b> do "
  "processo; em seguida, a <b>audiência</b> e as <b>provas</b>; os <b>recursos</b>; a <b>execução</b>; e, por fim, os "
  "<b>procedimentos especiais</b> (acordo extrajudicial, mandado de segurança, ação de cumprimento e outros).", "lead")
P("O texto é <b>objetivo</b>: cada tema traz o conceito, a explicação e o que a FGV cobra. Os temas mais importantes continuam "
  "explicados em camadas, porque Processo do Trabalho é uma matéria de <b>prazos e exceções</b> (8 dias, 5 dias, 48 horas, "
  "40 salários mínimos…), e prazo decorado sem sentido some da memória na hora da prova.")
H3("A ordem de leitura de cada tema")
N(["<b>O conceito, em palavras simples</b>: o que é e para que serve.",
   "<b>A comparação do cotidiano</b>, na caixa <font name=\"UI-SB\" size=\"7.6\" color=\"#8A6A2F\">%s</font>, "
   "com cada personagem entre aspas." % sp("PARA ENTENDER · QUEM É QUEM"),
   "<b>A explicação técnica</b>: o artigo da CLT, a súmula do TST, os prazos e as exceções.",
   "<b>O caso prático</b>, na caixa <font name=\"UI-SB\" size=\"7.6\" color=\"#24272E\">%s</font>, em geral fictício (e avisado)." % sp("CASO PRÁTICO"),
   "<b>O julgado narrado</b>, na caixa <b>O TST JÁ DECIDIU</b> ou <font name=\"UI-SB\" size=\"7.6\" color=\"#2F4858\">%s</font>." % sp("O STF JÁ DECIDIU"),
   "<b>As correntes</b>, na caixa <font name=\"UI-SB\" size=\"7.6\" color=\"#5E4B7A\">%s</font>, quando há divergência que a prova explora." % sp("CORRENTES DE ENTENDIMENTO")])
H3("As outras caixas")
desc = {"key": "o ponto central do tema, a frase que você leva para a prova.",
        "ex": "uma situação rápida que mostra a regra funcionando.",
        "fgv": "como o tema aparece na prova e a pegadinha mais comum.",
        "corr": "uma correção do seu mapa de estudo ou de um engano comum.",
        "upd": "mudança recente na lei ou na jurisprudência.",
        "mem": "macetes, siglas e números para decorar.",
        "low": "conteúdo que a OAB quase não cobra, explicado de forma curta."}
for k in ["key", "ex", "fgv", "corr", "upd", "mem", "low"]:
    edge, bg, label = KIND[k]
    B('<font name="UI-SB" size="7.6" color="%s">%s</font>  —  %s' % (edge, sp(label), desc[k]))
H3("A parte interativa")
B("O <b>sumário</b> e os itens de cada abertura de capítulo são clicáveis. O link <b>SUMÁRIO ↑</b> fica no alto de toda página.")
B("Cada capítulo termina com <b>flashcards</b> em forma de carta de baralho. Toque na carta para ver o verso, no fim do guia.")
callout("key", ["Aviso honesto: leis e julgados mudam. Os casos marcados como fictícios foram criados para ensinar; as súmulas, OJs "
                "e julgados do TST e do STF são reais e estão contados de forma simplificada. Este guia é material de estudo e não "
                "substitui a leitura da CLT."])

# ---------------------------------------------------------------------
H1("O peso de cada tema na prova", "peso", kicker="Introdução · Conferência do seu mapa")
P("Você acertou o número: <b>Processo do Trabalho tem 5 questões</b> na 1ª fase, separadas das 5 de Direito do Trabalho. "
  "Também acertou os temas: os seis grupos que você listou cobrem praticamente tudo o que a FGV pergunta. O ajuste está na "
  "<b>ordem</b>. Nas provas do 35º ao 45º Exame, o assunto que mais apareceu foi <b>recursos</b>, e não audiência.")
table([["Tema do seu mapa", "Peso real", "Comentário"],
       ["Recursos (RO, agravos, adesivo, preparo, cabimento, prazos)", '<font color="#7A1E2A"><b>ALTÍSSIMA</b></font>', "O campeão: cerca de 15 questões em 11 provas. Quase toda prova tem uma."],
       ["Execução e liquidação (cálculos, preclusão, garantia, embargos, Fazenda)", '<font color="#7A1E2A"><b>ALTA</b></font>', "Cerca de 11 questões em 11 provas. Prazos de 48 horas, 5 e 8 dias."],
       ["Competência e ritos (material, territorial, exceções, sumaríssimo)", '<font color="#7A1E2A"><b>ALTA</b></font>', "Cerca de 10 questões. A FGV adora perguntar se o caso é da Justiça do Trabalho."],
       ["Audiência e prova (ausência, revelia, confissão, ônus, perícia, testemunha)", '<font color="#7A1E2A"><b>ALTA</b></font>', "Cerca de 9 questões. Arquivamento × revelia é a pegadinha clássica."],
       ["Atos e despesas (custas, gratuidade, compensação, honorários, má-fé)", '<font color="#A9874F"><b>MÉDIA A ALTA</b></font>', "Cresceu depois da Reforma de 2017 e da ADI 5.766 (gratuidade)."],
       ["Procedimentos e ações (acordo extrajudicial, MS, ação de cumprimento)", '<font color="#A9874F"><b>MÉDIA</b></font>', "Acordo extrajudicial é o mais cobrado. Inclua o inquérito para falta grave."]],
      [0.42, 0.19, 0.39])
callout("corr", [
    "Seu mapa está certo nos temas. Três ajustes:",
    "- <b>A ordem de prioridade</b>: recursos em primeiro lugar, execução em segundo, competência e audiência logo depois.",
    "- <b>\"Atos e despesas\"</b> inclui também os <b>prazos processuais</b> (dias úteis, recesso) e o <b>jus postulandi</b> "
    "(a parte pode litigar sem advogado, com limites). Os dois estão no Capítulo II.",
    "- <b>Procedimentos</b>: além dos três que você citou, entram o <b>inquérito para apuração de falta grave</b> e, de forma curta, "
    "a <b>ação rescisória</b> e o <b>dissídio coletivo</b>.",
    "O peso vem da contagem de cursos preparatórios sobre as provas recentes, não de estatística oficial da FGV. Use-o para "
    "decidir a ordem de estudo, não para pular temas."])
ill("Onde estão as 5 questões, em média", 150, bars_fn([
    ("Recursos", 1.0, OX, "≈ 15 em 11 provas"),
    ("Execução e liquidação", 0.73, OX, "≈ 11"),
    ("Competência e ritos", 0.67, OX, "≈ 10"),
    ("Audiência e prova", 0.6, GOLD_D, "≈ 9"),
    ("Despesas e honorários", 0.45, GOLD_D, "frequente"),
    ("Procedimentos especiais", 0.35, HX("#8B8F97"), "reveza")], total=1.0),
    caption="Contagem aproximada do 35º ao 45º Exame. As duas últimas linhas são estimativas.")

# ---------------------------------------------------------------------
H1("As três ideias que explicam a matéria", "ideias", kicker="Introdução · O espírito do Processo do Trabalho")
P("Quase toda regra do Processo do Trabalho nasce de uma destas três ideias. Quando não lembrar a regra, pergunte qual delas "
  "está em jogo.")
H3("1. A CLT primeiro; o CPC só para preencher buracos")
P("O processo do trabalho tem regras próprias na CLT. O CPC só se aplica quando a CLT for <b>omissa</b> e a regra do CPC for "
  "<b>compatível</b> com o processo do trabalho (art. 769 da CLT e art. 15 do CPC). Na execução, antes do CPC vem a Lei de "
  "Execução Fiscal, a Lei 6.830/1980 (art. 889 da CLT).")
callout("ana", [
    "Pense na CLT como a <b>receita da casa</b> e no CPC como o <b>livro de receitas</b> da biblioteca.",
    "- <b>\"A receita da casa\"</b> (CLT) manda: 8 dias para recorrer. Ponto final, não se consulta o livro.",
    "- <b>\"O livro de receitas\"</b> (CPC) só entra quando a receita da casa não fala nada sobre um passo, e desde que o passo "
    "do livro não estrague o prato. Por isso o recurso trabalhista é de 8 dias, e não de 15."])
H3("2. Simplicidade, oralidade e rapidez")
P("O processo do trabalho foi pensado para o trabalhador que, muitas vezes, nem tem advogado. Daí vêm a audiência concentrada, a "
  "defesa oral, as decisões interlocutórias que não se recorrem na hora, os prazos curtos e a <b>conciliação</b> como objetivo "
  "permanente: o juiz é obrigado a propor acordo pelo menos duas vezes.")
H3("3. Proteção, mas sem desequilíbrio")
P("A desigualdade entre as partes aparece no processo: o empregador paga <b>depósito recursal</b> para recorrer, e o empregado não; "
  "a ausência do reclamante gera arquivamento, mas a do reclamado gera revelia. Desde a Reforma de 2017, porém, o empregado "
  "também responde por <b>custas</b>, <b>honorários</b> e <b>má-fé</b>, dentro dos limites que o STF fixou na ADI 5.766.")
callout("mem", ["Prazo geral de recurso: <b>8 dias</b>. Embargos de declaração: <b>5 dias</b>. Recurso extraordinário: <b>15 dias</b>. "
                "Prazos contados em <b>dias úteis</b> (art. 775)."])
