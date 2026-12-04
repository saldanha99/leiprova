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
    ("Recurso no Juizado", "Rejeição da denúncia ou queixa, sentença e homologação da transação: apelação, 10 dias, com razões, à Turma Recursal. Caiu em 4 das 10 últimas provas."),
    ("Nunca RESE, nunca inominado", "No Juizado Criminal, a rejeição vai por apelação (no CPP seria RESE). Recurso inominado é do Juizado Cível."),
    ("Menor potencial ofensivo", "Toda contravenção e crime com pena máxima até 2 anos. Lesão culposa, mesmo com amputação, entra."),
    ("Lei Maria da Penha", "Violência doméstica contra a mulher: nada da Lei 9.099, crime ou contravenção (art. 41; Súmula 536). Lesão: incondicionada (Súmula 542)."),
    ("Lei 14.994/2024", "Descumprir medida protetiva: 2 a 5 anos. Lesão doméstica e contra a mulher: 2 a 5 anos. Ameaça contra a mulher: dobro e incondicionada."),
    ("Composição dos danos", "Homologada, é irrecorrível e título executivo. Na ação privada e na condicionada, é renúncia; na incondicionada, não impede a denúncia."),
    ("Transação penal", "Pena restritiva ou multa imediata, sem processo. Impedem: condenação a prisão por crime, outra transação em 5 anos, antecedentes ruins."),
    ("Súmula Vinculante 35", "Transação descumprida não vira prisão: retoma-se o caso e o MP denuncia."),
    ("Suspensão do processo", "Pena mínima até 1 ano, dentro ou fora do Juizado; 2 a 4 anos de prova; no concurso, somam-se as mínimas (Súmula 243)."),
    ("Revogação da suspensão", "Processado por crime ou dano não reparado: obrigatória. Contravenção ou outra condição: facultativa. Prescrição não corre."),
    ("ANPP × Lei 9.099", "ANPP: mínima menor que 4, sem violência, com confissão, só se não couber transação; vedado a quem teve transação, suspensão ou ANPP em 5 anos."),
    ("Rito e citação", "Denúncia oral; citação pessoal, sem edital (não encontrado, vai ao juízo comum); a defesa responde antes do recebimento."),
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
       ["<b>Máxima até 2 anos</b>", "Infração de menor potencial ofensivo e transação penal (art. 61)"],
       ["<b>Mínima até 1 ano</b>", "Suspensão condicional do processo (art. 89)"],
       ["<b>Mínima menor que 4 anos</b>", "ANPP (CPP, art. 28-A)"],
       ["<b>2 a 4 anos</b>", "Período de prova da suspensão do processo"],
       ["<b>5 anos</b>", "Sem nova transação (art. 76, § 2º, II); sem ANPP para quem teve transação, suspensão ou ANPP"],
       ["<b>10 dias</b>", "Apelação no Juizado, com razões; contrarrazões (art. 82)"],
       ["<b>5 dias</b>", "Embargos de declaração no Juizado (art. 83)"],
       ["<b>6 meses</b>", "Prazo para a vítima representar ou oferecer queixa (CPP, art. 38)"],
       ["<b>Até a metade</b>", "Redução da multa na transação, quando for a única pena aplicável (art. 76, § 1º)"],
       ["<b>2 a 4 anos (idoso)</b>", "Crimes do Estatuto com esse máximo: só o rito sumaríssimo, sem benefícios (ADI 3.096)"],
       ["<b>40 g ou 6 plantas</b>", "Presunção de uso próprio de maconha (STF, Tema 506)"],
       ["<b>3 juízes</b>", "Composição da Turma Recursal"]],
      [0.28, 0.72])
callout("mem", ["Os números em uma frase: <b>\"Máxima 2, transação; mínima 1, suspensão; mínima menos de 4, ANPP; apelação 10 com razões; "
                "declaração 5; cinco anos de carência\"</b>."])

H1("Os conceitos em uma página", "c8-conc", kicker="Capítulo VIII · Os conceitos para fechar, juntos")
conceito("<b>O Juizado.</b> Criado pela CF (art. 98, I) para os crimes de menor potencial ofensivo; busca reparar o dano e evitar a prisão; "
         "oralidade, simplicidade, informalidade, economia e celeridade; conexo a crime comum, conserva composição e transação.")
conceito("<b>Competência.</b> Toda contravenção e crime com máxima até 2 anos. Violência doméstica contra a mulher, Justiça Militar e crimes do "
         "Idoso de 2 a 4 anos ficam sem os benefícios; contra criança e adolescente, a lei também afasta a 9.099.")
conceito("<b>Fase preliminar.</b> Termo circunstanciado; sem flagrante para quem se compromete a comparecer; composição homologada é "
         "irrecorrível e, na ação privada e na condicionada, extingue a punibilidade. Lesão leve e culposa dependem de representação.")
conceito("<b>Transação penal.</b> Pena alternativa imediata, sem processo, sem reincidência e sem antecedentes; vedada a quem teve outra em 5 "
         "anos ou condenação a prisão por crime; descumprida, o MP denuncia (SV 35).")
conceito("<b>Suspensão do processo.</b> Pena mínima até 1 ano; 2 a 4 anos de prova com condições; revogação obrigatória por novo processo "
         "por crime; cumprida, extingue a punibilidade.")
conceito("<b>Rito e recursos.</b> Denúncia oral, citação pessoal, defesa antes do recebimento, sentença sem relatório. Apelação em 10 dias com "
         "razões à Turma Recursal; embargos em 5; RE sim, REsp não.")

H1("Verso dos cartões", "verso", kicker="Respostas dos flashcards", new_page=True)
P("Cada verso traz a pergunta e a resposta. Use o link <b>‹ VOLTAR AO CARTÃO</b> para retornar à frente da carta.", "small")
card_backs()
