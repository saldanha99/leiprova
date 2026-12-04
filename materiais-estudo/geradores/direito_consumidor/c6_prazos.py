# -*- coding: utf-8 -*-
# CAPÍTULO VI — DECADÊNCIA E PRESCRIÇÃO
opener("VI", "Capítulo VI", "Decadência<br/>e prescrição",
       ["Todo direito tem prazo. No CDC, a regra é simples: para reclamar do <b>vício</b>, prazo de <b>decadência</b> de 30 ou 90 dias; para "
        "pedir indenização pelo <b>acidente de consumo</b>, prazo de <b>prescrição</b> de 5 anos. Fora disso, valem os prazos do Código Civil "
        "e de leis especiais.",
        "A FGV cobrou a contagem e a obstação da decadência (41º, o fogão) e o transporte aéreo internacional (39º, a mala extraviada)."],
       [("Decadência: reclamar do vício", "c6-dec"), ("Prescrição: indenizar o acidente", "c6-pre"),
        ("Outros prazos que a prova usa", "c6-out"), ("Flashcards do capítulo", "fc6")],
       "hourglass", "Cap. VI · Decadência e prescrição", "cap6")

# ---------------------------------------------------------------------
H1("Decadência: reclamar do vício", "c6-dec", kicker="Capítulo VI · CDC, art. 26")
H2("30 ou 90 dias, e quando começam", "c6-dec-a", "alta")
P("O direito de reclamar pelos vícios aparentes ou de fácil constatação <b>caduca</b> em <b>30 dias</b>, no fornecimento de serviço e de "
  "produtos <b>não duráveis</b>, e em <b>90 dias</b>, no de serviço e de produtos <b>duráveis</b> (art. 26).")
table([["Tipo de vício", "Não durável", "Durável", "Começa a contar"],
       ["<b>Aparente</b> ou de fácil constatação", "30 dias", "90 dias", "Da <b>entrega</b> do produto ou do <b>término</b> do serviço (§ 1º)"],
       ["<b>Oculto</b>", "30 dias", "90 dias", "Do momento em que <b>ficar evidenciado</b> o vício (§ 3º)"]],
      [0.28, 0.15, 0.15, 0.42])
ill("A linha do tempo da decadência", 112, prazos_fn,
    caption="O tamanho do prazo depende de o bem ser durável; o começo depende de o vício ser aparente ou oculto.")
callout("pal", ["<b>Caducar</b> é perder o direito pelo tempo: \"caduca em\" = prazo de <b>decadência</b>. <b>Durável</b> é o que não acaba com o "
                "uso (geladeira, carro, celular); <b>não durável</b> é o que se consome (comida, remédio, sementes). <b>Vício oculto</b> é o que já "
                "existia na compra, mas só aparece depois: o celular que, no 5º mês, começa a desligar sozinho."])
callout("stf", ["<b>Quanto tempo depois o vício oculto pode aparecer?</b> O CDC adotou o critério da <b>vida útil</b> do bem, e não o da garantia: o "
                "fornecedor pode responder pelo vício oculto mesmo depois de vencida a garantia contratual, enquanto durar a vida útil "
                "esperada do produto (REsp 984.106, 2012)."], title="O STJ JÁ DECIDIU")
H2("O que obsta a decadência", "c6-dec-b", "alta")
P("Obstam a decadência (art. 26, § 2º):")
N(["a <b>reclamação comprovadamente formulada</b> pelo consumidor perante o <b>fornecedor</b>, até a resposta negativa correspondente, que "
   "deve ser transmitida de forma inequívoca;",
   "a instauração de <b>inquérito civil</b>, até seu encerramento."])
B("A reclamação ao fornecedor pode ser <b>documental ou verbal</b>, desde que comprovada (REsp 1.442.597, 2017): telefone com protocolo, "
  "e-mail, mensagem.")
B("A simples reclamação ao <b>Procon</b>, sem pretensão dirigida ao fornecedor, <b>não</b> obsta a decadência (STJ).")
callout("pal", ["<b>Obstar</b> é \"travar o relógio\": enquanto o fornecedor não responde, o prazo fica parado. Quando chega a resposta negativa, "
                "o relógio volta a andar."])
callout("caso", ["<b>Questão do 41º Exame, em resumo.</b> Nísia recebeu o fogão em 12/09; no primeiro uso, em 20/09, o forno superaqueceu. Em "
                 "22/09 ela reclamou ao SAC do fabricante, por telefone e e-mail, com protocolo; a resposta negativa veio em 30/09. Em 13/10, "
                 "reclamou ao Procon. Resposta: o prazo é de <b>90 dias</b> (fogão é durável), <b>obstado pela reclamação ao fabricante</b> até a "
                 "resposta negativa. Erradas: \"30 dias\" e as que davam efeito à reclamação no Procon."])
callout("caso", ["A geladeira de Bruna (durável) começou a falhar no 2º mês: vício <b>oculto</b>. Os 90 dias contam do dia em que o vício "
                 "apareceu. Bruna liga para o SAC da fabricante e anota o protocolo: o prazo fica <b>obstado</b> até a resposta negativa. Se ela "
                 "só reclamasse no Procon, o prazo continuaria correndo."], title="CASO-GUIA · BRUNA × LOJA MAX")
callout("mem", ["\"<b>Trinta</b> para o que <b>termina</b>, <b>noventa</b> para o que <b>dura</b>.\" Aparente conta da entrega; oculto, de quando aparece. "
                "Reclamação ao <b>fornecedor</b> trava; ao Procon, não."])
conceito("Vício: decadência de <b>30 dias</b> (não durável) ou <b>90 dias</b> (durável), contados da entrega (aparente) ou de quando o vício "
         "aparece (oculto). Obstam: reclamação <b>ao fornecedor</b> até a resposta negativa e o inquérito civil.")

# ---------------------------------------------------------------------
H1("Prescrição: indenizar o acidente", "c6-pre", kicker="Capítulo VI · CDC, art. 27")
H2("Cinco anos do conhecimento do dano e de sua autoria", "c6-pre-a", "alta")
P("Prescreve em <b>5 anos</b> a pretensão à reparação pelos danos causados por <b>fato do produto ou do serviço</b>, iniciando-se a contagem do "
  "prazo a partir do <b>conhecimento do dano e de sua autoria</b> (art. 27).")
callout("pal", ["<b>Prescrição</b> é a perda do direito de <b>exigir</b> em juízo uma prestação (aqui, a indenização). O prazo só começa quando a "
                "vítima sabe <b>o que</b> sofreu e <b>quem</b> causou. Exemplo: o paciente descobre, 3 anos depois da cirurgia, que a dor vinha de "
                "uma gaze esquecida; os 5 anos contam a partir dessa descoberta."])
callout("corr", ["<b>Indenização por vício: qual prazo?</b> O art. 26 cuida das alternativas do art. 18 (troca, dinheiro de volta, abatimento). "
                 "Para pedir <b>perdas e danos</b> pela má execução do contrato, o STJ aplica o prazo geral de <b>10 anos</b> do Código Civil "
                 "(art. 205), como no caso da metragem do imóvel menor que a anunciada: <b>90 dias</b> para pedir o abatimento e <b>10 anos</b> "
                 "para a indenização (REsp 1.819.058, 2019)."])
conceito("Acidente de consumo: prescrição de <b>5 anos</b>, contados do <b>conhecimento do dano e da autoria</b> (art. 27). Não confunda com "
         "a decadência de 30/90 dias do vício.")

# ---------------------------------------------------------------------
H1("Outros prazos que a prova usa", "c6-out", kicker="Capítulo VI · Súmulas, temas e leis especiais")
H2("Quando o prazo não vem do CDC", "c6-out-a", "media")
table([["Situação", "Prazo", "Base"],
       ["Repetição do indébito em <b>relação contratual</b> (telefonia, TV por assinatura)", "<b>10 anos</b>", "CC, art. 205; EAREsp 750.497 (Corte Especial)"],
       ["Repetição de tarifa de <b>água e esgoto</b>", "<b>10 anos</b> (prazo do CC)", "Súmula 412 do STJ"],
       ["Reembolso de despesa coberta pelo <b>plano de saúde</b>", "<b>10 anos</b>", "REsp 1.756.283 (2ª Seção)"],
       ["Devolução de valores por cláusula de <b>reajuste</b> nula de plano de saúde", "<b>3 anos</b>", "Tema 610 do STJ"],
       ["Restituição de <b>comissão de corretagem</b> e SATI por abusividade", "<b>3 anos</b>", "Tema 938 do STJ"],
       ["Dano moral por <b>negativação</b> indevida", "<b>3 anos</b>", "CC, art. 206, § 3º, V"],
       ["<b>Prestação de contas</b> sobre tarifas bancárias", "Não há decadência do art. 26", "Súmula 477 do STJ"],
       ["Segurado contra a seguradora (indenização)", "<b>1 ano</b> da ciência da recusa expressa e motivada", "Lei 15.040/2024, art. 126, II"],
       ["Ação civil pública de consumo", "<b>5 anos</b> (analogia com a ação popular), com divergência", "STJ, vários julgados"]],
      [0.47, 0.22, 0.31])
callout("upd", ["<b>Lei 15.040/2024 (Marco Legal dos Seguros)</b>, em vigor desde dezembro de 2025, revogou o art. 206, § 1º, II, do Código Civil. "
                "Hoje a pretensão do segurado contra a seguradora prescreve em <b>1 ano</b>, contado da ciência da <b>recusa expressa e "
                "motivada</b> (art. 126, II); a de beneficiários e terceiros prejudicados, em <b>3 anos</b> (art. 126, III). A lei é anterior ao "
                "edital e vale para a prova. A Súmula 101 do STJ (seguro em grupo, 1 ano) fica como referência histórica."],
        title="ATUALIZAÇÃO · LEI 15.040/2024")
H2("Transporte aéreo internacional", "c6-out-b", "alta")
P("Nos voos <b>internacionais</b>, as normas e os tratados que limitam a responsabilidade das transportadoras aéreas, especialmente as "
  "Convenções de <b>Varsóvia e Montreal</b>, têm prevalência em relação ao CDC (CF, art. 178; STF, Tema 210). A regra vale para o <b>dano "
  "material</b>, inclusive o limite da indenização e o prazo de prescrição de 2 anos da convenção.")
B("Para o <b>dano moral</b>, as convenções <b>não</b> se aplicam: vale o CDC (STF, RE 1.394.401, 2022; ajuste da tese no ARE 766.618, 2023).")
B("Nos voos <b>domésticos</b>, aplica-se o CDC.")
callout("caso", ["<b>Questão do 39º Exame, em resumo.</b> Luan e Vanessa tiveram uma mala extraviada num voo do Rio de Janeiro para os Estados "
                 "Unidos, com prejuízo de R$ 15.000. A empresa alegou o teto da Convenção de Varsóvia. Resposta: nos voos <b>internacionais</b> "
                 "prevalecem as limitações das convenções; nos <b>domésticos</b>, aplica-se o CDC. Erradas: \"o CDC sempre se aplica\", \"as "
                 "convenções valem também para voos domésticos\" e \"só valem se estiverem no contrato\"."])
callout("ana", ["Pense numa mala com duas etiquetas.",
                "- <b>\"Etiqueta do conteúdo\"</b> (dano material, o que estava na mala): segue a <b>Convenção</b>, com teto.",
                "- <b>\"Etiqueta do aborrecimento\"</b> (dano moral, a viagem estragada): segue o <b>CDC</b>, sem teto.",
                "- <b>\"Voo dentro do Brasil\"</b>: as duas etiquetas seguem o CDC."], title="PARA ENTENDER · QUEM É QUEM")
conceito("Fora do CDC: relação contratual e indébito, <b>10 anos</b>; negativação e reajuste de plano, <b>3 anos</b>; seguro, <b>1 ano</b> da "
         "recusa (Lei 15.040). Voo internacional: dano <b>material</b> segue Varsóvia e Montreal; dano <b>moral</b>, o CDC.")

flashcards("fc6", [
    ("Prazo para reclamar de vício em produto durável?",
     "<b>90 dias</b> de decadência (art. 26, II)."),
    ("Quando começa o prazo do vício oculto?",
     "Quando <b>ficar evidenciado</b> o vício (art. 26, § 3º)."),
    ("Reclamação ao Procon obsta a decadência?",
     "<b>Não</b>; obsta a reclamação <b>ao fornecedor</b> até a resposta negativa."),
    ("A reclamação que obsta pode ser verbal?",
     "<b>Sim</b>, se comprovada (REsp 1.442.597)."),
    ("Prazo da ação por acidente de consumo?",
     "<b>5 anos</b> do conhecimento do dano e da autoria (art. 27)."),
    ("Mala extraviada em voo internacional: CDC ou Convenção?",
     "Dano material: <b>Convenção</b> (Tema 210). Dano moral: <b>CDC</b>."),
    ("Prazo do segurado contra a seguradora hoje?",
     "<b>1 ano</b> da ciência da recusa expressa e motivada (Lei 15.040, art. 126, II)."),
])
