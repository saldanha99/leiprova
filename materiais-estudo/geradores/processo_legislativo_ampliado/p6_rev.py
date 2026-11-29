# -*- coding: utf-8 -*-
# =====================================================================
# CAPÍTULO VI — JURISPRUDÊNCIA E REVISÃO FINAL
# =====================================================================
opener("VI", "Capítulo VI", "Jurisprudência<br/>e revisão final",
       ["Tudo o que foi visto, condensado para a véspera da prova: os julgados que fecham o material, os dez pontos que mais caem e o verso de todos os cartões.",
        "Se o tempo for curto, comece por aqui e volte aos capítulos só para o que não ficou claro."],
       [("Jurisprudência do fim do material", "c6-jur"), ("Os 10 pontos que mais caem", "c6-top"),
        ("Verso dos cartões", "verso")],
       "scales", "Cap. VI · Revisão final", "cap6")

H1("Jurisprudência do fim do material", "c6-jur", kicker="Capítulo VI · Material, item 13")
table([["Caso", "Resultado", "Por quê"],
       ["Lei de iniciativa do Tribunal de Contas que dá gratificação a <b>militares</b> cedidos a ele (ADI 5.027, 2024)", "Inconstitucional", "Militares são subordinados ao Governador, e a iniciativa da remuneração é dele."],
       ["Mudança do percentual de cargos em comissão reservados a servidores de carreira (mesma ADI)", "Válida", "Desde que não reduza a reserva a patamar simbólico."],
       ["Lei parlamentar sobre o teto da <b>RPV</b> (Tema 1.326)", "Válida", "A matéria não é reservada; gerar despesa, por si só, não atrai a reserva."],
       ["Lei fixando <b>prazo</b> para o Executivo enviar projeto ou regulamentar (ADI 4.052)", "Inconstitucional", "Viola a separação dos Poderes."],
       ["Iniciativa <b>privativa</b> do Governador sobre a organização do MP estadual (ADI 400)", "Inconstitucional", "A iniciativa é do PGJ, de forma concorrente."],
       ["<b>Rito de urgência</b> previsto nos regimentos (ADI 6.968)", "Válido", "É interna corporis."],
       ["Lei parlamentar que proíbe substituir <b>grevista privado</b> por servidor (ADI 1.164)", "Válida", "Não há vício de iniciativa."],
       ["Lei estadual que obriga TV e jornais a divulgar fotos de <b>crianças desaparecidas</b> (ADI 5.292)", "Inconstitucional", "Radiodifusão é da União, e a lei fere a livre iniciativa e a liberdade de imprensa."],
       ["Descumprimento <b>só do regimento interno</b> (Tema 1.120)", "Sem vício constitucional", "É interna corporis."],
       ["<b>Votação remota</b> na pandemia (ADI 6.442)", "Válida", "Não afastou a participação nem a publicidade."],
       ["Lei parlamentar sobre <b>isenção de custas judiciais</b> (ADI 3.629)", "Inconstitucional", "A iniciativa é do Judiciário."]],
      [0.48, 0.17, 0.35])

H1("Os 10 pontos que mais caem", "c6-top", kicker="Capítulo VI · Revisão de véspera")
top = [
    ("Medida provisória", "Matérias proibidas (NA·DI·PE·PRO·JU·OR·PO·CO·PE); 60 + 60 dias parados no recesso; trancamento parcial no 45º dia; sem reedição na mesma sessão legislativa; impostos só com conversão até 31/12."),
    ("Iniciativa privativa do Executivo", "Art. 61, § 1º, com simetria para Governador e Prefeito. A sanção não conserta o vício: a Súmula 5 está superada."),
    ("Tema 917", "Criar despesa não torna inconstitucional a lei de iniciativa parlamentar."),
    ("Matéria tributária", "Iniciativa comum. A reserva vale só para os Territórios."),
    ("Veto", "15 dias úteis; motivos ao Presidente do Senado em 48 h; derrubada por maioria absoluta em sessão conjunta e voto aberto; parcial só de dispositivo inteiro; não existe veto tácito."),
    ("Emenda parlamentar", "Mesmo tema e sem aumento de despesa. Os \"jabutis\" em MP são inconstitucionais."),
    ("PEC", "Legitimados sem iniciativa popular; 3/5 em dois turnos em cada Casa; promulgação pelas Mesas; nada durante intervenção, estado de defesa ou de sítio."),
    ("Cláusulas pétreas", "FO·VO·SE·DI. O voto obrigatório não está protegido; o art. 5º inteiro e as anterioridades tributária e eleitoral estão."),
    ("LC x lei ordinária", "Não há hierarquia: só matéria e quórum."),
    ("Controle preventivo", "MS só de parlamentar, só por vício formal, ou contra PEC que fere cláusula pétrea."),
]
rows = []
for i, (t, s) in enumerate(top, 1):
    rows.append([Paragraph('<font name="BD" size="20" color="#A9874F">%02d</font>' % i, ParagraphStyle("tn", leading=22)),
                 [Paragraph('<font name="BD" size="12.5">%s</font>' % t, ParagraphStyle("tt", leading=15, textColor=INK)),
                  Paragraph(fix(s), ParagraphStyle("td", fontName="G", fontSize=9, leading=13, textColor=HX("#3A3C42")))]])
tt = Table(rows, colWidths=[1.5 * cm, CW - 1.5 * cm])
tt.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -2), 0.4, RULE),
                        ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
                        ("LEFTPADDING", (0, 0), (-1, -1), 2)]))
story.append(tt)
story.append(Spacer(1, 8))
callout("fgv", ["<b>Para a 2ª fase de Constitucional:</b> o mandado de segurança de parlamentar no STF contra PEC tendente a abolir cláusula pétrea "
                "e a ADI por vício de iniciativa são peças clássicas."], title="SEGUNDA FASE")

H1("Verso dos cartões", "verso", kicker="Respostas dos flashcards")
P("Cada verso traz a pergunta e a resposta. Use o link <b>‹ VOLTAR AO CARTÃO</b> para retornar à frente da carta.", "small")
card_backs()


