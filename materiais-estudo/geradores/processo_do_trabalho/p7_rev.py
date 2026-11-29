# -*- coding: utf-8 -*-
# CAPÍTULO VII — REVISÃO FINAL
opener("VII", "Capítulo VII", "Revisão<br/>de véspera",
       ["Tudo o que foi visto, condensado: os pontos que mais caem, os prazos que a FGV adora trocar e o verso de todos os cartões.",
        "Se o tempo for curto, leia este capítulo e volte aos outros só no que não ficou claro."],
       [("Os 15 pontos que mais caem", "c7-top"), ("Os prazos e números da matéria", "c7-num"), ("Verso dos cartões", "verso")],
       "scales", "Cap. VII · Revisão final", "cap7")

H1("Os 15 pontos que mais caem", "c7-top", kicker="Capítulo VII · Revisão de véspera")
top = [
    ("Irrecorribilidade das interlocutórias", "Não há recurso imediato (art. 893, § 1º). Exceções da Súmula 214: decisão de TRT contra súmula ou OJ do TST, recurso para o mesmo tribunal e remessa para outro TRT."),
    ("Prazos recursais", "Tudo é 8 dias (RO, RR, AP, AI, embargos, adesivo). Embargos de declaração: 5. Recurso extraordinário: 15. Fazenda: em dobro."),
    ("Depósito recursal", "Só do empregador condenado em pecúnia. Metade: doméstico, MEI, ME, EPP, sem fins lucrativos. Isentos: gratuidade, filantrópicas, recuperação judicial."),
    ("Recurso adesivo", "RO, AP, RR e embargos; 8 dias; não precisa ser da mesma matéria (Súmula 283); segue a sorte do principal."),
    ("Agravos", "Petição: execução, delimitar matérias e valores. Instrumento: destrancar recurso, depósito de 50%."),
    ("Competência material", "Relação de trabalho. Estatutário e temporário do art. 37, IX: Justiça Comum. Acidente contra o empregador: JT (SV 22); contra o INSS: Estadual."),
    ("Competência territorial", "Local da prestação dos serviços (art. 651). Exceção em 5 dias, antes da audiência, com suspensão do processo (art. 800)."),
    ("Sumaríssimo", "Até 40 SM; sem Administração direta, autárquica e fundacional; sem citação por edital; 2 testemunhas; RR só por súmula do TST, SV ou CF."),
    ("Ausência na audiência", "Reclamante: arquivamento e custas, mesmo com gratuidade, salvo justificativa em 15 dias. Reclamado: revelia, mas o advogado presente salva a defesa e os documentos."),
    ("Ônus da prova", "Autor: fato constitutivo. Réu: impeditivo, modificativo, extintivo. Distribuição dinâmica fundamentada antes da instrução. Ponto acima de 20 empregados."),
    ("Gratuidade e honorários", "Até 40% do teto ou declaração de pobreza. Honorários de 5% a 15%, recíprocos e sem compensação. Beneficiário: suspensão por 2 anos; perícia paga pela União."),
    ("Liquidação", "Prazo comum de 8 dias para impugnar os cálculos, com itens e valores, sob pena de preclusão (art. 879, § 2º)."),
    ("Execução", "De ofício só sem advogado. Pagar ou garantir em 48 horas. Embargos em 5 dias após a garantia. Fazenda: 30 dias, sem garantia, precatório ou RPV."),
    ("Prescrição intercorrente", "2 anos, a partir do descumprimento de ordem judicial pelo exequente, declarável de ofício (art. 11-A)."),
    ("Acordo extrajudicial", "Petição conjunta, advogados distintos, 15 dias para o juiz, suspensão da prescrição; homologar é faculdade (Súmula 418); se negar, cabe RO."),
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

H1("Os prazos e números da matéria", "c7-num", kicker="Capítulo VII · A FGV troca os números para pegar você")
table([["Número", "O que significa"],
       ["<b>48 horas</b>", "Envio da notificação; presunção de recebimento (Súmula 16); pagar ou garantir a execução; pedido de revisão do valor da causa"],
       ["<b>5 dias</b>", "Mínimo entre a notificação e a audiência; exceção de incompetência; embargos de declaração; embargos à execução; complementar o preparo"],
       ["<b>8 dias</b>", "Recursos em geral; impugnação dos cálculos de liquidação"],
       ["<b>10 dias</b>", "União sobre as contribuições na liquidação; pagamento das verbas rescisórias, que o acordo extrajudicial não afasta"],
       ["<b>15 dias</b>", "Justificar a ausência à audiência; apreciação no sumaríssimo; decisão no acordo extrajudicial; recurso extraordinário"],
       ["<b>20 dias</b>", "Prazo mínimo até a audiência para a Fazenda Pública; defesa oral (20 minutos)"],
       ["<b>30 dias</b>", "Embargos da Fazenda Pública; inquérito para apuração de falta grave"],
       ["<b>45 dias</b>", "Protesto da decisão e inclusão no BNDT sem garantia"],
       ["<b>120 dias</b>", "Prazo decadencial do mandado de segurança"],
       ["<b>6 meses</b>", "Perempção após dois arquivamentos seguidos"],
       ["<b>2 anos</b>", "Prescrição intercorrente; suspensão dos honorários do beneficiário; ação rescisória"],
       ["<b>2 / 40 salários mínimos</b>", "Teto do rito sumário / do sumaríssimo"],
       ["<b>2 / 3 / 6 testemunhas</b>", "Sumaríssimo / ordinário / inquérito"],
       ["<b>20 empregados</b>", "Acima disso, o controle de jornada é obrigatório"],
       ["<b>2%</b>", "Custas, com mínimo de R$ 10,64 e máximo de 4 vezes o teto do RGPS"],
       ["<b>5% a 15%</b>", "Honorários de sucumbência"],
       ["<b>1% a 10%</b>", "Multa por litigância de má-fé (sobre o valor da causa)"],
       ["<b>20%</b>", "Depósito prévio da ação rescisória; sinal da arrematação"],
       ["<b>40% do teto</b>", "Salário que dá direito automático à justiça gratuita"],
       ["<b>50%</b>", "Depósito do agravo de instrumento; depósito das ME, EPP, MEI e domésticos"]],
      [0.28, 0.72])
callout("upd", ["Lembrete final: para o 48º Exame valem a legislação e a jurisprudência vigentes na data do edital (21/09/2026). "
                "O Tema 41 do TST (preparo pago por terceiro, de 13/03/2026) é anterior ao edital e pode ser cobrado. O Tema 1.389 do "
                "STF (pejotização e competência) estava pendente."])

H1("Verso dos cartões", "verso", kicker="Respostas dos flashcards", new_page=True)
P("Cada verso traz a pergunta e a resposta. Use o link <b>‹ VOLTAR AO CARTÃO</b> para retornar à frente da carta.", "small")
card_backs()
