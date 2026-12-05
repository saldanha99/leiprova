# -*- coding: utf-8 -*-
# CAPÍTULO V — LIQUIDAÇÃO E EXECUÇÃO
opener("V", "Capítulo V", "Liquidação<br/>e execução",
       ["Ganhar a ação não coloca dinheiro no bolso do trabalhador. Primeiro é preciso saber quanto é devido (a liquidação); depois, "
        "obrigar o devedor a pagar (a execução).",
        "A FGV cobra os prazos da execução (8 dias, 48 horas, 5 dias), a preclusão na impugnação dos cálculos, a garantia do juízo, "
        "os embargos e a execução contra a Fazenda Pública."],
       [("Títulos e início da execução", "c5-tit"), ("Liquidação e cálculos", "c5-liq"),
        ("Citação, garantia e penhora", "c5-gar"), ("Embargos à execução e impugnação", "c5-emb"),
        ("Execução contra a Fazenda Pública", "c5-faz"), ("Desconsideração, prescrição intercorrente e outros incidentes", "c5-inc"),
        ("Flashcards do capítulo", "fc5")],
       "gavel", "Cap. V · Liquidação e execução", "cap5")

# ---------------------------------------------------------------------
H1("Títulos e início da execução", "c5-tit", kicker="Capítulo V · Arts. 876 a 878 da CLT")
H2("O que pode ser executado", "c5-tit-a", "alta")
P("A execução trabalhista se baseia em um <b>título executivo</b>. São títulos (art. 876):")
B("<b>Judiciais</b>: as <b>sentenças</b> transitadas em julgado ou das quais não caiba recurso com efeito suspensivo, e os "
  "<b>acordos</b> homologados não cumpridos.")
B("<b>Extrajudiciais</b>: os <b>termos de ajuste de conduta</b> (TAC) firmados com o <b>Ministério Público do Trabalho</b> e os "
  "<b>termos de conciliação</b> firmados perante as <b>Comissões de Conciliação Prévia</b>. O TST também admite o <b>cheque</b> e a "
  "<b>nota promissória</b> emitidos em reconhecimento de dívida trabalhista (IN 39/2016, art. 13).")
B("A Justiça do Trabalho executa <b>de ofício</b> as <b>contribuições previdenciárias</b> das sentenças condenatórias e dos acordos que "
  "homologar (art. 876, parágrafo único).")
callout("pal", ["<b>Título executivo</b> é o documento que permite cobrar à força: a <b>sentença</b> transitada em julgado, o <b>acordo</b> não cumprido, o termo de ajuste de conduta do MPT e o termo da Comissão de Conciliação Prévia. Exemplo: a loja fez acordo de R$ 10.000 em 5 parcelas e não pagou a terceira; Ana executa o acordo."])
H2("Quem inicia a execução", "c5-tit-b", "altissima")
P("Antes da Reforma de 2017, o juiz podia iniciar a execução de ofício em qualquer caso. Hoje, a execução é promovida <b>pelas "
  "partes</b>, e o juiz só pode iniciá-la de ofício quando as partes <b>não estiverem representadas por advogado</b>, isto é, no "
  "<b>jus postulandi</b> (art. 878).")
callout("fgv", ["Pegadinha: \"o juiz do trabalho deve promover a execução de ofício em qualquer caso\". <b>Errado</b> desde a Reforma: "
                "só quando a parte estiver sem advogado (art. 878). As <b>contribuições previdenciárias</b>, porém, continuam a ser "
                "executadas de ofício (art. 876, parágrafo único)."])

# ---------------------------------------------------------------------
callout("pal", ["Desde 2017, o juiz só inicia a execução <b>de ofício</b> (sem pedido) quando a parte <b>não tem advogado</b>. Com advogado, é preciso pedir. Exemplo: o advogado de Ana pede a execução; sem o pedido, o processo fica parado."])
H1("Liquidação e cálculos", "c5-liq", kicker="Capítulo V · Art. 879 da CLT")
H2("As três formas de liquidar", "c5-liq-a", "alta")
P("Quando a sentença não diz o valor exato, ele é apurado na <b>liquidação</b>, que pode ser feita (art. 879, caput):")
table([["Forma", "Quando se usa", "Exemplo"],
       ["<b>Por cálculo</b>", "Basta fazer contas com os dados dos autos", "Horas extras com base nos cartões de ponto já juntados"],
       ["<b>Por arbitramento</b>", "É preciso um perito para avaliar", "Valor de um salário-utilidade, como a moradia"],
       ["<b>Pelo procedimento comum</b> (antigos \"artigos\")", "É preciso provar fato novo", "Apurar quantas horas extras houve, quando não há cartões"]],
      [0.26, 0.38, 0.36])
B("Na liquidação, <b>não se pode modificar nem inovar</b> a sentença, nem discutir matéria da causa principal (art. 879, § 1º).")
B("O juiz pode nomear <b>perito</b> para os cálculos complexos e fixar os seus honorários (art. 879, § 6º).")
callout("pal", ["<b>Liquidar</b> é transformar a condenação em <b>valor</b>. Por <b>cálculos</b> (contas a partir dos documentos), por <b>arbitramento</b> (um perito estima) ou pelo <b>procedimento comum</b> (precisa provar fato novo). Exemplo: a sentença manda pagar horas extras; o contador faz a conta de quantas horas e quanto valem."])
H2("O prazo de 8 dias e a preclusão", "c5-liq-b", "altissima")
P("É o ponto mais cobrado da liquidação. Elaborada a conta, o juiz <b>deve</b> abrir às partes <b>prazo comum de 8 dias</b> para "
  "<b>impugnação fundamentada</b>, com a <b>indicação dos itens e valores</b> de que discordam, <b>sob pena de preclusão</b> (art. 879, § 2º).")
callout("ana", [
    "Pense na <b>conta do restaurante</b> que o garçom traz à mesa.",
    "- <b>\"Você tem um tempo para conferir\"</b> (8 dias) e apontar o item errado: \"não pedi a sobremesa, são R$ 20,00 a menos\".",
    "- <b>\"Se pagar sem reclamar\"</b>, não adianta voltar no dia seguinte: perdeu a chance. É a <b>preclusão</b>. E não basta dizer "
    "\"a conta está errada\": é preciso apontar <b>o item e o valor</b>."])
B("A <b>União</b> é intimada para se manifestar sobre as contribuições previdenciárias em <b>10 dias</b>, sob pena de preclusão (art. 879, § 3º).")
B("A decisão que homologa os cálculos (a \"sentença de liquidação\") <b>não admite recurso imediato</b>. Ela só pode ser impugnada "
  "nos <b>embargos à execução</b> (pelo executado) ou na <b>impugnação</b> (pelo exequente), depois de garantido o juízo (art. 884, § 3º).")
callout("caso", [
    "<i>Caso fictício.</i> O perito apresenta os cálculos: R$ 72.000,00. O juiz abre o prazo de 8 dias. A empresa não se manifesta. "
    "Garantida a execução, ela opõe embargos dizendo que o cálculo das horas extras está errado.",
    "Os embargos <b>não podem</b> discutir os cálculos: a empresa deixou passar o prazo de 8 dias, e a matéria está <b>preclusa</b> "
    "(art. 879, § 2º). Se ela tivesse impugnado no prazo, apontando itens e valores, poderia renovar a discussão nos embargos."])
callout("pal", ["Feita a conta, o juiz abre <b>8 dias</b>, comuns às duas partes, para <b>impugnar</b> os cálculos de forma fundamentada, apontando itens e valores. Quem não impugna perde a chance (<b>preclusão</b>). Exemplo: a loja não contestou os cálculos no prazo; não pode discuti-los depois nos embargos."])
H2("Correção monetária e juros", "c5-liq-c", "media")
callout("stf", [
    "<b>ADC 58 (2020): o índice de correção dos créditos trabalhistas.</b> A CLT mandava corrigir os créditos pela TR, índice que "
    "ficou quase em zero por anos. Os trabalhadores perdiam com a inflação, e a questão chegou ao STF.",
    "O STF decidiu que, até que o Congresso fizesse uma lei nova, vale o <b>IPCA-E</b> na fase <b>pré-judicial</b> e a taxa <b>SELIC</b> "
    "a partir do <b>ajuizamento</b> (a SELIC já inclui os juros). Depois, a Lei 14.905/2024 mudou o Código Civil, e o TST passou a "
    "aplicar, a partir de 30/08/2024, o <b>IPCA</b> como correção mais os <b>juros legais</b> (SELIC menos IPCA)."])

# ---------------------------------------------------------------------
H1("Citação, garantia e penhora", "c5-gar", kicker="Capítulo V · Arts. 880 a 883-A da CLT")
H2("Os passos da execução", "c5-gar-a", "altissima")
ill("Da conta ao pagamento", 132, steps([
    ("Liquidação", "impugnação em 8 dias, sob pena de preclusão"),
    ("Citação", "pagar ou garantir em 48 horas (art. 880)"),
    ("Garantia ou penhora", "depósito, seguro-garantia ou bens (arts. 882 e 883)"),
    ("Embargos", "5 dias após a garantia (art. 884)"),
    ("Sentença dos embargos", "o juiz julga embargos e impugnação"),
    ("Agravo de petição", "8 dias, delimitando matérias e valores")]))
B("O executado é <b>citado</b> para <b>pagar</b> em <b>48 horas</b> ou <b>garantir</b> a execução, sob pena de penhora (art. 880).")
B("Para garantir, ele pode <b>depositar</b> o valor atualizado, apresentar <b>seguro-garantia judicial</b> ou <b>nomear bens à penhora</b>, "
  "seguindo a ordem do art. 835 do CPC (art. 882).")
B("Se não pagar nem garantir, são <b>penhorados</b> bens suficientes para o pagamento (art. 883).")
B("A decisão judicial transitada em julgado pode ser <b>protestada</b>, e o nome do executado pode ser incluído em órgãos de proteção ao "
  "crédito e no <b>BNDT</b>, depois de <b>45 dias</b> da citação sem garantia (art. 883-A).")
callout("pal", ["Citado, o executado tem <b>48 horas</b> para <b>pagar</b> ou <b>garantir</b> a execução (depósito, bens ou seguro-garantia). Se não fizer nada, vem a <b>penhora</b>. Depois de <b>45 dias</b> sem garantia, o nome pode ir a protesto e cadastros de inadimplentes. Exemplo: a loja ignora a citação; o juiz bloqueia o dinheiro da conta pelo sistema do Banco Central."])
H2("Penhora: o que pode e o que não pode", "c5-gar-b", "media")
B("A penhora em <b>dinheiro</b> é prioritária, inclusive em execução provisória, e não fere direito líquido e certo do executado (Súmula 417).")
B("O <b>salário</b> do devedor pode ser penhorado em parte para pagar crédito trabalhista, que tem natureza alimentar (art. 833, § 2º, "
  "do CPC). O TST limita a aplicação da antiga OJ 153 da SDI-2, que proibia a penhora, aos atos anteriores ao CPC de 2015.")
B("O <b>bem de família</b> é impenhorável também na execução trabalhista (Lei 8.009/1990).")
callout("mem", ["<b>8 – 48 – 5 – 8</b>: <b>8</b> dias para impugnar os cálculos, <b>48 horas</b> para pagar ou garantir, <b>5</b> dias para "
                "embargar, <b>8</b> dias para o agravo de petição. Protesto e BNDT: <b>45</b> dias."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Impenhorável</b> é o bem que não pode ser tomado para pagar dívida: o <b>bem de família</b> (a casa onde mora), os instrumentos de trabalho, a poupança até 40 salários mínimos. Salários podem ser penhorados para pagar dívida trabalhista, por ser de natureza alimentar. Exemplo: penhora parcial do salário do sócio para pagar a empregada."])
H1("Embargos à execução e impugnação", "c5-emb", kicker="Capítulo V · Art. 884 da CLT")
H2("Prazo, garantia e matéria", "c5-emb-a", "altissima")
B("<b>Garantida a execução</b> ou penhorados os bens, o executado tem <b>5 dias</b> para opor <b>embargos à execução</b>, e o exequente "
  "tem o mesmo prazo para apresentar <b>impugnação</b> (art. 884, caput).")
B("A matéria de defesa é <b>restrita</b>: cumprimento da decisão ou do acordo, <b>quitação</b> ou <b>prescrição</b> da dívida (art. 884, "
  "§ 1º). A prescrição aqui é a posterior à sentença, como a <b>intercorrente</b>.")
B("É nos embargos que o executado pode impugnar a <b>sentença de liquidação</b>, e o exequente tem igual direito no mesmo prazo "
  "(art. 884, § 3º), respeitada a preclusão do art. 879, § 2º.")
B("É <b>inexigível</b> o título fundado em lei ou ato normativo declarado <b>inconstitucional</b> pelo STF (art. 884, § 5º).")
B("A exigência de garantia <b>não se aplica</b> às <b>entidades filantrópicas</b> e a quem compõe ou compôs a sua diretoria (art. 884, § 6º).")
callout("cor", [
    "<b>A exceção de pré-executividade</b>",
    "- É uma defesa <b>sem garantia do juízo</b>, construída pela jurisprudência para matérias de ordem pública que o juiz pode "
    "conhecer de ofício e que não exigem prova: pagamento comprovado, ilegitimidade evidente, nulidade da citação.",
    "- A CLT não a prevê, mas a jurisprudência a admite. A decisão que a <b>rejeita</b> é interlocutória e não admite recurso imediato; "
    "a que a <b>acolhe</b> e extingue a execução cabe agravo de petição."])
callout("pal", ["<b>Embargos à execução</b> são a defesa do executado: <b>5 dias</b> depois de <b>garantir o juízo</b>, para alegar pagamento, quitação ou prescrição da dívida. As entidades filantrópicas não precisam garantir. Exemplo: a loja deposita o valor e, em 5 dias, alega que já pagou parte da dívida."])
H2("Embargos de terceiro", "c5-emb-b", "media")
P("Quem <b>não é parte</b> no processo e tem um bem seu penhorado (o comprador de um carro do executado, por exemplo) se defende "
  "por <b>embargos de terceiro</b> (arts. 674 a 681 do CPC). Na execução, podem ser opostos até <b>5 dias</b> depois da adjudicação, "
  "da alienação ou da arrematação, mas sempre antes da assinatura da carta (art. 675 do CPC). Da sentença cabe <b>agravo de petição</b>.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Embargos de terceiro</b> são a defesa de quem <b>não é parte</b>, mas teve um bem penhorado. Exemplo: o carro penhorado na execução contra a loja é, na verdade, da irmã do sócio, que comprou antes; ela apresenta embargos de terceiro."])
H1("Execução contra a Fazenda Pública", "c5-faz", kicker="Capítulo V · Art. 100 da CF e art. 535 do CPC")
H2("Sem penhora: precatório e RPV", "c5-faz-a", "alta")
P("Os bens públicos são <b>impenhoráveis</b>. Por isso, a execução contra a Fazenda Pública segue um caminho próprio:")
B("A Fazenda é intimada para, em <b>30 dias</b>, apresentar <b>embargos</b> ou <b>impugnação</b> (art. 1º-B da Lei 9.494/1997; art. 535 "
  "do CPC), <b>sem garantia do juízo</b>.")
B("Transitada em julgado a decisão, o pagamento é feito por <b>precatório</b> ou, para valores pequenos, por <b>requisição de "
  "pequeno valor (RPV)</b> (art. 100 da CF). Na União, a RPV vai até <b>60 salários mínimos</b>; Estados e Municípios fixam os seus "
  "limites em lei própria.")
B("A Fazenda tem prazo em <b>dobro</b> para recorrer e não paga custas nem depósito recursal (Decreto-Lei 779/1969).")
B("Sentença contra a Fazenda está sujeita a <b>remessa necessária</b>, salvo quando a condenação não ultrapassar os limites do art. "
  "496, § 3º, do CPC, ou estiver em conformidade com súmula ou tese vinculante (Súmula 303).")
callout("fgv", ["Pegadinha: \"a Fazenda Pública deve garantir o juízo para opor embargos à execução no prazo de 5 dias\". "
                "<b>Errado duas vezes</b>: a Fazenda <b>não garante</b> o juízo, e o prazo é de <b>30 dias</b>."])

# ---------------------------------------------------------------------
callout("pal", ["O <b>poder público</b> não sofre penhora. Paga por <b>precatório</b> (entra na fila do orçamento do ano seguinte) ou, se o valor for pequeno, por <b>RPV</b> (requisição de pequeno valor, paga em até 60 dias). Pequeno valor: <b>60 salários mínimos</b> para a União, <b>40</b> para os Estados e <b>30</b> para os Municípios, salvo lei local. Exemplo: a Prefeitura condenada em 10 salários mínimos paga por RPV."])
H1("Desconsideração, prescrição intercorrente e outros incidentes", "c5-inc", kicker="Capítulo V · Arts. 11-A e 855-A da CLT")
H2("Incidente de desconsideração da personalidade jurídica", "c5-inc-a", "alta")
P("Para alcançar os bens dos <b>sócios</b> quando a empresa não paga, o juiz instaura o incidente de desconsideração do CPC "
  "(arts. 133 a 137), aplicado ao processo do trabalho pelo art. 855-A.")
B("A instauração <b>suspende</b> o processo, sem prejuízo de tutela de urgência cautelar (art. 855-A, § 2º).")
B("Da decisão que resolve o incidente (art. 855-A, § 1º):")
B("na fase de <b>conhecimento</b>, <b>não cabe recurso</b> de imediato (Súmula 214);", 2)
B("na fase de <b>execução</b>, cabe <b>agravo de petição</b>, <b>independentemente de garantia</b> do juízo;", 2)
B("se proferida pelo <b>relator</b>, em incidente instaurado no tribunal, cabe <b>agravo interno</b>.", 2)
callout("pal", ["<b>Desconsiderar a personalidade jurídica</b> é ir atrás dos <b>bens dos sócios</b> quando a empresa não paga. Usa-se o <b>incidente</b> do CPC: os sócios são citados para se defender antes. Exemplo: a loja fechou sem bens; Ana pede a desconsideração e o juiz cita os dois sócios."])
H2("Prescrição intercorrente", "c5-inc-b", "alta")
B("Ocorre no curso da execução, no prazo de <b>2 anos</b> (art. 11-A).")
B("O prazo começa quando o <b>exequente deixa de cumprir uma determinação judicial</b> no curso da execução (§ 1º). Ex.: o juiz manda "
  "indicar bens do devedor e o exequente não faz nada.")
B("Pode ser <b>requerida</b> ou <b>declarada de ofício</b>, em qualquer grau de jurisdição (§ 2º).")
B("Só se aplica às determinações judiciais feitas a partir de <b>11/11/2017</b>, data em que a Reforma entrou em vigor (IN 41/2018, art. 2º).")
callout("corr", ["A antiga Súmula 114 do TST dizia que a prescrição intercorrente era inaplicável na Justiça do Trabalho. Ela ficou "
                 "superada pelo art. 11-A, incluído pela Reforma de 2017. Na prova, a prescrição intercorrente <b>existe</b>: 2 anos, "
                 "declarável de ofício."])
callout("pal", ["<b>Prescrição intercorrente</b> é a que corre <b>durante a execução</b>: se o credor deixa de cumprir uma ordem do juiz por <b>2 anos</b>, a dívida prescreve, e o juiz pode declarar de ofício. Exemplo: o juiz manda Ana indicar bens dos sócios; ela fica 2 anos sem responder."])
H2("Execução provisória e expropriação", "c5-inc-c", "baixa")
callout("low", ["A <b>execução provisória</b> vai até a <b>penhora</b> (art. 899, caput), embora o TST admita a aplicação do CPC em "
                "alguns pontos. Na <b>arrematação</b>, o arrematante paga sinal de <b>20%</b> e completa o valor em <b>24 horas</b>, sob "
                "pena de perder o sinal (art. 888, §§ 2º e 4º). O exequente tem preferência na <b>adjudicação</b> (art. 888, § 1º)."])

flashcards("fc5", [
    ("O juiz pode iniciar a execução de ofício?",
     "Só quando as partes <b>não tiverem advogado</b> (art. 878). As contribuições previdenciárias, sempre de ofício."),
    ("Qual o prazo para impugnar os cálculos de liquidação?",
     "<b>8 dias</b>, prazo comum, com indicação de itens e valores, <b>sob pena de preclusão</b> (art. 879, § 2º)."),
    ("Cabe recurso imediato da sentença de liquidação?",
     "<b>Não.</b> Ela é impugnada nos <b>embargos à execução</b> ou na <b>impugnação</b> (art. 884, § 3º)."),
    ("Qual o prazo para pagar ou garantir a execução?",
     "<b>48 horas</b> da citação (art. 880)."),
    ("Qual o prazo dos embargos à execução e o que eles exigem?",
     "<b>5 dias</b>, depois de <b>garantido</b> o juízo (art. 884). Filantrópicas não garantem (§ 6º)."),
    ("Qual o prazo de embargos da Fazenda Pública?",
     "<b>30 dias</b>, sem garantia do juízo (Lei 9.494/1997, art. 1º-B; CPC, art. 535)."),
    ("Da decisão de desconsideração na execução, cabe recurso?",
     "Sim: <b>agravo de petição</b>, <b>independentemente de garantia</b> (art. 855-A, § 1º, II)."),
    ("Como funciona a prescrição intercorrente?",
     "<b>2 anos</b>, a partir do descumprimento de determinação judicial pelo exequente; declarável <b>de ofício</b> (art. 11-A)."),
])
