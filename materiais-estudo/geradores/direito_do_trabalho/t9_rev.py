# -*- coding: utf-8 -*-
# CAPÍTULO IX — REVISÃO FINAL
opener("IX", "Capítulo IX", "Revisão<br/>de véspera",
       ["Tudo o que foi visto, condensado: os pontos que mais caem, os números que a FGV adora trocar e o verso de todos os cartões.",
        "Se o tempo for curto, leia este capítulo e volte aos outros só no que não ficou claro."],
       [("Os 15 pontos que mais caem", "c9-top"), ("Os números da matéria", "c9-num"), ("Verso dos cartões", "verso")],
       "scales", "Cap. IX · Revisão final", "cap9")

H1("Os 15 pontos que mais caem", "c9-top", kicker="Capítulo IX · Revisão de véspera")
top = [
    ("Horas extras e controle de jornada", "Máximo de 2 por dia, +50%. Fora do controle (art. 62): externo incompatível, gerente com 40% de gratificação, teletrabalho por produção."),
    ("Banco de horas", "Anual = norma coletiva; semestral = acordo individual escrito; mensal = acordo tácito. Saldo na rescisão = hora extra."),
    ("Intervalo intrajornada", "Mais de 6h: 1 a 2h; 4 a 6h: 15 min. Supressão: só o tempo suprimido, +50%, natureza indenizatória. Norma coletiva reduz até 30 min."),
    ("Férias", "12 + 12 meses; dobra se concedidas fora do concessivo (não por pagamento atrasado: ADPF 501). Até 3 períodos (14 + 5 + 5). Abono de 1/3 a pedido."),
    ("Requisitos do vínculo", "Pessoa física, pessoalidade, não eventualidade, onerosidade e subordinação. Vale a realidade, não o nome do contrato."),
    ("Contratos especiais", "Experiência: 90 dias, uma prorrogação. Temporário: 180 + 90. Intermitente: convocação em 3 dias, resposta em 1 dia útil. Doméstico: mais de 2 dias por semana."),
    ("Terceirização", "Lícita em qualquer atividade (Tema 725). Tomadora: subsidiária. Administração Pública: só com culpa provada pelo trabalhador (Temas 246 e 1.118)."),
    ("Parcelas que não são salário", "Prêmios, abonos, ajuda de custo, diárias e auxílio-alimentação, mesmo habituais. Utilidade \"para\" o trabalho não é salário."),
    ("Equiparação salarial", "Mesma função, igual valor, mesmo empregador e mesmo estabelecimento; até 4 anos de casa e 2 na função; sem paradigma remoto."),
    ("Gestante", "Da confirmação a 5 meses após o parto; desconhecimento não importa (Tema 497); vale no aviso prévio e na experiência."),
    ("Acidentado", "12 meses após o fim do auxílio-doença acidentário; exige afastamento acima de 15 dias e benefício (salvo doença profissional descoberta depois)."),
    ("Verbas rescisórias", "Justa causa: saldo + férias vencidas. Pedido de demissão: sem aviso, multa, saque e seguro. Acordo: metade do aviso, 20%, 80%, sem seguro."),
    ("Aviso prévio", "30 + 3 por ano completo, até 90; proporcional só a favor do empregado; redução de 2h ou 7 dias; pagar a redução anula o aviso."),
    ("Prescrição", "2 anos após o contrato; 5 anos para trás do ajuizamento. Arquivamento interrompe só para pedidos idênticos. FGTS: 5 anos."),
    ("Negociado sobre o legislado", "611-A pode (exemplificativo); 611-B não pode (taxativo); sem contrapartida obrigatória; ACT prevalece sobre CCT; 2 anos, sem ultratividade."),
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

H1("Os números da matéria", "c9-num", kicker="Capítulo IX · A FGV troca os números para pegar você")
table([["Número", "O que significa"],
       ["<b>5 e 10 minutos</b>", "Variação de ponto que não é hora extra (por marcação e por dia)"],
       ["<b>2 horas</b>", "Limite diário de horas extras"],
       ["<b>11 horas</b>", "Intervalo entre duas jornadas"],
       ["<b>15 minutos / 1 a 2 horas</b>", "Intervalo para jornada de 4 a 6h / acima de 6h"],
       ["<b>52min30s, 20%</b>", "Hora noturna urbana e adicional (rural: 60 min e 25%)"],
       ["<b>30 / 26 horas</b>", "Tempo parcial sem hora extra / com até 6 extras"],
       ["<b>40%</b>", "Gratificação mínima do gerente do art. 62, II"],
       ["<b>14 + 5 + 5</b>", "Fracionamento das férias"],
       ["<b>30 dias</b>", "Aviso das férias; suspensão disciplinar máxima; abandono de emprego"],
       ["<b>90 dias</b>", "Contrato de experiência; prorrogação do temporário; teto do aviso prévio"],
       ["<b>180 dias</b>", "Contrato temporário (+ 90)"],
       ["<b>2 anos</b>", "Prazo determinado; aprendiz; estágio; vigência da norma coletiva; prescrição bienal; sócio retirante"],
       ["<b>4 anos / 2 anos</b>", "Diferença máxima de tempo no empregador / na função, para a equiparação"],
       ["<b>18 meses</b>", "Quarentena do ex-empregado para voltar como terceirizado"],
       ["<b>5 meses</b>", "Garantia da gestante após o parto"],
       ["<b>12 meses</b>", "Garantia do acidentado após a alta"],
       ["<b>1 ano</b>", "Garantia do dirigente sindical e do cipeiro após o mandato"],
       ["<b>10 dias</b>", "Prazo para pagar as verbas rescisórias"],
       ["<b>8% / 2% / 40% / 20%</b>", "FGTS geral / aprendiz / multa / multa na culpa recíproca, força maior e acordo"],
       ["<b>80%</b>", "Saque do FGTS no acordo do art. 484-A"],
       ["<b>48 / 72 horas</b>", "Aviso de greve comum / em atividade essencial"],
       ["<b>5 anos</b>", "Prescrição quinquenal, inclusive do FGTS"]],
      [0.28, 0.72])
callout("upd", ["Lembrete final: no 48º Exame valem <b>44 horas</b> semanais, <b>1 dia</b> de repouso e <b>5 dias</b> de licença-paternidade. "
                "A EC 141/2026 e a Lei 15.371/2026 entraram em vigor depois do edital."])

H1("Verso dos cartões", "verso", kicker="Respostas dos flashcards", new_page=True)
P("Cada verso traz a pergunta e a resposta. Use o link <b>‹ VOLTAR AO CARTÃO</b> para retornar à frente da carta.", "small")
card_backs()
