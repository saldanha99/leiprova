# -*- coding: utf-8 -*-
# CAPÍTULO IV — PRÁTICAS ABUSIVAS, COBRANÇA E CADASTROS
opener("IV", "Capítulo IV", "Práticas abusivas,<br/>cobrança e cadastros",
       ["Depois do anúncio e do contrato, vem o dia a dia da relação: o fornecedor que empurra um produto junto com outro, que cobra com "
        "ameaça, que cobra o que não devia ou que põe o nome do consumidor no SPC sem avisar.",
        "A FGV cobrou o <b>escore de crédito</b> (39º) e o <b>débito automático</b> da fatura do cartão (46º, visto no capítulo I). Venda "
        "casada, devolução em dobro e as súmulas de negativação são os clássicos do tema."],
       [("As práticas abusivas", "c4-pra"), ("A cobrança de dívidas", "c4-cob"), ("Bancos de dados e cadastros", "c4-cad"),
        ("Flashcards do capítulo", "fc4")],
       "shield", "Cap. IV · Práticas abusivas", "cap4")

# ---------------------------------------------------------------------
H1("As práticas abusivas", "c4-pra", kicker="Capítulo IV · CDC, arts. 39 a 41")
H2("Um rol de exemplos, com a venda casada à frente", "c4-pra-a", "alta")
P("É vedado ao fornecedor de produtos ou serviços, <b>dentre outras práticas abusivas</b> (art. 39), o que está na tabela. Como no art. 51, "
  "o \"dentre outras\" faz do rol uma lista <b>exemplificativa</b>.")
table([["Inciso", "A prática (art. 39)", "Exemplo"],
       ["<b>I</b>", "Condicionar o fornecimento de produto ou serviço ao de outro (<b>venda casada</b>), ou impor limites quantitativos sem justa causa", "\"Só financio o carro com o seguro do banco\""],
       ["<b>III</b>", "Enviar ou entregar ao consumidor, <b>sem solicitação prévia</b>, qualquer produto ou serviço", "Cartão de crédito que chega sem pedido"],
       ["<b>IV</b>", "Prevalecer-se da fraqueza ou ignorância do consumidor, tendo em vista sua idade, saúde, conhecimento ou condição social", "Vender plano caro a idoso confuso"],
       ["<b>V</b>", "Exigir do consumidor vantagem manifestamente excessiva", "Taxa de conveniência sem serviço algum"],
       ["<b>VI</b>", "Executar serviços <b>sem orçamento prévio</b> e autorização expressa do consumidor", "Oficina que troca o motor sem perguntar"],
       ["<b>IX</b>", "Recusar a venda a quem se disponha a pagar à vista", "\"Só vendemos no cartão da loja\""],
       ["<b>X</b>", "Elevar sem justa causa o preço de produtos ou serviços", "Água a R$ 20 no dia da enchente"],
       ["<b>XII</b>", "Deixar de estipular prazo para o cumprimento da obrigação", "\"Entregamos quando der\""]],
      [0.15, 0.55, 0.3])
B("Os produtos enviados sem solicitação equiparam-se às <b>amostras grátis</b>: não há obrigação de pagar (art. 39, par. único).")
B("O orçamento discriminado vale por <b>10 dias</b>, contados do recebimento pelo consumidor, e, aprovado, obriga as partes (art. 40).")
callout("pal", ["<b>Venda casada</b> é amarrar uma compra à outra: \"para levar A, tem de levar B\". O consumidor tem o direito de comprar só "
                "o que quer. Note a diferença: oferecer um <b>combo mais barato</b> é permitido, desde que os itens também sejam vendidos "
                "separadamente."])
callout("stf", ["<b>Súmula 532 do STJ:</b> constitui prática comercial abusiva o envio de cartão de crédito sem prévia e expressa solicitação do "
                "consumidor, configurando ato ilícito indenizável e sujeito a multa administrativa.",
                "<b>Pipoca do cinema.</b> O STJ considerou venda casada a regra do cinema que proibia a entrada com alimentos comprados fora: o "
                "consumidor era obrigado a comprar na bombonière do próprio cinema."], title="O STJ JÁ DECIDIU")
callout("caso", ["Para finalizar a compra da geladeira, o site da Loja Max exigia a contratação da <b>garantia estendida</b>. É <b>venda "
                 "casada</b> (art. 39, I): a garantia estendida é um seguro opcional, que o consumidor contrata se quiser. O advogado de Bruna "
                 "pede a devolução dos R$ 400 e pode noticiar a prática ao Procon, que aplica multa administrativa (art. 56)."],
        title="CASO-GUIA · BRUNA × LOJA MAX")
conceito("Práticas abusivas (art. 39) formam rol <b>exemplificativo</b>. As mais cobradas: <b>venda casada</b>, envio sem pedido (vira amostra "
         "grátis; cartão sem pedido gera dano, Súmula 532), aproveitar-se da fraqueza do consumidor e serviço sem <b>orçamento</b> (vale 10 "
         "dias).")

# ---------------------------------------------------------------------
H1("A cobrança de dívidas", "c4-cob", kicker="Capítulo IV · CDC, arts. 42, 42-A e 71")
H2("Sem constranger e sem cobrar a mais", "c4-cob-a", "alta")
B("Na cobrança de débitos, o consumidor inadimplente <b>não será exposto a ridículo</b>, nem submetido a qualquer tipo de constrangimento ou "
  "ameaça (art. 42). A cobrança vexatória é também <b>crime</b> (art. 71).")
B("O consumidor cobrado em quantia indevida tem direito à <b>repetição do indébito</b>, por valor <b>igual ao dobro</b> do que pagou em excesso, "
  "acrescido de correção monetária e juros legais, <b>salvo hipótese de engano justificável</b> (art. 42, par. único).")
B("Os documentos de cobrança devem informar nome, endereço e CPF ou CNPJ do fornecedor (art. 42-A).")
callout("pal", ["<b>Repetição do indébito</b> é \"devolver o que foi pago sem dever\". Três requisitos: houve <b>cobrança indevida</b>, o consumidor "
                "<b>pagou</b> e não houve <b>engano justificável</b>. Exemplo: a operadora cobra R$ 80 por um pacote que Bruna nunca contratou e "
                "ela paga. Tem direito a <b>R$ 160</b>, corrigidos. Se só foi cobrada e não pagou, não há dobro: há apenas o direito de não pagar."])
callout("cor", ["<b>Precisa provar a má-fé do fornecedor para ter o dobro?</b>",
                "- <b>Antes</b>: parte do STJ exigia a prova de má-fé.",
                "- <b>Hoje</b>: a Corte Especial decidiu que a devolução em dobro <b>independe da natureza do elemento volitivo</b>: basta que a "
                "cobrança seja contrária à <b>boa-fé objetiva</b> (EAREsp 676.608, 2020). Para cobranças não ligadas a serviço público, a regra vale "
                "para as feitas a partir de 30/03/2021 (modulação).",
                "Na prova: <b>não</b> se exige má-fé; só o engano justificável afasta o dobro."])
callout("caso", ["<b>Caso prático.</b> Um advogado é procurado por Rui, que pagou por 6 meses uma tarifa de R$ 30 que o contrato da conta não "
                 "previa. Ele propõe ação de repetição do indébito pedindo <b>R$ 360</b> (o dobro de R$ 180), com correção e juros, no Juizado "
                 "Especial Cível do domicílio de Rui. O banco alega que não agiu de má-fé. O argumento não basta: a cobrança contrariou a boa-fé "
                 "objetiva e não houve engano justificável."])
conceito("Cobrança sem ridículo nem ameaça (art. 42; crime do art. 71). Pagou o que não devia? Recebe <b>em dobro</b>, com correção e juros, "
         "salvo <b>engano justificável</b>; não é preciso provar má-fé.")

# ---------------------------------------------------------------------
H1("Bancos de dados e cadastros", "c4-cad", kicker="Capítulo IV · CDC, arts. 43 e 44; Súmulas do STJ")
H2("Avisar antes, apagar em 5 anos, corrigir em 5 dias", "c4-cad-a", "alta")
B("O consumidor terá <b>acesso</b> às informações existentes em cadastros, fichas e registros sobre ele, e às suas fontes (art. 43).")
B("Os cadastros devem ser objetivos, claros, verdadeiros e em linguagem de fácil compreensão; informações negativas não podem ficar por "
  "período superior a <b>5 anos</b> (§ 1º).")
B("A abertura de cadastro deverá ser <b>comunicada por escrito</b> ao consumidor, quando não solicitada por ele (§ 2º).")
B("O consumidor pode exigir a <b>correção</b> de dado inexato; o arquivista tem <b>5 dias úteis</b> para comunicar a alteração (§ 3º).")
B("Consumada a prescrição da cobrança, os cadastros não podem fornecer informação que impeça ou dificulte novo crédito (§ 5º).")
table([["Súmula do STJ", "O que diz"],
       ["<b>359</b>", "Cabe ao <b>órgão mantenedor</b> do cadastro (SPC, Serasa) a notificação do devedor <b>antes</b> de proceder à inscrição"],
       ["<b>404</b>", "É <b>dispensável o aviso de recebimento</b> (AR) na carta que comunica a inscrição"],
       ["<b>323</b>", "A inscrição pode ser mantida até o prazo máximo de <b>5 anos</b>, independentemente da prescrição da execução"],
       ["<b>385</b>", "Se já havia <b>inscrição legítima anterior</b>, a nova anotação irregular não gera dano moral, ressalvado o direito ao cancelamento"],
       ["<b>548</b>", "O <b>credor</b> deve excluir o nome do devedor em até <b>5 dias úteis</b> após o integral e efetivo pagamento"],
       ["<b>550</b>", "O <b>escore de crédito</b> é lícito e <b>dispensa o consentimento</b> do consumidor, que tem direito a conhecer as fontes e as informações pessoais usadas"]],
      [0.2, 0.8])
callout("pal", ["<b>Escore de crédito</b> é uma nota (de 0 a 1.000, por exemplo) que estima a chance de a pessoa pagar em dia, calculada com "
                "dados de pagamento. O banco pode usá-lo sem pedir licença, mas o consumidor pode perguntar <b>de onde vieram os dados</b> e "
                "<b>quais informações</b> pesaram na nota."])
callout("caso", ["<b>Questão do 39º Exame, em resumo.</b> Adônis teve crédito negado por causa de uma nota baixa no escore, calculado sem seu "
                 "consentimento e sem explicação sobre as fontes e os dados pessoais usados. Resposta: o <b>consentimento prévio é desnecessário</b>, "
                 "mas deve ser garantido o <b>acesso às informações pessoais valoradas e às fontes</b> dos dados (Súmula 550). Erradas: \"exige "
                 "consentimento em 5 dias úteis\", \"dispensa indicar as fontes\" e \"as informações são confidenciais\"."])
callout("caso", ["Bruna deixou de pagar uma parcela que contestava. Dias depois, descobre que o nome dela está no Serasa sem ter recebido "
                 "qualquer aviso. Quem devia notificá-la era o <b>Serasa</b> (Súmula 359), por carta simples (Súmula 404). Sem a notificação, a "
                 "inscrição é irregular e gera <b>dano moral</b>, que não precisa ser provado (dano presumido). Se Bruna já tivesse outra "
                 "negativação legítima, só teria direito ao cancelamento (Súmula 385)."], title="CASO-GUIA · BRUNA × LOJA MAX")
callout("low", ["O <b>cadastro positivo</b> (Lei 12.414/2011, alterada pela Lei Complementar 166/2019) reúne o histórico de bons pagamentos; "
                "o consumidor é incluído automaticamente e pode pedir a saída a qualquer tempo. Raramente cai."])
conceito("Cadastro negativo: o <b>órgão mantenedor</b> avisa antes (Súmula 359), sem AR (404); fica no máximo <b>5 anos</b>; o credor tira o "
         "nome em <b>5 dias úteis</b> após o pagamento (548). O escore <b>dispensa consentimento</b>, mas dá direito a conhecer fontes e dados (550).")

flashcards("fc4", [
    ("O rol de práticas abusivas do art. 39 é taxativo?",
     "<b>Não</b>, é exemplificativo (\"dentre outras\")."),
    ("Exigir garantia estendida para vender a TV é permitido?",
     "<b>Não</b>: é venda casada (art. 39, I)."),
    ("Produto enviado sem pedido precisa ser pago?",
     "<b>Não</b>: equipara-se a amostra grátis (art. 39, par. único)."),
    ("Por quanto tempo vale o orçamento?",
     "<b>10 dias</b> do recebimento (art. 40)."),
    ("Para a devolução em dobro, é preciso provar má-fé?",
     "<b>Não</b>; só o <b>engano justificável</b> afasta o dobro (EAREsp 676.608)."),
    ("Quem notifica o consumidor antes da negativação?",
     "O <b>órgão mantenedor</b> do cadastro (Súmula 359), sem AR (404)."),
    ("Prazo para o credor excluir o nome após o pagamento?",
     "<b>5 dias úteis</b> (Súmula 548)."),
    ("O escore de crédito exige consentimento do consumidor?",
     "<b>Não</b>, mas ele tem acesso às fontes e aos dados (Súmula 550)."),
])
