# -*- coding: utf-8 -*-
# CAPÍTULO V — CONTROLE E MUDANÇA DA CONSTITUIÇÃO
opener("V", "Capítulo V", "Controle e mudança<br/>da Constituição",
       ["A Constituição precisa mudar sem se romper. Ela pode ser emendada, mas tem um núcleo que nenhuma maioria pode abolir: as cláusulas pétreas.",
        "Este capítulo mostra como o Judiciário vigia o processo legislativo, as formas de mudar a Constituição e os limites desse poder."],
       [("Demais entes e controle judicial", "c5-ctrl"), ("Mutação e revisão", "c5-mut"),
        ("Reforma e seus limites", "c5-ref"), ("Cláusulas pétreas", "c5-pet"),
        ("Controle da emenda e direito adquirido", "c5-ctrl2"), ("Flashcards do capítulo", "fc5")],
       "temple", "Cap. V · Controle e mudança da Constituição", "cap5")

H1("Demais entes e controle judicial", "c5-ctrl", kicker="Capítulo V · Material, itens 9 e 10")
H2("O processo nos Estados e Municípios", "c5-ctrl-a", "media")
P("Estados, DF e Municípios também fazem leis, e seguem, no essencial, o modelo federal. É o <b>princípio da simetria</b>: as regras básicas "
  "do processo legislativo da Constituição Federal funcionam como um molde obrigatório. Isso vale principalmente para a reserva de iniciativa, "
  "os quóruns de emenda e os limites ao poder de emenda.")
P("Mas há uma diferença estrutural: as Assembleias Legislativas e as Câmaras Municipais têm <b>uma Casa só</b>. Por isso, as regras de Casa "
  "iniciadora e Casa revisora não se aplicam a elas. Também não existe, nesses entes, o equivalente às sessões conjuntas do Congresso.")

callout("pal", ["<b>Constituição estadual</b> e <b>Lei Orgânica</b> do Município seguem o modelo federal no que é essencial. Exemplo: a Constituição de um Estado não pode dispensar a sanção do Governador numa lei ordinária, porque o modelo federal exige sanção."])
H2("Controle judicial durante a tramitação", "c5-ctrl-b", "alta")
P("Em regra, o Judiciário só analisa a constitucionalidade de uma norma <b>depois</b> que ela existe, por exemplo numa ADI. Mas há uma "
  "exceção importante: o <b>controle preventivo</b>, feito enquanto o projeto ainda tramita. Ele protege um direito específico do parlamentar: "
  "o direito de participar de um processo legislativo que respeite as regras da Constituição.")
callout("ana", [
    "Num <b>jogo de futebol</b>, só os jogadores em campo podem reclamar com o árbitro durante a partida. A torcida pode protestar, mas não interfere no jogo. "
    "E o árbitro só marca falta de regra; não pode anular um gol porque achou a jogada \"feia\".",
    "- <b>\"Os jogadores em campo\"</b> são os <b>parlamentares da Casa</b> onde o projeto tramita: só eles podem impetrar o MS.",
    "- <b>\"A torcida\"</b> são os <b>partidos, cidadãos e a OAB</b>: não têm legitimidade para esse controle.",
    "- <b>\"O árbitro\"</b> é o <b>STF</b>, que só controla o desrespeito às <b>regras</b> (vício formal), e não o conteúdo do projeto.",
    "- <b>\"O fim da partida\"</b> é a <b>aprovação</b>: acabou o jogo, o MS perde o objeto, e a discussão passa para a ADI."])
ill("O controle preventivo pelo Judiciário", 96, flow_fn([
    ("Parlamentar", "só o da Casa onde o projeto tramita", True),
    ("Mandado de segurança", "não cabe ADI: ainda não há norma", False),
    ("STF", "no processo federal, julga originariamente", True)]),
    caption="Aprovado o projeto, o mandado de segurança perde o objeto e o parlamentar perde a legitimidade.")
B("Não podem impetrar: partido sozinho, cidadão, OAB.")
B("O Judiciário analisa <b>só vício formal</b>: desrespeito às regras <b>constitucionais</b> do processo.")
B("<b>Não analisa o conteúdo</b> de projeto de lei. Se a lei for aprovada, cabe ADI depois.")
B("<b>Exceção:</b> PEC tendente a abolir cláusula pétrea. A Constituição proíbe até que ela seja <b>deliberada</b> (art. 60, § 4º), então a própria votação já viola a Constituição, e o MS pode atacá-la.")
callout("stf", [
    "<b>MS 32.033 (2013): o projeto contra os novos partidos.</b> Tramitava na Câmara e no Senado um projeto de lei que restringia o acesso de "
    "partidos recém-criados ao fundo partidário e ao tempo de rádio e TV. Um senador impetrou mandado de segurança no STF, alegando que o "
    "conteúdo do projeto era inconstitucional e pedindo a suspensão da tramitação. O relator chegou a conceder liminar.",
    "No julgamento final, o Plenário <b>negou</b> o mandado de segurança. O STF afirmou que não pode fazer controle <b>de conteúdo</b> sobre "
    "projeto de <b>lei</b>: isso seria transformar o Tribunal num participante do debate parlamentar. O controle preventivo fica limitado aos "
    "<b>vícios formais</b> e à <b>PEC tendente a abolir cláusula pétrea</b>. Se a lei fosse aprovada, caberia ADI."])
callout("key", ["<b>Regimento interno não é controlado pelo Judiciário.</b> Briga sobre interpretação do regimento é <b>interna corporis</b> (Tema 1.120). "
                "Também é interna corporis a adoção do rito de urgência regimental (ADI 6.968). Só cabe controle se houver violação da Constituição."])
callout("caso", [
    "<i>Caso fictício.</i> Na Câmara, o presidente da Casa aplica uma regra do regimento sobre ordem de votação de destaques que a oposição "
    "considera errada. Um deputado impetra MS no STF. O pedido é negado: é questão <b>interna corporis</b>. Se, em vez disso, a Mesa enviasse "
    "um projeto de lei complementar à sanção depois de aprová-lo por maioria simples, aí sim haveria violação de regra <b>constitucional</b> "
    "(art. 69), e o MS seria cabível."])
callout("fgv", ["Na <b>2ª fase</b> de Constitucional, o mandado de segurança do parlamentar no STF contra PEC tendente a abolir cláusula pétrea é peça clássica."])

callout("pal", ["<b>Controle preventivo</b> é barrar a norma <b>antes</b> de ela nascer. O único caminho no Judiciário é o <b>mandado de segurança</b> de um <b>parlamentar</b>, que tem direito de não votar proposta inconstitucional. <b>Interna corporis</b> é assunto interno da Casa, como interpretar o regimento, que o Judiciário não revê. Exemplo: um senador impetra MS no STF contra PEC que acaba com o voto direto."])
H1("Mutação e revisão", "c5-mut", kicker="Capítulo V · Material, itens 11, 11.1.1 e 11.1.2")
H2("Por que a Constituição muda", "c5-mut-a", "baixa")
P("A Constituição precisa acompanhar a sociedade sem se romper. Ela é <b>rígida</b>, mais difícil de alterar do que uma lei, e é isso que garante "
  "a sua <b>supremacia</b>. Há duas formas de mudança: a <b>formal</b>, que altera o texto (a reforma por emendas e a revisão), e a "
  "<b>informal</b>, que muda o sentido sem tocar no texto (a mutação).")
callout("low", ["José Afonso da Silva defende iniciativa popular de PEC federal por analogia ao art. 61, § 2º. A posição majoritária, que vale na prova, é que <b>não cabe</b>."])
H2("Mutação constitucional", "c5-mut-b", "media")
P("Às vezes a Constituição muda sem que nenhuma vírgula seja alterada. O <b>texto</b> continua o mesmo, mas a <b>interpretação</b> muda, "
  "porque a sociedade mudou ou porque se percebeu que a leitura antiga era incompleta. É a <b>mutação constitucional</b>, obra do chamado "
  "\"poder constituinte difuso\". O limite é que a nova leitura tem de <b>caber nas palavras</b> do texto; se não couber, deixa de ser "
  "mutação e passa a ser uma interpretação inconstitucional.")
callout("ana", [
    "O <b>regulamento de um clube</b> diz, desde 1970, que \"os sócios podem trazer a família à piscina\". Na época, todos entendiam família como "
    "pai, mãe e filhos. Hoje, o clube entende que entram também o padrasto, a madrasta e o companheiro do mesmo sexo. Ninguém mudou o regulamento: "
    "mudou a forma de lê-lo.",
    "- <b>\"O regulamento\"</b> é o <b>texto constitucional</b>, que permanece.",
    "- <b>\"A nova leitura\"</b> é a <b>mutação</b>.",
    "- <b>\"Quem interpreta\"</b>, em regra, é o <b>STF</b>, mas o Legislativo também pode provocar mutações."])
mt = Table([
    [Paragraph('<font name="UI-SB" size="7" color="#A9874F">%s</font><br/><font name="BD-I" size="12.5" color="#1D1E22">'
               '"…é reconhecida a união estável entre o homem e a mulher como entidade familiar…"</font><br/>'
               '<font name="G-I" size="8" color="#6B6F78">Art. 226, § 3º. O texto não mudou desde 1988.</font>' % sp("O MESMO TEXTO"),
               ParagraphStyle("mq", alignment=TA_CENTER, leading=17)), ""],
    [Paragraph('<font name="UI-SB" size="7" color="#6B6F78">%s</font><br/><font name="G" size="9">Família protegida: só a união entre homem e mulher.</font>' % sp("LEITURA ANTIGA"),
               ParagraphStyle("ma", alignment=TA_CENTER, leading=13)),
     Paragraph('<font name="UI-SB" size="7" color="#7A1E2A">%s</font><br/><font name="G" size="9">A união homoafetiva também é entidade familiar (ADI 4.277 e ADPF 132, 2011).</font>' % sp("LEITURA ATUAL"),
               ParagraphStyle("mb", alignment=TA_CENTER, leading=13))]],
    colWidths=[CW / 2, CW / 2])
mt.setStyle(TableStyle([("SPAN", (0, 0), (1, 0)), ("BACKGROUND", (0, 0), (-1, 0), CARD), ("BOX", (0, 0), (-1, -1), 0.5, RULE),
                        ("LINEABOVE", (0, 0), (-1, 0), 1.6, GOLD), ("LINEABOVE", (0, 1), (-1, 1), 0.5, RULE),
                        ("LINEAFTER", (0, 1), (0, 1), 0.5, RULE), ("BACKGROUND", (0, 1), (-1, 1), HX("#EFEAE0")),
                        ("TOPPADDING", (0, 0), (-1, -1), 11), ("BOTTOMPADDING", (0, 0), (-1, -1), 11),
                        ("LEFTPADDING", (0, 0), (-1, -1), 14), ("RIGHTPADDING", (0, 0), (-1, -1), 14)]))
story.append(KeepTogether([Label("FIXE NA MEMÓRIA", 6.8, GOLD_D, align="c", space=2, after=3),
                           Paragraph("Mutação: o texto fica, o sentido muda", ss["illt"]), Spacer(1, 4), mt]))
story.append(Spacer(1, 10))
callout("stf", [
    "<b>ADI 4.277 e ADPF 132 (2011): a união homoafetiva.</b> O art. 226, § 3º, fala em união estável \"entre o homem e a mulher\", e o Código Civil "
    "repetia a fórmula. Casais do mesmo sexo não tinham seus direitos de família reconhecidos. O STF, por unanimidade, deu ao dispositivo "
    "interpretação conforme a Constituição: à luz da igualdade, da dignidade e da proibição de discriminação, a união homoafetiva também é "
    "<b>entidade familiar</b>, com os mesmos direitos. O texto não mudou; o sentido, sim."])
callout("stf", [
    "<b>ADIs 3.406 e 3.470 (2017): o amianto e o art. 52, X.</b> O STF julgava leis do Rio de Janeiro que proibiam o amianto e, no caminho, "
    "declarou incidentalmente inconstitucional um artigo da lei federal que o permitia. Surgiu a dúvida: essa declaração, feita em controle "
    "difuso, valeria para todos ou só entre as partes, dependendo de resolução do Senado (art. 52, X)?",
    "A maioria entendeu que a decisão do Plenário do STF, mesmo no controle difuso, <b>já vale para todos</b>, e que a resolução do Senado "
    "passou a ter a função de <b>dar publicidade</b> à decisão. É apontada como mutação do art. 52, X, embora o tema ainda divida a doutrina."])
H3("Outros exemplos e detalhes")
B("Do material: a progressão de regime nos crimes hediondos, os efeitos do mandado de injunção e a Súmula Vinculante 21 (depósito prévio em recurso administrativo).")
B("Formas apontadas pela doutrina: atos que complementam a Constituição, interpretação, práticas e costumes, \"construção\" constitucional. A <b>prática inconstitucional</b> não é mutação legítima.")
B("A mutação pode vir do Legislativo (ao regulamentar e depois mudar a lei) ou do Judiciário (ao definir o alcance da norma).")
callout("low", ["<b>Mutação pura x impura</b> é classificação doutrinária do material, e a OAB não cobra. A pura nasce de uma mudança de valores da "
                "sociedade como um todo; a impura, da pressão de grupos ou de práticas do governo, do Legislativo ou do Judiciário, sem refletir uma mudança social geral."])
callout("pal", ["<b>Mutação constitucional</b> é a Constituição <b>mudar de sentido sem mudar de texto</b>: as palavras são as mesmas, a interpretação muda com o tempo. Exemplo: \"família\" no art. 226 passou a incluir a união de pessoas do mesmo sexo (STF, 2011), sem nenhuma emenda."])
H2("Revisão constitucional (art. 3º do ADCT)", "c5-mut-c", "media")
P("O constituinte de 1988 previu que, cinco anos depois, haveria uma grande \"revisão geral\" da Constituição, com rito mais fácil. Ela "
  "aconteceu entre 1993 e 1994, gerou apenas seis emendas e se esgotou. Não pode ser repetida.")
table([["Característica", "Como foi"],
       ["Quando", "<b>Uma única vez</b>, cinco anos após a promulgação (1993–1994)."],
       ["Rito simplificado", "<b>Maioria absoluta</b>, <b>turno único</b>, <b>sessão unicameral</b>. Promulgação pela <b>Mesa do Congresso</b>."],
       ["Resultado", "6 Emendas Constitucionais de Revisão, em 1994."],
       ["Hoje", "<b>Não pode ser repetida</b>. As Constituições Estaduais também não podem prever revisão."]],
      [0.26, 0.74], first_col_bold=True)

H1("Reforma e seus limites", "c5-ref", kicker="Capítulo V · Material, item 11.1.3")
H2("O caminho das emendas", "c5-ref-a", "alta")
P("A <b>reforma</b> é a forma permanente de mudar o texto da Constituição: proposta por um legitimado, votação em <b>dois turnos em cada Casa com 3/5</b> "
  "e promulgação pelas <b>Mesas</b>. Quem a exerce é o <b>poder constituinte derivado reformador</b>: um poder criado pela própria Constituição e, "
  "por isso, <b>limitado</b> por ela. É aqui que entra a distinção mais importante do capítulo.")
callout("ana", [
    "Os <b>fundadores de uma empresa</b> escreveram o contrato social e deram aos futuros sócios o poder de alterá-lo. Mas deixaram cláusulas que "
    "não podem ser mudadas por ninguém: o nome da empresa e a sua finalidade principal. Se os sócios quiserem mudar isso, terão de fechar a empresa e abrir outra.",
    "- <b>\"Os fundadores\"</b> são o <b>poder constituinte originário</b>, de 1988: ilimitado.",
    "- <b>\"Os sócios que alteram o contrato\"</b> são o <b>poder reformador</b>, o Congresso: limitado.",
    "- <b>\"As cláusulas intocáveis\"</b> são as <b>cláusulas pétreas</b>.",
    "- <b>\"Fechar e abrir outra empresa\"</b> é fazer uma <b>nova Constituição</b>."])
H2("Os quatro tipos de limite", "c5-ref-b", "altissima")
lim = [("Temporal", "Não existe na CF/88: ela pôde ser emendada desde o primeiro dia."),
       ("Circunstancial", "Nenhuma emenda durante intervenção federal, estado de defesa ou estado de sítio. Intervenção de Estado em Município não impede."),
       ("Formal", "Só os legitimados propõem; 2 turnos com 3/5; sem Casa revisora; promulgação pelas Mesas; rejeitada não volta na mesma sessão legislativa."),
       ("Material", "As cláusulas pétreas, explícitas (art. 60, § 4º) e implícitas.")]
cells = []
for t, s in lim:
    cells.append([Paragraph('<font name="BD" size="16" color="#D9C59C">%s</font>' % t, ParagraphStyle("lt", leading=20)),
                  Spacer(1, 4),
                  Paragraph(s, ParagraphStyle("ls", fontName="G-I", fontSize=8.7, leading=12, textColor=SOFT))])
story.append(KeepTogether([Label("FIXE NA MEMÓRIA", 6.8, GOLD_D, align="c", space=2, after=3), Paragraph("Os limites ao poder de reforma", ss["illt"]), Spacer(1, 4),
                           grid(cells, 2, [("BACKGROUND", (0, 0), (-1, -1), CHAR), ("LINEAFTER", (0, 0), (0, -1), 0.4, FAINT),
                                           ("LINEBELOW", (0, 0), (-1, 0), 0.4, FAINT), ("TOPPADDING", (0, 0), (-1, -1), 12),
                                           ("BOTTOMPADDING", (0, 0), (-1, -1), 13), ("LEFTPADDING", (0, 0), (-1, -1), 14)])]))
story.append(Spacer(1, 10))
P("A razão do <b>limite circunstancial</b> é intuitiva: em momentos de crise grave, o ambiente político não é livre nem sereno o bastante para "
  "mexer na Constituição. Uma emenda aprovada sob estado de sítio poderia ser fruto da pressão do momento.")
callout("caso", [
    "<i>Caso fictício.</i> Diante de grave perturbação da ordem no Estado X, o Presidente decreta intervenção federal na segurança pública do Estado. "
    "Na mesma semana, a Câmara se prepara para votar em 2º turno uma PEC sobre o sistema tributário. A votação <b>não pode ocorrer</b> enquanto durar a "
    "intervenção. Foi exatamente o que aconteceu em 2018, durante a intervenção no Rio de Janeiro, quando a reforma da Previdência da época ficou parada."])
H3("Detalhes dos limites formais")
B("A iniciativa de PEC é <b>sempre concorrente</b>: ninguém tem iniciativa privativa. Não há iniciativa popular nem dos Municípios.")
B("<b>Tempo entre os turnos:</b> a Constituição não exige intervalo mínimo. Duas sessões no mesmo dia, com pouco tempo de diferença, foram aceitas (EC 62, ADI 4.357). O que não pode é votar os dois turnos numa única sessão.")
B("<b>Não existe Casa revisora</b> na PEC: as duas Casas precisam concordar com o mesmo texto. Mudança só de redação não obriga a voltar.")
B("<b>\"PEC paralela\":</b> pode-se promulgar a parte já aprovada pelas duas Casas, se for autônoma em relação ao resto, e o trecho alterado segue como nova PEC.")
B("<b>Substitutivo rejeitado</b> não impede a análise da proposta original (MS 22.503).")
callout("corr", ["O material diz (p. 58) que a PEC rejeitada poderia voltar numa sessão legislativa <b>extraordinária</b> do mesmo ano. É posição só doutrinária. "
                 "A FGV cobra a letra da Constituição: <b>não pode na mesma sessão legislativa</b>."])
callout("pal", ["- <b>Limite formal</b>: o caminho especial da PEC (quem propõe, 3/5, dois turnos).",
    "- <b>Limite circunstancial</b>: não se emenda a Constituição durante <b>intervenção federal, estado de defesa ou estado de sítio</b>.",
    "- <b>Limite material</b>: as <b>cláusulas pétreas</b>.",
    "- <b>Limite temporal</b>: a Constituição de 1988 não tem (a do Império tinha).",
    "Exemplo: com intervenção federal no Rio de Janeiro, em 2018, nenhuma PEC pôde ser promulgada."])
H2("Limites implícitos", "c5-ref-c", "media")
P("Além do que está escrito no art. 60, a doutrina e o STF reconhecem limites que decorrem da lógica do sistema. Se o Congresso pudesse, "
  "por exemplo, reduzir o quórum de emenda para maioria simples, todas as outras proteções cairiam com facilidade. Uma emenda <b>não pode</b>:")
B("tirar do <b>povo</b> a titularidade do poder constituinte;")
B("mudar <b>quem</b> altera a Constituição (por exemplo, deixando o Presidente emendar sozinho);")
B("<b>facilitar o processo de emenda</b>, como reduzir o quórum de 3/5;")
B("tornar os <b>mandatos eternos</b>;")
B("<b>criar novas cláusulas pétreas</b>: só pode reforçar as que existem;")
B("fazer a <b>\"dupla revisão\"</b>: revogar primeiro o art. 60, § 4º para depois abolir uma cláusula pétrea. Não é aceita no Brasil.")
callout("low", ["A discussão filosófica do material (Thomas Jefferson e a ideia de que cada geração deveria ser livre para refazer a Constituição) é só contexto. "
                "O argumento que prevalece: o poder originário é superior ao de reforma e pode proteger um núcleo; quem quiser mudá-lo precisa de uma nova Constituição."])

H1("Cláusulas pétreas", "c5-pet", kicker="Capítulo V · Material, itens 11.1.3.2 a 11.1.3.4")
H2("As quatro colunas do art. 60, § 4º", "c5-pet-a", "altissima")
P("As <b>cláusulas pétreas</b> são o núcleo duro da Constituição, os valores que o constituinte de 1988 quis proteger de qualquer maioria futura. "
  "A Constituição diz que não será objeto de deliberação a proposta de emenda <b>\"tendente a abolir\"</b> quatro coisas: a forma federativa "
  "de Estado; o voto direto, secreto, universal e periódico; a separação dos Poderes; e os direitos e garantias individuais.")
P("A expressão \"tendente a abolir\" é a chave. Ela não proíbe <b>qualquer mudança</b> nesses temas, mas apenas a que ataque o seu <b>núcleo "
  "essencial</b>. Uma emenda pode reorganizar competências entre os entes ou detalhar um direito, desde que não o esvazie.")
ill("As cláusulas pétreas explícitas", 282, temple_fn,
    caption="Macete FO·VO·SE·DI. Mudar a redação sem atingir o núcleo é permitido: a Constituição proíbe a emenda \"tendente a abolir\".")
H3("Forma federativa")
B("<b>Pode</b> mudar a divisão de competências, desde que preserve a autonomia dos entes. <b>Não pode</b> acabar com os Estados nem permitir a separação de um deles.")
callout("stf", [
    "<b>ADI 939 (1993): o IPMF.</b> A EC 3/1993 criou o Imposto Provisório sobre Movimentação Financeira, antecessor da CPMF, e determinou que ele "
    "seria cobrado no mesmo ano e também dos Estados e Municípios, afastando a anterioridade e a imunidade recíproca.",
    "Foi a primeira vez que o STF declarou inconstitucional uma <b>emenda à Constituição</b>. Cobrar imposto federal dos outros entes feria a "
    "<b>imunidade recíproca</b>, que protege a autonomia da Federação. E cobrar no mesmo ano feria a <b>anterioridade tributária</b>, que o Tribunal "
    "reconheceu como garantia individual do contribuinte, mesmo estando fora do art. 5º."])
H3("Separação dos Poderes")
B("Não pode suprimir a independência de um Poder, nem concentrar funções típicas de um Poder em outro.")
B("Uma emenda que implantasse o <b>parlamentarismo</b> é discutível: o povo escolheu o presidencialismo no plebiscito de 1993. Para parte da doutrina, a mudança exigiria nova consulta popular.")
H3("Voto direto, secreto, universal e periódico")
B("Não pode criar <b>eleição indireta</b> para Presidente nem acabar com o <b>voto secreto</b>.")
B("Não pode tirar o voto do <b>analfabeto</b> ou de quem tem <b>16 e 17 anos</b>: seria ferir a universalidade.")
B("Não pode criar <b>cargos vitalícios ou hereditários</b>, como uma monarquia, porque o voto precisa ser periódico.")
callout("stf", [
    "<b>MS 20.257 (1980): a prorrogação dos mandatos.</b> Ainda na Constituição anterior, tramitava uma emenda que prorrogava por dois anos os "
    "mandatos de prefeitos e vereadores, para fazer coincidir as eleições. Parlamentares impetraram mandado de segurança dizendo que a proposta "
    "feria a periodicidade dos mandatos, então protegida.",
    "O STF fixou duas lições que valem até hoje. Primeira: o parlamentar tem legitimidade para impetrar MS contra a <b>própria tramitação</b> de "
    "uma emenda que fira cláusula pétrea, porque a Constituição proíbe até a deliberação. Segunda: no mérito, uma prorrogação isolada, para "
    "coincidir eleições, <b>não aboliu</b> a periodicidade do voto. O pedido foi negado."])
callout("fgv", ["Pegadinha que falta no material: o <b>voto OBRIGATÓRIO não é cláusula pétrea</b>. Uma emenda pode tornar o voto facultativo, "
                "porque o art. 60, § 4º protege o voto direto, secreto, universal e periódico, e não a obrigatoriedade."])
H3("Direitos e garantias individuais")
B("<b>Todo o art. 5º</b> é protegido, inclusive os tratados de direitos humanos aprovados com o rito de emenda.")
B("Direitos fora do art. 5º também: a <b>anterioridade tributária</b> (ADI 939) e a <b>anterioridade eleitoral</b> do art. 16 (ADI 3.685).")
B("Do art. 6º ao art. 17, só o <b>núcleo essencial</b> é protegido, avaliado caso a caso.")
callout("stf", [
    "<b>ADI 3.685 (2006): a verticalização das coligações.</b> A EC 52/2006, promulgada em março de um ano eleitoral, acabou com a regra que "
    "obrigava os partidos a repetir nos Estados as coligações feitas para Presidente, e mandava aplicar a mudança já nas eleições daquele ano.",
    "O STF entendeu que a <b>anterioridade eleitoral</b> (art. 16: a lei que altera o processo eleitoral não se aplica à eleição que ocorra até "
    "um ano depois) é garantia individual do eleitor e, portanto, cláusula pétrea. A emenda valeu, mas <b>só a partir das eleições seguintes</b>."])
callout("caso", [
    "<i>Caso fictício.</i> Uma PEC propõe que leis penais mais severas possam retroagir para punir crimes de corrupção cometidos antes da sua "
    "vigência. Mesmo com amplo apoio popular, a proposta <b>não pode sequer ser votada</b>: ela tende a abolir a garantia da irretroatividade "
    "da lei penal mais grave (art. 5º, XL). Um deputado pode impetrar MS no STF para interromper a tramitação."])
callout("pal", ["<b>\"Tendente a abolir\"</b> quer dizer que a emenda não pode <b>esvaziar</b> o núcleo da cláusula pétrea; ela pode, porém, <b>mexer</b> no tema sem destruí-lo. Exemplo: emenda que cria novo direito fundamental é válida; emenda que acaba com o habeas corpus é inválida."])
H2("Como as cláusulas pétreas são protegidas", "c5-pet-b", "alta")
B("<b>Antes da votação:</b> cabe MS de parlamentar contra a tramitação da PEC, porque a Constituição proíbe até a <b>deliberação</b> (MS 20.257).")
B("<b>Depois da promulgação:</b> a emenda pode ser atacada por ADI no STF ou em qualquer processo, perante qualquer juiz, no controle difuso.")
H2("Direitos sociais são cláusula pétrea?", "c5-pet-c", "media")
P("O art. 60, § 4º, IV fala em \"direitos e garantias <b>individuais</b>\". Os direitos sociais (saúde, educação, previdência, trabalho) estão "
  "em outro capítulo. Eles também são intocáveis? A questão divide a doutrina e não tem uma resposta fechada no STF.")
callout("cor", [
    "- <b>Corrente ampliativa (José Afonso da Silva, Barroso, Bonavides, Ingo Sarlet):</b> sim. Os direitos sociais são direitos fundamentais e "
    "estão protegidos, porque o constituinte usou \"individuais\" num sentido amplo.",
    "- <b>Corrente restritiva (minoritária):</b> não. A Constituição falou em direitos individuais, e a proteção não deve ser estendida.",
    "- <b>Posição intermediária, a melhor para a prova:</b> as regras sobre direitos sociais podem ser alteradas, inclusive para reduzir benefícios, "
    "<b>desde que não se atinja o núcleo essencial</b>. É a linha que o STF seguiu ao manter as reformas da Previdência (ECs 20, 41 e 103)."])
callout("ex", ["Uma emenda que <b>extinguisse o SUS</b> ou o ensino público provavelmente seria inconstitucional. Extinguir o <b>salário-família</b>, havendo outros benefícios às famílias, provavelmente não."])
B("<b>Efeito cliquet</b> ou <b>vedação ao retrocesso social</b>: os direitos sociais conquistados não podem ser simplesmente desfeitos. A análise considera o sistema como um todo, e não cada benefício isolado.")

H1("Controle da emenda e direito adquirido", "c5-ctrl2", kicker="Capítulo V · Material, item 12")
H2("Controle judicial da PEC e da emenda promulgada", "c5-ctrl2-a", "alta")
P("A emenda constitucional não é imune ao controle. Como o poder reformador é limitado, o que ele produz pode ser inconstitucional, e o STF "
  "pode dizer isso, como fez na ADI 939. O controle muda conforme o momento:")
B("<b>PEC em tramitação:</b> só MS de parlamentar. Se a emenda for promulgada, o MS perde o objeto (MS 24.430).")
B("<b>Emenda promulgada:</b> controle difuso ou concentrado, sobre a forma e o conteúdo.")
callout("key", ["<b>O vício não some com o tempo.</b> Não existe \"usucapião de constitucionalidade\": uma norma inconstitucional não vira válida por estar em vigor há anos (ADI 4.451)."])
callout("pal", ["<b>Direito adquirido</b> é o direito que a pessoa <b>já conquistou</b> porque cumpriu todos os requisitos antes da mudança. Exemplo: quem já tinha tempo para se aposentar antes da Reforma da Previdência pode se aposentar pelas regras antigas, mesmo que só peça depois."])
H2("Emenda x direito adquirido", "c5-ctrl2-b", "media")
P("O art. 5º, XXXVI diz que \"a lei não prejudicará o direito adquirido\". Mas uma <b>emenda constitucional</b> pode atingir um direito já "
  "adquirido? Aqui, a doutrina e a prática do STF caminham de forma um pouco diferente.")
callout("cor", [
    "- <b>Doutrina majoritária:</b> a emenda <b>não pode</b> atingir direito adquirido. A garantia do art. 5º, XXXVI é individual e, por isso, "
    "cláusula pétrea (art. 60, § 4º, IV). A palavra \"lei\" ali deve ser lida em sentido amplo, abrangendo as emendas.",
    "- <b>Prática do STF:</b> o Tribunal protege o direito adquirido, mas afirma que <b>não existe direito adquirido a regime jurídico</b>. "
    "Quem é servidor não tem direito de manter para sempre as regras de remuneração ou aposentadoria vigentes quando entrou.",
    "- <b>Posição minoritária:</b> o direito adquirido seria oponível só à lei, e não à emenda, porque o constituinte derivado poderia redefinir seu alcance."])
callout("stf", [
    "<b>Tema 480: o teto remuneratório.</b> A EC 41/2003 fixou um teto para a remuneração dos servidores e mandou aplicá-lo também a quem já "
    "recebia acima dele. Servidores que ganhavam mais alegaram direito adquirido e irredutibilidade de vencimentos.",
    "O STF decidiu que o teto se aplica <b>de imediato</b>, inclusive a quem já recebia acima: não há direito adquirido a receber em desacordo "
    "com a Constituição, nem a regime jurídico de remuneração. Os valores excedentes deixaram de ser pagos a partir da emenda."])
B("<b>Retroatividade:</b> as emendas têm retroatividade <b>mínima</b>: alcançam os efeitos futuros de atos passados. Num contrato assinado antes de uma emenda, as <b>parcelas futuras</b> seguem a regra nova; as já vencidas, não. Retroatividade média ou máxima só vale para norma <b>originária</b> e se estiver expressa.")

flashcards("fc5", [
    ("Quem pode impetrar MS contra a tramitação de um projeto inconstitucional?",
     "Só o <b>parlamentar da Casa</b> onde tramita, no STF, e só por vício formal, ou contra PEC tendente a abolir cláusula pétrea (MS 32.033)."),
    ("O voto obrigatório é cláusula pétrea?",
     "<b>Não.</b> São pétreos o voto direto, secreto, universal e periódico."),
    ("Pode haver emenda constitucional durante intervenção federal?",
     "Não, nem durante estado de defesa ou de sítio. É o limite <b>circunstancial</b>."),
    ("O que é mutação constitucional? Dê um exemplo.",
     "Mudança de <b>sentido</b> sem mudança do <b>texto</b>. Ex.: a união homoafetiva como entidade familiar (ADI 4.277) e o novo papel do Senado no art. 52, X."),
    ("Uma lei inconstitucional em vigor há 20 anos se torna válida?",
     "Não. Não existe \"<b>usucapião de constitucionalidade</b>\" (ADI 4.451)."),
    ("Uma emenda pode reduzir o quórum de 3/5 para aprovar PEC?",
     "Não. É limite <b>implícito</b>: o processo de reforma não pode ser facilitado."),
    ("Uma emenda constitucional já foi declarada inconstitucional pelo STF?",
     "Sim. A primeira foi a EC 3/1993, do IPMF (ADI 939), por ferir a imunidade recíproca e a anterioridade tributária."),
    ("Um MS contra a votação de uma PEC foi impetrado, mas a emenda foi promulgada. E agora?",
     "O MS <b>perde o objeto</b> (MS 24.430). A via passa a ser a ADI ou o controle difuso."),
])
