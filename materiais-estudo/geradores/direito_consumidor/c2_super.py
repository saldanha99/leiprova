# -*- coding: utf-8 -*-
# CAPÍTULO II — SUPERENDIVIDAMENTO
opener("II", "Capítulo II", "Superendivi-<br/>damento",
       ["A Lei 14.181/2021 acrescentou ao CDC um capítulo inteiro para quem <b>não consegue mais pagar as dívidas sem deixar de comer, "
        "morar e se tratar</b>. Ela cria o dever de <b>crédito responsável</b> e um processo para <b>repactuar</b> todas as dívidas de uma vez, "
        "com um plano de até 5 anos.",
        "Caiu em <b>3 das últimas 6 provas</b> (41º, 44º e 46º). A FGV cobra o conceito, o crédito responsável e o que acontece com o "
        "credor que falta à audiência."],
       [("O que é superendividamento", "c2-con"), ("Crédito responsável", "c2-cre"), ("A repactuação das dívidas", "c2-rep"),
        ("O mínimo existencial", "c2-min"), ("Flashcards do capítulo", "fc2")],
       "wallet", "Cap. II · Superendividamento", "cap2")

# ---------------------------------------------------------------------
H1("O que é superendividamento", "c2-con", kicker="Capítulo II · CDC, arts. 6º, XI e XII, e 54-A")
H2("Pessoa natural, de boa-fé, sem o mínimo para viver", "c2-con-a", "alta")
P("Entende-se por superendividamento a <b>impossibilidade manifesta</b> de o consumidor <b>pessoa natural</b>, de <b>boa-fé</b>, pagar a "
  "totalidade de suas <b>dívidas de consumo</b>, exigíveis e vincendas, <b>sem comprometer seu mínimo existencial</b> (art. 54-A, § 1º).")
B("As dívidas abrangem quaisquer compromissos financeiros de consumo, <b>inclusive operações de crédito</b>, compras a prazo e serviços de "
  "prestação continuada (§ 2º): empréstimo, cartão, consignado, crediário, conta de luz.")
B("<b>Não</b> se aplica a dívidas contraídas mediante <b>fraude ou má-fé</b>, de contratos celebrados com o propósito de não pagar, ou da "
  "compra de produtos e serviços de <b>luxo de alto valor</b> (§ 3º).")
B("São <b>direitos básicos</b> do consumidor: a garantia de práticas de <b>crédito responsável</b>, de educação financeira e de prevenção e "
  "tratamento do superendividamento (art. 6º, XI), e a <b>preservação do mínimo existencial</b> na repactuação (art. 6º, XII).")
callout("pal", ["<b>Pessoa natural</b> é a pessoa física: empresa não pede repactuação pelo CDC. <b>Dívidas exigíveis e vincendas</b>: as que já "
                "venceram e as que ainda vão vencer. <b>Mínimo existencial</b>: a parte da renda que tem de sobrar para a pessoa viver com "
                "dignidade (comida, aluguel, remédio). Exemplo: dona Cida, aposentada, recebe R$ 2.400; as parcelas de quatro empréstimos somam "
                "R$ 2.300. Sobram R$ 100 para o mês: ela está superendividada."])
callout("ana", ["Pense numa mochila de pedras que alguém carrega montanha acima.",
                "- <b>\"As pedras\"</b> são as parcelas das dívidas.",
                "- <b>\"O fôlego mínimo\"</b> é o mínimo existencial: sem ele, a pessoa cai.",
                "- <b>\"Redistribuir o peso\"</b> é a repactuação: as pedras continuam lá, mas espalhadas em até 5 anos, para dar para subir."],
        title="PARA ENTENDER · QUEM É QUEM")
callout("caso", ["<b>Questão do 44º Exame, em resumo.</b> Joana, aposentada, fez vários empréstimos por causa de um grave problema de saúde, e "
                 "ainda tem dívidas de cartão, lojas e consignados. As parcelas superam a aposentadoria e comprometem alimentação e saúde. "
                 "Resposta: Joana pode pedir <b>judicialmente</b> a renegociação das dívidas, <b>preservando o mínimo existencial</b>, com um plano "
                 "compatível com sua renda. Erradas: \"só as dívidas de consumo, e não os empréstimos\" (o § 2º inclui operações de crédito); "
                 "\"precisa provar que a dívida veio da doença\"; e \"não há renegociação judicial\"."])
conceito("Superendividado é o consumidor <b>pessoa natural</b> e de <b>boa-fé</b> que não consegue pagar as dívidas de consumo (inclusive "
         "<b>empréstimos</b>) sem perder o <b>mínimo existencial</b>. Ficam de fora as dívidas de fraude, má-fé e bens de luxo.")

# ---------------------------------------------------------------------
H1("Crédito responsável", "c2-cre", kicker="Capítulo II · CDC, arts. 54-B a 54-G")
H2("O que o banco deve fazer e o que não pode fazer", "c2-cre-a", "alta")
table([["Dever ou proibição", "Regra", "Artigo"],
       ["<b>Informar antes</b>", "Custo efetivo total, taxa mensal de juros, encargos de mora, total a pagar, prazo de validade da oferta (mínimo de 2 dias) e direito à liquidação antecipada", "54-B"],
       ["<b>Avaliar a capacidade de pagar</b>", "Avaliar, de forma responsável, as condições de crédito do consumidor, consultando inclusive os cadastros de proteção ao crédito", "54-D, II"],
       ["<b>Proibido</b>: \"sem consulta\"", "Indicar que a operação pode ser concluída <b>sem consulta</b> a cadastros ou <b>sem avaliação</b> da situação financeira do consumidor", "54-C, II"],
       ["<b>Proibido</b>: esconder riscos", "Ocultar ou dificultar a compreensão sobre os ônus e os riscos da contratação", "54-C, III"],
       ["<b>Proibido</b>: assédio", "Assediar ou pressionar o consumidor, principalmente se <b>idoso</b>, analfabeto, doente ou em vulnerabilidade agravada, ou se a contratação envolver prêmio", "54-C, IV"],
       ["<b>Proibido</b>: renúncia a processo", "Condicionar o atendimento à renúncia ou desistência de ações judiciais ou ao pagamento de honorários", "54-C, V"],
       ["<b>Sanção</b>", "O descumprimento pode levar à <b>redução dos juros</b> e encargos e à <b>dilação do prazo</b>, sem prejuízo de indenização", "54-D, par. único"]],
      [0.24, 0.6, 0.16])
callout("caso", ["<b>Questão do 41º Exame, em resumo.</b> Jordana, aposentada de 89 anos, recebeu ligação do Banco Mútuo anunciando crédito "
                 "<b>sem análise da situação financeira</b>. Em dificuldade, contratou; hoje não consegue pagar as dívidas, que crescem todo mês. "
                 "Resposta: é <b>direito básico</b> do consumidor a garantia de práticas de <b>crédito responsável</b> e a proteção contra a "
                 "publicidade enganosa. Erradas: \"precisa provar negligência do preposto\" (a responsabilidade é objetiva); \"tinha 10 dias para "
                 "se arrepender\" (são 7); e \"o banco só precisa consultar os cadastros\" (deve avaliar a capacidade de pagamento)."])
H2("Contratos conexos e a contestação no cartão", "c2-cre-b", "media")
B("O contrato de crédito ligado à compra de um produto é <b>conexo</b> a ela: se o consumidor se arrepende da compra ou ela é desfeita, o "
  "financiamento cai junto (art. 54-F).")
B("É vedado cobrar quantia que o consumidor <b>contestou</b> no cartão, quando ele avisou com antecedência de pelo menos 10 dias da data "
  "do vencimento, enquanto não resolvida a controvérsia (art. 54-G, I).")
conceito("Crédito responsável: informar o custo total antes, <b>avaliar a capacidade de pagar</b> e não assediar, sobretudo o <b>idoso</b>. "
         "Prometer crédito \"sem consulta\" é proibido. A sanção é reduzir juros e alongar o prazo.")

# ---------------------------------------------------------------------
H1("A repactuação das dívidas", "c2-rep", kicker="Capítulo II · CDC, arts. 104-A a 104-C")
H2("A audiência com todos os credores", "c2-rep-a", "alta")
P("A requerimento do consumidor superendividado pessoa natural, o juiz poderá instaurar <b>processo de repactuação de dívidas</b>, com a "
  "realização de <b>audiência conciliatória</b> com a presença de <b>todos os credores</b>, em que o consumidor apresentará proposta de plano "
  "de pagamento com prazo máximo de <b>5 anos</b>, preservados o mínimo existencial e as garantias originais (art. 104-A).")
ill("As duas fases da repactuação", 118, flowbox_fn([
    ("Pedido do consumidor", "ao juiz, com a proposta de plano"),
    ("Audiência conciliatória", "todos os credores; plano de até 5 anos"),
    ("Acordo homologado", "sentença com força de título executivo"),
    ("Sem acordo: plano compulsório", "o juiz impõe o plano (art. 104-B)")], dark=1),
    caption="O pedido não é insolvência civil e pode ser repetido 2 anos depois de pago o plano anterior.")
B("<b>Ficam de fora</b> da repactuação: dívidas com <b>garantia real</b>, financiamentos <b>imobiliários</b> e crédito <b>rural</b> (art. 104-A, "
  "§ 1º), além das de fraude, má-fé e luxo.")
B("Homologado o acordo, a sentença tem eficácia de <b>título executivo</b> e força de coisa julgada (§ 3º).")
B("O pedido <b>não importa declaração de insolvência</b> civil e só pode ser repetido depois de <b>2 anos</b>, contados da liquidação das "
  "obrigações do plano (§ 5º).")
B("Sem acordo, a pedido do consumidor, o juiz instaura o processo por superendividamento e impõe um <b>plano judicial compulsório</b>: ao "
  "menos o principal corrigido, em até 5 anos, com a 1ª parcela em até <b>180 dias</b> (art. 104-B, § 4º).")
B("A fase conciliatória também pode ocorrer nos órgãos do Sistema Nacional de Defesa do Consumidor, como o <b>Procon</b> (art. 104-C).")
H2("E o credor que falta?", "c2-rep-b", "alta")
P("O não comparecimento <b>injustificado</b> de qualquer credor à audiência acarretará: a <b>suspensão da exigibilidade</b> do débito; a "
  "<b>interrupção dos encargos da mora</b>; e a <b>sujeição compulsória ao plano</b>, se o valor for certo e conhecido pelo consumidor, "
  "devendo o pagamento a esse credor ocorrer <b>apenas depois</b> do pagamento aos credores presentes (art. 104-A, § 2º).")
callout("pal", ["O banco que não vai à audiência é <b>punido</b> de três formas: não pode cobrar enquanto isso (exigibilidade suspensa); para de "
                "correr juros e multa de atraso (encargos interrompidos); e entra no plano à força, mas <b>no fim da fila</b>, recebendo só "
                "depois dos credores que compareceram."])
callout("caso", ["<b>Questão do 46º Exame, em resumo.</b> Mário pediu a repactuação das dívidas; na audiência, todos os credores compareceram, "
                 "menos o Banco XYZ, que considerou o procedimento inútil. Resposta: a ausência <b>interrompe os encargos da mora</b> incidentes no "
                 "crédito do banco. Pegadinha: a alternativa que dizia que o banco se submete ao plano <b>\"nas mesmas condições\"</b> dos presentes "
                 "está errada: ele se submete, mas recebe <b>depois</b> deles. Também erradas: vencimento antecipado e liberdade para cobrar sozinho."])
callout("stf", ["<b>Competência.</b> E se um dos credores for a Caixa Econômica Federal? O STJ decidiu que a repactuação, por envolver o concurso "
                "de todos os credores, é julgada pela <b>Justiça Estadual</b>, ainda que haja ente federal entre eles (2ª Seção, CC 193.066, "
                "2023).",
                "<b>Sem acordo, sem multa.</b> O STJ também entendeu que não há base legal para aplicar ao credor que comparece, mas não faz "
                "acordo, as penalidades do § 2º: a consequência é seguir para o plano judicial compulsório."], title="O STJ JÁ DECIDIU")
conceito("O consumidor pede ao juiz a repactuação; na audiência, com <b>todos os credores</b>, propõe plano de até <b>5 anos</b>. Credor "
         "ausente sem justificativa: dívida suspensa, <b>encargos da mora interrompidos</b> e plano compulsório, recebendo <b>depois</b> dos "
         "presentes. Sem acordo, o juiz impõe o plano.")

# ---------------------------------------------------------------------
H1("O mínimo existencial", "c2-min", kicker="Capítulo II · Decretos 11.150/2022 e 11.567/2023; STF, ADPFs 1005, 1006 e 1097")
H2("R$ 600 e a decisão do STF de 2026", "c2-min-a", "media")
P("O CDC deixou para o regulamento fixar o valor do mínimo existencial. O Decreto 11.150/2022 fixou 25% do salário mínimo; o Decreto "
  "11.567/2023 trocou por um valor fixo de <b>R$ 600</b>. A regra é polêmica: R$ 600 por mês é pouco para viver com dignidade.")
callout("upd", ["<b>STF, ADPFs 1005, 1006 e 1097 (julgamento concluído em 23/04/2026).</b> O Supremo manteve o modelo dos decretos, mas:",
                "- por <b>unanimidade</b>, determinou que o Conselho Monetário Nacional <b>revise anualmente</b> o valor do mínimo existencial, "
                "com base em estudos técnicos;",
                "- por <b>maioria</b>, entendeu que as parcelas do <b>crédito consignado</b> não podem comprometer o mínimo existencial, derrubando a "
                "regra que as excluía do cálculo.",
                "A decisão é anterior ao edital do 48º Exame e pode ser cobrada."], title="ATUALIZAÇÃO 2026")
callout("low", ["O valor exato do mínimo existencial quase não cai na prova. O que cai é o <b>conceito</b> (renda que preserva a dignidade) e "
                "que ele deve ser <b>preservado</b> no plano de pagamento."])
conceito("Mínimo existencial é a renda que tem de sobrar para o consumidor viver. Hoje, o decreto fixa <b>R$ 600</b>; o STF mandou revisar o "
         "valor <b>todo ano</b> e incluir o <b>consignado</b> na conta (2026).")

flashcards("fc2", [
    ("Quem pode pedir repactuação por superendividamento?",
     "O consumidor <b>pessoa natural</b>, de <b>boa-fé</b> (art. 54-A)."),
    ("Empréstimos bancários entram na repactuação?",
     "<b>Sim</b>: operações de crédito são dívidas de consumo (art. 54-A, § 2º)."),
    ("Quais dívidas ficam fora da repactuação?",
     "Garantia real, financiamento <b>imobiliário</b>, crédito <b>rural</b>, fraude, má-fé e luxo."),
    ("Qual o prazo máximo do plano de pagamento?",
     "<b>5 anos</b> (art. 104-A)."),
    ("Credor faltou à audiência sem justificar. Consequências?",
     "Exigibilidade suspensa, <b>encargos da mora interrompidos</b>, plano compulsório, recebendo <b>depois</b> dos presentes."),
    ("Oferecer crédito \"sem consulta ao SPC\" é permitido?",
     "<b>Não</b>. É proibido (art. 54-C, II)."),
    ("O que o STF decidiu sobre o mínimo existencial em 2026?",
     "Revisão <b>anual</b> do valor pelo CMN e o <b>consignado</b> entra no cálculo."),
])
