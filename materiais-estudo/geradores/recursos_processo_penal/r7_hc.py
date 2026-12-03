# -*- coding: utf-8 -*-
# CAPÍTULO VII — HABEAS CORPUS
opener("VII", "Capítulo VII", "Habeas<br/>corpus",
       ["O habeas corpus é a ação constitucional que protege a <b>liberdade de locomoção</b>: o direito de ir, vir e ficar. Cabe "
        "sempre que alguém sofre ou está ameaçado de sofrer violência ou coação por <b>ilegalidade ou abuso de poder</b>.",
        "É a ação mais democrática do processo: qualquer pessoa pode impetrá-la, sem advogado e sem custas. A FGV cobra as hipóteses "
        "do art. 648, a legitimidade, as súmulas que vedam o HC e a competência."],
       [("Natureza e espécies", "c7-nat"), ("Cabimento: o art. 648", "c7-cab"), ("Quando não cabe", "c7-nao"),
        ("Legitimidade e procedimento", "c7-leg"), ("Competência e recursos", "c7-comp"), ("Flashcards do capítulo", "fc7")],
       "chainbreak", "Cap. VII · Habeas corpus", "cap7")

# ---------------------------------------------------------------------
H1("Natureza e espécies", "c7-nat", kicker="Capítulo VII · CF, art. 5º, LXVIII; CPP, arts. 647 a 667")
H2("Uma ação, não um recurso", "c7-nat-a", "alta")
P("Conceder-se-á habeas corpus sempre que alguém sofrer ou se achar ameaçado de sofrer <b>violência ou coação em sua liberdade de "
  "locomoção</b>, por <b>ilegalidade ou abuso de poder</b> (CF, art. 5º, LXVIII). Embora o CPP o coloque entre os recursos, é uma "
  "<b>ação autônoma</b> de impugnação, que cabe antes, durante e depois do processo.")
callout("ana", [
    "Pense no <b>botão de emergência</b> de um elevador.",
    "- <b>\"Qualquer pessoa pode apertar\"</b>: qualquer um impetra HC, em favor de si ou de outro.",
    "- <b>\"Funciona a qualquer hora\"</b>: não há prazo.",
    "- <b>\"Só serve para quem está preso no elevador\"</b>: o HC protege só a <b>liberdade de locomoção</b>, não outros direitos."])
table([["Espécie", "Quando", "Resultado"],
       ["<b>Preventivo</b>", "Há <b>ameaça</b> de prisão ilegal", "<b>Salvo-conduto</b> (art. 660, § 4º)"],
       ["<b>Liberatório</b> (repressivo)", "A prisão ilegal <b>já ocorreu</b>", "<b>Alvará de soltura</b>"],
       ["<b>Coletivo</b>", "Um grupo de pessoas na mesma situação", "Ordem para todo o grupo"]],
      [0.28, 0.4, 0.32])
callout("pal", ["<b>Salvo-conduto</b>: documento que garante que a pessoa <b>não será presa</b> por aquele motivo. <b>Alvará de soltura</b>: a "
                "ordem para soltar quem já está preso. <b>Coação</b>: qualquer prisão ou ameaça de prisão contra alguém."])
callout("stf", [
    "<b>HC 143.641 (2018): o HC coletivo das mães e gestantes.</b> Um coletivo de advogados impetrou HC em favor de <b>todas</b> as mulheres "
    "presas preventivamente que fossem gestantes ou mães de crianças de até 12 anos.",
    "O STF admitiu o <b>HC coletivo</b> e concedeu a ordem para substituir a preventiva por <b>prisão domiciliar</b>, salvo crimes com "
    "violência ou grave ameaça, contra os próprios filhos ou situações excepcionais. A regra depois virou lei (CPP, arts. 318-A e 318-B)."])
callout("upd", ["A Lei 14.836/2024 incluiu o <b>art. 647-A</b> no CPP: qualquer autoridade judicial, no âmbito de sua competência, pode "
                "expedir <b>de ofício</b> ordem de habeas corpus, <b>individual ou coletivo</b>, quando verificar a ilegalidade no curso de "
                "qualquer processo, <b>ainda que não conheça</b> da ação ou do recurso em que o pedido foi feito."])
conceito("HC é <b>ação constitucional</b> contra violência ou coação ilegal à <b>liberdade de locomoção</b>: preventivo (salvo-conduto), "
         "liberatório (alvará de soltura) ou coletivo. O juiz pode concedê-lo <b>de ofício</b> (art. 647-A).")

# ---------------------------------------------------------------------
H1("Cabimento: o art. 648", "c7-cab", kicker="Capítulo VII · As sete hipóteses de coação ilegal")
H2("Quando a coação é ilegal", "c7-cab-a", "altissima")
table([["Inciso", "A coação é ilegal quando...", "Exemplo"],
       ["<b>I</b>", "<b>Não houver justa causa</b>", "Trancar ação penal por fato atípico"],
       ["<b>II</b>", "Alguém estiver preso <b>por mais tempo</b> do que determina a lei", "Excesso de prazo na prisão preventiva"],
       ["<b>III</b>", "Quem ordenar a coação <b>não tiver competência</b>", "Prisão decretada por juiz incompetente"],
       ["<b>IV</b>", "Houver <b>cessado o motivo</b> que autorizou a coação", "A testemunha ameaçada já depôs e a preventiva continua"],
       ["<b>V</b>", "Não for alguém admitido a prestar <b>fiança</b>, nos casos em que a lei a autoriza", "Fiança negada em crime afiançável sem motivo"],
       ["<b>VI</b>", "O processo for <b>manifestamente nulo</b>", "Réu condenado sem citação"],
       ["<b>VII</b>", "Estiver <b>extinta a punibilidade</b>", "Prisão por crime já prescrito"]],
      [0.12, 0.48, 0.4])
callout("mem", ["Macete das sete hipóteses: <b>\"Justa causa, Tempo, Competência, Motivo, Fiança, Nulidade, Extinção\"</b>. Todas descrevem "
                "uma prisão (ou ameaça) que <b>não deveria existir</b>."])
H2("O trancamento da ação penal", "c7-cab-b", "alta")
B("O HC pode <b>trancar</b> o inquérito ou a ação penal, mas só excepcionalmente: quando, <b>sem exame aprofundado de provas</b>, ficar "
  "evidente a <b>atipicidade</b> do fato, a <b>extinção da punibilidade</b> ou a <b>ausência de indícios</b> de autoria ou de prova da materialidade.")
B("O HC não admite <b>dilação probatória</b>: a prova tem de vir <b>pré-constituída</b>, com a petição.")
callout("pal", [
    "- <b>Justa causa</b>: um mínimo de provas que justifique processar alguém.",
    "- <b>Trancar</b> a ação penal: encerrar o inquérito ou o processo por meio do HC.",
    "- <b>Dilação probatória</b>: produzir provas durante a ação (ouvir testemunhas, fazer perícia). O HC não tem essa fase.",
    "- <b>Prova pré-constituída</b>: documentos já prontos, juntados ao pedido. Exemplo: a certidão que mostra que o crime já prescreveu."])
callout("caso", ["<b>Caso fictício.</b> Sílvio está preso preventivamente há mais de um ano, sem que a instrução tenha começado, por demora "
                 "causada só pelo Judiciário. A defesa impetra <b>HC</b> alegando <b>excesso de prazo</b> (art. 648, II). Se, em vez disso, ele "
                 "quisesse provar com testemunhas que não estava no local do crime, o HC <b>não</b> seria a via, porque exige prova pré-constituída."])
conceito("A coação é ilegal sem <b>justa causa</b>, por <b>excesso de prazo</b>, por <b>incompetência</b>, quando cessou o <b>motivo</b>, quando se nega "
         "<b>fiança</b> devida, com <b>nulidade</b> manifesta ou <b>punibilidade extinta</b>. O HC não admite produção de provas.")

# ---------------------------------------------------------------------
H1("Quando não cabe", "c7-nao", kicker="Capítulo VII · CF, art. 142, § 2º; súmulas do STF")
H2("As vedações que caem na prova", "c7-nao-a", "altissima")
table([["Não cabe HC...", "Fonte"],
       ["Contra condenação só a <b>pena de multa</b>, ou em processo por infração cuja única pena cominada é a multa", "Súmula 693 do STF"],
       ["Contra a imposição de <b>exclusão de militar</b> ou de <b>perda de patente ou de função pública</b>", "Súmula 694 do STF"],
       ["Quando <b>já extinta</b> a pena privativa de liberdade", "Súmula 695 do STF"],
       ["<b>Originário</b> para o Pleno do STF contra decisão de Turma ou do Plenário em HC ou no seu recurso", "Súmula 606 do STF"],
       ["Contra decisão de relator que, em HC requerido a tribunal superior, <b>indefere a liminar</b>", "Súmula 691 do STF (mitigada)"],
       ["Quanto ao <b>mérito</b> das punições disciplinares militares", "CF, art. 142, § 2º"]],
      [0.72, 0.28])
B("A lógica é sempre a mesma: sem <b>risco à liberdade de locomoção</b>, não há HC. A multa não pode ser convertida em prisão; a perda de "
  "cargo não prende ninguém; a pena extinta não ameaça mais.")
callout("stf", [
    "<b>Súmula 691 do STF e a sua mitigação.</b> <b>Liminar</b> é uma decisão rápida e provisória, dada no começo; o <b>relator</b> é o ministro "
    "responsável pelo processo. Pela súmula, o STF não conhece de HC contra a decisão do relator que nega a liminar em "
    "outro HC no tribunal superior: seria \"pular\" uma instância.",
    "O próprio STF, porém, <b>afasta a súmula</b> em casos de <b>flagrante ilegalidade</b> ou decisão teratológica, e concede a ordem."])
H2("Punição disciplinar militar", "c7-nao-b", "alta")
B("A Constituição veda o HC em relação a punições disciplinares militares (art. 142, § 2º). O STF interpreta: o HC não discute o "
  "<b>mérito</b> (a conveniência da punição), mas cabe para examinar a <b>legalidade</b>: hierarquia, competência da autoridade, previsão "
  "da punição e a pena aplicada.")
H2("HC substitutivo de recurso", "c7-nao-c", "alta")
B("STF e STJ <b>não conhecem</b> do HC impetrado como <b>substituto</b> do recurso próprio (apelação, recurso ordinário, agravo em execução). "
  "Mas, se houver <b>flagrante ilegalidade</b>, concedem a ordem <b>de ofício</b>.")
callout("fgv", ["Pegadinha: \"cabe HC para discutir a condenação ao pagamento de multa\". <b>Errado</b> (Súmula 693). E \"cabe HC quando a pena já "
                "foi cumprida\". <b>Errado</b> (Súmula 695): o caminho para limpar a condenação é a <b>revisão criminal</b>."])
conceito("Não cabe HC sem risco à <b>liberdade</b>: pena só de <b>multa</b> (693), perda de cargo ou patente (694), pena <b>já extinta</b> (695) e "
         "<b>mérito</b> de punição militar. HC no lugar do recurso próprio não é conhecido, salvo ilegalidade flagrante, concedida de ofício.")

# ---------------------------------------------------------------------
H1("Legitimidade e procedimento", "c7-leg", kicker="Capítulo VII · CPP, arts. 654 e seguintes")
H2("Quem é quem no HC", "c7-leg-a", "altissima")
table([["Figura", "Quem é", "Detalhes"],
       ["<b>Impetrante</b>", "Quem pede a ordem", "<b>Qualquer pessoa</b>, em seu favor ou de outrem, e o MP (art. 654). Não precisa de advogado"],
       ["<b>Paciente</b>", "Quem sofre a coação", "Só <b>pessoa física</b>: pessoa jurídica não tem liberdade de locomoção"],
       ["<b>Autoridade coatora</b>", "Quem pratica a coação", "Autoridade pública ou <b>particular</b> (hospital que retém paciente, por exemplo)"]],
      [0.22, 0.25, 0.53])
B("A impetração de HC <b>não é atividade privativa de advogado</b> (Estatuto da OAB, art. 1º, § 1º). Pode impetrar o estrangeiro, o "
  "analfabeto (com assinatura a rogo), o menor e a pessoa jurídica, esta em favor de uma pessoa física.")
B("O HC é <b>gratuito</b> (CF, art. 5º, LXXVII).")
B("Não há <b>prazo</b>, e a <b>liminar</b>, embora não prevista no CPP, é admitida pela jurisprudência.")
callout("caso", ["<b>Caso fictício.</b> Tânia, vizinha de Ulisses, vê que ele foi preso sem ordem judicial e fora de flagrante. Sem ser advogada, "
                 "ela pode impetrar HC em favor dele: Tânia é a <b>impetrante</b>, Ulisses é o <b>paciente</b> e o delegado é a <b>autoridade coatora</b>."])
callout("mem", ["<b>I</b>mpetrante <b>P</b>ede, <b>P</b>aciente <b>P</b>adece, <b>C</b>oator <b>C</b>onstrange. A pessoa jurídica pode ser impetrante, "
                "mas <b>nunca</b> paciente."])
conceito("No HC, o <b>impetrante</b> pode ser qualquer pessoa, sem advogado; o <b>paciente</b> é sempre pessoa física; o <b>coator</b> pode ser "
         "autoridade ou particular. É gratuito, sem prazo e admite liminar.")

# ---------------------------------------------------------------------
H1("Competência e recursos", "c7-comp", kicker="Capítulo VII · Quem julga o HC e como recorrer")
H2("Quem julga", "c7-comp-a", "alta")
P("A regra é simples: o HC é julgado pelo órgão <b>imediatamente superior</b> à autoridade coatora.")
table([["Autoridade coatora", "Quem julga o HC"],
       ["Delegado de polícia ou particular", "<b>Juiz de 1º grau</b>"],
       ["Juiz de 1º grau (estadual ou federal)", "<b>TJ</b> ou <b>TRF</b>"],
       ["Turma recursal do Juizado", "<b>TJ</b> ou <b>TRF</b> (a Súmula 690 do STF está superada)"],
       ["TJ ou TRF", "<b>STJ</b> (CF, art. 105, I, \"c\")"],
       ["Tribunal superior (STJ, TSE, STM)", "<b>STF</b> (CF, art. 102, I, \"i\")"]],
      [0.5, 0.5])
H2("Os recursos no HC", "c7-comp-b", "altissima")
table([["Decisão", "Recurso", "Prazo"],
       ["Juiz de 1º grau <b>concede ou nega</b> o HC", "<b>RESE</b> (art. 581, X)", "5 dias"],
       ["Juiz de 1º grau <b>concede</b> o HC", "Também <b>recurso de ofício</b> (art. 574, I)", "—"],
       ["TJ ou TRF <b>denega</b> HC em única ou última instância", "<b>Recurso ordinário ao STJ</b> (CF, art. 105, II, \"a\")", "5 dias"],
       ["Tribunal superior <b>denega</b> HC em única instância", "<b>Recurso ordinário ao STF</b> (CF, art. 102, II, \"a\")", "5 dias"],
       ["Tribunal <b>concede</b> o HC", "REsp ou RE, pelo MP", "15 dias"]],
      [0.45, 0.4, 0.15])
B("O recurso ordinário constitucional só cabe da decisão <b>denegatória</b>: concedida a ordem, a acusação usa recurso especial ou "
  "extraordinário. O prazo do recurso ordinário em HC é de <b>5 dias</b> (Súmula 319 do STF).")
callout("caso", ["<b>Caso fictício, ligando as pontas.</b> O juiz <b>concede</b> o HC de Ana e manda soltá-la. Duas coisas podem acontecer ao mesmo "
                 "tempo: o juiz envia a decisão ao Tribunal de Justiça por <b>recurso de ofício</b> (art. 574, I), porque a lei manda; e o MP, se "
                 "discordar, interpõe <b>RESE</b> em 5 dias (art. 581, X). Se o juiz tivesse <b>negado</b> o HC, não haveria recurso de ofício: a "
                 "defesa interporia RESE ou impetraria novo HC no tribunal."])
ill("O caminho do HC até o STF", 128, steps([
    ("Delegado", "coator"),
    ("Juiz", "julga o HC"),
    ("TJ / TRF", "RESE ou novo HC"),
    ("STJ", "recurso ordinário"),
    ("STF", "recurso ordinário")]),
    caption="Cada degrau julga a coação praticada pelo degrau de baixo.")
conceito("O HC é julgado pelo órgão <b>acima</b> do coator. Da decisão do juiz cabe <b>RESE</b> (e recurso de ofício se concedido); do acórdão "
         "<b>denegatório</b> do tribunal cabe <b>recurso ordinário</b> ao STJ ou ao STF, em <b>5 dias</b>.")

flashcards("fc7", [
    ("Precisa de advogado para impetrar habeas corpus?",
     "<b>Não</b>. Qualquer pessoa pode impetrar (art. 654; EAOAB, art. 1º, § 1º)."),
    ("Pessoa jurídica pode ser paciente em HC?",
     "<b>Não</b>. Pode ser impetrante, nunca paciente."),
    ("Cabe HC contra condenação só à pena de multa?",
     "<b>Não</b> (Súmula 693 do STF)."),
    ("Cabe HC quando a pena já está extinta?",
     "<b>Não</b> (Súmula 695 do STF)."),
    ("Qual recurso contra a decisão do juiz que nega o HC?",
     "<b>RESE</b> (art. 581, X)."),
    ("Qual recurso contra o acórdão do TJ que denega o HC?",
     "<b>Recurso ordinário</b> ao STJ, em <b>5 dias</b>."),
    ("O que gera o HC preventivo concedido?",
     "<b>Salvo-conduto</b>."),
    ("O juiz pode conceder HC de ofício?",
     "<b>Sim</b>, individual ou coletivo (art. 647-A, Lei 14.836/2024)."),
    ("Cabe HC sobre punição disciplinar militar?",
     "Não sobre o <b>mérito</b>; cabe para examinar a <b>legalidade</b>."),
])
