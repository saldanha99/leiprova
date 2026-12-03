# -*- coding: utf-8 -*-
# CAPÍTULO VIII — REVISÃO FINAL
opener("VIII", "Capítulo VIII", "Revisão<br/>de véspera",
       ["Tudo o que foi visto, condensado: os pontos que mais caem, os prazos que a FGV troca e os conceitos para fechar de cada "
        "capítulo, juntos.",
        "Se o tempo for curto, leia este capítulo e volte aos outros só no que não ficou claro."],
       [("Os 15 pontos que mais caem", "c8-top"), ("Os prazos da matéria", "c8-num"),
        ("Os conceitos em uma página", "c8-conc"), ("Verso dos cartões", "verso")],
       "seal", "Cap. VIII · Revisão final", "cap8")

H1("Os 15 pontos que mais caem", "c8-top", kicker="Capítulo VIII · Revisão de véspera")
top = [
    ("Apelação × RESE", "Sentença que julga o mérito: apelação. Decisão listada no art. 581: RESE. Se cabe apelação, não se usa RESE, nem para parte da sentença."),
    ("Primeira fase do júri", "Pronúncia e desclassificação: RESE. Impronúncia e absolvição sumária: apelação (art. 416)."),
    ("Rejeição da denúncia", "RESE no rito comum; apelação no Juizado (caiu em 3 das 10 últimas provas). O recebimento é irrecorrível: HC. Súmulas 707 (contrarrazões) e 709 (acórdão recebe)."),
    ("Apelação no júri", "Só nas alíneas a a d. Erro do juiz o tribunal corrige; veredicto contrário à prova gera novo júri, uma única vez."),
    ("Prazos da apelação", "5 dias + 8 de razões (3 em contravenção); Juizado, 10 dias com razões; ofendido não habilitado, 15 dias após o MP."),
    ("Prazos do RESE", "5 dias + 2 de razões; lista de jurados, 20 dias; retratação em 2 dias. Reformada a decisão, a outra parte recorre por simples petição."),
    ("Fungibilidade", "Recurso errado aproveitado sem má-fé, sem erro grosseiro e no prazo do correto (art. 579; STJ, Tema 1.219)."),
    ("Reformatio in pejus", "Em recurso só da defesa, nem pior direto nem indireto (após anulação). Nem a multa sobe (RHC 194.952). Novo júri com os mesmos fatos: teto da pena anterior."),
    ("Efeito extensivo", "A decisão do recurso de um réu aproveita aos corréus se não for de caráter exclusivamente pessoal (art. 580)."),
    ("Prazos e intimação", "Dias corridos, contados da intimação (Súmula 710); sexta-feira, conta da segunda (Súmula 310); recesso de 20/12 a 20/1, salvo réu preso."),
    ("Agravo em execução", "Toda decisão do juiz da execução; 5 dias (Súmula 700); rito do RESE; sem efeito suspensivo."),
    ("Embargos", "Declaração: 2 dias (5 no Juizado), interrompem. Infringentes: 10 dias, só defesa, acórdão não unânime com voto vencido pró-réu."),
    ("Revisão criminal", "Só pro reo, a qualquer tempo, após o trânsito; réu, procurador ou CADI; sem prisão (Súmula 393); tribunal julga; nunca agrava."),
    ("Habeas corpus: cabimento", "Liberdade de locomoção; qualquer pessoa impetra; paciente só pessoa física. Não cabe: multa (693), pena extinta (695), mérito militar."),
    ("Habeas corpus: recursos", "Juiz concede ou nega: RESE (e recurso de ofício se concede). Tribunal denega: recurso ordinário, em 5 dias."),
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

H1("Os prazos da matéria", "c8-num", kicker="Capítulo VIII · A FGV troca os números para pegar você")
table([["Prazo", "O que significa"],
       ["<b>5 dias</b>", "Interposição da apelação, do RESE e do agravo em execução (Súmula 700); recurso ordinário em HC (Súmula 319)"],
       ["<b>8 dias</b>", "Razões e contrarrazões da apelação (art. 600)"],
       ["<b>3 dias</b>", "Razões da apelação em contravenção penal; razões do assistente de acusação"],
       ["<b>2 dias</b>", "Razões do RESE (art. 588); juízo de retratação (art. 589); embargos de declaração (arts. 382 e 619)"],
       ["<b>10 dias</b>", "Apelação no Juizado, já com razões (art. 82 da Lei 9.099); embargos infringentes e de nulidade (art. 609)"],
       ["<b>5 dias (Juizado)</b>", "Embargos de declaração na Lei 9.099 (art. 83)"],
       ["<b>15 dias</b>", "Apelação supletiva do ofendido não habilitado, após o fim do prazo do MP (Súmula 448); REsp e RE"],
       ["<b>20 dias</b>", "RESE contra a inclusão ou exclusão de jurado da lista geral (art. 586, par. único)"],
       ["<b>48 horas</b>", "Carta testemunhável (art. 640)"],
       ["<b>20/12 a 20/1</b>", "Suspensão dos prazos processuais penais, salvo réu preso e medidas urgentes (art. 798-A)"],
       ["<b>Em dobro</b>", "Prazos da Defensoria Pública, com intimação pessoal"],
       ["<b>A qualquer tempo</b>", "Revisão criminal (art. 622) e habeas corpus"]],
      [0.25, 0.75])
callout("mem", ["Os números em uma frase: <b>\"Apelação 5 e 8, RESE 5 e 2, agravo 5, declaração 2, infringentes 10, Juizado 10; "
                "revisão e HC, sem prazo\"</b>."])

H1("Os conceitos em uma página", "c8-conc", kicker="Capítulo VIII · Os conceitos para fechar, juntos")
conceito("<b>Teoria geral.</b> Recurso é voluntário, previsto em lei, um por decisão; fungibilidade sem má-fé; o MP não desiste; nenhuma "
         "reforma para pior em recurso só da defesa; prazos corridos da intimação; decisão de fato se estende ao corréu.")
conceito("<b>Apelação.</b> Contra a sentença de mérito e decisões definitivas fora do art. 581; 5 + 8 dias; no júri, só as alíneas a a d, com "
         "novo júri uma vez; vítima apela se o MP ficar inerte.")
conceito("<b>RESE.</b> Contra as decisões do art. 581: rejeição da denúncia, pronúncia, incompetência, liberdade, extinção da punibilidade, HC "
         "e ANPP; 5 + 2 dias; retratação do juiz; Súmulas 707 e 709.")
conceito("<b>Agravo em execução.</b> Contra decisões do juiz da execução; 5 dias; rito do RESE; sem efeito suspensivo.")
conceito("<b>Embargos.</b> Declaração corrige ambiguidade, obscuridade, contradição ou omissão em 2 dias; infringentes, só da defesa, contra "
         "acórdão não unânime, em 10 dias.")
conceito("<b>Revisão criminal.</b> Ação autônoma, só pro reo, a qualquer tempo após o trânsito; três hipóteses do art. 621; julgada por "
         "tribunal; nunca agrava; pode gerar indenização.")
conceito("<b>Habeas corpus.</b> Ação constitucional pela liberdade de locomoção; qualquer pessoa impetra; não cabe sem risco à liberdade; "
         "RESE ou recurso ordinário conforme a origem; pode ser concedido de ofício.")

H1("Verso dos cartões", "verso", kicker="Respostas dos flashcards", new_page=True)
P("Cada verso traz a pergunta e a resposta. Use o link <b>‹ VOLTAR AO CARTÃO</b> para retornar à frente da carta.", "small")
card_backs()
