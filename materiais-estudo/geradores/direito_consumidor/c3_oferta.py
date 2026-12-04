# -*- coding: utf-8 -*-
# CAPÍTULO III — OFERTA, INFORMAÇÃO E PUBLICIDADE
opener("III", "Capítulo III", "Oferta, informação<br/>e publicidade",
       ["Antes de qualquer contrato vem o anúncio. No CDC, <b>o que foi anunciado obriga</b>: o fornecedor não pode prometer um preço e "
        "cobrar outro, nem esconder o que o consumidor precisa saber sobre o produto.",
        "A FGV cobrou a <b>recusa em cumprir a oferta</b> (42º), o <b>dever de informação</b> na embalagem (43º) e o <b>SAC</b> (40º). A "
        "publicidade enganosa e abusiva aparece como alternativa."],
       [("A oferta vincula", "c3-ofe"), ("O dever de informar", "c3-inf"), ("Publicidade enganosa e abusiva", "c3-pub"),
        ("O SAC", "c3-sac"), ("Flashcards do capítulo", "fc3")],
       "megaphone", "Cap. III · Oferta e publicidade", "cap3")

# ---------------------------------------------------------------------
H1("A oferta vincula", "c3-ofe", kicker="Capítulo III · CDC, arts. 30, 34 e 35")
H2("Anunciou, tem de cumprir", "c3-ofe-a", "alta")
P("Toda informação ou publicidade, <b>suficientemente precisa</b>, veiculada por qualquer forma ou meio de comunicação com relação a "
  "produtos e serviços oferecidos ou apresentados, <b>obriga o fornecedor</b> que a fizer veicular ou dela se utilizar e <b>integra o "
  "contrato</b> que vier a ser celebrado (art. 30).")
callout("pal", ["<b>Vincular</b> é obrigar. Se a loja anunciou \"notebook i7, 16 GB, por R$ 3.000\", esse anúncio passa a fazer parte do contrato, "
                "mesmo que o contrato assinado não fale nisso. <b>Suficientemente precisa</b>: com dados concretos (preço, modelo, prazo). Um "
                "exagero genérico, como \"o melhor café do mundo\", não vincula: é o chamado <b>puffing</b>."])
H2("Se o fornecedor se recusar: três escolhas do consumidor", "c3-ofe-b", "alta")
P("Se o fornecedor recusar cumprimento à oferta, o consumidor poderá, <b>alternativamente e à sua livre escolha</b> (art. 35):")
N(["<b>exigir o cumprimento forçado</b> da obrigação, nos termos da oferta;",
   "<b>aceitar outro produto</b> ou prestação de serviço equivalente;",
   "<b>rescindir o contrato</b>, com direito à restituição da quantia paga, atualizada, e a perdas e danos."])
B("O fornecedor responde <b>solidariamente</b> pelos atos de seus <b>prepostos</b> ou <b>representantes autônomos</b> (art. 34).")
B("Para o STJ, a simples <b>falta de estoque</b> não basta para livrar o fornecedor do cumprimento forçado (REsp 1.872.048, 2021).")
callout("caso", ["<b>Questão do 42º Exame, em resumo.</b> Gláucia comprou, no site de um representante autônomo da fabricante XYZ, um computador "
                 "e dois monitores para o estágio em home office. Os produtos não chegaram; a empresa alegou falta de estoque e de matéria-prima. "
                 "Resposta: Gláucia pode <b>desistir da compra</b> e pedir a <b>devolução integral</b> do valor pago (art. 35, III). Erradas: "
                 "\"esperar 30 dias\" (esse prazo é do vício, art. 18), \"esperar a fábrica normalizar\" e \"a fabricante não responde pelo "
                 "representante autônomo\" (art. 34: responde, e solidariamente)."])
callout("corr", ["<b>Erro grosseiro.</b> A vinculação da oferta tem limite na boa-fé: se o preço é <b>evidentemente</b> um erro (um carro "
                 "anunciado por R$ 1.500), o consumidor não pode exigir o cumprimento. A jurisprudência só livra o fornecedor quando o erro é "
                 "perceptível por qualquer pessoa; um desconto apenas generoso continua vinculando."])
callout("caso", ["O anúncio da Loja Max dizia: geladeira frost free por <b>R$ 2.999</b>. No carrinho, o preço aparece como R$ 3.499. Bruna "
                 "escolhe: pode exigir a geladeira por R$ 2.999 (cumprimento forçado), aceitar outra equivalente ou desistir e receber o que "
                 "pagou. A escolha é <b>dela</b>, e não da loja."], title="CASO-GUIA · BRUNA × LOJA MAX")
conceito("Oferta <b>precisa</b> obriga e integra o contrato (art. 30). Se o fornecedor se recusa, o consumidor escolhe: <b>cumprimento "
         "forçado</b>, <b>outro equivalente</b> ou <b>rescisão</b> com devolução e perdas e danos (art. 35). O fornecedor responde pelos "
         "representantes autônomos (art. 34).")

# ---------------------------------------------------------------------
H1("O dever de informar", "c3-inf", kicker="Capítulo III · CDC, arts. 6º, III, 31 a 33")
H2("Clara, precisa, ostensiva e em português", "c3-inf-a", "alta")
P("A oferta e a apresentação de produtos ou serviços devem assegurar informações <b>corretas, claras, precisas, ostensivas e em língua "
  "portuguesa</b> sobre suas características, qualidades, quantidade, composição, preço, garantia, prazos de validade e origem, entre "
  "outros dados, bem como sobre os <b>riscos</b> que apresentam à saúde e segurança dos consumidores (art. 31).")
B("Nos produtos refrigerados, as informações serão gravadas de forma <b>indelével</b> (art. 31, par. único).")
B("Fabricantes e importadores devem assegurar a oferta de <b>peças de reposição</b> enquanto não cessar a fabricação; cessada, por "
  "<b>período razoável</b> de tempo (art. 32).")
B("Na venda por telefone ou reembolso postal, devem constar o nome e o endereço do fabricante na embalagem, na publicidade e nos impressos "
  "(art. 33).")
callout("pal", ["<b>Ostensiva</b> é a informação que <b>salta aos olhos</b>, e não a que está escondida no rodapé ou num site. Exemplo: o "
                "biscoito que passou de 200 g para 160 g tem de avisar isso na frente da embalagem, em letra visível. Dizer \"veja as "
                "informações no nosso site\" não basta."])
callout("caso", ["<b>Questão do 43º Exame, em resumo.</b> A Fábrica Épsilon reduziu o peso do principal biscoito infantil sem informar de forma "
                 "ostensiva, sem baixar o preço e sem indicar açúcar e lactose. Resposta: a informação sobre a <b>redução quantitativa</b> e os "
                 "<b>ingredientes</b> deve estar <b>visível</b>, em mensagem <b>clara e precisa</b>. Erradas: \"só viola se houver dano "
                 "material\", \"pode ser em língua estrangeira\" e \"basta pôr no site\"."])
callout("stf", ["<b>\"Contém glúten\" não basta.</b> Para o STJ, a advertência genérica é insuficiente: o rótulo deve alertar que o glúten é "
                "<b>prejudicial aos portadores de doença celíaca</b>. Informar é avisar sobre o <b>risco</b>, e não só listar o ingrediente.",
                "<b>Redução do conteúdo.</b> Responde por vício de quantidade quem diminui o volume do produto sem informar de forma clara e "
                "ostensiva na embalagem, ainda que tenha baixado o preço (REsp 1.364.915). O regulamento do Ministério da Justiça exige o aviso "
                "de redução na embalagem por um período mínimo depois da mudança.",
                "<b>Peças do carro.</b> A falta de peças de reposição de veículo zero-quilômetro lançado há pouco tempo é <b>vício do produto</b> "
                "(REsp 2.149.058, 2024)."], title="O STJ JÁ DECIDIU")
callout("mem", ["Preço com divergência entre a gôndola e o caixa: o consumidor paga o <b>menor</b> (Lei 10.962/2004). Cobrar preço diferente "
                "conforme a forma de pagamento (dinheiro, PIX, cartão) é <b>permitido</b>, desde que informado (Lei 13.455/2017)."])
conceito("Informação <b>correta, clara, precisa, ostensiva e em português</b>, inclusive sobre <b>riscos</b> e redução de quantidade (art. 31). "
         "Peças de reposição enquanto houver fabricação e por tempo razoável depois (art. 32).")

# ---------------------------------------------------------------------
H1("Publicidade enganosa e abusiva", "c3-pub", kicker="Capítulo III · CDC, arts. 36 a 38 e 60")
H2("Enganosa engana; abusiva ofende", "c3-pub-a", "media")
B("A publicidade deve ser veiculada de tal forma que o consumidor, fácil e imediatamente, a <b>identifique como tal</b> (art. 36): é proibida "
  "a publicidade clandestina e a subliminar.")
B("<b>Enganosa</b> é a publicidade inteira ou parcialmente falsa, ou que, mesmo <b>por omissão</b>, induza em erro o consumidor; por omissão, "
  "quando deixar de informar sobre <b>dado essencial</b> do produto ou serviço (art. 37, §§ 1º e 3º).")
B("<b>Abusiva</b> é, dentre outras, a publicidade discriminatória, que incite à violência, explore o medo ou a superstição, se aproveite da "
  "deficiência de julgamento e experiência da <b>criança</b>, desrespeite valores ambientais ou induza a comportamento prejudicial à saúde "
  "ou segurança (art. 37, § 2º).")
B("O ônus da prova da veracidade e correção da informação publicitária cabe a <b>quem a patrocina</b> (art. 38). A sanção típica é a "
  "<b>contrapropaganda</b> (art. 60).")
table([["", "Publicidade enganosa", "Publicidade abusiva"],
       ["O problema", "<b>Mente</b> ou <b>omite</b> dado essencial", "<b>Ofende valores</b>, mesmo sem mentir"],
       ["O que atinge", "O <b>bolso</b> e a decisão de compra", "A <b>ética</b>: criança, meio ambiente, saúde, igualdade"],
       ["Exemplo", "\"Sem juros\" num crediário que cobra juros embutidos", "Anúncio que estimula a criança a pressionar os pais"],
       ["Artigo", "37, §§ 1º e 3º", "37, § 2º"]],
      [0.2, 0.4, 0.4])
callout("stf", ["<b>Publicidade para crianças.</b> Uma fabricante de biscoitos fez campanha em que a criança só ganhava um relógio se juntasse "
                "embalagens e pagasse mais. O STJ considerou a publicidade <b>abusiva</b> e a prática uma <b>venda casada</b>, por se dirigir à "
                "criança, que não tem discernimento para avaliar a oferta (REsp 1.558.086, 2016)."], title="O STJ JÁ DECIDIU")
callout("fgv", ["No <b>41º Exame</b>, a alternativa correta somou dois direitos básicos: o <b>crédito responsável</b> e a <b>proteção contra a "
                "publicidade enganosa</b> (art. 6º, IV e XI). Ofertar crédito \"sem análise da situação financeira\" a uma idosa é, ao mesmo "
                "tempo, prática proibida e publicidade que induz em erro."])
conceito("<b>Enganosa</b>: mente ou omite dado essencial. <b>Abusiva</b>: ofende valores (criança, medo, violência, ambiente, saúde). Quem "
         "anuncia prova que é verdade (art. 38); a sanção é a contrapropaganda.")

# ---------------------------------------------------------------------
H1("O SAC", "c3-sac", kicker="Capítulo III · Decreto 11.034/2022 (vigente na data do edital)")
H2("Atendimento todo dia, sem propaganda na espera", "c3-sac-a", "media")
P("O Serviço de Atendimento ao Consumidor por telefone e meios eletrônicos dos fornecedores de serviços regulados (planos de saúde, "
  "telefonia, bancos, energia) é regulado por decreto. Na data do edital do 48º Exame, valia o <b>Decreto 11.034/2022</b>:")
B("O acesso ao SAC estará disponível <b>ininterruptamente</b>, 24 horas por dia, 7 dias por semana (art. 4º).")
B("Atendimento <b>humano</b> por telefone em horário não inferior a <b>8 horas diárias</b> (art. 5º, I).")
B("É <b>vedada</b> a veiculação de <b>mensagens publicitárias</b> durante a espera, salvo consentimento prévio do consumidor; é <b>admitida</b> a "
  "de mensagens <b>informativas</b> sobre direitos e deveres dos consumidores ou outros canais de atendimento (art. 4º, §§ 5º e 6º).")
B("O <b>cancelamento</b> tem efeitos imediatos e pode ser pedido por todos os meios usados para contratar (art. 14); as demandas são "
  "respondidas em até <b>7 dias corridos</b> (art. 13).")
callout("caso", ["<b>Questão do 40º Exame, em resumo.</b> O SAC do plano de saúde de Magda parava às 22h de sexta e só voltava às 6h de "
                 "segunda, sem outro canal; durante a espera, tocava mensagens informativas e publicidade dos patrocinadores. Resposta: é "
                 "<b>vedado interromper</b> o atendimento, e a operadora só pode veicular mensagens <b>informativas</b> que tratem dos direitos e "
                 "deveres dos consumidores. Erradas: as que admitiam interrupção em horários divulgados ou publicidade dos próprios produtos."])
callout("upd", ["<b>Decreto 13.135/2026</b>, publicado em 13/10/2026, <b>revogou</b> o Decreto 11.034/2022 e vale desde <b>02/11/2026</b>. Entre "
                "as novidades: atendimento humano das <b>8h às 20h, sete dias por semana</b>; espera de até 20 segundos para 80% das ligações; "
                "proibição de publicidade em <b>qualquer etapa</b> do atendimento; uso de inteligência artificial, desde que o consumidor "
                "possa pedir atendimento humano.",
                "Como entrou em vigor <b>depois do edital</b> (21/09/2026), não é cobrado no 48º Exame (item 3.6.14.4). Estude o 11.034 para a "
                "prova e saiba que, na prática, a regra mudou."], title="ATUALIZAÇÃO 2026")
conceito("SAC (Decreto 11.034): acesso <b>24 horas, 7 dias</b>; humano ao menos 8 horas por dia; na espera, só mensagens <b>informativas</b>, "
         "nunca publicidade sem consentimento; cancelamento imediato; resposta em 7 dias corridos.")

flashcards("fc3", [
    ("A oferta precisa obriga o fornecedor mesmo fora do contrato?",
     "<b>Sim</b>: obriga e integra o contrato (art. 30)."),
    ("Quais as três escolhas do consumidor se a oferta não é cumprida?",
     "<b>Cumprimento forçado</b>, <b>outro equivalente</b> ou <b>rescisão</b> com devolução e perdas e danos (art. 35)."),
    ("Falta de estoque livra o fornecedor de cumprir a oferta?",
     "<b>Não</b> (STJ, REsp 1.872.048)."),
    ("A fabricante responde pelo representante autônomo?",
     "<b>Sim</b>, solidariamente (art. 34)."),
    ("Pode-se informar a composição só no site da empresa?",
     "<b>Não</b>: a informação deve ser ostensiva, no produto, em português (art. 31)."),
    ("Diferença entre publicidade enganosa e abusiva?",
     "Enganosa <b>mente ou omite</b>; abusiva <b>ofende valores</b> (art. 37)."),
    ("Quem prova a veracidade da publicidade?",
     "<b>Quem a patrocina</b> (art. 38)."),
    ("O SAC pode tocar publicidade durante a espera?",
     "<b>Não</b>, salvo consentimento; mensagens <b>informativas</b> podem (Decreto 11.034)."),
])
