# -*- coding: utf-8 -*-
# CAPÍTULO V — VÍCIO E FATO DO PRODUTO E DO SERVIÇO
opener("V", "Capítulo V", "Vício e acidente<br/>de consumo",
       ["Quando o produto dá problema, a primeira pergunta é: ele <b>só não presta</b> ou ele <b>machucou alguém</b>? No primeiro caso há "
        "<b>vício</b> (arts. 18 a 25): todos os fornecedores respondem juntos, e o fornecedor tem 30 dias para consertar. No segundo há "
        "<b>fato do produto</b>, o acidente de consumo (arts. 12 a 17): o fabricante responde, e o comerciante só em certos casos.",
        "Somados, vício e acidente renderam <b>4 questões</b> nas últimas provas. Este capítulo junta o material de vícios com o acidente "
        "de consumo, porque a prova cobra justamente a diferença."],
       [("Vício ou fato?", "c5-dif"), ("Vício de qualidade do produto", "c5-qua"), ("Vício de quantidade e do serviço", "c5-qtd"),
        ("As garantias", "c5-gar"), ("O acidente de consumo", "c5-fat"), ("O recall", "c5-rec"), ("Flashcards do capítulo", "fc5")],
       "wrench", "Cap. V · Vício e acidente", "cap5")

# ---------------------------------------------------------------------
H1("Vício ou fato?", "c5-dif", kicker="Capítulo V · A pergunta que resolve a questão")
P("Há vício sem defeito, mas não há defeito sem vício. O <b>vício</b> fica <b>dentro</b> do produto: ele não funciona, funciona mal ou vale menos. "
  "O <b>defeito</b> (fato do produto) <b>sai</b> do produto e atinge a pessoa ou outros bens: é o <b>acidente de consumo</b>.")
table([["", "Vício (arts. 18 a 25)", "Fato do produto ou serviço (arts. 12 a 17)"],
       ["O que é", "Produto ou serviço <b>inadequado</b>, impróprio ou que vale menos", "Produto ou serviço <b>inseguro</b>, que causa um acidente"],
       ["Exemplo", "A TV liga sem som", "A TV explode e queima o sofá e a mão do dono"],
       ["Quem responde", "<b>Todos</b> os fornecedores, <b>solidariamente</b>, inclusive o comerciante", "Fabricante, produtor, construtor e importador; o <b>comerciante</b>, só nas hipóteses do art. 13"],
       ["O que se pede", "Conserto em 30 dias; depois, troca, dinheiro de volta ou abatimento", "<b>Indenização</b> pelos danos materiais e morais"],
       ["Prazo", "<b>Decadência</b>: 30 ou 90 dias (art. 26)", "<b>Prescrição</b>: 5 anos (art. 27)"]],
      [0.16, 0.42, 0.42])
callout("ana", ["Pense num guarda-chuva.",
                "- <b>\"Vício\"</b>: ele não abre direito. O problema ficou no guarda-chuva; você só não consegue usá-lo.",
                "- <b>\"Fato\"</b>: a haste se solta e fura o seu olho. O problema saiu do guarda-chuva e atingiu você.",
                "- <b>\"Quem paga\"</b>: no primeiro caso, cobre da loja ou da fábrica; no segundo, peça indenização à fábrica."],
        title="PARA ENTENDER · QUEM É QUEM")
conceito("<b>Vício</b>: o produto não presta (responsabilidade <b>solidária</b> de todos; decadência de 30/90 dias). <b>Fato</b>: o produto "
         "machuca (fabricante responde; comerciante só no art. 13; prescrição de 5 anos).")

# ---------------------------------------------------------------------
H1("Vício de qualidade do produto", "c5-qua", kicker="Capítulo V · CDC, art. 18")
H2("Trinta dias para consertar; depois, o consumidor escolhe", "c5-qua-a", "media")
P("Os fornecedores de produtos de consumo duráveis ou não duráveis <b>respondem solidariamente</b> pelos vícios de qualidade ou quantidade "
  "que os tornem impróprios ou inadequados ao consumo, ou lhes diminuam o valor (art. 18). Não sendo o vício sanado no prazo máximo de "
  "<b>30 dias</b>, pode o consumidor exigir, <b>alternativamente e à sua escolha</b> (§ 1º):")
N(["a <b>substituição</b> do produto por outro da mesma espécie, em perfeitas condições de uso;",
   "a <b>restituição imediata da quantia paga</b>, atualizada, sem prejuízo de perdas e danos;",
   "o <b>abatimento proporcional</b> do preço."])
ill("O caminho do vício de qualidade", 112, flowbox_fn([
    ("O vício aparece", "o consumidor leva à loja, à assistência ou à fábrica"),
    ("30 dias", "o fornecedor tenta consertar"),
    ("Não consertou", "o prazo acabou com o vício lá"),
    ("O consumidor escolhe", "troca, dinheiro de volta ou abatimento")], dark=3),
    caption="Produto essencial ou vício que compromete o produto: o consumidor pula direto para a escolha (§ 3º).")
B("As partes podem convencionar prazo <b>entre 7 e 180 dias</b>; no contrato de adesão, em cláusula separada e com manifestação expressa "
  "do consumidor (§ 2º).")
B("O consumidor usa as alternativas <b>de imediato</b>, sem esperar os 30 dias, se a substituição das partes puder comprometer a qualidade, "
  "diminuir o valor ou se tratar de <b>produto essencial</b> (§ 3º).")
B("No produto <b>in natura</b> (frutas, verduras), responde o <b>fornecedor imediato</b>, salvo quando identificado claramente o produtor (§ 5º).")
B("São impróprios: produtos com <b>prazo de validade vencido</b>; deteriorados, adulterados, falsificados ou perigosos; e os inadequados ao "
  "fim a que se destinam (§ 6º).")
callout("pal", ["<b>Produto essencial</b> é aquele de que a pessoa precisa no dia a dia e não pode esperar um mês sem: geladeira, fogão, celular. "
                "<b>Abatimento proporcional</b>: ficar com o produto e pagar menos. Exemplo: o sofá veio com um rasgo pequeno; Bruna fica com ele "
                "e recebe 20% de volta."])
callout("stf", ["<b>Onde levar o produto?</b> A escolha é do consumidor: na loja, na assistência técnica ou na fábrica (REsp 1.634.851, 2017). E o "
                "<b>comerciante</b> tem o dever de receber o produto viciado e encaminhá-lo ao conserto (REsp 1.568.938, 2020).",
                "<b>Os 30 dias não são \"franquia\".</b> Reconhecido o vício, a indenização cobre todos os prejuízos, inclusive os dos primeiros 30 "
                "dias (REsp 1.935.157, 2025).",
                "<b>Dinheiro de volta é o valor pago.</b> Na restituição, devolve-se o valor atualizado pago pelo produto, e não o valor de usado "
                "ou de tabela (REsp 2.000.701, 2022).",
                "<b>Mas sem abuso.</b> Se o carro foi consertado e o consumidor o usou por anos, ele não pode, depois, pedir o dinheiro de volta "
                "(REsp 2.103.427, 2024)."], title="O STJ JÁ DECIDIU")
callout("caso", ["Dois meses depois da entrega, a geladeira de Bruna para de gelar. A geladeira é <b>produto essencial</b>: Bruna não precisa "
                 "esperar os 30 dias e pode exigir de imediato a troca, o dinheiro de volta ou o abatimento (§ 3º). Ela pode cobrar da <b>Loja "
                 "Max</b> ou da <b>fabricante</b>, à escolha, porque a responsabilidade pelo vício é <b>solidária</b>."],
        title="CASO-GUIA · BRUNA × LOJA MAX")
conceito("Vício de qualidade: todos respondem <b>solidariamente</b>; o fornecedor tem <b>30 dias</b> (convencionável de 7 a 180); depois, o "
         "consumidor escolhe <b>troca, restituição ou abatimento</b>. Produto <b>essencial</b>: escolha imediata.")

# ---------------------------------------------------------------------
H1("Vício de quantidade e do serviço", "c5-qtd", kicker="Capítulo V · CDC, arts. 19 a 25")
H2("Quantidade: sem o prazo de 30 dias", "c5-qtd-a", "media")
P("Os fornecedores respondem solidariamente pelos vícios de quantidade sempre que o conteúdo líquido for inferior às indicações da "
  "embalagem ou da publicidade, podendo o consumidor exigir, <b>alternativamente e à sua escolha</b> (art. 19):")
N(["o <b>abatimento proporcional</b> do preço;", "a <b>complementação</b> do peso ou medida;",
   "a <b>substituição</b> do produto por outro da mesma espécie, marca ou modelo;",
   "a <b>restituição imediata</b> da quantia paga, atualizada, sem prejuízo de perdas e danos."])
B("Não há o prazo de 30 dias para o fornecedor sanar: a escolha é imediata.")
B("O <b>fornecedor imediato</b> responde quando fez a pesagem com instrumento não aferido segundo os padrões oficiais (§ 2º).")
callout("caso", ["<b>Questão do 47º Exame, em resumo.</b> Ana encomendou 2 litros de sorvete à fábrica, mas recebeu pouco mais de 1 litro. O "
                 "entregador disse que estava autorizado a abater o preço. Ana queria a quantidade, e não o desconto. Resposta: Ana pode "
                 "<b>optar</b> entre abater o preço, pedir a <b>complementação</b>, a substituição ou o desfazimento da compra. Erradas: \"aceitar "
                 "o abatimento escolhido pelo preposto\" e \"deixar o fabricante propor outra solução\". A escolha é do <b>consumidor</b>."])
H2("Serviço: reexecução, devolução ou abatimento", "c5-qtd-b", "media")
B("No vício do serviço, o consumidor pode exigir: a <b>reexecução</b> dos serviços, sem custo adicional; a restituição imediata da quantia "
  "paga; ou o abatimento proporcional do preço (art. 20). A reexecução pode ser confiada a <b>terceiros</b>, por conta e risco do fornecedor "
  "(§ 1º).")
B("No conserto de produtos, é implícita a obrigação de usar <b>peças de reposição originais</b> e novas, salvo autorização do consumidor "
  "(art. 21).")
B("Os órgãos públicos e concessionárias devem fornecer serviços adequados, eficientes, seguros e, quanto aos essenciais, <b>contínuos</b> (art. 22).")
B("A <b>ignorância</b> do fornecedor sobre os vícios <b>não o exime</b> de responsabilidade (art. 23), e é vedada a cláusula que exonere ou "
  "atenue a responsabilidade (art. 25).")
conceito("Quantidade: abatimento, <b>complementação</b>, troca ou dinheiro de volta, <b>sem</b> os 30 dias. Serviço: <b>reexecução</b> (até por "
         "terceiro), dinheiro de volta ou abatimento. Não saber do vício não livra o fornecedor.")

# ---------------------------------------------------------------------
H1("As garantias", "c5-gar", kicker="Capítulo V · CDC, arts. 24, 26 e 50")
H2("Legal, contratual e estendida", "c5-gar-a", "media")
table([["Garantia", "Regra", "Exemplo"],
       ["<b>Legal</b>", "Obrigatória, <b>independe de termo</b> escrito e o fornecedor não pode se exonerar (art. 24). Prazo para reclamar: 30 ou 90 dias (art. 26)", "Toda geladeira tem 90 dias de garantia legal"],
       ["<b>Contratual</b>", "Facultativa, <b>complementar à legal</b>, conferida por <b>termo escrito</b> padronizado (art. 50)", "\"Garantia de fábrica de 1 ano\""],
       ["<b>Estendida</b>", "Não está no CDC: é um <b>seguro</b> opcional. Exigir a contratação é venda casada (art. 39, I)", "\"Mais 2 anos de garantia por R$ 400\""]],
      [0.18, 0.55, 0.27])
callout("pal", ["<b>Complementar</b> quer dizer \"soma-se\". Para o STJ, o prazo de 90 dias para reclamar (art. 26) começa a correr "
                "<b>depois</b> que termina a garantia contratual. Assim, com garantia de fábrica de 1 ano, Bruna tem o ano contratual e, "
                "depois dele, mais 90 dias."])
conceito("Garantia <b>legal</b>: obrigatória, sem termo escrito, irrenunciável. <b>Contratual</b>: facultativa, escrita, soma-se à legal. "
         "<b>Estendida</b>: seguro opcional; impor é venda casada.")

# ---------------------------------------------------------------------
H1("O acidente de consumo", "c5-fat", kicker="Capítulo V · CDC, arts. 12 a 14 e 17")
H2("O fabricante responde sem culpa", "c5-fat-a", "alta")
P("O fabricante, o produtor, o construtor e o importador respondem, <b>independentemente da existência de culpa</b>, pela reparação dos danos "
  "causados aos consumidores por <b>defeitos</b> do produto, bem como por informações insuficientes ou inadequadas sobre sua utilização e "
  "riscos (art. 12).")
B("O produto é <b>defeituoso</b> quando não oferece a <b>segurança</b> que dele legitimamente se espera (§ 1º). Não é defeituoso só porque "
  "outro de melhor qualidade foi lançado (§ 2º).")
B("O fornecedor só se livra se provar (§ 3º): que <b>não colocou</b> o produto no mercado; que o <b>defeito inexiste</b>; ou a <b>culpa "
  "exclusiva</b> do consumidor ou de terceiro. O ônus dessa prova é do <b>fornecedor</b>.")
B("No serviço, o fornecedor também responde sem culpa (art. 14). <b>Exceção</b>: os <b>profissionais liberais</b> (médico, advogado, dentista) "
  "respondem mediante <b>verificação de culpa</b> (§ 4º).")
B("Equiparam-se aos consumidores <b>todas as vítimas do evento</b> (art. 17): o <b>bystander</b>.")
H2("E o comerciante? Responde subsidiariamente", "c5-fat-b", "alta")
P("O comerciante é igualmente responsável quando (art. 13): o fabricante, construtor, produtor ou importador <b>não puderem ser "
  "identificados</b>; o produto for fornecido <b>sem identificação clara</b> do fabricante; ou <b>não conservar adequadamente</b> os produtos "
  "perecíveis. Quem pagar tem <b>direito de regresso</b> contra os demais, vedada a denunciação da lide (arts. 13, par. único, e 88).")
callout("pal", ["<b>Subsidiária</b> quer dizer \"no lugar de\": o comerciante só responde pelo acidente se o fabricante não aparece ou se a culpa "
                "foi da própria loja (guardou mal o iogurte, que estragou). Compare com o vício, em que a loja responde sempre, junto com a "
                "fábrica. <b>Bystander</b> é o \"passante\": quem não comprou nada, mas foi atingido."])
callout("caso", ["<b>Questão do 38º Exame, em resumo.</b> Diego deu ao filho uma papinha industrializada comprada na padaria; a criança passou "
                 "mal, e o pote estava vencido. Os outros potes, da mesma caixa lacrada enviada pelo fabricante, estavam em ordem. Resposta: "
                 "responsabilidade <b>objetiva do fabricante</b>, recaindo sobre o comerciante responsabilidade <b>subsidiária</b>. Erradas: \"o "
                 "comerciante não responde de modo algum\", \"o comerciante responde objetivamente por ter vendido\" e \"culpa da vítima\"."])
callout("caso", ["<b>Questão do 45º Exame, em resumo.</b> Uma semana depois da compra, o aquecedor de Maria teve curto-circuito e causou um "
                 "incêndio na casa; a falha de fabricação já fora relatada por outros consumidores. O fabricante alegou uso inadequado. "
                 "Resposta: o fabricante responde <b>independentemente de culpa</b>; basta o <b>nexo causal</b> entre o defeito e os danos. "
                 "Erradas: as que exigiam de Maria a prova de que usou o aparelho corretamente (o ônus de provar a culpa exclusiva é do "
                 "fabricante)."])
callout("stf", ["<b>Corpo estranho no alimento.</b> A simples compra de alimento industrializado com corpo estranho dentro gera dano moral, "
                "<b>mesmo sem ingestão</b>, porque expõe o consumidor a risco concreto (STJ, 2ª Seção, REsp 1.899.304, 2021).",
                "<b>Assalto na cancela do shopping.</b> O shopping responde por roubo à mão armada ocorrido na cancela de entrada do "
                "estacionamento, ainda que na via pública (REsp 2.031.816, 2023).",
                "<b>Fraudes bancárias.</b> Bancos respondem objetivamente pelos danos de fraudes de terceiros nas operações bancárias, que são "
                "<b>fortuito interno</b> (Súmula 479). Em 2026, a 3ª Turma esclareceu que, no golpe da falsa central, a responsabilidade não é "
                "automática: é preciso falha do banco, como não barrar transações fora do perfil do cliente."], title="O STJ JÁ DECIDIU")
callout("caso", ["Meses depois, o compressor da geladeira de Bruna <b>explode</b>, queima os armários da cozinha e fere o braço dela. Agora é "
                 "<b>fato do produto</b>. O advogado de Bruna propõe ação de indenização (danos materiais e morais) contra a <b>fabricante</b>, "
                 "que responde sem culpa. A Loja Max só responderia se a fabricante não fosse identificada. Se a explosão tivesse atingido a "
                 "vizinha, ela também seria consumidora, por equiparação (art. 17)."], title="CASO-GUIA · BRUNA × LOJA MAX")
conceito("Acidente de consumo: fabricante, produtor, construtor e importador respondem <b>sem culpa</b>; só se livram provando que não "
         "colocaram o produto no mercado, que o defeito não existe ou a <b>culpa exclusiva</b> da vítima ou de terceiro. Comerciante: "
         "<b>subsidiário</b> (art. 13). Profissional liberal: com <b>culpa</b>. Vítimas são consumidores (art. 17).")

# ---------------------------------------------------------------------
H1("O recall", "c5-rec", kicker="Capítulo V · CDC, art. 10")
H2("Descobriu o risco depois? Avise imediatamente", "c5-rec-a", "alta")
B("O fornecedor não poderá colocar no mercado produto ou serviço que sabe ou deveria saber apresentar <b>alto grau de nocividade ou "
  "periculosidade</b> à saúde ou segurança (art. 10).")
B("O fornecedor que, <b>posteriormente</b> à introdução do produto no mercado, tiver conhecimento da periculosidade, deverá <b>comunicar o "
  "fato imediatamente às autoridades competentes e aos consumidores</b>, mediante anúncios publicitários (§ 1º), veiculados na imprensa, "
  "rádio e televisão, <b>às expensas do fornecedor</b> (§ 2º).")
callout("caso", ["<b>Questão do 42º Exame, em resumo.</b> A Óleo Essencial de Barreto fabrica há 50 anos um óleo pós-banho. Um químico da empresa "
                 "descobriu que o produto, associado a um novo protetor solar, pode causar queimaduras graves. Resposta: a empresa deve "
                 "<b>comunicar imediatamente</b> o risco às <b>autoridades</b> e aos <b>consumidores</b>. Erradas: \"cessar a fabricação\", \"a "
                 "autoridade deve proibir de ofício\" e \"nada a fazer, porque o produto está no mercado há 50 anos\"."])
callout("pal", ["<b>Recall</b> é o \"chamamento\": a empresa avisa publicamente que um produto tem risco e convoca os consumidores para "
                "consertar ou trocar, de graça. O consumidor que não atendeu ao recall <b>não perde</b> o direito à indenização se sofrer um "
                "acidente."])
conceito("Descoberto o risco <b>depois</b> da venda, o fornecedor deve <b>comunicar imediatamente</b> as autoridades e os consumidores, com "
         "anúncios pagos por ele (art. 10, §§ 1º e 2º): é o recall.")

flashcards("fc5", [
    ("Qual a diferença entre vício e fato do produto?",
     "Vício: produto <b>inadequado</b>. Fato: produto <b>inseguro</b>, que causa acidente."),
    ("No vício, o comerciante responde?",
     "<b>Sim</b>, solidariamente com todos os fornecedores (art. 18)."),
    ("Quanto tempo o fornecedor tem para sanar o vício de qualidade?",
     "<b>30 dias</b>; convencionável de <b>7 a 180</b> (art. 18, §§ 1º e 2º)."),
    ("Quando o consumidor não precisa esperar os 30 dias?",
     "Produto <b>essencial</b> ou vício que compromete o produto ou diminui o valor (§ 3º)."),
    ("No vício de quantidade, quem escolhe a solução?",
     "O <b>consumidor</b>: abatimento, complementação, troca ou restituição (art. 19)."),
    ("No acidente de consumo, o comerciante responde?",
     "<b>Subsidiariamente</b>, nas hipóteses do art. 13."),
    ("Profissional liberal responde sem culpa?",
     "<b>Não</b>: responde mediante verificação de culpa (art. 14, § 4º)."),
    ("Descobriu o risco após a venda: o que fazer?",
     "<b>Comunicar imediatamente</b> autoridades e consumidores (recall, art. 10, § 1º)."),
])
