# -*- coding: utf-8 -*-
# INTRODUÇÃO
opener("§", "Introdução", "Antes de abrir<br/>o dossiê",
       ["O Direito do Trabalho diz quais são os direitos. O Processo do Trabalho diz como cobrá-los: onde entrar com a ação, "
        "o que acontece na audiência, quem prova o quê, como recorrer e como transformar a sentença em dinheiro.",
        "É uma matéria de prazos e de regras próprias. A FGV gosta de misturar a regra da CLT com a do CPC para ver se você "
        "sabe qual vale na Justiça do Trabalho."],
       [("Como usar este guia", "como-usar"), ("Pequeno dicionário do processo", "dic"), ("O peso de cada tema na prova", "peso"),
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
desc = {"pal": "os termos jurídicos traduzidos para o português do dia a dia, com exemplo.",
        "key": "o ponto central do tema, a frase que você leva para a prova.",
        "ex": "uma situação rápida que mostra a regra funcionando.",
        "fgv": "como o tema aparece na prova e a pegadinha mais comum.",
        "corr": "uma correção do seu mapa de estudo ou de um engano comum.",
        "upd": "mudança recente na lei ou na jurisprudência.",
        "mem": "macetes, siglas e números para decorar.",
        "low": "conteúdo que a OAB quase não cobra, explicado de forma curta."}
for k in ["pal", "key", "ex", "fgv", "corr", "upd", "mem", "low"]:
    edge, bg, label = KIND[k]
    B('<font name="UI-SB" size="7.6" color="%s">%s</font>  —  %s' % (edge, sp(label), desc[k]))
H3("A parte interativa")
B("O <b>sumário</b> e os itens de cada abertura de capítulo são clicáveis. O link <b>SUMÁRIO ↑</b> fica no alto de toda página.")
B("Cada capítulo termina com <b>flashcards</b> em forma de carta de baralho. Toque na carta para ver o verso, no fim do guia.")
callout("key", ["Aviso honesto: leis e julgados mudam. Os casos marcados como fictícios foram criados para ensinar; as súmulas, OJs "
                "e julgados do TST e do STF são reais e estão contados de forma simplificada. Este guia é material de estudo e não "
                "substitui a leitura da CLT."])

# ---------------------------------------------------------------------
# ---------------------------------------------------------------------
H1("Pequeno dicionário do processo", "dic", kicker="Introdução · Para quem está vendo o Processo do Trabalho pela primeira vez")
P("O Processo do Trabalho tem vocabulário próprio, e muita questão derruba o candidato só porque ele não entendeu uma palavra. Leia esta "
  "página antes de começar e volte a ela sempre que um termo travar a leitura.", "lead")
table([["Termo", "O que quer dizer", "Exemplo"],
       ["<b>Reclamação trabalhista</b>", "O nome da <b>ação</b> na Justiça do Trabalho", "Ana entra com reclamação pedindo horas extras"],
       ["<b>Reclamante</b> / <b>reclamado</b>", "Quem <b>processa</b> / quem <b>é processado</b>", "Ana (reclamante) contra a Loja X (reclamada)"],
       ["<b>Vara</b>, <b>TRT</b> e <b>TST</b>", "Primeira instância (juiz), segunda (Tribunal Regional) e o tribunal superior em Brasília", "Sentença da Vara, recurso ao TRT"],
       ["<b>Rito</b>", "O <b>roteiro</b> que o processo segue, conforme o valor da causa", "Até 40 salários mínimos: sumaríssimo"],
       ["<b>Jus postulandi</b>", "O direito de a parte atuar <b>sem advogado</b>", "Ana vai sozinha à Vara e faz a reclamação verbal"],
       ["<b>Preposto</b>", "A pessoa que <b>representa a empresa</b> na audiência", "A gerente vai à audiência em nome da loja"],
       ["<b>Revelia</b> / <b>confissão ficta</b>", "Revelia: o réu <b>não se defende</b>. Confissão ficta: os fatos do autor são <b>presumidos verdadeiros</b>", "A loja falta à audiência e perde as horas extras"],
       ["<b>Ônus da prova</b>", "O encargo de <b>provar</b> o que se alega", "Ana prova as horas extras; a loja, o pagamento"],
       ["<b>Sucumbência</b>", "<b>Perder</b> o pedido; quem perde paga honorários ao advogado da outra parte", "Perdeu o pedido de dano moral"],
       ["<b>Custas</b> / <b>depósito recursal</b>", "Custas: taxa do processo (2%). Depósito: <b>dinheiro que a empresa deposita</b> para poder recorrer", "A loja deposita para apresentar recurso ordinário"],
       ["<b>Deserção</b>", "O recurso <b>não é julgado</b> porque faltou pagar custas ou depósito", "A loja esqueceu o depósito: recurso deserto"],
       ["<b>Preclusão</b>", "Perder a chance de fazer algo porque o <b>prazo passou</b>", "Não impugnou os cálculos em 8 dias"],
       ["<b>Liquidação</b> / <b>execução</b>", "Liquidação: <b>calcular</b> quanto é devido. Execução: <b>cobrar à força</b>", "Conta de R$ 30.000; penhora da conta da loja"],
       ["<b>Penhora</b>", "<b>Reservar bens</b> do devedor para pagar a dívida", "Bloqueio do dinheiro no banco"],
       ["<b>Precatório</b> / <b>RPV</b>", "As formas de o <b>poder público</b> pagar condenações: fila anual / pagamento rápido do valor pequeno", "A Prefeitura paga por RPV em 60 dias"]],
      [0.24, 0.46, 0.30])
callout("pal", ["Ao longo do guia, a caixa <b>EM PALAVRAS SIMPLES</b> repete essa tradução no ponto em que o termo aparece, sempre com um "
                "exemplo. Se a regra técnica parecer difícil, leia primeiro essa caixa e só depois volte à regra."])
H1("O peso de cada tema na prova", "peso", kicker="Introdução · Levantamento das 10 últimas provas")
P("Para medir o peso de cada tema, foram lidas as <b>50 questões</b> de Processo do Trabalho das <b>10 últimas provas</b> da 1ª fase, "
  "do <b>38º ao 47º Exame</b> (julho de 2023 a setembro de 2026). A prova é a mesma no Brasil inteiro, e a matéria tem <b>5 questões</b> "
  "em toda prova, separadas das 5 de Direito do Trabalho.")
table([["Tema", "Questões", "Provas", "Peso"],
       ["Recursos (RO, adesivo, agravos, preparo, cabimento)", "<b>10</b>", "8 de 10", '<font color="#7A1E2A"><b>ALTÍSSIMA</b></font>'],
       ["Atos e despesas (custas, gratuidade, honorários, má-fé, horários, prazos)", "<b>10</b>", "7 de 10", '<font color="#7A1E2A"><b>ALTA</b></font>'],
       ["Execução e liquidação", "<b>9</b>", "7 de 10", '<font color="#7A1E2A"><b>ALTA</b></font>'],
       ["Audiência e prova (ausências, ônus, perícia, testemunha)", "<b>9</b>", "7 de 10", '<font color="#7A1E2A"><b>ALTA</b></font>'],
       ["Competência e ritos", "<b>7</b>", "5 de 10", '<font color="#A9874F"><b>MÉDIA A ALTA</b></font>'],
       ["Procedimentos (acordo extrajudicial, MS, ação de cumprimento)", "<b>5</b>", "4 de 10", '<font color="#A9874F"><b>MÉDIA</b></font>']],
      [0.5, 0.13, 0.15, 0.22])
callout("fgv", [
    "<b>Os assuntos que mais se repetiram:</b>",
    "- <b>Recurso adesivo</b>: 4 vezes (39º, 42º, 46º e 47º). Cabe no processo do trabalho, no prazo das contrarrazões, e segue a sorte do principal.",
    "- <b>Acordo extrajudicial</b>: 3 vezes (38º, 42º e 47º). Petição conjunta, advogados distintos, e o juiz não é obrigado a homologar.",
    "- <b>Execução contra a Fazenda</b>: 2 vezes (39º e 43º). Sem garantia do juízo e com 30 dias para embargar.",
    "- <b>Recurso no dissídio coletivo</b>: 2 vezes (38º e 45º). Recurso ordinário ao TST, em 8 dias."])
callout("corr", [
    "O levantamento confirma a ordem do guia, com um ajuste: <b>atos e despesas</b> (custas, gratuidade, honorários periciais, má-fé, "
    "horário dos atos) empatou com recursos e sobe para <b>alta</b>. Competência e ritos fica logo abaixo.",
    "Os números vêm da leitura de cada questão (enunciado e alternativas) no acervo público das provas. A classificação por tema é deste guia, e não da FGV: uma questão que mistura dois temas foi contada só no tema central."])
ill("Questões de Processo do Trabalho nas 10 últimas provas (38º a 47º)", 150, bars_fn([
    ("Recursos", 1.0, OX, "10 questões"),
    ("Atos e despesas", 1.0, OX, "10 questões"),
    ("Execução e liquidação", 0.9, OX, "9 questões"),
    ("Audiência e prova", 0.9, OX, "9 questões"),
    ("Competência e ritos", 0.7, GOLD_D, "7 questões"),
    ("Procedimentos especiais", 0.5, GOLD_D, "5 questões")], total=1.0),
    caption="Contagem das 50 questões do 38º ao 47º Exame, pelo tema central de cada uma.")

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
