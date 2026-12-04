# -*- coding: utf-8 -*-
# CAPÍTULO VIII — REVISÃO FINAL
opener("VIII", "Capítulo VIII", "Revisão<br/>de véspera",
       ["Tudo o que foi visto, condensado: os pontos que mais caem, os números que a FGV troca e os conceitos para fechar de cada "
        "capítulo, juntos.",
        "Se o tempo for curto, leia este capítulo e volte aos outros só no que não ficou claro."],
       [("Os 12 pontos que mais caem", "c8-top"), ("Os números da matéria", "c8-num"),
        ("Os conceitos em uma página", "c8-conc"), ("Verso dos cartões", "verso")],
       "seal", "Cap. VIII · Revisão final", "cap8")

H1("Os 12 pontos que mais caem", "c8-top", kicker="Capítulo VIII · Revisão de véspera")
top = [
    ("Proteção contratual", "O tema que mais cai (5 das 20 questões). Cláusula que não foi dada a conhecer não obriga (art. 46); interpretação a favor do consumidor (art. 47); cláusula abusiva é nula de pleno direito (art. 51)."),
    ("Arrependimento", "Compra fora do estabelecimento (internet, telefone, domicílio): 7 dias da assinatura ou do recebimento, sem motivo, com devolução de tudo, inclusive o frete (art. 49)."),
    ("Superendividamento", "Pessoa natural de boa-fé, dívidas de consumo, mínimo existencial preservado. Repactuação com plano de até 5 anos; credor que falta à conciliação sofre as sanções do art. 104-A, § 2º."),
    ("Acidente de consumo", "Fato do produto: fabricante, produtor, construtor e importador respondem sem culpa; o comerciante só subsidiariamente (art. 13). Todas as vítimas são consumidoras (art. 17)."),
    ("Vício do produto", "Todos da cadeia respondem solidariamente. 30 dias para sanar; depois, troca, restituição ou abatimento à escolha do consumidor; uso imediato se o produto for essencial (art. 18)."),
    ("Oferta vincula", "Informação suficientemente precisa obriga o fornecedor (art. 30); recusa: cumprimento forçado, outro equivalente ou rescisão com perdas e danos (art. 35)."),
    ("Publicidade", "Enganosa engana (inclusive por omissão); abusiva ofende valores (discrimina, explora o medo, se aproveita da criança). Quem prova a veracidade é o anunciante (art. 38)."),
    ("Práticas abusivas", "Venda casada, limite quantitativo sem justa causa, produto sem pedido (amostra grátis), exigir vantagem excessiva (art. 39)."),
    ("Cobrança indevida", "Pagou o que não devia: devolução em dobro, salvo engano justificável; basta conduta contrária à boa-fé, sem prova de má-fé (EAREsp 676.608)."),
    ("Cadastros", "Notificação prévia pelo arquivista (Súmula 359), por carta simples (404); máximo de 5 anos (323); sem dano moral se já havia inscrição legítima (385)."),
    ("Prazos", "Vício: decadência de 30 dias (não durável) e 90 dias (durável), da entrega ou, se oculto, da descoberta. Acidente: prescrição de 5 anos do conhecimento do dano e da autoria."),
    ("Defesa em juízo", "Foro do domicílio do consumidor, inversão do ônus, sem denunciação da lide. A coletividade é tutelada por ação civil pública; a coisa julgada coletiva só beneficia."),
]
rows = []
for i, (t, s) in enumerate(top, 1):
    rows.append([Paragraph('<font name="BD" size="20" color="#A9874F">%02d</font>' % i, ParagraphStyle("tn", leading=22)),
                 [Paragraph('<font name="BD" size="12.5">%s</font>' % t, ParagraphStyle("tt", leading=15, textColor=INK)),
                  Paragraph(fix(s), ParagraphStyle("td", fontName="G", fontSize=9, leading=13, textColor=HX("#3A3C42")))]])
tt = Table(rows, colWidths=[1.5 * cm, CW - 1.5 * cm])
tt.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -2), 0.4, RULE),
                        ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                        ("LEFTPADDING", (0, 0), (-1, -1), 2)]))
story.append(tt)

H1("Os números da matéria", "c8-num", kicker="Capítulo VIII · A FGV troca os números para pegar você")
table([["Número", "O que significa"],
       ["<b>7 dias</b>", "Direito de arrependimento, da assinatura ou do recebimento (art. 49)"],
       ["<b>30 / 90 dias</b>", "Decadência do vício: produto ou serviço não durável / durável (art. 26)"],
       ["<b>30 dias (7 a 180)</b>", "Prazo para sanar o vício; as partes podem ajustar entre 7 e 180 dias (art. 18, §§ 1º e 2º)"],
       ["<b>5 anos</b>", "Prescrição do acidente de consumo (art. 27); limite do cadastro negativo (art. 43, § 1º); plano de repactuação"],
       ["<b>2%</b>", "Multa máxima de mora no fornecimento de crédito (art. 52, § 1º)"],
       ["<b>Corpo 12</b>", "Tamanho mínimo da fonte no contrato de adesão (art. 54, § 3º)"],
       ["<b>10 dias</b>", "Validade do orçamento do serviço, salvo estipulação em contrário (art. 40, § 1º)"],
       ["<b>180 dias</b>", "Prazo máximo para a 1ª parcela do plano judicial compulsório (art. 104-B, § 4º)"],
       ["<b>2 anos</b>", "Prazo para novo pedido de repactuação (art. 104-A, § 5º)"],
       ["<b>1 ano</b>", "Constituição mínima da associação para a ação coletiva (art. 82, IV); fluid recovery (art. 100); prescrição do segurado contra a seguradora (Súmula 101), alterada pela Lei 15.040 nos novos contratos"],
       ["<b>R$ 600</b>", "Mínimo existencial fixado pelo Decreto 11.150/2022 (mantido pelo STF em 2026)"],
       ["<b>30 dias</b>", "Prazo para o autor individual pedir a suspensão e aproveitar a ação coletiva (art. 104)"]],
      [0.24, 0.76])
callout("mem", ["Os números em uma frase: <b>\"Sete para se arrepender; trinta e noventa para reclamar; trinta para consertar; cinco para "
                "processar e para ficar no cadastro; dois por cento de multa; corpo doze no contrato\"</b>."])

H1("Os conceitos em uma página", "c8-conc", kicker="Capítulo VIII · Os conceitos para fechar, juntos")
conceito("<b>Relação de consumo.</b> Consumidor é o destinatário final (teoria finalista mitigada pela vulnerabilidade); equiparam-se a "
         "coletividade, as vítimas do acidente e os expostos às práticas comerciais. O CDC vale para bancos e planos de saúde, não para a "
         "previdência fechada nem para os planos de autogestão.")
conceito("<b>Contratos.</b> Cláusula desconhecida não obriga; interpretação pró-consumidor; arrependimento de 7 dias fora do estabelecimento; "
         "cláusula abusiva é nula, sem invalidar o contrato; na adesão, destaque para limitar direitos e fonte corpo 12.")
conceito("<b>Superendividamento.</b> Pessoa natural, de boa-fé, dívidas de consumo; crédito responsável com informação e sem assédio; "
         "repactuação global com plano de até 5 anos, preservado o mínimo existencial.")
conceito("<b>Oferta e publicidade.</b> A oferta precisa vincula e se integra ao contrato; informação clara e ostensiva; publicidade enganosa "
         "ou abusiva é proibida e quem prova a veracidade é o anunciante.")
conceito("<b>Práticas abusivas e cadastros.</b> Venda casada, amostra não pedida e vantagem excessiva são vedadas; cobrança indevida paga gera "
         "devolução em dobro; o cadastro exige notificação prévia e dura no máximo 5 anos.")
conceito("<b>Vício e fato.</b> Vício é defeito que atinge o bolso: cadeia solidária, 30 dias para sanar e escolha do consumidor. Fato é "
         "acidente que atinge a pessoa: fabricante responde, comerciante só subsidiariamente.")
conceito("<b>Prazos.</b> Decadência de 30 ou 90 dias para o vício, obstada pela reclamação comprovada e pelo inquérito civil; prescrição de 5 "
         "anos para o acidente; outros prazos seguem as regras próprias (repetição de indébito em 10 anos).")
conceito("<b>Defesa em juízo.</b> Foro do domicílio do consumidor, inversão do ônus, sem denunciação da lide; difusos, coletivos e "
         "individuais homogêneos defendidos por MP, Defensoria, Procon e associações; coisa julgada só beneficia.")

H1("Verso dos cartões", "verso", kicker="Respostas dos flashcards", new_page=True)
P("Cada verso traz a pergunta e a resposta. Use o link <b>‹ VOLTAR AO CARTÃO</b> para retornar à frente da carta.", "small")
card_backs()
