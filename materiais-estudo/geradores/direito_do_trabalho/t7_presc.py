# -*- coding: utf-8 -*-
# CAPÍTULO VII — PRESCRIÇÃO E RESPONSABILIDADES
opener("VII", "Capítulo VII", "Prescrição e<br/>responsabilidade",
       ["Ter um direito não basta: é preciso cobrá-lo a tempo e de quem pode pagar. A prescrição diz até quando o empregado pode "
        "cobrar; a responsabilidade diz quem, além do empregador direto, entra na conta.",
        "Grupo econômico, sócio retirante, sucessão e terceirização são os personagens dessa segunda parte."],
       [("Prescrição bienal e quinquenal", "c7-presc"), ("Prescrição total, parcial e casos especiais", "c7-tot"),
        ("Grupo econômico e sucessão", "c7-grupo"), ("Sócio retirante", "c7-socio"),
        ("Terceirização e outras responsabilidades", "c7-terc"), ("Flashcards do capítulo", "fc7")],
       "chain", "Cap. VII · Prescrição e responsabilidade", "cap7")

# ---------------------------------------------------------------------
H1("Prescrição bienal e quinquenal", "c7-presc", kicker="Capítulo VII · Art. 7º, XXIX, da CF e art. 11 da CLT")
H2("Os dois prazos que correm juntos", "c7-presc-a", "alta")
P("<b>Prescrição</b> é a perda do direito de <b>cobrar</b> na Justiça por causa do tempo. No Direito do Trabalho há dois prazos, "
  "e o empregado precisa respeitar os dois ao mesmo tempo:")
B("<b>Bienal</b>: a ação deve ser ajuizada em até <b>2 anos</b> depois do <b>fim do contrato</b>. Passou disso, perde-se tudo.")
B("<b>Quinquenal</b>: ajuizada a tempo, a ação só alcança os direitos dos <b>últimos 5 anos</b>, contados da data do "
  "<b>ajuizamento</b> para trás, e não do fim do contrato (Súmula 308, I).")
callout("ana", [
    "Pense numa <b>caixa de correio</b> que guarda cartas por 5 anos.",
    "- <b>\"As cartas\"</b> são os direitos de cada mês do contrato.",
    "- <b>\"A caixa só guarda os últimos 5 anos\"</b>: carta mais antiga que isso já foi descartada (<b>quinquenal</b>).",
    "- <b>\"Depois que você se muda\"</b> (fim do contrato), tem <b>2 anos</b> para ir buscar as cartas (<b>bienal</b>). "
    "Enquanto demora, a caixa continua descartando as mais antigas: por isso, quanto antes ajuizar, mais cartas salva."])
ill("Os dois prazos em um caso", 132, presc_fn,
    caption="Contrato de mar/2019 a jan/2025. Ação em jun/2026: dentro dos 2 anos; alcança só de jun/2021 em diante.")
B("O prazo bienal conta da data de término do contrato com a <b>projeção do aviso prévio</b>, ainda que indenizado (OJ 83).")
B("A prescrição é <b>interrompida</b> pelo ajuizamento da reclamação, ainda que em juízo incompetente e ainda que extinta sem "
  "resolução do mérito, mas <b>só para os pedidos idênticos</b> (art. 11, § 3º; Súmula 268).")
B("<b>Não corre</b> prescrição contra o menor de 18 anos (art. 440).")
B("As ações <b>declaratórias</b> de anotação da CTPS para fins de prova junto à Previdência são <b>imprescritíveis</b> (art. 11, § 1º).")
callout("caso", [
    "<i>Caso fictício.</i> Felipe trabalhou de 2015 a 10/02/2024 e nunca recebeu horas extras. Ajuíza a ação em 05/02/2026.",
    "A ação é tempestiva: veio antes de 2 anos do fim do contrato. Mas Felipe só recebe as horas extras de <b>05/02/2021</b> em "
    "diante, os 5 anos anteriores ao ajuizamento. As de 2015 a 2020 estão prescritas."])

# ---------------------------------------------------------------------
callout("pal", ["São dois prazos que correm juntos. <b>Bienal</b>: o empregado tem <b>2 anos</b>, depois de sair, para entrar com a ação. <b>Quinquenal</b>: a ação alcança só os <b>últimos 5 anos</b>, contados para trás <b>da data do ajuizamento</b>. Exemplo: Ana saiu em janeiro de 2026 e processa em dezembro de 2027; cobra as horas extras de dezembro de 2022 em diante."])
H1("Prescrição total, parcial e casos especiais", "c7-tot", kicker="Capítulo VII · Hipóteses particulares")
H2("Ato único ou lesão que se renova", "c7-tot-a", "media")
P("Quando o empregador <b>altera ou descumpre</b> o que foi combinado, a pergunta é: a lesão aconteceu uma vez só, ou se repete "
  "todo mês? Daí sai o tipo de prescrição (art. 11, § 2º; Súmula 294).")
table([["Tipo", "Quando ocorre", "Efeito"],
       ["<b>Total</b>", "Alteração ou descumprimento do <b>pactuado</b> (contrato, regulamento): <b>ato único</b> do empregador",
        "O prazo de 5 anos conta da <b>alteração</b>. Passou, perde-se o direito inteiro, inclusive as parcelas futuras"],
       ["<b>Parcial</b>", "O direito à parcela também está assegurado por <b>lei</b>: a lesão se renova a cada mês",
        "Prescrevem só as parcelas anteriores aos 5 anos; o direito continua"]], [0.14, 0.43, 0.43])
callout("caso", [
    "<i>Caso fictício.</i> Em 2018, a empresa cortou uma gratificação prevista só no regulamento interno. Em 2026, a empregada cobra.",
    "É prescrição <b>total</b>: a gratificação vinha do regulamento (pactuado), e o corte foi um ato único em 2018. Passaram-se mais "
    "de 5 anos: tudo prescrito. Se o direito estivesse na <b>lei</b> (como o adicional noturno), a prescrição seria <b>parcial</b>."])
B("<b>Equiparação salarial</b> e <b>desvio de função</b>: prescrição <b>parcial</b>, só das diferenças anteriores aos 5 anos (Súmulas 6, IX, e 275, I).")
B("<b>Prescrição intercorrente</b>: ocorre no curso da <b>execução</b>, em <b>2 anos</b>, quando o exequente deixa de cumprir uma "
  "determinação do juiz; pode ser declarada de ofício (art. 11-A). É tema mais processual.")
B("<b>Decadência</b>: o inquérito para apurar falta grave do estável deve ser ajuizado em <b>30 dias</b> da suspensão do empregado (art. 853).")
callout("pal", ["<b>Prescrição total</b>: o direito nasce de um <b>ato único</b> do patrão, e o prazo corre dele. <b>Parcial</b>: a lesão <b>se renova</b> todo mês, e só as parcelas antigas prescrevem (Súmula 294 do TST). Exemplo: o corte de um adicional que estava na lei prescreve mês a mês; a alteração de um benefício criado só no contrato prescreve de uma vez."])
H2("A prescrição do FGTS", "c7-tot-b", "alta")
callout("stf", [
    "<b>ARE 709.212 (2014): o fim dos 30 anos.</b> Por décadas, a cobrança dos depósitos do FGTS não feitos prescrevia em 30 anos, "
    "como dizia a lei do FGTS e a antiga Súmula 362. Um banco questionou a regra.",
    "O STF decidiu que, por ser um direito do trabalhador do art. 7º, o FGTS segue a prescrição do art. 7º, XXIX: <b>5 anos</b>, "
    "respeitados os <b>2 anos</b> após o fim do contrato. Para não surpreender ninguém, modulou os efeitos a partir de <b>13/11/2014</b>."])
table([["Situação", "Prazo (Súmula 362 do TST)"],
       ["Ciência da lesão a partir de 13/11/2014", "<b>5 anos</b>, observados os 2 anos após o fim do contrato"],
       ["Prazo já em curso em 13/11/2014", "O que acabar <b>primeiro</b>: 30 anos do termo inicial ou 5 anos a partir de 13/11/2014"]],
      [0.42, 0.58])
B("O FGTS sobre parcelas que o empregado <b>nunca recebeu</b> segue a prescrição da parcela principal: prescrita a hora extra, "
  "prescreve o FGTS sobre ela (Súmula 206).")

# ---------------------------------------------------------------------
callout("pal", ["Para cobrar <b>depósitos de FGTS não feitos</b>, vale a regra geral: <b>2 anos</b> após o fim do contrato e os <b>últimos 5 anos</b> (STF, ARE 709.212, com regra de transição; Súmula 362 do TST). Antes era 30 anos. Exemplo: o empregado que descobre, ao sair, 8 anos sem depósito só cobra os últimos 5 (respeitada a transição)."])
H1("Grupo econômico e sucessão", "c7-grupo", kicker="Capítulo VII · Art. 2º, §§ 2º e 3º, e art. 448-A")
H2("Grupo econômico", "c7-grupo-a", "alta")
P("Quando várias empresas formam um <b>grupo econômico</b>, todas respondem <b>solidariamente</b> pelas dívidas trabalhistas de "
  "qualquer uma delas (art. 2º, § 2º). O empregado pode cobrar a dívida inteira de qualquer empresa do grupo.")
B("O grupo pode ser <b>por subordinação</b> (uma empresa controla as outras) ou <b>por coordenação</b> (as empresas mantêm a "
  "autonomia, mas atuam juntas) (art. 2º, § 2º).")
B("A <b>mera identidade de sócios</b> não basta. É preciso demonstrar o <b>interesse integrado</b>, a <b>efetiva comunhão de "
  "interesses</b> e a <b>atuação conjunta</b> das empresas (art. 2º, § 3º).")
B("Trabalhar para várias empresas do grupo na mesma jornada <b>não</b> gera vários contratos, salvo ajuste em contrário (Súmula 129).")
callout("stf", [
    "<b>RE 1.387.795, Tema 1.232 (2025): a empresa do grupo que não foi ré.</b> Era comum o trabalhador processar só uma empresa e, "
    "na execução, quando ela não tinha bens, pedir a penhora dos bens de outra empresa do mesmo grupo, que nunca tinha participado "
    "do processo nem pôde se defender.",
    "O STF decidiu que, em regra, a execução <b>não pode</b> ser dirigida contra empresa do grupo que <b>não participou da fase de "
    "conhecimento</b>. As exceções são a <b>sucessão empresarial</b> e o <b>abuso da personalidade jurídica</b>, apurados em incidente "
    "próprio. Lição prática: o advogado deve incluir no processo, desde a petição inicial, todas as empresas do grupo."])
callout("pal", ["<b>Grupo econômico</b> são empresas ligadas, sob comando comum ou com interesse integrado e atuação conjunta. Elas respondem <b>solidariamente</b>: o empregado cobra de qualquer uma. Ter <b>os mesmos sócios</b>, sozinho, não basta (art. 2º, § 3º). Exemplo: a padaria e o mercado do mesmo grupo, com caixa e gerência comuns."])
H2("Sucessão de empregadores", "c7-grupo-b", "media")
P("A venda da empresa, a mudança dos donos ou da forma societária <b>não afeta</b> os contratos de trabalho nem os direitos "
  "adquiridos dos empregados (arts. 10 e 448). Quem compra a empresa compra também as dívidas trabalhistas.")
B("A <b>sucessora</b> responde pelas obrigações trabalhistas, inclusive as do tempo do antigo dono (art. 448-A).")
B("A <b>sucedida</b> só responde <b>solidariamente</b> se ficar comprovada <b>fraude</b> na transferência (art. 448-A, parágrafo único).")
B("Quem arremata uma unidade produtiva isolada em <b>recuperação judicial</b> ou falência <b>não</b> é sucessor nas dívidas trabalhistas "
  "(Lei 11.101/2005, arts. 60 e 141).")

# ---------------------------------------------------------------------
callout("pal", ["<b>Sucessão</b> é a troca do dono do negócio. Para o empregado, nada muda: o <b>novo dono</b> (sucessor) responde por todas as dívidas trabalhistas, inclusive as antigas. O antigo (sucedido) só responde junto se houver <b>fraude</b> (art. 448-A). Exemplo: o restaurante foi vendido; o garçom cobra do novo proprietário as horas extras do ano anterior."])
H1("Sócio retirante", "c7-socio", kicker="Capítulo VII · Art. 10-A")
H2("Por quanto tempo o ex-sócio responde", "c7-socio-a", "alta")
P("O sócio que deixa a sociedade continua respondendo pelas dívidas trabalhistas do <b>tempo em que era sócio</b>, mas com dois "
  "limites: a responsabilidade é <b>subsidiária</b> e só alcança as ações ajuizadas em até <b>2 anos</b> depois de averbada a "
  "alteração do contrato social (art. 10-A).")
ill("A ordem de cobrança", 120, chain_fn)
B("A ordem é obrigatória: primeiro a <b>empresa devedora</b>, depois os <b>sócios atuais</b> e, por último, os <b>sócios retirantes</b>.")
B("Se a alteração societária foi feita com <b>fraude</b>, o retirante responde <b>solidariamente</b> com os demais (art. 10-A, parágrafo único).")
callout("caso", [
    "<i>Caso fictício.</i> Marta saiu da sociedade de uma padaria, com averbação na Junta Comercial em março de 2023. Um ex-empregado, "
    "que trabalhou lá de 2020 a 2022, ajuíza ação em abril de 2025.",
    "Marta <b>não responde</b>: a ação veio mais de 2 anos depois da averbação da sua saída. Se a ação tivesse sido ajuizada em "
    "janeiro de 2025, ela responderia, mas só depois da padaria e dos sócios atuais. E, se a saída tivesse sido fraudulenta, "
    "responderia junto com todos, sem ordem."])
callout("mem", ["Retirante: <b>subsidiário, 2 anos, último da fila</b>. Com fraude: <b>solidário</b>."])

# ---------------------------------------------------------------------
callout("pal", ["O <b>sócio retirante</b> (o que saiu da sociedade) responde pelas dívidas do tempo em que era sócio, mas só em ações propostas até <b>2 anos</b> depois de registrada a saída, e por último: primeiro a empresa, depois os sócios atuais. Se saiu para fraudar, responde <b>junto</b> com a empresa. Exemplo: sócio que saiu em 2023 não responde por ação ajuizada em 2026."])
H1("Terceirização e outras responsabilidades", "c7-terc", kicker="Capítulo VII · Quem mais paga a conta")
H2("A tomadora de serviços", "c7-terc-a", "alta")
P("Na terceirização lícita, a empresa contratante responde <b>subsidiariamente</b> pelas obrigações trabalhistas do período em "
  "que se beneficiou do trabalho (Lei 6.019, art. 5º-A, § 5º; Súmula 331, IV). Ou seja: paga se a prestadora não pagar. "
  "A responsabilidade alcança <b>todas</b> as verbas da condenação daquele período (Súmula 331, VI).")
H2("A Administração Pública como tomadora", "c7-terc-b", "alta")
callout("stf", [
    "<b>RE 760.931, Tema 246 (2017), e RE 1.298.647, Tema 1.118 (2025).</b> A Lei de Licitações dizia que a inadimplência da "
    "contratada não transfere ao Poder Público a responsabilidade pelos encargos trabalhistas. A Justiça do Trabalho, porém, "
    "condenava os entes públicos quase automaticamente, presumindo que tinham falhado em fiscalizar.",
    "O STF decidiu, primeiro, que a responsabilidade <b>não é automática</b>: depende de <b>culpa</b> na fiscalização do contrato "
    "(Tema 246). Depois, em 2025, definiu que o <b>ônus de provar</b> essa falha é do <b>trabalhador</b> (Tema 1.118). Não basta "
    "inverter o ônus da prova: sem prova da omissão do ente público, não há condenação."])
callout("cor", [
    "<b>Quem prova a falha na fiscalização?</b>",
    "- <b>Antes (posição que prevalecia no TST)</b>: o ente público, por ter os documentos do contrato e pelo princípio da aptidão para a prova.",
    "- <b>Hoje (STF, Tema 1.118, vinculante)</b>: o <b>trabalhador</b> deve provar a conduta negligente do ente público e o nexo com o dano.",
    "Na prova, a resposta é a do STF."])
callout("pal", ["Quando a tomadora é o <b>poder público</b>, a responsabilidade <b>não é automática</b>: é preciso provar que ele <b>falhou na fiscalização</b> da terceirizada, e esse ônus é do <b>trabalhador</b> (STF, Temas 246 e 1.118). Exemplo: a faxineira terceirizada da Prefeitura só cobra da Prefeitura se mostrar que ela sabia dos salários atrasados e nada fez."])
H2("Outros casos de responsabilidade", "c7-terc-c", "media")
table([["Situação", "Responsabilidade", "Base"],
       ["Empresas do mesmo grupo econômico", "<b>Solidária</b>", "Art. 2º, § 2º"],
       ["Tomadora na terceirização", "<b>Subsidiária</b>", "Lei 6.019, art. 5º-A, § 5º"],
       ["Tomadora no trabalho temporário", "<b>Subsidiária</b>; <b>solidária</b> na falência da ETT", "Lei 6.019, arts. 10, § 7º, e 16"],
       ["Sócio retirante", "<b>Subsidiária</b>; solidária se houver fraude", "Art. 10-A"],
       ["Sucedida na sucessão", "Só <b>solidária</b> se houver fraude", "Art. 448-A"],
       ["Empreiteiro principal, pelas dívidas do subempreiteiro", "Responde perante os empregados do subempreiteiro", "Art. 455"],
       ["Dono da obra (empreitada)", "<b>Não responde</b>, salvo se for construtora ou incorporadora", "OJ 191 da SDI-1"],
       ["Consórcio de empregadores rurais", "<b>Solidária</b> entre os produtores consorciados", "Jurisprudência; Lei 8.212, art. 25-A, § 3º"]],
      [0.4, 0.38, 0.22])
callout("fgv", ["Pegadinha clássica: \"pessoa física contrata empreiteiro para reformar sua casa; o empreiteiro não paga o pedreiro\". "
                "O dono da obra <b>não responde</b> (OJ 191). Só responderia se fosse empresa construtora ou incorporadora."])

flashcards("fc7", [
    ("Quais os dois prazos de prescrição trabalhista?",
     "<b>2 anos</b> após o fim do contrato para ajuizar e <b>5 anos</b> para trás, contados do <b>ajuizamento</b> (art. 7º, XXIX; Súmula 308, I)."),
    ("Ação arquivada interrompe a prescrição?",
     "<b>Sim</b>, mas só para os <b>pedidos idênticos</b> (art. 11, § 3º; Súmula 268)."),
    ("Corre prescrição contra o empregado menor de 18 anos?",
     "<b>Não</b> (art. 440)."),
    ("Qual o prazo de prescrição do FGTS não depositado?",
     "<b>5 anos</b>, respeitados 2 após o contrato (ARE 709.212; Súmula 362), com modulação para prazos em curso em 13/11/2014."),
    ("Sócios em comum bastam para caracterizar grupo econômico?",
     "<b>Não.</b> É preciso interesse integrado, comunhão de interesses e atuação conjunta (art. 2º, § 3º)."),
    ("Por quanto tempo responde o sócio retirante?",
     "Por ações ajuizadas até <b>2 anos</b> após a averbação da saída, de forma <b>subsidiária</b> e por último (art. 10-A)."),
    ("A Administração Pública responde automaticamente na terceirização?",
     "<b>Não.</b> Só com <b>culpa</b> provada na fiscalização, e o ônus é do <b>trabalhador</b> (Temas 246 e 1.118 do STF)."),
    ("O dono da obra responde pelas dívidas do empreiteiro?",
     "<b>Não</b>, salvo se for construtora ou incorporadora (OJ 191)."),
])
