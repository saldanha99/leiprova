# -*- coding: utf-8 -*-
# CAPÍTULO VI — O RITO SUMARÍSSIMO
opener("VI", "Capítulo VI", "O rito<br/>sumaríssimo",
       ["Quando nenhum acordo resolve, começa o processo. No Juizado, ele é <b>sumaríssimo</b>: denúncia oral, citação pessoal e uma "
        "<b>única audiência</b> em que tudo acontece, da defesa à sentença.",
        "A FGV cobra a <b>citação</b> (no Juizado não há citação por edital) e a ordem da audiência, em que a defesa fala <b>antes</b> de o "
        "juiz receber a denúncia."],
       [("A denúncia oral", "c6-den"), ("Citação e intimação", "c6-cit"), ("A audiência de instrução e julgamento", "c6-aij"),
        ("Flashcards do capítulo", "fc6")],
       "bolt", "Cap. VI · Rito sumaríssimo", "cap6")

# ---------------------------------------------------------------------
H1("A denúncia oral", "c6-den", kicker="Capítulo VI · Lei 9.099/1995, art. 77")
H2("Sem acordo, o MP acusa", "c6-den-a", "media")
P("Não havendo aplicação de pena, pela ausência do autor do fato ou pela não ocorrência da transação, o MP oferecerá ao juiz, de imediato, "
  "<b>denúncia oral</b>, se não houver necessidade de diligências imprescindíveis (art. 77).")
B("Para oferecer a denúncia, <b>dispensa-se o exame de corpo de delito</b> quando a materialidade estiver aferida por <b>boletim médico</b> ou "
  "prova equivalente (art. 77, § 1º).")
B("Se a <b>complexidade</b> ou as circunstâncias do caso não permitirem a denúncia, o MP pede que as peças sejam enviadas ao <b>juízo comum</b> "
  "(art. 77, § 2º). Na ação privada, a <b>queixa</b> também pode ser oral (§ 3º).")
callout("pal", ["<b>Denúncia oral</b>: o promotor fala a acusação na audiência, e ela é reduzida a termo (escrita de forma resumida). "
                "<b>Boletim médico</b> é o atendimento do pronto-socorro, que basta para provar uma lesão leve, sem a perícia formal do IML."])
callout("caso", ["Agora imagine que Rafael recusou a composição e também a transação. Lúcia já tinha representado pela lesão leve. Na própria "
                 "audiência, o promotor oferece <b>denúncia oral</b>, usando o atendimento do pronto-socorro como prova da lesão. Quanto ao "
                 "<b>dano</b>, que é de ação privada, só Lúcia pode acusar, por <b>queixa</b>, dentro de 6 meses."], title="CASO-GUIA · LÚCIA × RAFAEL")
conceito("Sem acordo, o MP oferece <b>denúncia oral</b>; o boletim médico supre o exame de corpo de delito. Caso complexo vai ao "
         "<b>juízo comum</b>.")

# ---------------------------------------------------------------------
H1("Citação e intimação", "c6-cit", kicker="Capítulo VI · Lei 9.099/1995, arts. 66 a 68")
H2("Citação sempre pessoal", "c6-cit-a", "media")
P("A citação será <b>pessoal</b> e far-se-á no próprio Juizado, sempre que possível, ou por mandado (art. 66). Não encontrado o acusado para "
  "ser citado, o juiz encaminhará as peças ao <b>juízo comum</b> (art. 66, parágrafo único).")
callout("pal", ["<b>Citação</b> é o ato que avisa o acusado de que ele está sendo processado. <b>Intimação</b> é o aviso de qualquer outro ato (uma "
                "audiência, uma decisão). No Juizado, a citação tem de ser <b>pessoal</b>: se o acusado sumiu, o caso sai do Juizado, porque "
                "o rito rápido não combina com a citação por <b>edital</b> (publicada no jornal oficial)."])
B("A <b>intimação</b> pode ser feita por <b>correspondência com aviso de recebimento</b> pessoal (art. 67). Esse meio vale para a intimação, "
  "e não para a citação.")
callout("caso", ["<b>Questão do 38º Exame, em resumo.</b> Luciane move queixa por injúria contra Jorge, que não foi encontrado em casa porque está "
                 "morando temporariamente com a mãe na cidade vizinha, em endereço conhecido. As alternativas: citação pelo chefe do serviço, "
                 "por hora certa, por <b>carta precatória</b> ou por AR. Como o endereço é conhecido e a citação deve ser <b>pessoal</b>, o "
                 "caminho é a <b>carta precatória</b>, para que o oficial de justiça da outra comarca cite Jorge. Ele não estava se ocultando "
                 "(o que afasta a hora certa), e o AR serve para intimação."])
callout("pal", ["<b>Carta precatória</b> é o pedido de um juiz a outro, de outra comarca, para que cumpra um ato lá, como citar alguém. "
                "<b>Citação por hora certa</b> é a usada quando o acusado se <b>esconde</b> do oficial de justiça."])
conceito("No Juizado, a citação é <b>pessoal</b> (no Juizado ou por mandado, inclusive por precatória). Não encontrado o acusado, o caso vai ao "
         "<b>juízo comum</b>: não há citação por edital. A <b>intimação</b> pode ser por carta com AR.")

# ---------------------------------------------------------------------
H1("A audiência de instrução e julgamento", "c6-aij", kicker="Capítulo VI · Lei 9.099/1995, arts. 78 a 81")
H2("Tudo num só ato", "c6-aij-a", "media")
P("Aberta a audiência, será dada a palavra ao defensor para <b>responder à acusação</b>, após o que o juiz <b>receberá, ou não</b>, a denúncia "
  "ou queixa; havendo recebimento, serão ouvidas a vítima e as testemunhas de acusação e defesa, interrogado o acusado, se presente, "
  "passando-se imediatamente aos debates orais e à prolação da sentença (art. 81).")
ill("A ordem da audiência do Juizado", 82, steps([
    ("Defesa responde", "antes de tudo"),
    ("Juiz recebe ou rejeita", "a denúncia ou queixa"),
    ("Vítima e testemunhas", "acusação, depois defesa"),
    ("Interrogatório", "o acusado fala por último"),
    ("Sentença", "no mesmo ato")]),
    caption="O detalhe que mais cai: a defesa fala ANTES de o juiz decidir se recebe a acusação.")
B("Se não houve tentativa de composição e de transação antes, elas são <b>renovadas</b> no início da audiência (art. 79).")
B("Todas as provas são produzidas na audiência; o juiz pode limitar as excessivas, impertinentes ou protelatórias (art. 81, § 1º).")
B("Nenhum ato será adiado; o juiz pode determinar a <b>condução coercitiva</b> de quem deva comparecer (art. 80).")
B("A sentença <b>dispensa o relatório</b>, mencionando os elementos de convicção do juiz (art. 81, § 3º).")
callout("pal", ["<b>Responder à acusação</b> antes do recebimento é uma garantia: a defesa tenta convencer o juiz a nem aceitar a denúncia. "
                "<b>Relatório</b> é a parte da sentença que resume o processo; no Juizado, ela pode ser pulada."])
callout("fgv", ["Se o juiz <b>rejeitar</b> a denúncia ou a queixa nessa audiência, o recurso é a <b>apelação</b> do art. 82, em 10 dias, e não o RESE. "
                "Foi exatamente o caso do 40º Exame: queixa por exercício arbitrário das próprias razões, rejeitada na audiência de instrução. "
                "O detalhe está no próximo capítulo."])
conceito("Audiência única: a <b>defesa responde</b>, o juiz <b>recebe ou rejeita</b>, ouvem-se vítima e testemunhas, interroga-se o acusado, e "
         "seguem debates e <b>sentença</b>, que dispensa o relatório.")

flashcards("fc6", [
    ("A denúncia no Juizado precisa ser escrita?",
     "<b>Não</b>. Pode ser <b>oral</b> (art. 77)."),
    ("O que substitui o exame de corpo de delito para a denúncia no Juizado?",
     "O <b>boletim médico</b> ou prova equivalente (art. 77, § 1º)."),
    ("Existe citação por edital no Juizado?",
     "<b>Não</b>. Não encontrado o acusado, o caso vai ao <b>juízo comum</b> (art. 66, par. único)."),
    ("A carta com AR serve para citar no Juizado?",
     "<b>Não</b>. Serve para <b>intimar</b> (art. 67); a citação é pessoal."),
    ("No Juizado, a defesa fala antes ou depois do recebimento da denúncia?",
     "<b>Antes</b> (art. 81)."),
    ("A sentença do Juizado precisa de relatório?",
     "<b>Não</b> (art. 81, § 3º)."),
])
