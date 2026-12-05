# -*- coding: utf-8 -*-
# CAPÍTULO IV — RECURSOS
opener("IV", "Capítulo IV", "Recursos<br/>trabalhistas",
       ["É o tema campeão de Processo do Trabalho na OAB. O sistema é mais simples que o do CPC: quase todos os recursos têm o "
        "mesmo prazo de 8 dias, e as decisões interlocutórias não são recorríveis na hora.",
        "A FGV cobra o recurso cabível em cada situação, os prazos e o preparo (custas e depósito recursal)."],
       [("Os princípios e as regras gerais", "c4-ger"), ("O preparo: custas e depósito recursal", "c4-prep"),
        ("Recurso ordinário", "c4-ro"), ("Recurso adesivo", "c4-ad"), ("Agravo de petição e agravo de instrumento", "c4-ag"),
        ("Embargos de declaração", "c4-ed"), ("Recurso de revista e recursos no TST", "c4-rr"), ("Flashcards do capítulo", "fc4")],
       "stairs", "Cap. IV · Recursos", "cap4")

# ---------------------------------------------------------------------
H1("Os princípios e as regras gerais", "c4-ger", kicker="Capítulo IV · Arts. 893 a 899 da CLT")
H2("O mapa dos recursos", "c4-ger-a", "altissima")
ill("O caminho do processo até o STF", 118, flow_fn([
    ("Vara do Trabalho", "sentença: cabe recurso ordinário, em 8 dias", False),
    ("TRT", "acórdão em recurso ordinário: cabe recurso de revista, em 8 dias", False),
    ("TST", "turma: embargos à SDI-1, em 8 dias", False),
    ("STF", "recurso extraordinário, em 15 dias, só matéria constitucional", True)]))
table([["Recurso", "Cabe contra", "Prazo", "Base"],
       ["<b>Recurso ordinário</b>", "Sentença (decisão definitiva ou terminativa) da Vara; acórdão do TRT em ação de sua competência originária", "8 dias", "Art. 895"],
       ["<b>Agravo de petição</b>", "Decisões do juiz na <b>execução</b>", "8 dias", "Art. 897, \"a\""],
       ["<b>Agravo de instrumento</b>", "Despacho que <b>nega seguimento</b> a recurso", "8 dias", "Art. 897, \"b\""],
       ["<b>Recurso de revista</b>", "Acórdão do TRT em recurso ordinário (dissídio individual)", "8 dias", "Art. 896"],
       ["<b>Embargos no TST</b>", "Decisões das turmas (divergência) ou da SDC (infringentes)", "8 dias", "Art. 894"],
       ["<b>Embargos de declaração</b>", "Qualquer decisão com omissão, contradição ou obscuridade", "<b>5 dias</b>", "Art. 897-A"],
       ["<b>Recurso extraordinário</b>", "Decisão de última instância que ofenda a Constituição", "<b>15 dias</b>", "Art. 102, III, da CF"],
       ["<b>Pedido de revisão</b>", "Valor da causa fixado pelo juiz (rito sumário)", "<b>48 horas</b>", "Lei 5.584/1970, art. 2º, § 1º"]],
      [0.22, 0.48, 0.12, 0.18])
callout("mem", ["<b>Tudo é 8</b> (RO, RR, AP, AI, embargos no TST, adesivo, agravo interno), <b>menos</b>: embargos de declaração "
                "(<b>5</b>), recurso extraordinário (<b>15</b>) e pedido de revisão (<b>48 horas</b>). Fazenda Pública: prazo em <b>dobro</b>."])
callout("pal", ["<b>Recurso</b> é o pedido para um tribunal <b>rever</b> a decisão. No Processo do Trabalho, quase todos têm prazo de <b>8 dias</b>; as exceções são os <b>embargos de declaração</b> (5 dias) e o <b>recurso extraordinário</b> (15 dias). Exemplo: sentença publicada na segunda; Ana tem 8 dias úteis para o recurso ordinário."])
H2("Irrecorribilidade imediata das interlocutórias", "c4-ger-b", "altissima")
P("No processo do trabalho, as <b>decisões interlocutórias</b> (as que resolvem questões no meio do processo, como indeferir uma "
  "testemunha) <b>não admitem recurso imediato</b>. Elas são impugnadas no recurso contra a decisão final (art. 893, § 1º). A parte "
  "deve registrar o seu <b>protesto</b> em audiência, para evitar a preclusão. A Súmula 214 traz as exceções:")
N(["decisão de TRT <b>contrária a súmula ou OJ do TST</b> (cabe recurso de revista);",
   "decisão suscetível de impugnação por recurso para o <b>mesmo tribunal</b> (o agravo interno contra decisão do relator, por exemplo);",
   "decisão que acolhe <b>exceção de incompetência territorial</b> com remessa dos autos para TRT <b>distinto</b> (cabe recurso ordinário)."])
callout("ana", [
    "Pense numa <b>viagem com um GPS</b> que você não pode reprogramar no caminho.",
    "- <b>\"Cada curva errada\"</b> (a decisão interlocutória) você anota no caderno (o <b>protesto</b>).",
    "- <b>\"Ao chegar ao destino\"</b> (a sentença), você reclama de todas as curvas de uma vez, no recurso. Parar o carro a cada "
    "curva atrasaria a viagem inteira, e a CLT quer um processo rápido."])
callout("fgv", ["A FGV adora o candidato que traz o CPC para o processo do trabalho: \"contra a decisão que indeferiu a prova pericial "
                "cabe agravo de instrumento\". <b>Errado</b>: no processo do trabalho o agravo de instrumento só serve para destrancar "
                "recurso; a interlocutória é irrecorrível de imediato. Se não houver recurso e a decisão violar direito líquido e certo, "
                "pode caber <b>mandado de segurança</b>."])
callout("pal", ["<b>Decisão interlocutória</b> é a decisão no meio do processo (indeferir uma testemunha). No Trabalho, ela <b>não tem recurso imediato</b>: a parte protesta e discute no recurso contra a sentença. Exceções da Súmula 214: decisão do TRT contra súmula ou OJ do TST; decisão que admite recurso para o próprio tribunal; e a que acolhe incompetência territorial e manda o processo para <b>outro TRT</b>. Exemplo: o juiz indefere a perícia; o advogado registra o protesto na ata."])
H2("Efeito dos recursos e outras regras gerais", "c4-ger-c", "alta")
B("Os recursos têm efeito <b>meramente devolutivo</b>, e a execução provisória é permitida <b>até a penhora</b> (art. 899, caput). O "
  "efeito suspensivo pode ser pedido ao tribunal, ao relator ou ao presidente do tribunal (Súmula 414, I).")
B("Os recursos podem ser interpostos por <b>simples petição</b> (art. 899, caput), mas a jurisprudência exige <b>fundamentação</b> "
  "(Súmula 422, I). Essa exigência não se aplica ao recurso ordinário da Vara, salvo se a motivação for inteiramente dissociada da "
  "sentença (Súmula 422, III).")
B("<b>Efeito devolutivo em profundidade</b>: o recurso ordinário devolve ao tribunal todos os fundamentos da inicial e da defesa, "
  "mesmo os não examinados pela sentença. Se o processo estiver pronto, o tribunal julga o mérito desde logo (Súmula 393; art. 1.013, § 3º, do CPC).")

# ---------------------------------------------------------------------
callout("pal", ["<b>Efeito devolutivo</b> é o recurso levar a matéria ao tribunal; <b>suspensivo</b> seria impedir a decisão de ser cumprida até o julgamento. No Trabalho, os recursos têm, em regra, <b>só efeito devolutivo</b>: a parte pode começar a execução provisória. Exemplo: a loja recorre, mas Ana já pode pedir o cálculo e a penhora, sem receber o dinheiro antes do fim."])
H1("O preparo: custas e depósito recursal", "c4-prep", kicker="Capítulo IV · Arts. 789, § 1º, e 899 da CLT")
H2("Custas e depósito: quem paga o quê", "c4-prep-a", "altissima")
P("O <b>preparo</b> é o pagamento das despesas exigidas para recorrer. No processo do trabalho ele tem duas partes:")
table([["", "Custas", "Depósito recursal"],
       ["O que é", "Taxa pelo serviço judiciário", "<b>Garantia</b> da futura execução: fica depositado até o fim do processo"],
       ["Quem paga", "O <b>vencido</b>, seja empregado ou empregador", "Só o <b>empregador</b> (ou quem foi condenado em pecúnia)"],
       ["Quando", "No <b>prazo do recurso</b> (art. 789, § 1º)", "No <b>prazo do recurso</b> (art. 7º da Lei 5.584/1970; Súmula 245)"],
       ["Se não houver condenação em dinheiro", "Pagas sobre o valor da causa ou o fixado", "<b>Não é exigido</b> (Súmula 161)"],
       ["Limite", "4 vezes o teto do RGPS", "Teto fixado <b>anualmente pelo TST</b>, ou o valor da condenação, se menor"]],
      [0.22, 0.35, 0.43])
callout("pal", ["<b>Preparo</b> é pagar o que se exige para recorrer: <b>custas</b> (de quem foi condenado a pagá-las) e <b>depósito recursal</b> (só do <b>empregador</b> condenado em dinheiro). O depósito garante a futura execução. Exemplo: Ana perdeu tudo e recorre; não faz depósito, porque não é empregadora."])
H2("Quem paga só metade e quem não paga", "c4-prep-b", "altissima")
table([["Regra", "Quem", "Base"],
       ["<b>Metade</b> do depósito", "Entidades sem fins lucrativos, <b>empregadores domésticos</b>, <b>microempreendedores individuais</b>, "
        "<b>microempresas</b> e <b>empresas de pequeno porte</b>", "Art. 899, § 9º"],
       ["<b>Isentos</b> do depósito", "Beneficiários da <b>justiça gratuita</b>, <b>entidades filantrópicas</b> e empresas em "
        "<b>recuperação judicial</b>", "Art. 899, § 10"],
       ["Isentos de custas e depósito", "União, Estados, DF, Municípios, autarquias e fundações públicas; Ministério Público do Trabalho", "Art. 790-A; DL 779/1969"],
       ["Isenta de custas e depósito", "<b>Massa falida</b> (mas não a empresa em liquidação extrajudicial)", "Súmula 86"]],
      [0.22, 0.56, 0.22])
B("O depósito pode ser <b>substituído</b> por <b>fiança bancária</b> ou <b>seguro garantia judicial</b> (art. 899, § 11).")
B("O depósito é feito em <b>conta vinculada ao juízo</b> e corrigido pelos mesmos índices da poupança (art. 899, § 4º).")
callout("pal", ["Pagam <b>metade</b> do depósito: entidades sem fins lucrativos, empregadores domésticos, microempreendedores individuais, microempresas e empresas de pequeno porte. São <b>isentos</b>: beneficiários de justiça gratuita, entidades filantrópicas e empresas em <b>recuperação judicial</b>. Exemplo: a padaria (microempresa) deposita só metade para recorrer."])
H2("As regras de cálculo e de deserção", "c4-prep-c", "alta")
B("A cada novo recurso, a empresa deposita de novo, até atingir o <b>valor da condenação</b>. Atingido esse valor, nenhum depósito "
  "mais é exigido (Súmula 128, I).")
B("Na condenação <b>solidária</b>, o depósito feito por uma empresa aproveita às outras, salvo se a que depositou pedir a sua "
  "exclusão do processo (Súmula 128, III).")
B("Na <b>execução</b>, se o juízo já estiver <b>garantido</b>, não se exige depósito para o agravo de petição (Súmula 128, II).")
B("Se o valor do preparo estiver <b>insuficiente</b>, o recorrente é intimado para complementar em <b>5 dias</b>; só depois disso o "
  "recurso é considerado <b>deserto</b> (OJ 140 da SDI-1; art. 1.007, § 2º, do CPC).")
B("Pedido de gratuidade feito no próprio recurso dispensa a comprovação do preparo até a decisão sobre o pedido (art. 99, § 7º, do CPC).")
callout("stf", [
    "<b>Tema 41 dos recursos repetitivos (13/03/2026): o preparo pago por terceiro.</b> Uma empresa recorreu e "
    "as custas e o depósito recursal foram pagos por outra empresa do mesmo grupo. O tribunal regional declarou o recurso deserto, "
    "porque o pagamento não tinha sido feito pela própria recorrente.",
    "O Pleno do TST fixou que as custas e o depósito recursal <b>podem ser pagos por terceiro</b>, desde que observados os mesmos "
    "prazos e requisitos exigidos da parte, e que o depósito seja feito em dinheiro. Não há deserção só porque quem pagou foi outra "
    "pessoa. A tese é anterior ao edital do 48º Exame e pode ser cobrada."], title="O TST JÁ DECIDIU")
callout("fgv", ["Pegadinhas de preparo: (1) \"o empregado que recorre deve fazer o depósito recursal\": <b>errado</b>, o depósito é "
                "do empregador; o empregado paga só as custas, se vencido e não beneficiário; (2) \"a microempresa está isenta do "
                "depósito\": <b>errado</b>, paga <b>metade</b>; isenta é a empresa em <b>recuperação judicial</b>."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Deserção</b> é o recurso morrer por falta de preparo. Se o valor foi pago <b>a menos</b>, o recorrente tem <b>5 dias</b> para completar antes de o recurso ser declarado deserto. O depósito pode ser trocado por <b>fiança bancária ou seguro-garantia</b>. Exemplo: a loja depositou R$ 100 a menos; o juiz dá 5 dias para completar."])
H1("Recurso ordinário", "c4-ro", kicker="Capítulo IV · Art. 895 da CLT")
H2("Cabimento e processamento", "c4-ro-a", "altissima")
P("O recurso ordinário é a \"apelação\" do processo do trabalho. Cabe, em <b>8 dias</b> (art. 895):")
B("das decisões <b>definitivas</b> (com julgamento do mérito) ou <b>terminativas</b> (sem julgamento do mérito) das Varas do Trabalho, "
  "dirigido ao <b>TRT</b> (inciso I);")
B("das decisões definitivas ou terminativas dos <b>TRTs</b>, nos processos de sua <b>competência originária</b> (mandado de segurança, "
  "ação rescisória, dissídio coletivo), dirigido ao <b>TST</b> (inciso II).")
B("Também cabe recurso ordinário da sentença que <b>nega a homologação</b> do acordo extrajudicial e da decisão que acolhe exceção "
  "de incompetência com remessa a outro TRT (Súmula 214, \"c\").")
B("A tutela provisória concedida <b>na sentença</b> é impugnada no próprio recurso ordinário; o efeito suspensivo pode ser pedido em "
  "requerimento ao tribunal (Súmula 414, I).")
callout("pal", ["<b>Recurso ordinário</b> é o recurso contra a <b>sentença</b> da Vara, levado ao <b>TRT</b>, em <b>8 dias</b>. Ele permite rediscutir <b>fatos e provas</b>. Exemplo: a loja diz que as testemunhas de Ana mentiram; isso pode ser discutido no recurso ordinário, e não no recurso de revista."])
H2("O recurso ordinário no sumaríssimo", "c4-ro-b", "media")
B("É distribuído imediatamente e o relator o libera em até <b>10 dias</b>; o parecer do Ministério Público, se houver, é <b>oral</b>; "
  "e o acórdão pode consistir só na <b>certidão de julgamento</b>, se a sentença for confirmada por seus próprios fundamentos (art. 895, § 1º).")
callout("caso", [
    "<i>Caso fictício.</i> A sentença condena a empresa Beta a pagar R$ 50.000,00 e concede tutela de urgência para reintegrar uma "
    "empregada gestante. A empresa quer recorrer e suspender a reintegração.",
    "Cabe <b>recurso ordinário</b> em 8 dias, com <b>custas</b> (2% de R$ 50.000,00) e <b>depósito recursal</b> até o teto do ano. Para "
    "suspender a tutela concedida na sentença, a empresa faz <b>requerimento de efeito suspensivo</b> ao tribunal (Súmula 414, I). "
    "Mandado de segurança não cabe, porque há recurso próprio. Se a tutela tivesse sido concedida <b>antes</b> da sentença, caberia "
    "mandado de segurança (Súmula 414, II)."])

# ---------------------------------------------------------------------
H1("Recurso adesivo", "c4-ad", kicker="Capítulo IV · Súmula 283 do TST")
H2("O recurso de quem estava satisfeito", "c4-ad-a", "alta")
P("Quando as duas partes perdem em parte (<b>sucumbência recíproca</b>), uma delas pode preferir não recorrer, para encerrar o "
  "processo. Se a outra recorrer, a primeira ganha uma segunda chance: o <b>recurso adesivo</b>, interposto no prazo das "
  "<b>contrarrazões</b>.")
callout("ana", [
    "Pense em <b>dois vizinhos</b> que dividem o custo de um muro e cada um acha que pagou demais.",
    "- <b>\"O vizinho que aceita o acordo\"</b> não reclama, para acabar com a briga.",
    "- <b>\"Mas o outro vai ao síndico\"</b> (recorre). Aí o primeiro também pode reclamar do que achava injusto: pega carona no "
    "recurso alheio. Se o outro <b>desistir</b> da reclamação, a carona acaba junto."])
B("É compatível com o processo do trabalho e cabe, no prazo de <b>8 dias</b>, no <b>recurso ordinário</b>, no <b>agravo de petição</b>, "
  "no <b>recurso de revista</b> e nos <b>embargos</b> no TST (Súmula 283).")
B("<b>Não precisa</b> tratar da mesma matéria do recurso principal (Súmula 283).")
B("Segue o <b>principal</b>: se este não for conhecido ou se o recorrente desistir, o adesivo também não é conhecido (art. 997, § 2º, III, do CPC).")
B("Exige os mesmos pressupostos do recurso principal, inclusive o <b>preparo</b>, quando devido.")
callout("fgv", ["Pegadinhas do adesivo: (1) \"cabe recurso adesivo aos embargos de declaração\": <b>errado</b>; (2) \"o adesivo deve "
                "versar sobre a mesma matéria do recurso principal\": <b>errado</b> (Súmula 283); (3) \"o prazo é de 15 dias\": "
                "<b>errado</b>, é de <b>8</b>."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Recurso adesivo</b> é o de quem <b>aceitaria a decisão</b>, mas recorre porque a outra parte recorreu. É apresentado no prazo das <b>contrarrazões</b> e segue a sorte do principal: se este não for julgado, o adesivo também não é. Cabe no recurso ordinário, na revista, nos embargos e no agravo de petição (Súmula 283). Exemplo: Ana ganhou quase tudo; a loja recorre e Ana adere para pedir o dano moral negado."])
H1("Agravo de petição e agravo de instrumento", "c4-ag", kicker="Capítulo IV · Art. 897 da CLT")
H2("Agravo de petição: o recurso da execução", "c4-ag-a", "alta")
B("Cabe, em <b>8 dias</b>, das <b>decisões do juiz na execução</b> (art. 897, \"a\"): a sentença dos embargos à execução, a dos "
  "embargos de terceiro, a que resolve o incidente de desconsideração na execução (art. 855-A, § 1º, II).")
B("Só é recebido se o agravante <b>delimitar, justificadamente, as matérias e os valores</b> impugnados. A parte não impugnada pode "
  "ser executada imediatamente, até o final (art. 897, § 1º).")
B("Não exige <b>custas</b> prévias (pagas ao final, art. 789-A) e não exige depósito se o <b>juízo estiver garantido</b> (Súmula 128, II).")
callout("ex", ["A empresa discorda só do cálculo das horas extras (R$ 12.000,00) numa execução de R$ 40.000,00. No agravo de petição, "
               "ela precisa indicar essa matéria e esse valor. Os R$ 28.000,00 restantes, incontroversos, podem ser liberados ao "
               "empregado desde logo."])
callout("pal", ["<b>Agravo de petição</b> é o recurso da <b>fase de execução</b>, em 8 dias, ao TRT. Quem recorre precisa <b>delimitar as matérias e os valores</b> que contesta; o resto pode ser executado logo. Exemplo: a loja discorda só de R$ 3.000 de juros; os outros R$ 27.000 seguem para pagamento."])
H2("Agravo de instrumento: o recurso para destrancar outro", "c4-ag-b", "alta")
B("Cabe, em <b>8 dias</b>, dos <b>despachos que negam seguimento</b> a recursos (art. 897, \"b\"). Exemplo: o presidente do TRT não "
  "admite o recurso de revista; cabe agravo de instrumento para o TST.")
B("Exige depósito recursal de <b>50% do valor do depósito do recurso</b> que se pretende destrancar (art. 899, § 7º).")
B("O depósito é <b>dispensado</b> quando o agravo de instrumento busca destrancar recurso de revista contra decisão que contraria "
  "súmula ou OJ do TST (art. 899, § 8º).")
B("Atenção: no processo do trabalho, o agravo de instrumento <b>não</b> serve para atacar decisões interlocutórias, como no CPC.")
callout("mem", ["<b>Agravo de petição</b> = <b>P</b> de <b>P</b>enhora: é da execução, delimita matérias e valores. "
                "<b>Agravo de instrumento</b> = <b>destranca</b> recurso, com depósito de <b>50%</b>."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Agravo de instrumento</b> é o recurso contra a decisão que <b>não deixou subir</b> outro recurso. Exige depósito de <b>50%</b> do depósito do recurso trancado. Exemplo: o juiz da Vara nega seguimento ao recurso ordinário por intempestividade; a loja agrava de instrumento ao TRT."])
H1("Embargos de declaração", "c4-ed", kicker="Capítulo IV · Art. 897-A da CLT")
H2("Para esclarecer, não para reformar", "c4-ed-a", "alta")
B("Cabem em <b>5 dias</b> contra sentença ou acórdão, para sanar <b>omissão</b>, <b>contradição</b> ou <b>obscuridade</b>, e para "
  "corrigir <b>manifesto equívoco no exame dos pressupostos extrínsecos</b> do recurso (prazo, preparo, representação) (art. 897-A, caput).")
B("Os <b>erros materiais</b> podem ser corrigidos de ofício ou a requerimento de qualquer das partes (§ 1º).")
B("Se puderem gerar <b>efeito modificativo</b>, o juiz deve abrir vista à parte contrária por <b>5 dias</b>, sob pena de nulidade (§ 2º).")
B("<b>Interrompem</b> o prazo para outros recursos, para ambas as partes, salvo quando <b>intempestivos</b>, com representação irregular "
  "ou sem assinatura (§ 3º).")
B("Embargos manifestamente <b>protelatórios</b>: multa de até <b>2%</b> do valor atualizado da causa; na reiteração, até <b>10%</b>, e "
  "o depósito da multa passa a ser condição para recorrer (art. 1.026, §§ 2º e 3º, do CPC).")
B("Não exigem preparo e o embargado não precisa ser ouvido, salvo no caso de efeito modificativo.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Embargos de declaração</b> servem para corrigir <b>omissão, contradição, obscuridade</b> ou erro material, em <b>5 dias</b>. Eles <b>interrompem</b> o prazo dos outros recursos, que recomeça do zero. Só mudam o resultado (efeito modificativo) se a outra parte for ouvida antes. Exemplo: a sentença esqueceu de julgar o pedido de férias; Ana embarga."])
H1("Recurso de revista e recursos no TST", "c4-rr", kicker="Capítulo IV · Arts. 894, 896 e 896-A da CLT")
H2("Recurso de revista", "c4-rr-a", "alta")
P("O recurso de revista é um recurso de <b>natureza extraordinária</b>: não serve para rever fatos e provas (Súmula 126), mas para "
  "uniformizar a interpretação da lei. Cabe, em <b>8 dias</b>, contra acórdão do TRT em recurso ordinário, em dissídio individual, quando (art. 896):")
N(["der à <b>lei federal</b> interpretação <b>divergente</b> da de outro TRT, da SDI do TST ou de súmula do TST ou súmula vinculante do STF;",
   "der a <b>lei estadual, norma coletiva ou regulamento de empresa</b> que valha fora da área do TRT interpretação divergente;",
   "for proferido com <b>violação literal de lei federal</b> ou <b>afronta direta e literal à Constituição</b>."])
table([["Situação", "Cabe recurso de revista por"],
       ["Processo no rito <b>sumaríssimo</b>", "Contrariedade a <b>súmula do TST</b> ou <b>súmula vinculante</b>, e <b>violação direta da CF</b> (art. 896, § 9º; Súmula 442)"],
       ["Processo na fase de <b>execução</b> (inclusive embargos de terceiro)", "Só <b>ofensa direta e literal à Constituição</b> (art. 896, § 2º; Súmula 266)"],
       ["Execução fiscal e débitos trabalhistas na CNDT", "Também violação de lei federal e divergência (art. 896, § 10)"]],
      [0.42, 0.58])
B("<b>Transcendência</b>: o TST só examina o recurso de revista que oferecer transcendência <b>econômica</b>, <b>política</b>, "
  "<b>social</b> ou <b>jurídica</b> (art. 896-A).")
B("<b>Prequestionamento</b>: a matéria deve ter sido examinada pelo TRT; se não foi, a parte precisa opor embargos de declaração (Súmula 297).")
B("O recorrente deve <b>indicar o trecho</b> do acórdão que contém a tese impugnada e demonstrar a contrariedade, de forma analítica (art. 896, § 1º-A).")
callout("pal", ["<b>Recurso de revista</b> vai do TRT ao <b>TST</b> e discute <b>só o direito</b>, não as provas. Precisa de <b>transcendência</b> (relevância econômica, política, social ou jurídica). No sumaríssimo, só cabe por contrariedade a súmula do TST, a súmula vinculante ou por violação direta da Constituição. Exemplo: o TRT decidiu contra uma súmula do TST; cabe revista."])
H2("Embargos no TST e recurso extraordinário", "c4-rr-b", "media")
B("<b>Embargos de divergência</b> (SDI-1): contra decisão de turma do TST que divergir de outra turma, da SDI ou de súmula, OJ ou "
  "súmula vinculante. Prazo de <b>8 dias</b> (art. 894, II).")
B("<b>Embargos infringentes</b> (SDC): contra decisão não unânime em dissídio coletivo de competência originária do TST (art. 894, I, \"a\").")
B("<b>Recurso extraordinário</b>: <b>15 dias</b>, ao STF, contra decisão de última instância que contrarie a Constituição, com "
  "repercussão geral. Também cabe da sentença do rito sumário, se houver matéria constitucional.")
callout("fgv", ["Pegadinha: \"cabe recurso de revista contra decisão do TRT em agravo de petição por violação de lei federal\". "
                "<b>Errado</b>: na execução, o recurso de revista só cabe por <b>ofensa direta e literal à Constituição</b> (art. 896, § 2º)."])

flashcards("fc4", [
    ("Qual o prazo do recurso ordinário, do agravo de petição e do recurso de revista?",
     "<b>8 dias</b> (Lei 5.584/1970, art. 6º). Embargos de declaração: <b>5</b>; recurso extraordinário: <b>15</b>."),
    ("Cabe recurso imediato contra decisão interlocutória trabalhista?",
     "Em regra, <b>não</b> (art. 893, § 1º); exceções na <b>Súmula 214</b>."),
    ("O empregado vencido precisa fazer depósito recursal?",
     "<b>Não.</b> O depósito é do <b>empregador</b> condenado em pecúnia; o empregado paga só custas (Súmula 161)."),
    ("Quem paga metade do depósito recursal?",
     "Entidades sem fins lucrativos, <b>domésticos</b>, <b>MEI</b>, <b>ME</b> e <b>EPP</b> (art. 899, § 9º)."),
    ("Quem está isento do depósito recursal?",
     "Beneficiários da <b>gratuidade</b>, <b>filantrópicas</b> e empresas em <b>recuperação judicial</b> (art. 899, § 10)."),
    ("O recurso adesivo precisa tratar da mesma matéria do principal?",
     "<b>Não</b> (Súmula 283). Cabe em RO, AP, RR e embargos, em <b>8 dias</b>."),
    ("Qual o requisito específico do agravo de petição?",
     "<b>Delimitar justificadamente as matérias e os valores</b> impugnados (art. 897, § 1º)."),
    ("Qual o depósito do agravo de instrumento?",
     "<b>50%</b> do depósito do recurso que se quer destrancar (art. 899, § 7º)."),
    ("Na execução, quando cabe recurso de revista?",
     "Só por <b>ofensa direta e literal à Constituição</b> (art. 896, § 2º; Súmula 266)."),
    ("No sumaríssimo, cabe recurso de revista por contrariedade a OJ?",
     "<b>Não.</b> Só súmula do TST, súmula vinculante ou violação direta da CF (art. 896, § 9º; Súmula 442)."),
])
