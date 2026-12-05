# -*- coding: utf-8 -*-
# CAPÍTULO VI — RESCISÃO, AVISO PRÉVIO E FGTS
opener("VI", "Capítulo VI", "O fim<br/>do contrato",
       ["Todo contrato termina um dia, e a forma como ele termina decide quanto o empregado leva para casa: aviso prévio, "
        "férias, 13º, multa de 40% e saque do FGTS dependem de quem rompeu e por quê.",
        "É o tema em que a FGV mais monta casos com contas: \"quais verbas são devidas?\"."],
       [("As formas de rescisão e as verbas", "c6-verbas"), ("Justa causa", "c6-jc"), ("Rescisão indireta", "c6-ri"),
        ("Acordo e culpa recíproca", "c6-acordo"), ("Aviso prévio", "c6-aviso"), ("Prazos, multas e quitação", "c6-quit"),
        ("FGTS: depósitos, multa e saque", "c6-fgts"), ("Flashcards do capítulo", "fc6")],
       "door", "Cap. VI · Rescisão e FGTS", "cap6")

# ---------------------------------------------------------------------
H1("As formas de rescisão e as verbas", "c6-verbas", kicker="Capítulo VI · O quadro mais importante do guia")
H2("Quem rompeu e por quê", "c6-verbas-a", "altissima")
P("A lógica é simples: quanto mais a ruptura for <b>culpa ou vontade do empregador</b>, mais o empregado recebe. Quanto mais for "
  "<b>culpa ou vontade do empregado</b>, menos ele recebe. Por isso a dispensa sem justa causa é a mais cara, e a justa causa, a mais barata.")
callout("ana", [
    "Pense no fim de um <b>aluguel</b>.",
    "- <b>\"O dono que pede o imóvel de volta sem motivo\"</b> paga multa ao inquilino: é a <b>dispensa sem justa causa</b>.",
    "- <b>\"O inquilino que decide sair\"</b> avisa antes e não ganha multa: é o <b>pedido de demissão</b>.",
    "- <b>\"O inquilino despejado por destruir o imóvel\"</b> sai sem nada além do que já era dele: é a <b>justa causa</b>.",
    "- <b>\"O inquilino que sai porque o dono cortou a água\"</b> recebe como se tivesse sido despejado sem motivo: é a <b>rescisão indireta</b>.",
    "- <b>\"Os dois combinam o fim e dividem a multa\"</b>: é o <b>acordo</b> do art. 484-A."])
ill("Quais verbas são devidas em cada rescisão", 236, grid_fn(
    ["Saldo de salário", "Aviso prévio", "13º propor-cional", "Férias prop. + 1/3", "Férias vencidas + 1/3", "Saque do FGTS", "Multa do FGTS", "Seguro-desem-prego"],
    [("Sem justa causa", [True, True, True, True, True, True, "40%", True]),
     ("Rescisão indireta", [True, True, True, True, True, True, "40%", True]),
     ("Pedido de demissão", [True, "dá aviso", True, True, True, False, False, False]),
     ("Justa causa", [True, False, False, False, True, False, False, False]),
     ("Culpa recíproca", [True, "50%", "50%", "50%", True, True, "20%", False]),
     ("Acordo (art. 484-A)", [True, "metade", True, True, True, "80%", "20%", False]),
     ("Fim do prazo determinado", [True, False, True, True, True, True, False, False])], head_h=40),
    caption="Aviso prévio \"metade\" = metade do aviso indenizado. No pedido de demissão, quem deve o aviso é o empregado.")
callout("key", ["Duas verbas aparecem em <b>todas</b> as linhas: o <b>saldo de salário</b> e as <b>férias vencidas</b> com 1/3. "
                "Elas já eram do empregado, e nem a justa causa as tira."])
callout("fgv", ["O enunciado típico: \"empregado com 2 anos e 5 meses de casa pede demissão. Quais verbas recebe?\". Resposta: saldo de "
                "salário, 13º proporcional, férias proporcionais + 1/3 e férias vencidas + 1/3, se houver. <b>Não</b> recebe aviso prévio "
                "(ele é que deve dá-lo), multa de 40%, saque do FGTS nem seguro-desemprego."])

# ---------------------------------------------------------------------
callout("pal", ["- <b>Saldo de salário</b>: os dias trabalhados no último mês.",
    "- <b>Férias vencidas e proporcionais</b>, sempre com <b>1/3</b>; <b>13º proporcional</b>.",
    "- <b>Aviso prévio</b> trabalhado ou indenizado.",
    "- <b>FGTS</b> com <b>multa de 40%</b> e guias do <b>seguro-desemprego</b>, na dispensa sem justa causa.",
    "Exemplo: dispensada sem justa causa, Ana recebe tudo isso; se pede demissão, perde o saque do FGTS, a multa e o seguro-desemprego."])
H1("Justa causa", "c6-jc", kicker="Capítulo VI · Art. 482")
H2("As faltas graves do empregado", "c6-jc-a", "alta")
P("A <b>justa causa</b> é a dispensa motivada por uma falta grave do empregado, que torna impossível continuar a relação. "
  "É a pena máxima do Direito do Trabalho, por isso a lei lista as faltas (<b>taxatividade</b>) e a jurisprudência exige requisitos.")
table([["Alínea", "Falta", "Exemplo"],
       ["a", "Improbidade", "Furtar mercadoria, falsificar atestado"],
       ["b", "Incontinência de conduta ou mau procedimento", "Assédio sexual a colega"],
       ["c", "Negociação habitual concorrente, sem permissão", "Vender por conta própria os produtos que a empresa vende"],
       ["d", "Condenação criminal transitada, sem suspensão da pena", "Preso, não pode trabalhar"],
       ["e", "Desídia", "Atrasos e faltas repetidos, mesmo após punições"],
       ["f", "Embriaguez habitual ou em serviço", "Chegar embriagado para operar máquina"],
       ["g", "Violação de segredo da empresa", "Passar fórmula ao concorrente"],
       ["h", "Indisciplina (ordem geral) ou insubordinação (ordem pessoal)", "Recusar ordem direta e lícita do chefe"],
       ["i", "Abandono de emprego", "Faltar mais de <b>30 dias</b> sem justificar (Súmula 32)"],
       ["j / k", "Ato lesivo da honra ou ofensas físicas", "Agredir colega ou chefe, salvo legítima defesa"],
       ["l", "Prática constante de jogos de azar", "Apostas no local de trabalho"],
       ["m", "Perda da habilitação ou requisito da profissão, por dolo", "Motorista que perde a CNH por dirigir alcoolizado"]],
      [0.09, 0.47, 0.44])
H3("Os requisitos para a justa causa valer")
B("<b>Gravidade</b> e <b>proporcionalidade</b>: a pena deve combinar com a falta. Um atraso isolado pede advertência, não dispensa.")
B("<b>Imediatidade</b>: o empregador deve punir logo que souber da falta; demorar significa perdão tácito.")
B("<b>Nexo</b> entre a falta e a punição, e <b>non bis in idem</b>: a mesma falta não pode ser punida duas vezes. Quem já levou "
  "suspensão por um fato não pode ser dispensado pelo mesmo fato.")
callout("caso", [
    "<i>Caso fictício.</i> Tiago falta três dias sem avisar. A empresa o suspende por 2 dias. Na volta, o gerente decide que "
    "\"pensando melhor\" vai dispensá-lo por justa causa pelas mesmas faltas.",
    "A justa causa é <b>inválida</b>: as faltas já foram punidas com a suspensão (non bis in idem). A dispensa vira <b>sem justa causa</b>, "
    "com todas as verbas."])
callout("cor", [
    "<b>Alcoolismo crônico é justa causa?</b>",
    "- <b>Corrente majoritária (TST)</b>: <b>não</b>. O alcoolismo crônico é <b>doença</b> reconhecida pela OMS; o empregador deve "
    "encaminhar o empregado ao tratamento e ao INSS, não dispensá-lo. A dispensa pode até ser discriminatória.",
    "- <b>Corrente minoritária</b>: a letra do art. 482, f, fala em \"embriaguez habitual\" e autorizaria a justa causa.",
    "Na prova, siga o TST: <b>embriaguez em serviço</b> eventual pode ser justa causa; <b>alcoolismo crônico</b> é doença."])

# ---------------------------------------------------------------------
callout("pal", ["A <b>justa causa</b> precisa de três cuidados: <b>imediatidade</b> (punir logo que souber), <b>gravidade</b> e <b>proporcionalidade</b> (falta pequena pede advertência, não dispensa). Exemplo: a empresa soube do furto em janeiro e só dispensou em junho; o atraso pode configurar <b>perdão tácito</b>."])
H1("Rescisão indireta", "c6-ri", kicker="Capítulo VI · Art. 483")
H2("A justa causa do empregador", "c6-ri-a", "alta")
P("Na <b>rescisão indireta</b>, quem comete a falta grave é o <b>empregador</b>. O empregado considera o contrato rompido e recebe "
  "<b>tudo</b> o que receberia na dispensa sem justa causa: aviso prévio, multa de 40%, saque do FGTS e seguro-desemprego.")
B("<b>a)</b> exigir serviços superiores às forças do empregado, proibidos por lei, contrários aos bons costumes ou alheios ao contrato;")
B("<b>b)</b> tratar o empregado com <b>rigor excessivo</b>;")
B("<b>c)</b> expô-lo a perigo manifesto de mal considerável;")
B("<b>d)</b> <b>não cumprir as obrigações do contrato</b>: atrasar salários, não depositar o FGTS, não pagar horas extras;")
B("<b>e)</b> e <b>f)</b> ofender a honra ou fisicamente o empregado ou sua família;")
B("<b>g)</b> reduzir o trabalho por peça ou tarefa, afetando o salário.")
B("Nas alíneas <b>d</b> e <b>g</b>, o empregado pode escolher <b>continuar trabalhando</b> até a decisão judicial (art. 483, § 3º).")
callout("stf", [
    "<b>FGTS não depositado e rescisão indireta.</b> Empresas alegavam que a falta de depósito do FGTS não prejudicava o empregado "
    "durante o contrato, porque ele só poderia sacar o fundo depois, e que por isso não seria falta grave.",
    "O TST firmou, em tese vinculante, que a <b>ausência ou irregularidade dos depósitos do FGTS</b> é descumprimento contratual grave, "
    "que autoriza a <b>rescisão indireta</b>, sem necessidade de imediatidade. O mesmo raciocínio vale para a supressão reiterada do "
    "intervalo e das horas extras."],
    title="O TST JÁ DECIDIU")

# ---------------------------------------------------------------------
callout("pal", ["<b>Rescisão indireta</b> é o empregado \"dar justa causa\" no patrão, por falta grave dele: salário atrasado, exigir serviço proibido, rigor excessivo, assédio. O empregado sai e recebe <b>como se tivesse sido dispensado sem justa causa</b>. Exemplo: imagine que um advogado processe a empresa que não deposita o FGTS há 1 ano, pedindo a rescisão indireta e todas as verbas."])
H1("Acordo e culpa recíproca", "c6-acordo", kicker="Capítulo VI · As rupturas \"pela metade\"")
H2("O acordo do art. 484-A", "c6-acordo-a", "alta")
P("Desde 2017, empregado e empregador podem extinguir o contrato <b>de comum acordo</b>. Antes, era comum o \"acordo\" ilegal: "
  "a empresa dispensava, o empregado sacava o FGTS e devolvia a multa por fora. A lei legalizou o meio-termo.")
B("Paga-se pela <b>metade</b>: o aviso prévio, se indenizado, e a <b>multa do FGTS</b>, que fica em <b>20%</b>.")
B("As demais verbas, <b>integralmente</b>: saldo de salário, 13º proporcional, férias proporcionais e vencidas com 1/3.")
B("O empregado saca até <b>80%</b> do saldo do FGTS.")
B("<b>Não</b> há direito ao <b>seguro-desemprego</b>.")
callout("mem", ["Acordo = <b>metade, metade, 80, zero</b>: metade do aviso, metade da multa (20%), 80% do FGTS, zero de seguro-desemprego."])
callout("pal", ["No <b>acordo</b> (art. 484-A), empregado e patrão decidem juntos encerrar o contrato. O empregado recebe <b>metade do aviso indenizado</b> e <b>metade da multa do FGTS</b> (20%), saca <b>80%</b> do FGTS e <b>não</b> tem seguro-desemprego. Exemplo: Ana quer sair para abrir um negócio e a empresa concorda com o acordo."])
H2("Culpa recíproca", "c6-acordo-b", "media")
P("Quando <b>os dois</b> cometem falta grave ao mesmo tempo, reconhecida pelo juiz (art. 484), o empregado recebe <b>50%</b> do "
  "aviso prévio, do 13º e das férias proporcionais (Súmula 14) e a multa do FGTS cai para <b>20%</b>. Ele saca o FGTS, mas não tem "
  "seguro-desemprego.")

# ---------------------------------------------------------------------
H1("Aviso prévio", "c6-aviso", kicker="Capítulo VI · Arts. 487 a 491 e Lei 12.506/2011")
H2("O prazo proporcional", "c6-aviso-a", "altissima")
P("O <b>aviso prévio</b> é a comunicação antecipada de que o contrato vai acabar, para que o empregado procure outro emprego e o "
  "empregador procure outro empregado. Vale para os dois lados: quem rompe sem justa causa avisa o outro.")
B("O mínimo é de <b>30 dias</b> (art. 7º, XXI, da CF). A Lei 12.506/2011 acrescenta <b>3 dias por ano completo</b> de serviço, até "
  "o máximo de <b>90 dias</b> no total.")
B("O acréscimo proporcional é um direito <b>só do empregado</b>: quando ele pede demissão, deve ao empregador apenas 30 dias.")
B("O aviso <b>indenizado</b> conta como tempo de serviço: a data de saída na CTPS é a do fim do aviso (art. 487, § 1º; OJ 82).")
callout("caso", [
    "<i>Caso fictício.</i> Vera trabalhou 8 anos e 7 meses e é dispensada sem justa causa.",
    "Ela tem <b>30 + (8 x 3) = 54 dias</b> de aviso prévio. Os 7 meses não contam, porque o acréscimo é por <b>ano completo</b>. "
    "Se fosse ela a pedir demissão, deveria só <b>30 dias</b>."])
callout("pal", ["O <b>aviso prévio</b> é de <b>30 dias</b>, mais <b>3 dias por ano completo</b> na empresa, até <b>90 dias</b>. O acréscimo só beneficia o <b>empregado</b> (quando ele pede demissão, deve só 30 dias). Exemplo: 10 anos de casa dão 30 + 30 = 60 dias de aviso."])
H2("Como se cumpre o aviso", "c6-aviso-b", "alta")
B("Aviso dado pelo <b>empregador</b>: o empregado escolhe entre trabalhar <b>2 horas a menos por dia</b> ou faltar <b>7 dias corridos</b> "
  "no fim, sem desconto (art. 488). Pagar essas horas em vez de reduzi-las é <b>ilegal</b>: o aviso fica nulo (Súmula 230).")
B("No trabalho <b>rural</b>, a redução é de <b>1 dia por semana</b> (Lei 5.889, art. 15).")
B("Se o <b>empregado</b> não der o aviso ao pedir demissão, o empregador pode <b>descontar</b> os salários do período (art. 487, § 2º).")
B("O aviso é <b>irrenunciável</b> pelo empregado: o pedido de dispensa do cumprimento não exime o empregador de pagá-lo, salvo se "
  "o empregado já tiver novo emprego (Súmula 276; Tema 227 do TST, vinculante).")
B("A parte que deu o aviso pode <b>reconsiderar</b>, mas a outra pode aceitar ou não (art. 489).")
B("<b>Justa causa no curso do aviso</b>: se do empregador, ele paga o restante do aviso (art. 490); se do empregado, ele perde o "
  "restante do aviso (art. 491) e, salvo no abandono de emprego, as verbas rescisórias de natureza indenizatória (Súmula 73).")
callout("mem", ["<b>30 + 3 por ano, até 90.</b> Redução: <b>2 horas ou 7 dias</b> (rural: 1 dia por semana). Pagar a redução = aviso nulo."])

# ---------------------------------------------------------------------
callout("pal", ["No aviso dado pelo patrão, o empregado tem a jornada <b>reduzida em 2 horas por dia</b> ou falta <b>7 dias corridos</b> no fim, sem desconto, para procurar emprego. Exemplo: Ana escolhe sair 2 horas mais cedo todos os dias durante o aviso."])
H1("Prazos, multas e quitação", "c6-quit", kicker="Capítulo VI · Arts. 477, 467 e 507-B")
H2("O prazo de 10 dias e as duas multas", "c6-quit-a", "alta")
B("O empregador entrega os documentos e paga as verbas em até <b>10 dias</b> contados do <b>término do contrato</b>, em qualquer "
  "modalidade de rescisão (art. 477, § 6º).")
B("Atrasou: paga ao empregado <b>multa de 1 salário</b> (art. 477, § 8º), além da multa administrativa. A multa é devida mesmo "
  "que o vínculo só seja reconhecido em juízo (Súmula 462).")
B("Na Justiça, as verbas <b>incontroversas</b> não pagas na <b>primeira audiência</b> são acrescidas de <b>50%</b> (art. 467).")
B("Desde 2017, a rescisão <b>não precisa ser homologada</b> pelo sindicato, qualquer que seja o tempo de casa.")
callout("mem", ["<b>477 = 10 dias, multa de 1 salário.</b> <b>467 = primeira audiência, mais 50%.</b>"])
callout("pal", ["- <b>Multa do art. 477</b>: se o patrão não paga as verbas em <b>10 dias</b> do fim do contrato, paga <b>1 salário</b> de multa ao empregado.",
    "- <b>Multa do art. 467</b>: se, no processo, não paga na <b>primeira audiência</b> as verbas que ele mesmo reconhece (incontroversas), paga <b>50% a mais</b> sobre elas.",
    "Exemplo: a loja reconhece no processo que deve R$ 4.000 de férias e não paga na audiência; passa a dever R$ 6.000."])
H2("Quitação e PDV", "c6-quit-b", "media")
B("A quitação dada pelo empregado vale para as <b>parcelas e valores expressamente consignados</b> no recibo, salvo ressalva (Súmula 330).")
B("<b>Quitação anual</b>: durante ou depois do contrato, empregado e empregador podem firmar, <b>perante o sindicato</b>, termo de "
  "quitação anual das obrigações, com eficácia liberatória das parcelas nele especificadas (art. 507-B).")
B("<b>Plano de Demissão Voluntária</b> previsto em <b>norma coletiva</b>: dá <b>quitação plena e irrevogável</b> dos direitos do "
  "contrato, salvo disposição em contrário (art. 477-B).")
callout("stf", [
    "<b>RE 590.415, Tema 152 (2015): o PDV do Banco do Estado de Santa Catarina.</b> Uma empregada aderiu ao PDV do banco, recebeu "
    "a indenização e depois ajuizou ação cobrando outras verbas do contrato. O plano, aprovado em acordo coletivo, dizia que a "
    "adesão dava quitação ampla.",
    "O STF decidiu que a quitação ampla é <b>válida</b> quando o PDV foi aprovado em <b>acordo coletivo</b> e a cláusula consta do "
    "acordo e dos documentos assinados pelo empregado. A Reforma de 2017 transformou essa tese no art. 477-B."])
H2("Dispensa coletiva", "c6-quit-c", "media")
P("A lei diz que as dispensas individuais, plúrimas ou coletivas se equiparam e não precisam de autorização do sindicato nem de "
  "norma coletiva (art. 477-A).")
callout("stf", [
    "<b>RE 999.435, Tema 638 (2022): a dispensa em massa da Embraer.</b> Em 2009, na crise econômica, a Embraer dispensou mais de "
    "4 mil empregados de uma vez, sem conversar com o sindicato. A Justiça do Trabalho entendeu que a dispensa em massa exigia "
    "negociação prévia.",
    "O STF fixou que a <b>intervenção sindical prévia</b> é exigência procedimental <b>imprescindível</b> para a dispensa em massa. "
    "Mas atenção: o sindicato precisa ser <b>chamado ao diálogo</b>; ele <b>não precisa autorizar</b> nem é necessário fechar acordo coletivo."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Dispensa coletiva</b> é mandar embora muitos empregados de uma vez, pelo mesmo motivo. O STF (Tema 638) exige <b>diálogo prévio com o sindicato</b> antes dela, mas <b>não exige a autorização</b> do sindicato nem um acordo. Exemplo: a fábrica que fecha um turno precisa chamar o sindicato para negociar antes."])
H1("FGTS: depósitos, multa e saque", "c6-fgts", kicker="Capítulo VI · Lei 8.036/1990")
H2("Os depósitos e a multa", "c6-fgts-a", "alta")
P("O <b>FGTS</b> é uma poupança forçada em nome do empregado: todo mês o empregador deposita <b>8%</b> da remuneração numa conta "
  "vinculada (art. 15). Para o <b>aprendiz</b>, a alíquota é de <b>2%</b>. O empregado não paga nada.")
callout("ana", [
    "Pense num <b>cofrinho trancado</b> que \"o patrão\" enche todo mês com 8% do salário do \"empregado\".",
    "- <b>\"A chave do cofrinho\"</b> só é entregue em situações da lei: dispensa sem justa causa, aposentadoria, casa própria, doença grave.",
    "- <b>\"A multa de 40%\"</b> é um castigo para o patrão que dispensa sem motivo: ele põe no cofrinho mais 40% de tudo o que "
    "foi depositado durante o contrato.",
    "- <b>\"Pedir demissão ou ser dispensado por justa causa\"</b> não abre o cofrinho, mas o dinheiro <b>não se perde</b>: continua "
    "na conta, rendendo, até surgir outra hipótese de saque."])
B("A multa é de <b>40%</b> sobre o total depositado no contrato, corrigido, na dispensa sem justa causa e na rescisão indireta "
  "(art. 18, § 1º); de <b>20%</b> na culpa recíproca, na força maior e no acordo do art. 484-A.")
B("O afastamento por <b>acidente do trabalho</b> e o <b>serviço militar</b> não interrompem os depósitos (art. 15, § 5º).")
B("Contrato <b>nulo</b> com a Administração Pública, por falta de concurso: o trabalhador só tem direito ao salário das horas "
  "trabalhadas e aos <b>depósitos do FGTS</b> (Súmula 363).")
callout("pal", ["O <b>FGTS</b> é um depósito mensal de <b>8%</b> do salário (2% para o aprendiz) numa conta da Caixa em nome do empregado. Na dispensa sem justa causa, o patrão paga <b>multa de 40%</b> sobre todo o saldo depositado. Exemplo: Ana tem R$ 10.000 na conta; dispensada, recebe mais R$ 4.000 de multa e saca tudo."])
H2("Quando o empregado pode sacar (art. 20)", "c6-fgts-b", "alta")
table([["Pode sacar", "Não pode sacar"],
       ["Dispensa sem justa causa e rescisão indireta", "Pedido de demissão"],
       ["Culpa recíproca e força maior", "Dispensa por justa causa"],
       ["Acordo do art. 484-A (até 80%)", ""],
       ["Fim do contrato por prazo determinado", ""],
       ["Extinção da empresa ou morte do empregador individual", ""],
       ["Aposentadoria; 70 anos ou mais; morte (para os dependentes)", ""],
       ["Doenças graves (HIV, câncer, estágio terminal) do titular ou dependente", ""],
       ["Compra da casa própria e amortização do financiamento", ""],
       ["3 anos ininterruptos fora do regime do FGTS", ""],
       ["Calamidade pública e saque-aniversário (se optante)", ""]], [0.62, 0.38])
callout("corr", ["<b>Saque-aniversário.</b> Quem opta por sacar uma parte do FGTS todo ano, no mês do aniversário, ao ser dispensado sem "
                 "justa causa recebe só a <b>multa de 40%</b>; o saldo da conta não é liberado. A multa continua devida normalmente."])

flashcards("fc6", [
    ("Quais verbas recebe quem pede demissão?",
     "Saldo de salário, 13º proporcional, férias proporcionais e vencidas + 1/3. <b>Não</b>: aviso (ele deve), multa de 40%, saque, seguro-desemprego."),
    ("Quais verbas recebe quem é dispensado por justa causa?",
     "Só o <b>saldo de salário</b> e as <b>férias vencidas</b> + 1/3."),
    ("No acordo do art. 484-A, quanto é a multa do FGTS e quanto se saca?",
     "Multa de <b>20%</b>; saque de até <b>80%</b>; aviso indenizado pela <b>metade</b>; sem seguro-desemprego."),
    ("Quantos dias de aviso prévio tem quem trabalhou 10 anos e 11 meses?",
     "<b>60 dias</b>: 30 + (10 x 3). Os meses não contam. O máximo é 90."),
    ("Pode o empregador pagar as 2 horas de redução em vez de concedê-las?",
     "<b>Não.</b> O aviso fica nulo e deve ser concedido de novo ou pago (Súmula 230)."),
    ("Qual o prazo para pagar as verbas rescisórias e a multa pelo atraso?",
     "<b>10 dias</b> do término do contrato; multa de <b>1 salário</b> (art. 477, §§ 6º e 8º)."),
    ("A dispensa em massa precisa de autorização do sindicato?",
     "<b>Não</b> precisa de autorização, mas exige <b>intervenção sindical prévia</b>, com diálogo (Tema 638 do STF)."),
    ("Quem pede demissão perde o FGTS depositado?",
     "<b>Não.</b> Não saca naquele momento, mas o saldo continua na conta para outra hipótese de saque."),
])
