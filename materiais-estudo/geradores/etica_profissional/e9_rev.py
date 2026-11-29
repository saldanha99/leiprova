# -*- coding: utf-8 -*-
# CAPÍTULO IX — REVISÃO FINAL
opener("IX", "Capítulo IX", "Revisão<br/>de véspera",
       ["Tudo o que foi visto, condensado: os pontos que mais caem, os números e prazos que a FGV troca e os conceitos para fechar de "
        "cada capítulo, juntos.",
        "Se o tempo for curto, leia este capítulo e volte aos outros só no que não ficou claro."],
       [("Os 15 pontos que mais caem", "c9-top"), ("Os números da matéria", "c9-num"),
        ("Os conceitos em uma página", "c9-conc"), ("Verso dos cartões", "verso")],
       "seal", "Cap. IX · Revisão final", "cap9")

H1("Os 15 pontos que mais caem", "c9-top", kicker="Capítulo IX · Revisão de véspera")
top = [
    ("Honorários: o acordo sem o advogado", "Vale entre as partes, mas não prejudica os honorários contratuais nem a sucumbência, salvo se o advogado concordar."),
    ("Honorários: contrato nos autos", "Juntado antes do alvará ou precatório, o juiz manda pagar direto ao advogado. Sem cláusula, paga-se em três terços."),
    ("Honorários: cobrança", "Contrato escrito e decisão são títulos executivos. Sem duplicata; renunciar antes de cobrar; prescrição em 5 anos."),
    ("Quota litis", "Em dinheiro; somada à sucumbência, nunca acima da vantagem do cliente. Bens do cliente, só excepcionalmente."),
    ("Busca no escritório", "Indícios de crime do advogado, decisão motivada, mandado específico, OAB presente; documentos de clientes protegidos."),
    ("Prisão do advogado", "Por motivo profissional, só flagrante de crime inafiançável, com a OAB. Antes do trânsito, sala de Estado-Maior ou domiciliar."),
    ("Acesso aos autos e ao preso", "Sem procuração, salvo sigilo; SV 14 para o já documentado. Preso: contato pessoal e reservado, mesmo incomunicável."),
    ("Advogada mãe", "Única patrona que deu à luz ou adotou: prazos suspensos por 30 dias. Gestante sem detector de metais; preferência nas audiências."),
    ("Incompatibilidade × impedimento", "Incompatível não advoga nem em causa própria; servidor não advoga contra quem o paga; parlamentar, nem contra nem a favor do poder público."),
    ("Cancelamento × licenciamento", "Cargo incompatível definitivo cancela (número perdido); temporário licencia. Suplementar: mais de 5 causas por ano."),
    ("Sanções", "Censura: I a XVI e XXIX. Suspensão: XVII a XXV e XXX, 30 dias a 12 meses. Exclusão: XXVI a XXVIII ou 3 suspensões, com 2/3."),
    ("Processo disciplinar", "TED da Seccional do fato; sigilo; nada de denúncia anônima; prazos de 15 dias; recurso com efeito suspensivo, salvo E-S-C."),
    ("Sociedade de advogados", "Registro só na Seccional; sócio só advogado; uma por Seccional; sócio responde subsidiária e ilimitadamente."),
    ("Publicidade", "Informativa e sóbria. Sem TV, outdoor, mala direta, ostentação, preço ou promessa de resultado; anúncio pago nas redes pode."),
    ("Advogado empregado", "8 horas diárias e 40 semanais; hora extra com 100%; noturno das 20h às 5h, com 25%; sucumbência negociável (ADI 1194)."),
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
       ["<b>8 de 80</b>", "Questões de Ética na 1ª fase"],
       ["<b>15 + 15 dias</b>", "Prazo para juntar a procuração depois de atuar em urgência (art. 5º, § 1º)"],
       ["<b>10 dias</b>", "Permanência na causa depois da renúncia (art. 5º, § 3º); retirada de autos findos sem procuração (art. 7º, XVI)"],
       ["<b>30 minutos</b>", "Atraso da autoridade que permite ao advogado se retirar (art. 7º, XX)"],
       ["<b>30 dias / 8 dias</b>", "Suspensão dos prazos para a única patrona que deu à luz ou adotou / para o advogado que se tornou pai"],
       ["<b>2 a 4 anos</b>", "Pena de detenção do crime de violação de prerrogativas (art. 7º-B, Lei 14.365/2022)"],
       ["<b>Mais de 5 causas/ano</b>", "Habitualidade que obriga a inscrição suplementar (art. 10, § 2º)"],
       ["<b>2/3 de todos os membros</b>", "Quórum para declarar inidoneidade moral (art. 8º, § 3º) e para aplicar a exclusão (art. 38)"],
       ["<b>8 h / 40 h</b>", "Jornada do advogado empregado de empresa; hora extra com 100%; noturno das 20h às 5h, com 25%"],
       ["<b>1/3 + 1/3 + 1/3</b>", "Pagamento dos honorários sem cláusula: início, sentença de 1º grau e final"],
       ["<b>20%</b>", "Bens bloqueados que podem ser liberados para honorários e defesa (art. 24-A)"],
       ["<b>5 anos</b>", "Prescrição da cobrança de honorários, da prestação de contas e da punibilidade disciplinar"],
       ["<b>3 anos</b>", "Prescrição intercorrente do processo disciplinar parado; tempo mínimo de exercício para conselheiro seccional"],
       ["<b>30 dias a 12 meses</b>", "Prazo da suspensão disciplinar"],
       ["<b>1 a 10 anuidades</b>", "Valor da multa disciplinar, sempre cumulada"],
       ["<b>1 ano</b>", "Prazo, contado do cumprimento da sanção, para pedir a reabilitação"],
       ["<b>90 dias</b>", "Prazo para concluir o processo depois da suspensão preventiva"],
       ["<b>15 dias</b>", "Prazo geral de manifestação e de recurso nos processos da OAB (art. 69)"],
       ["<b>15 / 100 / 1.500</b>", "Advogados para criar Subseção / para ela ter conselho / inscritos para a Seccional criar a Caixa"],
       ["<b>10 anos; 6 → 3 → 1</b>", "Quinto constitucional: atividade exigida; lista sêxtupla, tríplice e escolha em 20 dias"]],
      [0.3, 0.7])

H1("Os conceitos em uma página", "c9-conc", kicker="Capítulo IX · Para ler na véspera")
conceito("<b>Atividade e mandato.</b> Postular e prestar consultoria são atos privativos; sem procuração, só na urgência (15 + 15 dias); "
         "quem renuncia fica 10 dias; o mandato não vence com o tempo.")
conceito("<b>Deveres e publicidade.</b> Publicidade informativa e sóbria, sem captação nem mercantilização; sigilo de ordem pública, que só "
         "cede com justa causa; pro bono gratuito e eventual, nunca eleitoral.")
conceito("<b>Prerrogativas.</b> Escritório inviolável, salvo crime do próprio advogado, com mandato específico e OAB presente; flagrante "
         "profissional só em crime inafiançável; acesso aos autos e ao preso sem procuração; desagravo independente da vontade do ofendido.")
conceito("<b>Inscrição.</b> Principal no domicílio profissional, suplementar acima de 5 causas por ano; cargo incompatível definitivo "
         "cancela, temporário licencia; incompatibilidade é proibição total, impedimento é parcial.")
conceito("<b>Sociedade e empregado.</b> Sociedade só de advogados, registrada na Seccional, uma por Seccional, com responsabilidade "
         "subsidiária e ilimitada do sócio; associado sem vínculo de emprego; empregado com 8 horas e independência técnica.")
conceito("<b>Honorários.</b> Contratuais, arbitrados e de sucumbência, todos alimentares; a sucumbência é do advogado; o acordo sem ele "
         "não o prejudica; sem duplicata; prescrição em 5 anos.")
conceito("<b>Disciplina.</b> Censura, suspensão, exclusão e multa conforme os blocos do art. 34; julga o TED do local do fato, em sigilo; "
         "suspensão preventiva pelo TED da inscrição principal; prescrição em 5 anos.")
conceito("<b>Organização.</b> A OAB é serviço público independente, sem concurso e sem TCU; quatro órgãos, só a Subseção sem personalidade; "
         "eleições trienais em novembro; lista sêxtupla no quinto constitucional.")

H1("Verso dos cartões", "verso", kicker="Respostas dos flashcards", new_page=True)
P("Cada verso traz a pergunta e a resposta. Use o link <b>‹ VOLTAR AO CARTÃO</b> para retornar à frente da carta.", "small")
card_backs()
