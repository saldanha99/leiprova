# -*- coding: utf-8 -*-
# CAPÍTULO VII — DEFESA DO CONSUMIDOR EM JUÍZO
opener("VII", "Capítulo VII", "Defesa do consumidor<br/>em juízo",
       ["O consumidor pode ir à Justiça sozinho, numa <b>ação individual</b>, ou ser defendido junto com milhares de outros, numa "
        "<b>ação coletiva</b> proposta pelo MP, pela Defensoria, pelo Procon ou por uma associação. O CDC traz regras próprias para as "
        "duas: foro do domicílio do consumidor, inversão do ônus da prova, proibição de denunciar a lide e uma coisa julgada que só "
        "beneficia.",
        "Na prova recente caiu 1 vez de forma direta (44º, ação civil pública da associação), mas as regras processuais aparecem como "
        "alternativas em várias questões."],
       [("O consumidor no processo individual", "c7-ind"), ("Difusos, coletivos e individuais homogêneos", "c7-dir"),
        ("Quem pode propor a ação coletiva", "c7-leg"), ("Competência, coisa julgada e execução", "c7-cj"),
        ("Flashcards do capítulo", "fc7")],
       "gavel2", "Cap. VII · Defesa em juízo", "cap7")

# ---------------------------------------------------------------------
H1("O consumidor no processo individual", "c7-ind", kicker="Capítulo VII · CDC, arts. 6º, VIII, 84, 88 e 101")
H2("Foro do domicílio e inversão do ônus da prova", "c7-ind-a", "media")
B("A ação de responsabilidade civil do fornecedor pode ser proposta no <b>domicílio do autor</b> (art. 101, I). É uma opção do consumidor, que "
  "pode preferir o domicílio do réu.")
B("É direito básico a <b>facilitação da defesa</b>, inclusive com a <b>inversão do ônus da prova</b>, a critério do juiz, quando for "
  "<b>verossímil</b> a alegação ou quando o consumidor for <b>hipossuficiente</b> (art. 6º, VIII).")
B("Na obrigação de fazer ou não fazer, o juiz concede a <b>tutela específica</b> ou o resultado prático equivalente; a conversão em perdas e "
  "danos só ocorre se o consumidor optar por ela ou se a tutela específica for impossível (art. 84, § 1º). O juiz pode impor <b>multa diária</b> "
  "(astreintes), mesmo sem pedido (§ 4º).")
B("É <b>vedada a denunciação da lide</b> (art. 88): quem indenizar o consumidor cobra depois, em ação de regresso, dos demais responsáveis.")
B("O réu que tiver seguro de responsabilidade pode <b>chamar ao processo</b> a seguradora; se o fornecedor falir, o consumidor pode acionar "
  "diretamente a seguradora (art. 101, II).")
table([["Inversão", "Quando", "Exemplo"],
       ["<b>Ope judicis</b> (pelo juiz)", "O juiz decide, no caso concreto, se há verossimilhança ou hipossuficiência (art. 6º, VIII)", "Cliente diz que não fez a ligação cobrada"],
       ["<b>Ope legis</b> (pela lei)", "A própria lei já põe o ônus no fornecedor, sem decisão do juiz: excludentes do acidente (arts. 12, § 3º, e 14, § 3º) e veracidade da publicidade (art. 38)", "A fábrica é quem prova a culpa exclusiva da vítima"]],
      [0.22, 0.5, 0.28])
callout("pal", ["<b>Ônus da prova</b> é o encargo de provar. Em regra, quem alega prova. <b>Inverter</b> é passar esse encargo ao fornecedor, que "
                "tem os registros, os laudos e os técnicos. <b>Hipossuficiente</b> é quem não tem meios de produzir a prova. <b>Denunciar a lide</b> "
                "é trazer um terceiro ao processo para que ele pague no lugar do réu: o CDC proíbe, porque isso atrasaria a indenização do "
                "consumidor."])
callout("caso", ["O advogado de Bruna propõe a ação de indenização pela explosão no <b>Juizado Especial Cível</b> da cidade onde ela mora (art. 101, "
                 "I), pedindo a <b>inversão do ônus da prova</b>. A fabricante tenta denunciar a lide à empresa que fornece o compressor. O juiz "
                 "indefere: a denunciação é <b>vedada</b> (art. 88). Se pagar, a fabricante cobra da fornecedora depois, em ação própria."],
        title="CASO-GUIA · BRUNA × LOJA MAX")
conceito("Ação individual: foro do <b>domicílio do consumidor</b>; inversão do ônus pelo juiz (verossimilhança ou hipossuficiência); tutela "
         "<b>específica</b> com multa diária; <b>sem denunciação da lide</b>, com regresso depois.")

# ---------------------------------------------------------------------
H1("Difusos, coletivos e individuais homogêneos", "c7-dir", kicker="Capítulo VII · CDC, art. 81, parágrafo único")
H2("Três tipos de direito coletivo", "c7-dir-a", "media")
table([["Direito", "Titulares", "Objeto", "Origem", "Exemplo"],
       ["<b>Difuso</b>", "<b>Indeterminados</b>", "Indivisível", "Circunstância de <b>fato</b>", "Publicidade enganosa na TV"],
       ["<b>Coletivo</b> (estrito)", "Grupo, categoria ou classe <b>determinável</b>", "Indivisível", "<b>Relação jurídica base</b> (lei ou contrato)", "Cláusula abusiva no contrato de todos os alunos da escola"],
       ["<b>Individual homogêneo</b>", "<b>Determináveis</b>", "<b>Divisível</b>", "<b>Origem comum</b>", "Indenização a cada comprador do carro com freio defeituoso"]],
      [0.18, 0.2, 0.14, 0.22, 0.26])
callout("pal", ["<b>Indivisível</b>: não dá para repartir; ou todos ganham, ou ninguém ganha (tirar o anúncio do ar beneficia todos de uma vez). "
                "<b>Divisível</b>: cada um recebe a sua parte (a indenização de cada comprador tem um valor). Por isso se diz que os individuais "
                "homogêneos são \"acidentalmente coletivos\": são direitos individuais, defendidos juntos por economia."])
callout("caso", ["<b>Questão do 44º Exame, em resumo.</b> A VittaBem lançou sucos \"sem conservantes\", amplamente anunciados; laudos mostraram "
                 "substâncias artificiais acima do permitido. Uma associação ajuizou ação civil pública pedindo a retirada dos produtos e "
                 "indenização por <b>dano moral coletivo</b>. A empresa alegou que não havia dano individual comprovado. Resposta: a "
                 "<b>coletividade</b>, ainda que indeterminável, <b>equipara-se a consumidor</b> e pode ser tutelada por ação civil pública. "
                 "Erradas: as que exigiam consumidor individual, identificado e que tivesse comprado o produto."])
conceito("<b>Difuso</b>: indeterminados, indivisível, ligados por fato. <b>Coletivo</b>: grupo determinável, indivisível, relação jurídica base. "
         "<b>Individual homogêneo</b>: determináveis, divisível, origem comum.")

# ---------------------------------------------------------------------
H1("Quem pode propor a ação coletiva", "c7-leg", kicker="Capítulo VII · CDC, art. 82; Lei 7.347/1985, art. 5º")
H2("MP, Defensoria, entes públicos, Procon e associações", "c7-leg-a", "media")
B("<b>Ministério Público</b>: defende difusos, coletivos e individuais homogêneos dos consumidores, ainda que decorrentes de serviço público "
  "(Súmula 601 do STJ).")
B("<b>União, Estados, Municípios e Distrito Federal</b>, sem exigência de pertinência temática (o Município pode questionar tarifas bancárias).")
B("<b>Órgãos da administração</b>, ainda que sem personalidade jurídica, destinados à defesa do consumidor: o <b>Procon</b>.")
B("<b>Associações</b> constituídas há pelo menos <b>1 ano</b>, com a defesa do consumidor entre seus fins, <b>dispensada a autorização "
  "assemblear</b>. O juiz pode dispensar o ano de constituição se houver manifesto interesse social (art. 82, § 1º).")
B("<b>Defensoria Pública</b> (Lei 7.347/1985, art. 5º, II).")
callout("pal", ["A legitimação é <b>extraordinária</b> (o autor defende direito alheio, em nome próprio), <b>concorrente</b> (todos podem) e "
                "<b>disjuntiva</b> (cada um pode agir sozinho, sem pedir licença aos outros). Se a associação autora desistir ou for extinta, o "
                "MP ou outro legitimado pode assumir a ação."])
B("Nas ações coletivas, <b>não há adiantamento</b> de custas, honorários periciais e despesas, nem condenação da associação autora em "
  "honorários, salvo comprovada <b>má-fé</b>, caso em que ela e os diretores pagam o <b>décuplo</b> das custas (art. 87).")
conceito("Ação coletiva: MP (Súmula 601), Defensoria, entes públicos, Procon e associações com <b>1 ano</b> e pertinência temática, sem "
         "autorização da assembleia. Sem adiantamento de custas; associação só paga se agir com má-fé.")

# ---------------------------------------------------------------------
H1("Competência, coisa julgada e execução", "c7-cj", kicker="Capítulo VII · CDC, arts. 93, 95, 100, 103 e 104; STF, Tema 1075")
H2("Onde propor a ação coletiva", "c7-cj-a", "baixa")
B("Ressalvada a competência da Justiça Federal, é competente o foro do <b>lugar do dano</b>, quando de âmbito local, e o foro da <b>Capital do "
  "Estado ou do Distrito Federal</b>, para danos de âmbito <b>regional ou nacional</b> (art. 93). A competência é <b>absoluta</b>.")
callout("stf", ["<b>STF, Tema 1075 (RE 1.101.937, 2021).</b> O art. 16 da Lei da Ação Civil Pública limitava os efeitos da sentença ao território "
                "do juiz que a proferiu. O STF declarou a regra <b>inconstitucional</b>: a sentença coletiva vale para todo o dano; nas ações "
                "nacionais ou regionais, segue-se o art. 93, II, do CDC; e, havendo várias ações, fica <b>prevento</b> o juízo que conheceu da "
                "primeira."], title="O STF JÁ DECIDIU")
H2("A coisa julgada só beneficia", "c7-cj-b", "media")
table([["Direito", "Procedência", "Improcedência por falta de provas", "Improcedência por outro motivo"],
       ["<b>Difuso</b>", "<b>Erga omnes</b>", "Sem coisa julgada coletiva: nova ação com nova prova", "Erga omnes, mas não prejudica as ações individuais"],
       ["<b>Coletivo</b>", "<b>Ultra partes</b>, limitada ao grupo", "Sem coisa julgada coletiva: nova ação com nova prova", "Ultra partes, mas não prejudica as ações individuais"],
       ["<b>Individual homogêneo</b>", "<b>Erga omnes</b>: beneficia todas as vítimas", "Não atinge quem não interveio", "Não atinge quem não interveio como litisconsorte"]],
      [0.2, 0.22, 0.29, 0.29])
B("As ações coletivas <b>não induzem litispendência</b> para as individuais; mas o autor individual só se beneficia da coisa julgada coletiva se "
  "pedir a <b>suspensão</b> da sua ação em <b>30 dias</b>, contados da ciência da ação coletiva (art. 104).")
callout("pal", ["<b>Erga omnes</b>: vale para todos. <b>Ultra partes</b>: vale além das partes, mas só para o grupo. A ideia central é que a ação "
                "coletiva <b>só pode ajudar</b> o consumidor: se ela perder, quem não participou continua livre para processar sozinho."])
H2("Sentença genérica e liquidação", "c7-cj-c", "baixa")
B("Na ação de individuais homogêneos, a condenação é <b>genérica</b>: fixa a responsabilidade do réu (art. 95). Cada vítima depois <b>liquida</b> e "
  "<b>executa</b> o seu dano.")
B("Passado <b>1 ano</b> sem habilitação de interessados em número compatível com a gravidade do dano, os legitimados promovem a liquidação e a "
  "execução, e o valor vai ao <b>Fundo</b> de defesa de direitos difusos (art. 100): é a <b>fluid recovery</b>.")
B("O cumprimento de sentença coletivo proposto pelo legitimado <b>interrompe</b> a prescrição para a execução individual (STJ, Tema 1253, 2024).")
callout("caso", ["Centenas de consumidores relatam explosões no mesmo modelo de geladeira. O Procon propõe ação civil pública para a reparação "
                 "dos danos individuais (<b>individuais homogêneos</b>). Bruna, que já tem a ação dela no Juizado, é intimada da ação coletiva. "
                 "Se quiser aproveitar uma eventual vitória coletiva, deve pedir a <b>suspensão</b> da sua ação em 30 dias. Se não pedir, segue "
                 "sozinha e fica fora dos efeitos da sentença coletiva."], title="CASO-GUIA · BRUNA × LOJA MAX")
conceito("Ação coletiva: foro do <b>local do dano</b> ou da <b>Capital</b> (dano regional ou nacional); a sentença vale para todo o dano (Tema "
         "1075). Coisa julgada <b>só beneficia</b>; o autor individual pede <b>suspensão em 30 dias</b> para aproveitá-la. Condenação genérica, "
         "liquidação individual e, sem habilitados em 1 ano, fluid recovery.")

flashcards("fc7", [
    ("Onde o consumidor pode propor a ação de responsabilidade?",
     "No <b>próprio domicílio</b> (art. 101, I)."),
    ("Quando o juiz inverte o ônus da prova?",
     "Alegação <b>verossímil</b> ou consumidor <b>hipossuficiente</b> (art. 6º, VIII)."),
    ("Cabe denunciação da lide na ação de consumo?",
     "<b>Não</b> (art. 88); cabe regresso em ação autônoma."),
    ("Difuso, coletivo ou individual homogêneo: qual é divisível?",
     "O <b>individual homogêneo</b>."),
    ("Requisitos da associação para a ação coletiva?",
     "<b>1 ano</b> de constituição e pertinência temática; dispensada autorização assemblear."),
    ("Ação coletiva induz litispendência com a individual?",
     "<b>Não</b>; para se beneficiar, o autor pede <b>suspensão em 30 dias</b> (art. 104)."),
    ("A sentença da ACP fica limitada ao território do juiz?",
     "<b>Não</b>: o art. 16 da LACP é inconstitucional (STF, Tema 1075)."),
])
