# -*- coding: utf-8 -*-
# INTRODUÇÃO
opener("§", "Introdução", "Antes de abrir<br/>o dossiê",
       ["Recurso é o pedido para que a decisão seja revista, em regra por um órgão superior, dentro do mesmo processo. No processo "
        "penal, ele é a principal ferramenta da defesa contra uma condenação ou uma prisão injusta.",
        "Ao lado dos recursos, estão duas ações autônomas que a FGV adora: a revisão criminal, que desfaz a condenação já transitada "
        "em julgado, e o habeas corpus, que protege a liberdade de locomoção a qualquer tempo."],
       [("Como usar este guia", "como-usar"), ("Pequeno dicionário do recurso", "dic"), ("O peso do tema na prova", "peso"), ("O mapa dos recursos", "mapa")],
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
desc = {"pal": "os termos jurídicos traduzidos para o português do dia a dia, com exemplo.",
        "ana": "a comparação do cotidiano, com cada personagem entre aspas.",
        "caso": "um caso fictício, no formato das questões da FGV.",
        "stf": "o julgado narrado: o conflito e o que o tribunal decidiu.",
        "fgv": "como o tema aparece na prova e a pegadinha mais comum.",
        "corr": "uma correção de engano comum.",
        "cor": "quando há divergência que a prova explora.",
        "upd": "mudança recente na lei ou na jurisprudência.",
        "mem": "macetes, siglas e números para decorar.",
        "low": "conteúdo que a OAB quase não cobra, explicado de forma curta."}
for k in ["pal", "ana", "caso", "stf", "fgv", "corr", "cor", "upd", "mem", "low"]:
    edge, bg, label = KIND[k]
    B('<font name="UI-SB" size="7.6" color="%s">%s</font>  —  %s' % (edge, sp(label), desc[k]))
H3("A parte interativa")
B("O <b>sumário</b> e os itens de cada abertura de capítulo são clicáveis. O link <b>SUMÁRIO ↑</b> fica no alto de toda página.")
B("Cada capítulo termina com <b>flashcards</b> em forma de carta de baralho. Toque na carta para ver o verso, no fim do guia.")
callout("key", ["Aviso honesto: os casos práticos são fictícios, criados para ensinar. Os julgados são reais e estão contados de forma "
                "simplificada. Este guia é material de estudo e não substitui a leitura do CPP (arts. 574 a 667) e da LEP (art. 197)."])

# ---------------------------------------------------------------------
H1("Pequeno dicionário do recurso", "dic", kicker="Introdução · Para quem está vendo o processo penal pela primeira vez")
P("Recursos têm vocabulário próprio, e muita questão erra o candidato só porque ele não entendeu uma palavra. Leia esta página "
  "antes de começar e volte a ela sempre que um termo travar a leitura.", "lead")
table([["Termo", "O que quer dizer", "Exemplo"],
       ["<b>Sentença</b>", "A decisão do juiz que <b>resolve o caso</b>: condena ou absolve", "\"Condeno Pedro a 4 anos\""],
       ["<b>Decisão interlocutória</b>", "Decisão <b>no meio do caminho</b>, que não encerra o processo", "Receber a denúncia; decretar uma prisão"],
       ["<b>Acórdão</b>", "Decisão de um <b>tribunal</b>, tomada por vários julgadores (desembargadores ou ministros)", "\"Por 2 votos a 1, a turma mantém a condenação\""],
       ["<b>Trânsito em julgado</b>", "Quando <b>não cabe mais nenhum recurso</b>: a decisão \"fecha\" e vira definitiva", "Passou o prazo e ninguém recorreu"],
       ["<b>Preclusão</b>", "Perder a chance de fazer um ato porque o <b>momento passou</b>", "Apelar no 6º dia de um prazo de 5"],
       ["<b>Interpor</b> / <b>razões</b>", "Interpor é <b>apresentar</b> o recurso; razões são o <b>texto com os argumentos</b>", "\"Apelo\" (interposição) e, depois, a petição explicando por quê"],
       ["<b>Contrarrazões</b>", "A <b>resposta</b> da outra parte aos argumentos do recurso", "O MP responde à apelação da defesa"],
       ["<b>Juízo a quo</b> / <b>ad quem</b>", "<b>A quo</b>: o juiz que decidiu. <b>Ad quem</b>: o tribunal que vai julgar o recurso", "Juiz da 1ª Vara Criminal → Tribunal de Justiça"],
       ["<b>Conhecer</b> / <b>prover</b>", "Conhecer é <b>aceitar analisar</b> o recurso; prover é <b>dar razão</b> a quem recorreu", "\"Conheço do recurso e nego provimento\""],
       ["<b>De ofício</b>", "Por <b>iniciativa do próprio juiz</b>, sem que ninguém tenha pedido", "O juiz manda soltar o preso ao ver a ilegalidade"],
       ["<b>Pro reo</b> / <b>pro societate</b>", "A favor do <b>réu</b> / a favor da <b>acusação</b>", "A revisão criminal só existe pro reo"],
       ["<b>Denúncia</b> / <b>queixa</b>", "A peça que <b>começa a ação penal</b>: denúncia, feita pelo MP; queixa, pela vítima (ação privada)", "Denúncia por roubo; queixa por calúnia"],
       ["<b>Sucumbência</b>", "Ter <b>perdido</b> algo na decisão. É o que dá interesse para recorrer", "O réu condenado sucumbiu"],
       ["<b>Impetrar</b> / <b>paciente</b>", "Impetrar é <b>pedir</b> o habeas corpus; paciente é a pessoa <b>presa ou ameaçada</b>", "A mãe impetra HC em favor do filho preso"]],
      [0.22, 0.48, 0.30])
callout("pal", ["Ao longo do guia, a caixa <b>EM PALAVRAS SIMPLES</b> repete essa tradução no ponto em que o termo aparece, sempre com um "
                "exemplo. Se a regra técnica parecer difícil, leia primeiro essa caixa e só depois volte à regra."])

# ---------------------------------------------------------------------
H1("O peso do tema na prova", "peso", kicker="Introdução · Levantamento das 10 últimas provas")
P("Para medir o peso de cada tema, foram lidas as questões de Processo Penal das <b>10 últimas provas</b> da 1ª fase, do <b>38º ao 47º "
  "Exame</b> (julho de 2023 a setembro de 2026). A prova é <b>a mesma no Brasil inteiro</b>: o Exame de Ordem é unificado, e só a ordem das "
  "questões muda entre os tipos de caderno.")
B("Processo Penal teve <b>6 questões em todas as 10 provas</b> (numeração 63 a 68 no caderno tipo 1): 60 questões no total.")
B("Recursos e ações autônomas foram o ponto central de <b>10 dessas 60 questões</b>, e apareceram em <b>9 das 10 provas</b>. Conte com "
  "<b>1 questão</b> por prova, às vezes 2.")
table([["Tema", "Questões", "Onde caiu", "Peso"],
       ["<b>Apelação</b>", "<b>5</b> (+3 limítrofes)", "40º, 41º, 43º, 44º, 46º", '<font color="#7A1E2A"><b>ALTÍSSIMA</b></font>'],
       ["<b>Habeas corpus</b>", "<b>2</b> (+1 limítrofe)", "39º (recurso ordinário), 42º (HC de ofício)", '<font color="#7A1E2A"><b>ALTA</b></font>'],
       ["<b>Teoria geral</b>", "<b>1</b>", "42º (efeito extensivo)", '<font color="#A9874F"><b>MÉDIA</b></font>'],
       ["<b>Agravo em execução</b>", "<b>1</b>", "45º (indulto negado pelo juiz da execução)", '<font color="#A9874F"><b>MÉDIA</b></font>'],
       ["<b>Embargos infringentes</b>", "<b>1</b>", "47º (acórdão com voto vencido)", '<font color="#A9874F"><b>MÉDIA</b></font>'],
       ["<b>Revisão criminal</b>", "<b>0</b> (+2 limítrofes)", "41º e 45º, como alternativa", '<font color="#A9874F"><b>MÉDIA</b></font>'],
       ["<b>RESE</b>", "<b>0</b> (+1 limítrofe)", "47º (quebra da fiança); é alternativa nas questões de apelação", '<font color="#A9874F"><b>MÉDIA</b></font>']],
      [0.24, 0.2, 0.38, 0.18])
callout("fgv", [
    "<b>O padrão mais forte do levantamento:</b> a decisão que <b>rejeita a denúncia ou a queixa no Juizado</b> (JECrim) caiu em <b>3 das 10 "
    "provas</b> (40º, 44º e 46º). Nas três, a resposta é a <b>apelação</b> (Lei 9.099, art. 82), e o RESE aparece como alternativa errada.",
    "- O RESE quase não foi o ponto central, mas aparece como <b>pegadinha</b>: a FGV cobra justamente a fronteira entre apelação e RESE.",
    "- A revisão criminal aparece como <b>alternativa</b>: no 41º, a lei mais benéfica após o trânsito vai ao <b>juiz da execução</b> (Súmula 611), "
    "e não à revisão."])
callout("corr", [
    "Seu mapa está certo no essencial. O levantamento muda só um ponto e acrescenta outro:",
    "- <b>O RESE desce para média</b>: nenhuma questão das 10 provas teve o RESE como resposta central. Estude a lista do art. 581 para "
    "<b>não confundir</b> com a apelação, que é o que a FGV cobra.",
    "- <b>Revisão criminal e habeas corpus não são recursos</b>: são <b>ações autônomas de impugnação</b>. Por isso a revisão cabe depois do "
    "trânsito em julgado.",
    "Os números vêm da leitura das questões (enunciado e alternativas) no acervo público das provas. A classificação por tema é deste guia, e "
    "não da FGV. \"Limítrofe\" é a questão em que o recurso aparece, mas o ponto central é outro (fiança, nulidade, correlação)."])
ill("Questões de recursos nas 10 últimas provas (38º a 47º)", 160, bars_fn([
    ("Apelação", 5 / 5, OX, "5 questões"),
    ("Habeas corpus", 2 / 5, OX, "2 questões"),
    ("Teoria geral", 1 / 5, GOLD_D, "1 questão"),
    ("Agravo em execução", 1 / 5, GOLD_D, "1 questão"),
    ("Embargos", 1 / 5, GOLD_D, "1 questão"),
    ("Revisão criminal", 0.04, GOLD_D, "só como alternativa"),
    ("Recurso em sentido estrito", 0.04, GOLD_D, "só como alternativa")], total=1.0),
    caption="Contagem das questões cujo ponto central é o recurso ou a ação. Fonte: provas do 38º ao 47º Exame.")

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
