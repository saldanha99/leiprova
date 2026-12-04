# -*- coding: utf-8 -*-
# INTRODUÇÃO
opener("§", "Introdução", "Antes de abrir<br/>o dossiê",
       ["O Código de Defesa do Consumidor (CDC, Lei 8.078/1990) existe porque, numa compra, as partes não estão em pé de igualdade: "
        "quem fabrica e vende sabe tudo sobre o produto, redige o contrato e tem advogados; quem compra, não. O CDC "
        "<b>reequilibra</b> essa balança.",
        "Este guia junta, num livro só, os cinco materiais que você enviou: proteção contratual, práticas comerciais, vício do "
        "produto e do serviço, prescrição e decadência e defesa do consumidor em juízo. Também inclui o superendividamento e o "
        "acidente de consumo, que a FGV cobrou nas últimas provas."],
       [("Como usar este guia", "como-usar"), ("Pequeno dicionário do consumidor", "dic"), ("O peso do tema na prova", "peso"),
        ("Quem é consumidor e quem é fornecedor", "base"), ("O caminho de um caso de consumo", "mapa")],
       "bag", "Introdução", "intro")

H1("Como usar este guia", "como-usar", kicker="Introdução")
P("Direito do Consumidor vale <b>2 questões</b> em toda prova da 1ª fase, e elas costumam ser das mais acessíveis: quase sempre a "
  "resposta está na <b>letra do CDC</b> ou numa súmula conhecida do STJ. A lei e a jurisprudência foram conferidas até a data do "
  "edital do 48º Exame.", "lead")
P("Cada tema segue a mesma ordem: a <b>regra</b> com o artigo, a tradução <b>em palavras simples</b>, a <b>comparação do cotidiano</b>, "
  "o <b>caso prático</b> (muitas vezes com um advogado entrando com a ação), o <b>julgado</b> e, no fim, a caixa que resume tudo:")
callout("fim", ["É o <b>conceito para fechar</b>: uma ou duas frases que resumem o tema inteiro, para você ler de novo na véspera "
                "e levar para a prova."])
H3("As caixas do guia")
desc = {"pal": "os termos jurídicos traduzidos para o português do dia a dia, com exemplo.",
        "ana": "a comparação do cotidiano, com cada personagem entre aspas.",
        "caso": "um caso fictício, no formato das questões da FGV. O CASO-GUIA acompanha Bruna e a Loja Max do começo ao fim.",
        "stf": "o julgado narrado: o conflito e o que o tribunal decidiu.",
        "fgv": "como o tema aparece na prova e a pegadinha mais comum.",
        "corr": "uma correção ou complemento ao material.",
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
                "simplificada. Este guia é material de estudo e não substitui a leitura do CDC."])

# ---------------------------------------------------------------------
H1("Pequeno dicionário do consumidor", "dic", kicker="Introdução · Para quem está vendo a matéria pela primeira vez")
P("Leia esta página antes de começar e volte a ela sempre que um termo travar a leitura.", "lead")
table([["Termo", "O que quer dizer", "Exemplo"],
       ["<b>Consumidor</b>", "Quem compra ou usa um produto ou serviço como <b>destinatário final</b>, para uso próprio (art. 2º)", "Quem compra uma geladeira para a própria casa"],
       ["<b>Consumidor por equiparação</b>", "Quem não comprou nada, mas a lei trata como consumidor: a coletividade, a vítima de um acidente, quem é exposto a uma prática", "O vizinho ferido pela explosão do botijão alheio"],
       ["<b>Fornecedor</b>", "Quem coloca produto ou serviço no mercado com <b>habitualidade</b>: fabricante, loja, banco, plano de saúde (art. 3º)", "A loja que vende a geladeira"],
       ["<b>Vulnerabilidade</b>", "A fraqueza do consumidor na relação. A lei a <b>presume</b> em todo consumidor (art. 4º, I)", "Ninguém lê nem negocia o contrato do banco"],
       ["<b>Inversão do ônus da prova</b>", "O juiz manda o <b>fornecedor</b> provar que não errou, quando a versão do consumidor é verossímil ou ele é hipossuficiente (art. 6º, VIII)", "A operadora prova que a ligação foi feita"],
       ["<b>Boa-fé objetiva</b>", "Dever de agir com <b>lealdade</b>, informar e cooperar, sem pegar o outro de surpresa", "Não esconder taxas no contrato"],
       ["<b>Contrato de adesão</b>", "Contrato pronto: o consumidor só <b>assina</b>, sem discutir as cláusulas (art. 54)", "Contrato de celular, de plano de saúde"],
       ["<b>Cláusula abusiva</b>", "Cláusula que deixa o consumidor em desvantagem exagerada. É <b>nula</b>: vale como se não existisse (art. 51)", "\"A loja não responde por nenhum defeito\""],
       ["<b>Direito de arrependimento</b>", "Desistir em <b>7 dias</b> da compra feita <b>fora da loja</b> (internet, telefone), sem motivo (art. 49)", "Comprou on-line, desistiu no 5º dia"],
       ["<b>Vício</b>", "Problema que torna o produto <b>inadequado</b> ou vale menos, sem ferir ninguém (arts. 18 a 20)", "A TV liga sem som"],
       ["<b>Fato do produto</b> (defeito)", "Problema que <b>causa um acidente</b>: dano à saúde, ao corpo ou a outros bens (arts. 12 a 14)", "A TV explode e queima a sala"],
       ["<b>Responsabilidade objetiva</b>", "O fornecedor responde <b>sem precisar provar culpa</b>; basta o dano e o nexo com o produto", "Não importa se a fábrica foi cuidadosa"],
       ["<b>Solidária</b> × <b>subsidiária</b>", "Solidária: o consumidor cobra de <b>qualquer um</b>, por inteiro. Subsidiária: só cobra de um quando o outro falha", "Vício: cobra da loja ou da fábrica"],
       ["<b>Decadência</b> e <b>prescrição</b>", "Prazos para reclamar. Decadência: perde o <b>direito de reclamar</b> do vício. Prescrição: perde a <b>ação de indenização</b>", "Vício: 30 ou 90 dias. Acidente: 5 anos"],
       ["<b>Venda casada</b>", "Condicionar a venda de um produto à compra de outro (art. 39, I)", "\"Só vendo a TV com garantia estendida\""],
       ["<b>Repetição do indébito</b>", "Devolução do que foi <b>cobrado e pago indevidamente</b>, em dobro no CDC (art. 42, par. único)", "Cobrou R$ 100 a mais: devolve R$ 200"],
       ["<b>Superendividamento</b>", "Quando o consumidor de boa-fé não consegue pagar as dívidas sem perder o <b>mínimo para viver</b> (art. 54-A)", "Aposentada com 4 empréstimos que somam toda a renda"],
       ["<b>Ação civil pública</b>", "Ação <b>coletiva</b>, proposta por MP, Defensoria, Procon ou associação, que protege muitos consumidores de uma vez", "MP processa o banco por tarifa ilegal cobrada de todos"]],
      [0.24, 0.48, 0.28])
callout("pal", ["Ao longo do guia, a caixa <b>EM PALAVRAS SIMPLES</b> repete essa tradução no ponto em que o termo aparece, sempre com um "
                "exemplo. Se a regra técnica parecer difícil, leia primeiro essa caixa e só depois volte à regra."])

# ---------------------------------------------------------------------
H1("O peso do tema na prova", "peso", kicker="Introdução · Levantamento das 10 últimas provas")
P("Para medir o peso de cada tema, foram lidas <b>todas as questões de Direito do Consumidor</b> das <b>10 últimas provas</b> da 1ª fase, "
  "do <b>38º ao 47º Exame</b> (julho de 2023 a setembro de 2026). A prova é a mesma no Brasil inteiro: o Exame de Ordem é unificado. "
  "São <b>2 questões por prova</b> (as de número 45 e 46 no caderno), <b>20 questões</b> no total.")
table([["Tema", "Questões", "Onde caiu", "Peso"],
       ["<b>Proteção contratual</b>: cláusulas abusivas, adesão, arrependimento, boa-fé", "<b>5</b>", "38º, 40º, 43º, 45º, 47º", '<font color="#7A1E2A"><b>ALTÍSSIMA</b></font>'],
       ["<b>Superendividamento</b> e crédito responsável", "<b>3</b>", "41º, 44º, 46º", '<font color="#7A1E2A"><b>ALTA</b></font>'],
       ["<b>Acidente de consumo</b> (fato do produto) e recall", "<b>3</b>", "38º, 42º, 45º", '<font color="#7A1E2A"><b>ALTA</b></font>'],
       ["<b>Oferta, informação</b> e SAC", "<b>3</b>", "40º, 42º, 43º", '<font color="#7A1E2A"><b>ALTA</b></font>'],
       ["<b>Práticas abusivas</b>, cobrança e cadastros", "<b>2</b>", "39º (escore), 46º (débito automático)", '<font color="#7A1E2A"><b>ALTA</b></font>'],
       ["<b>Prescrição e decadência</b>", "<b>2</b>", "39º (Varsóvia), 41º (fogão)", '<font color="#7A1E2A"><b>ALTA</b></font>'],
       ["<b>Vício do produto e do serviço</b>", "<b>1</b>", "47º (sorvete); é a base da questão do 41º", '<font color="#A9874F"><b>MÉDIA</b></font>'],
       ["<b>Defesa do consumidor em juízo</b>", "<b>1</b>", "44º (ação civil pública)", '<font color="#A9874F"><b>MÉDIA</b></font>'],
       ["Publicidade enganosa e abusiva", "<b>0</b>", "só como alternativa (41º)", '<font color="#A9874F"><b>MÉDIA</b></font>']],
      [0.42, 0.12, 0.3, 0.16])
callout("fgv", [
    "<b>O padrão da FGV em Consumidor:</b> quase toda questão é um <b>caso de consulta</b> (\"você, como advogado(a), foi procurado...\") "
    "e a resposta está na letra do CDC. As erradas costumam inventar uma exigência que a lei não faz: provar culpa, esperar a fábrica "
    "normalizar, aceitar a solução que o fornecedor escolheu.",
    "- Em <b>todas as 10 provas</b> houve ao menos uma questão de contrato, de superendividamento ou de acidente de consumo.",
    "- Superendividamento caiu em três provas (41º, 44º e 46º) desde a Lei 14.181/2021: é o tema \"novo\" que a banca gosta."])
callout("corr", [
    "<b>Como ler esta contagem.</b> A classificação por tema é deste guia, e não da FGV. As questões foram lidas no acervo público das provas "
    "(enunciado e alternativas); o gabarito oficial não estava disponível nesse acervo, então as respostas indicadas ao longo do guia vêm "
    "da letra da lei e da jurisprudência citada.",
    "- O <b>acidente de consumo</b> (arts. 12 a 17) não está nos cinco materiais que você enviou, mas caiu em 3 das 10 provas. Por isso ele "
    "entra no capítulo de vícios, lado a lado com o vício, que é a comparação que a prova cobra."])
ill("Questões de Consumidor nas 10 últimas provas (38º a 47º)", 190, bars_fn([
    ("Proteção contratual", 5 / 5, OX, "5 questões"),
    ("Superendividamento", 3 / 5, OX, "3 questões"),
    ("Acidente de consumo", 3 / 5, OX, "3 questões"),
    ("Oferta, informação e SAC", 3 / 5, OX, "3 questões"),
    ("Práticas abusivas e cadastros", 2 / 5, OX, "2 questões"),
    ("Prescrição e decadência", 2 / 5, OX, "2 questões"),
    ("Vício do produto", 1 / 5, GOLD_D, "1 questão"),
    ("Defesa em juízo", 1 / 5, GOLD_D, "1 questão")], total=1.0),
    caption="Contagem por ponto central da questão. Fonte: provas do 38º ao 47º Exame, questões 45 e 46.")

# ---------------------------------------------------------------------
H1("Quem é consumidor e quem é fornecedor", "base", kicker="Introdução · CDC, arts. 2º, 3º, 17 e 29")
H2("A porta de entrada do CDC", "base-a", "alta")
P("O CDC só se aplica quando existe <b>relação de consumo</b>: de um lado um <b>consumidor</b>, do outro um <b>fornecedor</b>, e entre eles um "
  "<b>produto</b> ou um <b>serviço</b>. Sem isso, vale o Código Civil.")
table([["Figura", "Regra", "Exemplo"],
       ["<b>Consumidor padrão</b>", "Pessoa física ou jurídica que adquire ou utiliza produto ou serviço como destinatário final (art. 2º)", "Quem compra um celular para uso próprio"],
       ["<b>Coletividade</b>", "Equipara-se a consumidor a coletividade de pessoas, ainda que indetermináveis, que haja intervindo nas relações de consumo (art. 2º, par. único)", "Todos os que viram um anúncio enganoso"],
       ["<b>Vítima do acidente</b> (bystander)", "Equiparam-se aos consumidores todas as vítimas do evento (art. 17)", "O pedestre atingido pelo carro com freio defeituoso"],
       ["<b>Exposto às práticas</b>", "Equiparam-se aos consumidores todas as pessoas, determináveis ou não, expostas às práticas comerciais (art. 29)", "Quem recebe ligações de telemarketing abusivo"],
       ["<b>Fornecedor</b>", "Toda pessoa física ou jurídica, pública ou privada, nacional ou estrangeira, e os entes despersonalizados, que desenvolvem atividade de produção, comercialização ou prestação de serviços (art. 3º)", "Fábrica, loja, banco, concessionária de água"],
       ["<b>Serviço</b>", "Qualquer atividade fornecida mediante remuneração, inclusive bancária, financeira, de crédito e securitária, salvo as trabalhistas (art. 3º, § 2º)", "Conta-corrente, seguro, plano de saúde"]],
      [0.22, 0.5, 0.28])
callout("pal", ["<b>Destinatário final</b> é quem tira o produto do mercado para usar, e não para revender ou usar como insumo do negócio. O "
                "STJ adota a <b>teoria finalista mitigada</b>: em regra, quem compra para o negócio não é consumidor, mas pode ser, se provar "
                "que é <b>vulnerável</b> diante do fornecedor. Exemplo: a costureira que compra uma máquina de costura de uma grande fabricante."])
callout("stf", ["<b>Súmula 297 do STJ:</b> o CDC é aplicável às instituições financeiras. <b>Súmula 608:</b> aplica-se aos planos de saúde, "
                "<b>salvo</b> os administrados por entidades de <b>autogestão</b>. <b>Súmula 602:</b> aplica-se aos empreendimentos habitacionais "
                "promovidos pelas sociedades cooperativas. <b>Súmula 563:</b> aplica-se às entidades abertas de previdência complementar, e não às "
                "fechadas."], title="O STJ JÁ DECIDIU · SÚMULAS DE APLICAÇÃO DO CDC")
callout("fgv", ["No <b>44º Exame</b>, uma associação ajuizou ação civil pública contra a fabricante de sucos com aditivos acima do permitido. A "
                "empresa dizia que o CDC não se aplicava, porque não havia consumidor individual identificado. Resposta: a <b>coletividade</b>, "
                "ainda que indeterminável, <b>equipara-se a consumidor</b> (art. 2º, par. único) e pode ser defendida por ação civil pública."])
conceito("Há relação de consumo quando um <b>destinatário final</b> compra ou usa produto ou serviço de quem o fornece com habitualidade. "
         "Também são consumidores, por equiparação, a <b>coletividade</b>, as <b>vítimas do acidente</b> e os <b>expostos às práticas</b> comerciais.")

# ---------------------------------------------------------------------
H1("O caminho de um caso de consumo", "mapa", kicker="Introdução · Da oferta ao processo")
P("Antes dos detalhes, veja a ordem em que os problemas aparecem na vida real. Os capítulos do guia seguem esse caminho.")
ill("Da oferta à sentença", 96, steps([
    ("Oferta", "anúncio"),
    ("Contrato", "cláusulas e adesão"),
    ("Pagamento", "crédito e cobrança"),
    ("Problema", "vício ou acidente"),
    ("Prazo", "decadência ou prescrição"),
    ("Processo", "ação")], phases=[(0, 1, "antes da compra"), (2, 3, "depois da compra"), (4, 5, "reclamar")]),
    caption="Em cada etapa, o CDC tem uma regra própria. Os capítulos III, I, II, IV, V, VI e VII cobrem cada uma.")
callout("caso", ["<b>Bruna</b>, 28 anos, vê no site da <b>Loja Max</b> o anúncio de uma geladeira frost free por <b>R$ 2.999</b>. Ela compra "
                 "pela internet, num contrato pronto de adesão, parcelando no cartão. Na finalização, o site só libera a compra se ela "
                 "contratar também uma <b>garantia estendida</b> de R$ 400.",
                 "Nos próximos capítulos, você vai acompanhar o que acontece com Bruna: a cláusula que isenta a loja de atrasos, a desistência "
                 "em 7 dias, a geladeira que para de gelar, o compressor que explode, os prazos para reclamar e a ação que o advogado dela propõe."],
        title="CASO-GUIA · BRUNA × LOJA MAX")
callout("mem", ["As perguntas que resolvem quase toda questão: <b>1.</b> Há relação de consumo? <b>2.</b> É vício (o produto não presta) ou "
                "fato (o produto machucou)? <b>3.</b> Quem responde, solidária ou subsidiariamente? <b>4.</b> Qual o prazo: decadência de 30/90 "
                "dias ou prescrição de 5 anos? <b>5.</b> A cláusula ou a prática é abusiva?"])
