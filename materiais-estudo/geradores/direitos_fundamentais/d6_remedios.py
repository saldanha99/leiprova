# -*- coding: utf-8 -*-
# CAPÍTULO VI — REMÉDIOS CONSTITUCIONAIS
opener("VI", "Capítulo VI", "Remédios<br/>constitucionais",
       ["Um direito sem meio de defesa é só uma promessa. Os remédios constitucionais são as ações que a Constituição criou para "
        "proteger os direitos fundamentais quando eles são ameaçados ou violados.",
        "É o tema mais cobrado do guia. A FGV descreve um caso e pergunta qual remédio cabe, quem pode propor, se precisa de "
        "advogado e se há custas."],
       [("Como escolher o remédio certo", "c6-esc"), ("Habeas corpus", "c6-hc"), ("Mandado de segurança", "c6-ms"),
        ("Mandado de segurança coletivo", "c6-msc"), ("Mandado de injunção", "c6-mi"), ("Habeas data", "c6-hd"),
        ("Ação popular", "c6-ap"), ("Direito de petição e de certidão", "c6-pet"), ("Flashcards do capítulo", "fc6")],
       "shield", "Cap. VI · Remédios constitucionais", "cap6")

# ---------------------------------------------------------------------
H1("Como escolher o remédio certo", "c6-esc", kicker="Capítulo VI · Art. 5º, LXVIII a LXXIII")
H2("A pergunta que resolve a questão", "c6-esc-a", "altissima")
P("Cada remédio protege um tipo de direito. Para escolher, pergunte <b>o que está sendo violado</b>:")
ill("Qual remédio usar?", 152, flow_fn([
    ("HC", "habeas corpus: a liberdade de ir e vir foi atingida?", True),
    ("HD", "habeas data: quero saber ou corrigir dados sobre mim", False),
    ("MI", "mandado de injunção: falta a lei que regulamenta meu direito", False),
    ("MS", "mandado de segurança: qualquer outro direito líquido e certo", False),
    ("AP", "ação popular: houve dano ao patrimônio público?", True)]))
callout("ana", [
    "Pense numa <b>farmácia</b> com um remédio para cada doença.",
    "- <b>\"Estou preso injustamente\"</b>: o remédio é o <i>habeas corpus</i>.",
    "- <b>\"O governo não me mostra o que guarda sobre mim\"</b>: <i>habeas data</i>.",
    "- <b>\"Tenho o direito na Constituição, mas falta a lei para exercê-lo\"</b>: mandado de injunção.",
    "- <b>\"Uma autoridade feriu um direito meu, e eu tenho prova documental\"</b>: mandado de segurança. É o remédio <b>residual</b>: "
    "serve para tudo o que não for caso de <i>habeas corpus</i> ou <i>habeas data</i>.",
    "- <b>\"O prefeito está desviando dinheiro público\"</b>: ação popular, proposta por qualquer cidadão."])
ill("Os cinco remédios lado a lado", 176, grid_fn(
    ["PROTEGE", "QUEM PROPÕE", "ADVOGADO", "CUSTAS", "PRAZO"],
    [("Habeas corpus", ["locomoção", "qualquer pessoa", "dispensa", "gratuito", "não há"]),
     ("Mandado de segurança", ["líquido e certo", "o titular", "exige", "há custas", "120 dias"]),
     ("Mandado de injunção", ["falta de norma", "o titular", "exige", "há custas", "não há"]),
     ("Habeas data", ["dados pessoais", "o próprio titular", "exige", "gratuito", "não há"]),
     ("Ação popular", ["patrimônio público", "cidadão eleitor", "exige", "isento*", "5 anos"])], head_h=26),
    caption="* Na ação popular, o autor é isento de custas e de sucumbência, salvo comprovada má-fé. HC e HD são gratuitos (art. 5º, LXXVII).")
conceito("Para escolher o remédio, identifique o direito atingido: <b>locomoção</b> (HC), <b>dados pessoais</b> (HD), <b>falta de norma</b> "
         "(MI), <b>patrimônio público</b> (ação popular). O que sobrar, com prova documental, é <b>mandado de segurança</b>.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Remédio constitucional</b> é a ação que \"cura\" a violação de um direito. A pergunta que resolve: <b>qual direito</b> foi violado? Liberdade de ir e vir: <b>HC</b>. Informação sobre si mesmo: <b>HD</b>. Falta de lei: <b>MI</b>. Patrimônio público: <b>ação popular</b>. Qualquer outro direito provado por documento: <b>MS</b>."])
H1("Habeas corpus", "c6-hc", kicker="Capítulo VI · Art. 5º, LXVIII")
H2("Cabimento e legitimidade", "c6-hc-a", "altissima")
P("Conceder-se-á <i>habeas corpus</i> sempre que alguém sofrer ou se achar <b>ameaçado</b> de sofrer violência ou coação em sua "
  "<b>liberdade de locomoção</b>, por ilegalidade ou abuso de poder (LXVIII).")
B("<b>Preventivo</b> (salvo-conduto): contra a <b>ameaça</b>. <b>Repressivo</b> (liberatório): contra a prisão já ocorrida.")
B("<b>Qualquer pessoa</b> pode impetrar, em favor próprio ou de outra pessoa, <b>sem advogado</b>, inclusive estrangeiro, analfabeto "
  "(a rogo) e pessoa jurídica (em favor de pessoa física). O próprio juiz pode concedê-lo <b>de ofício</b>.")
B("O <b>paciente</b> é quem sofre a coação; o <b>impetrante</b> é quem pede; a <b>autoridade coatora</b> pode ser pública ou até "
  "<b>particular</b> (o hospital que não deixa o paciente sair até pagar a conta).")
B("É <b>gratuito</b> (LXXVII).")
callout("pal", ["O <b>habeas corpus</b> protege a <b>liberdade de locomoção</b>, contra prisão ou ameaça de prisão ilegal. Qualquer pessoa pode impetrar, <b>sem advogado</b>, inclusive em favor de outra; é <b>gratuito</b>. Exemplo: a mãe escreve à mão um HC em favor do filho preso sem ordem judicial."])
H2("Quando não cabe", "c6-hc-b", "alta")
table([["Situação", "Base"],
       ["Contra <b>punições disciplinares militares</b>, quanto ao mérito (cabe só para discutir a <b>legalidade</b>: competência, previsão legal, pena cabível)", "Art. 142, § 2º"],
       ["Quando já <b>extinta a pena</b> privativa de liberdade", "Súmula 695 do STF"],
       ["Quando a condenação é só à <b>pena de multa</b>, ou o processo é por crime punido só com multa", "Súmula 693 do STF"],
       ["Para discutir <b>perda de patente</b> ou imposição de pena de exclusão de militar ou perda de função pública", "Súmula 694 do STF"],
       ["Para discutir <b>afastamento de cargo</b>, quebra de sigilo bancário ou outro direito que não seja a locomoção", "Jurisprudência (cabe MS)"]],
      [0.78, 0.22])
callout("fgv", ["Pegadinha: \"cabe <i>habeas corpus</i> contra a decisão que suspendeu a habilitação para dirigir\". Em regra, <b>não</b>: "
                "não há risco à liberdade de locomoção em sentido físico. O remédio, se houver direito líquido e certo, é o "
                "<b>mandado de segurança</b>. Cabe HC, porém, contra a <b>apreensão de passaporte</b> que impede a pessoa de viajar, "
                "segundo a jurisprudência do STJ."])
conceito("O <i>habeas corpus</i> protege a <b>liberdade de locomoção</b> contra ilegalidade ou abuso, preventiva ou repressivamente. "
         "Qualquer pessoa impetra, <b>sem advogado</b> e <b>sem custas</b>.")

# ---------------------------------------------------------------------
callout("pal", ["O HC <b>não cabe</b> quando <b>não há risco à liberdade</b>: contra pena de <b>multa</b> (Súmula 693), quando a pena já foi <b>extinta</b> (Súmula 695) ou para discutir a <b>perda de patente</b> de militar (Súmula 694). Nas punições disciplinares militares, não se discute o <b>mérito</b>, só a legalidade. Exemplo: condenado só a pagar multa, o réu não pode usar HC."])
H1("Mandado de segurança", "c6-ms", kicker="Capítulo VI · Art. 5º, LXIX, e Lei 12.016/2009")
H2("O remédio residual", "c6-ms-a", "altissima")
P("Conceder-se-á mandado de segurança para proteger <b>direito líquido e certo</b>, não amparado por <i>habeas corpus</i> ou "
  "<i>habeas data</i>, quando o responsável pela ilegalidade ou abuso de poder for <b>autoridade pública</b> ou <b>agente de pessoa "
  "jurídica no exercício de atribuições do Poder Público</b> (LXIX).")
B("<b>Direito líquido e certo</b> é o direito cujos fatos podem ser provados <b>de plano</b>, por <b>documentos</b>. Não há produção de "
  "prova no mandado de segurança: nem testemunhas, nem perícia. A controvérsia sobre o <b>direito</b> (a interpretação da lei) não "
  "impede o MS (Súmula 625 do STF).")
B("O prazo para impetrar é <b>decadencial</b> de <b>120 dias</b>, contados da ciência do ato (art. 23 da Lei 12.016/2009). O prazo é "
  "constitucional (Súmula 632 do STF).")
B("Cabe também contra ato de dirigente de entidade privada que exerce função delegada, como o diretor de <b>universidade particular</b> "
  "que nega a matrícula, ou o de <b>concessionária</b> de serviço público.")
B("Não há <b>honorários</b> de sucumbência (art. 25 da Lei 12.016/2009; Súmula 512 do STF).")
callout("pal", ["<b>Mandado de segurança</b> protege <b>direito líquido e certo</b> (provado só com documentos) contra ato <b>ilegal ou abusivo</b> de autoridade, quando não couber HC nem HD. O prazo é de <b>120 dias</b> da ciência do ato. Exemplo: o candidato aprovado é eliminado por um requisito que não estava no edital; com o edital e os documentos, impetra MS."])
H2("Quando não cabe", "c6-ms-b", "altissima")
table([["Não cabe mandado de segurança contra", "Base"],
       ["<b>Lei em tese</b> (a lei genérica, que ainda não foi aplicada a ninguém)", "Súmula 266 do STF"],
       ["Ato do qual caiba <b>recurso administrativo com efeito suspensivo</b>, independentemente de caução", "Art. 5º, I, da Lei 12.016"],
       ["Decisão judicial da qual caiba <b>recurso com efeito suspensivo</b>", "Art. 5º, II; Súmula 267 do STF"],
       ["Decisão judicial <b>transitada em julgado</b>", "Art. 5º, III; Súmula 268 do STF"],
       ["Atos de <b>gestão comercial</b> de empresas públicas e sociedades de economia mista", "Art. 1º, § 2º"],
       ["Como substituto de <b>ação de cobrança</b>: o MS não produz efeitos patrimoniais para o passado", "Súmulas 269 e 271 do STF"]],
      [0.78, 0.22])
callout("upd", ["O STF julgou <b>inconstitucional</b> a regra da Lei 12.016/2009 que <b>proibia liminar</b> para compensar créditos "
                "tributários, liberar mercadorias do exterior, reclassificar servidores ou conceder aumento a eles (art. 7º, § 2º), e "
                "a que exigia ouvir o Poder Público antes da liminar no MS coletivo (art. 22, § 2º) (ADI 4.296, 2021). Hoje, a liminar "
                "pode ser concedida nesses casos, presentes os requisitos."])
callout("caso", [
    "<i>Caso fictício.</i> Bianca foi aprovada em 1º lugar num concurso, dentro do número de vagas, e o prazo de validade terminou "
    "sem que ela fosse nomeada. Ela tem o edital, o resultado e a publicação do fim do prazo.",
    "Cabe <b>mandado de segurança</b>: o candidato aprovado dentro das vagas tem <b>direito subjetivo à nomeação</b> (RE 598.099, "
    "Tema 161), e Bianca prova tudo por documentos. Ela deve impetrá-lo em até <b>120 dias</b> do fim da validade do concurso."])
conceito("O mandado de segurança protege <b>direito líquido e certo</b>, provado por <b>documentos</b>, contra ato de autoridade, quando "
         "não couber HC ou HD. Prazo de <b>120 dias</b>, sem honorários e sem cabimento contra lei em tese.")

# ---------------------------------------------------------------------
callout("pal", ["O MS <b>não cabe</b>: contra <b>lei em tese</b> (Súmula 266); contra decisão judicial <b>transitada em julgado</b> (Súmula 268); contra decisão judicial que tenha recurso com <b>efeito suspensivo</b>; e contra atos de <b>gestão comercial</b> das estatais. Exemplo: o comerciante não pode impetrar MS só porque uma lei nova, ainda não aplicada a ele, aumentou um tributo."])
H1("Mandado de segurança coletivo", "c6-msc", kicker="Capítulo VI · Art. 5º, LXX")
H2("Quem pode impetrar", "c6-msc-a", "altissima")
P("O mandado de segurança coletivo pode ser impetrado por (LXX):")
B("<b>partido político</b> com <b>representação no Congresso Nacional</b> (basta um parlamentar em qualquer das Casas);")
B("<b>organização sindical</b>, <b>entidade de classe</b> ou <b>associação</b> legalmente constituída e em funcionamento há pelo menos "
  "<b>1 ano</b>, em defesa dos interesses de seus membros ou associados.")
callout("cor", [
    "<b>O requisito de 1 ano vale para quem?</b>",
    "- Pela leitura gramatical, poderia alcançar todas as entidades da alínea \"b\".",
    "- O <b>STF</b> entende que o prazo de <b>1 ano</b> de funcionamento se aplica <b>só às associações</b>; sindicatos e entidades de "
    "classe não precisam dele.",
    "Na prova, siga o STF."])
B("A entidade age como <b>substituta processual</b>: <b>não precisa de autorização</b> dos associados (Súmula 629 do STF).")
B("Pode defender interesse de <b>só uma parte</b> da categoria (Súmula 630 do STF).")
B("Protege direitos <b>coletivos</b> e <b>individuais homogêneos</b> (art. 21, parágrafo único, da Lei 12.016/2009).")
B("O MS coletivo <b>não induz litispendência</b> para as ações individuais, mas o impetrante individual só se beneficia da decisão "
  "coletiva se <b>desistir</b> do seu MS em 30 dias da ciência da impetração coletiva (art. 22, § 1º).")
callout("fgv", ["Pegadinhas: (1) \"o partido político sem representação no Congresso pode impetrar MS coletivo\": <b>errado</b>; "
                "(2) \"o sindicato precisa estar em funcionamento há 1 ano\": <b>errado</b>, pelo STF, o prazo é só para associação; "
                "(3) \"a associação precisa de autorização expressa dos associados\": <b>errado</b> no MS coletivo (Súmula 629)."])
conceito("O MS coletivo é impetrado por <b>partido com representação no Congresso</b> ou por <b>sindicato, entidade de classe ou "
         "associação</b> (esta com <b>1 ano</b> de funcionamento), como <b>substituto processual</b>, sem autorização dos associados.")

# ---------------------------------------------------------------------
callout("pal", ["Podem impetrar o <b>MS coletivo</b>: <b>partido político</b> com representação no Congresso; e <b>sindicato, entidade de classe ou associação</b> legalmente constituída e em funcionamento há pelo menos <b>1 ano</b> (o prazo vale só para a associação). Não precisa de autorização dos membros e pode defender só <b>parte</b> da categoria (Súmulas 629 e 630). Exemplo: o sindicato dos professores impetra MS coletivo contra o corte de uma gratificação."])
H1("Mandado de injunção", "c6-mi", kicker="Capítulo VI · Art. 5º, LXXI, e Lei 13.300/2016")
H2("O remédio contra a omissão do legislador", "c6-mi-a", "altissima")
P("Conceder-se-á mandado de injunção sempre que a <b>falta de norma regulamentadora</b> torne inviável o exercício dos direitos e "
  "liberdades constitucionais e das prerrogativas inerentes à nacionalidade, à soberania e à cidadania (LXXI).")
B("Só cabe quando a Constituição prevê um direito que depende de <b>norma regulamentadora</b> (norma de eficácia <b>limitada</b>) e essa "
  "norma não existe. Se a norma existe, mas é ruim, não cabe.")
B("<b>Individual</b>: proposto por qualquer pessoa titular do direito. <b>Coletivo</b>: pelo <b>Ministério Público</b>, <b>partido "
  "político</b> com representação no Congresso, <b>organização sindical, entidade de classe ou associação</b> com 1 ano de "
  "funcionamento, e pela <b>Defensoria Pública</b> (art. 12 da Lei 13.300/2016).")
B("Não há prazo para impetrar, enquanto durar a omissão.")
callout("pal", ["<b>Mandado de injunção</b> é usado quando um direito da Constituição <b>não pode ser exercido</b> porque falta a <b>lei</b> que o regulamenta. Exemplo: a Constituição garante a greve dos servidores \"nos termos de lei\", que nunca foi feita; o STF mandou aplicar, no que couber, a lei de greve dos empregados privados."])
H2("Os efeitos da decisão", "c6-mi-b", "altissima")
P("A Lei 13.300/2016 adotou a <b>teoria concretista intermediária</b>. Reconhecida a omissão, o tribunal (art. 8º):")
N(["determina <b>prazo razoável</b> para que o órgão omisso edite a norma;",
   "se a omissão continuar, estabelece as <b>condições</b> para o exercício do direito, ou para que o interessado promova ação "
   "própria. O prazo é dispensado se o órgão já descumpriu prazo anterior em outro mandado de injunção."])
B("A decisão tem eficácia, em regra, <b>só entre as partes</b> (<i>inter partes</i>), mas pode ter eficácia <b>ultra partes</b> ou "
  "<b>erga omnes</b> quando isso for inerente ou indispensável ao exercício do direito (art. 9º).")
B("Se a norma for editada depois, ela vale para o futuro (<b>ex nunc</b>), salvo se for mais favorável ao beneficiado (art. 11).")
callout("stf", [
    "<b>MIs 670, 708 e 712 (2007): a greve dos servidores públicos.</b> A Constituição garante o direito de greve do servidor público, "
    "\"nos termos e nos limites definidos em lei específica\" (art. 37, VII). Quase vinte anos depois, a lei ainda não existia.",
    "O STF mudou a sua posição tradicional (que só comunicava a omissão ao Congresso) e decidiu aplicar aos servidores, <b>no que "
    "couber</b>, a <b>lei de greve do setor privado</b> (Lei 7.783/1989), com efeitos para todos, até que o Congresso edite a lei própria. "
    "É o caso mais famoso da virada concretista."])
callout("fgv", ["Mandado de injunção × ADO: o MI é proposto pelo <b>titular do direito</b> e protege um caso concreto (controle "
                "<b>difuso</b> da omissão). A ação direta de inconstitucionalidade por omissão (ADO) é proposta pelos legitimados do "
                "art. 103 e tem efeito geral (controle <b>concentrado</b>)."])
conceito("O mandado de injunção combate a <b>falta de norma regulamentadora</b> que inviabiliza um direito constitucional. O tribunal "
         "dá <b>prazo</b> ao legislador e, se a omissão persistir, fixa as <b>condições</b> para o exercício do direito.")

# ---------------------------------------------------------------------
callout("pal", ["Pela Lei 13.300/2016, a decisão do MI vale, em regra, <b>só para as partes</b> (inter partes), mas pode valer para <b>todos</b> (erga omnes) quando isso for inerente ao direito. O juiz fixa um <b>prazo</b> para o legislador e, se ele continuar omisso, as <b>condições</b> para o direito ser exercido. Exemplo: o servidor com deficiência obtém, por MI, o direito à aposentadoria especial segundo as regras do regime geral."])
H1("Habeas data", "c6-hd", kicker="Capítulo VI · Art. 5º, LXXII, e Lei 9.507/1997")
H2("O direito de saber e de corrigir", "c6-hd-a", "altissima")
P("Conceder-se-á <i>habeas data</i> (LXXII):")
B("para assegurar o <b>conhecimento</b> de informações relativas à <b>pessoa do impetrante</b>, constantes de registros ou bancos de "
  "dados de entidades <b>governamentais</b> ou de <b>caráter público</b>;")
B("para a <b>retificação</b> de dados, quando não se prefira fazê-lo por processo sigiloso, judicial ou administrativo.")
B("A Lei 9.507/1997 acrescenta uma terceira finalidade: a <b>anotação</b> de contestação ou explicação sobre dado verdadeiro, mas "
  "justificável, que esteja sob pendência judicial ou amigável (art. 7º, III).")
B("<b>Caráter público</b>: bancos de dados que podem ser transmitidos a terceiros, mesmo que privados, como o <b>SPC</b> e o <b>Serasa</b>.")
B("É uma ação <b>personalíssima</b>: só se obtêm dados <b>do próprio impetrante</b>. Para informações de interesse coletivo ou de terceiros, "
  "o caminho é o direito à informação (XXXIII) e, negado, o <b>mandado de segurança</b>. A jurisprudência admite que o <b>cônjuge ou "
  "herdeiro</b> impetre para obter dados da pessoa falecida.")
B("É <b>gratuito</b> (LXXVII), mas exige <b>advogado</b>.")
callout("pal", ["<b>Habeas data</b> serve para <b>conhecer</b>, <b>corrigir</b> ou <b>anotar explicação</b> sobre informações <b>da própria pessoa</b> em bancos de dados do governo ou de <b>caráter público</b>. É gratuito. Exemplo: Pedro quer ver e corrigir o que consta sobre ele no cadastro da Polícia Federal."])
H2("A recusa administrativa prévia", "c6-hd-b", "altissima")
P("O <i>habeas data</i> só é cabível depois de um <b>pedido administrativo</b> que tenha sido <b>negado</b> ou não respondido. Sem a "
  "recusa, falta interesse de agir (Súmula 2 do STJ; art. 8º, parágrafo único, da Lei 9.507/1997). A petição deve provar:")
table([["Finalidade", "Prova da recusa"],
       ["<b>Acesso</b> às informações", "Recusa, ou decurso de mais de <b>10 dias</b> sem decisão"],
       ["<b>Retificação</b> dos dados", "Recusa, ou decurso de mais de <b>15 dias</b> sem decisão"],
       ["<b>Anotação</b> de explicação", "Recusa, ou decurso de mais de <b>15 dias</b> sem decisão"]],
      [0.4, 0.6])
callout("stf", [
    "<b>RE 673.707, Tema 582 (2015): os dados na Receita.</b> Uma empresa queria saber quais pagamentos de tributos constavam em seu "
    "nome no sistema da Receita Federal (o SINCOR), para conferir os seus créditos. A Receita negou, dizendo que o sistema era interno.",
    "O STF decidiu que o <i>habeas data</i> é a ação adequada para o <b>contribuinte</b> obter os <b>dados sobre ele</b> constantes dos "
    "sistemas da Receita. São informações relativas à pessoa do impetrante, em banco de dados de entidade governamental."])
callout("fgv", ["Pegadinhas: (1) \"cabe <i>habeas data</i> para obter informações sobre o processo administrativo de outra pessoa\": "
                "<b>errado</b>, é personalíssimo; (2) \"cabe <i>habeas data</i> para obter <b>cópia de autos</b> de um processo\": "
                "<b>errado</b>, o caminho é o direito de certidão ou o MS; (3) \"o <i>habeas data</i> dispensa o pedido administrativo prévio\": "
                "<b>errado</b>."])
conceito("O <i>habeas data</i> garante <b>conhecer, retificar ou anotar</b> dados <b>sobre o próprio impetrante</b> em bancos públicos ou "
         "de caráter público. Exige <b>recusa administrativa prévia</b> e advogado, e é <b>gratuito</b>.")

# ---------------------------------------------------------------------
callout("pal", ["Antes do HD, é preciso <b>pedir na via administrativa</b> e ter o pedido <b>negado</b> ou não respondido (Súmula 2 do STJ): <b>10 dias</b> sem decisão sobre o acesso, ou <b>15 dias</b> sobre a correção. Exemplo: Pedro pediu os dados à Polícia Federal e, 10 dias depois, não teve resposta; agora pode impetrar o HD."])
H1("Ação popular", "c6-ap", kicker="Capítulo VI · Art. 5º, LXXIII, e Lei 4.717/1965")
H2("O cidadão fiscal do patrimônio público", "c6-ap-a", "altissima")
P("Qualquer <b>cidadão</b> é parte legítima para propor ação popular que vise a <b>anular ato lesivo</b> ao <b>patrimônio público</b> "
  "ou de entidade de que o Estado participe, à <b>moralidade administrativa</b>, ao <b>meio ambiente</b> e ao <b>patrimônio histórico "
  "e cultural</b>, ficando o autor, salvo comprovada <b>má-fé</b>, <b>isento de custas judiciais e do ônus da sucumbência</b> (LXXIII).")
B("<b>Cidadão</b> é o <b>eleitor</b>: a prova da cidadania se faz com o <b>título de eleitor</b> (art. 1º, § 3º, da Lei 4.717/1965). O "
  "jovem de <b>16 ou 17 anos</b> alistado pode propor, sem assistência, segundo a doutrina majoritária.")
B("<b>Não podem</b> propor: <b>pessoa jurídica</b> (Súmula 365 do STF), o <b>Ministério Público</b> e o estrangeiro (salvo o português "
  "equiparado, com direitos políticos). O MP atua como fiscal da lei e pode <b>assumir</b> a ação se o autor desistir (art. 9º).")
B("Não é preciso provar dano material: a lesão à <b>moralidade administrativa</b> basta (ARE 824.781, Tema 836).")
B("O prazo é de <b>5 anos</b> (art. 21 da Lei 4.717/1965).")
B("Não há foro por prerrogativa de função: a ação popular contra o <b>Presidente da República</b> é julgada pelo <b>juiz de 1º grau</b>.")
B("Exige <b>advogado</b>.")
callout("caso", [
    "<i>Caso fictício.</i> Um prefeito contrata, sem licitação, a empresa do próprio cunhado para reformar a prefeitura, pagando o "
    "dobro do preço de mercado. Carlos, eleitor do Município, quer agir. A associação de moradores também.",
    "Carlos pode propor <b>ação popular</b>, com advogado, sem pagar custas, para anular o contrato. A <b>associação</b> não pode "
    "propor ação popular (Súmula 365), mas pode representar ao <b>Ministério Público</b>, que pode ajuizar <b>ação civil pública</b> "
    "ou ação de improbidade."])
callout("mem", ["Ação popular: <b>cidadão</b> (título de eleitor), <b>não</b> PJ, <b>não</b> MP. <b>4 alvos</b>: patrimônio público, "
                "moralidade, meio ambiente, patrimônio histórico-cultural. Isento de custas, salvo <b>má-fé</b>. Prazo de <b>5 anos</b>."])
conceito("A ação popular permite que o <b>cidadão eleitor</b> anule atos lesivos ao <b>patrimônio público, à moralidade, ao meio "
         "ambiente e ao patrimônio histórico-cultural</b>, sem custas nem sucumbência, salvo má-fé.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Ação popular</b>: o <b>cidadão</b> (eleitor, com título) pede a anulação de ato lesivo ao <b>patrimônio público</b>, à <b>moralidade</b> administrativa, ao <b>meio ambiente</b> ou ao patrimônio histórico e cultural. É isenta de custas, salvo <b>má-fé</b>. Pessoa jurídica <b>não</b> pode propor (Súmula 365). Exemplo: um eleitor processa o Prefeito que contratou, sem licitação, a empresa do cunhado."])
H1("Direito de petição e de certidão", "c6-pet", kicker="Capítulo VI · Art. 5º, XXXIII, XXXIV e LXXVII")
H2("Os direitos de pedir e de saber", "c6-pet-a", "media")
B("São a todos assegurados, <b>independentemente do pagamento de taxas</b>: o <b>direito de petição</b> aos Poderes Públicos em defesa de "
  "direitos ou contra ilegalidade ou abuso de poder; e a obtenção de <b>certidões</b> em repartições públicas, para defesa de direitos "
  "e esclarecimento de situações de interesse pessoal (XXXIV).")
B("Todos têm direito a receber dos órgãos públicos informações de interesse <b>particular</b>, ou de interesse <b>coletivo ou geral</b>, "
  "ressalvadas aquelas cujo sigilo seja imprescindível à segurança da sociedade e do Estado (XXXIII). A Lei de Acesso à Informação "
  "(Lei 12.527/2011) regulamenta o inciso.")
B("O direito de petição <b>não é</b> uma ação judicial e não exige advogado. Se a certidão ou a informação for negada, o remédio é o "
  "<b>mandado de segurança</b>, e não o <i>habeas data</i>.")
B("São <b>gratuitas</b> as ações de <i>habeas corpus</i> e <i>habeas data</i> e, na forma da lei, os atos necessários ao exercício da "
  "cidadania (LXXVII).")
conceito("Todos podem <b>peticionar</b> ao Poder Público e obter <b>certidões</b> sem pagar taxas. Negada a certidão ou a informação "
         "de interesse geral, o remédio é o <b>mandado de segurança</b>.")

callout("pal", ["<b>Direito de petição</b> é pedir algo aos órgãos públicos ou denunciar um abuso, <b>sem pagar taxa</b>. <b>Direito de certidão</b> é obter documento oficial para <b>defender direitos</b> ou esclarecer situações pessoais, também sem taxa. Se a certidão for negada, o remédio é o <b>mandado de segurança</b>, e não o habeas data. Exemplo: a Prefeitura nega a certidão de tempo de serviço a um ex-servidor; ele impetra MS."])
flashcards("fc6", [
    ("Quem pode impetrar habeas corpus? Precisa de advogado?",
     "<b>Qualquer pessoa</b>, em favor próprio ou alheio, <b>sem advogado</b> e sem custas."),
    ("Cabe habeas corpus contra punição disciplinar militar?",
     "Não quanto ao mérito; só quanto à <b>legalidade</b> (art. 142, § 2º)."),
    ("Qual o prazo do mandado de segurança?",
     "<b>120 dias</b> da ciência do ato, prazo <b>decadencial</b> (Lei 12.016/2009, art. 23)."),
    ("Cabe mandado de segurança contra lei em tese?",
     "<b>Não</b> (Súmula 266 do STF)."),
    ("Quem pode impetrar MS coletivo?",
     "<b>Partido com representação no Congresso</b>; <b>sindicato, entidade de classe ou associação</b> (esta com 1 ano)."),
    ("Qual o efeito da decisão no mandado de injunção?",
     "Prazo para editar a norma e, se persistir a omissão, fixação das <b>condições</b>; em regra <i>inter partes</i> (Lei 13.300/2016)."),
    ("O que o habeas data exige antes da ação?",
     "<b>Recusa administrativa</b> (ou silêncio por 10 ou 15 dias) (Súmula 2 do STJ)."),
    ("Cabe habeas data para obter dados de terceiro?",
     "<b>Não.</b> É <b>personalíssimo</b>."),
    ("Pessoa jurídica pode propor ação popular?",
     "<b>Não</b> (Súmula 365 do STF). Só o <b>cidadão</b> eleitor."),
    ("O autor da ação popular paga custas se perder?",
     "<b>Não</b>, salvo comprovada <b>má-fé</b> (art. 5º, LXXIII)."),
])
