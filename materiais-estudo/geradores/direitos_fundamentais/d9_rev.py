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
    ("Qual remédio usar", "Locomoção: HC. Dados pessoais: HD. Falta de norma: MI. Patrimônio público: ação popular. O resto, com prova documental: MS."),
    ("Habeas corpus", "Qualquer pessoa, sem advogado, gratuito. Não cabe quanto ao mérito de punição disciplinar militar, nem só por multa."),
    ("Mandado de segurança", "Direito líquido e certo, prova documental, 120 dias, sem honorários. Não cabe contra lei em tese nem decisão transitada."),
    ("MS coletivo", "Partido com representação no Congresso; sindicato, entidade de classe ou associação (só esta precisa de 1 ano). Sem autorização dos associados."),
    ("Habeas data", "Dados do próprio impetrante; exige recusa administrativa (10 ou 15 dias); gratuito, com advogado."),
    ("Ação popular", "Cidadão eleitor; nunca PJ (Súmula 365) nem MP; isento de custas, salvo má-fé; 5 anos; sem foro privilegiado."),
    ("Mandado de injunção", "Falta de norma regulamentadora; prazo ao legislador e, persistindo, fixação das condições; em regra inter partes."),
    ("Domicílio", "Flagrante, desastre e socorro a qualquer hora; ordem judicial só de dia. Escritório e quarto de hotel ocupado são casa."),
    ("Interceptação e CPI", "Interceptação: ordem judicial, para fins penais. A CPI vê os dados, mas não ouve, não entra na casa e não prende."),
    ("Nacionalidade nata", "Solo (salvo pais a serviço de outro país); sangue com serviço, registro consular, ou residência e opção após os 18 anos."),
    ("Naturalização e cargos", "Língua portuguesa: 1 ano e idoneidade. Extraordinária: 15 anos e requerimento. Cargos de nato: MP3.COM."),
    ("Perda da nacionalidade", "Desde a EC 131/2023: cancelamento judicial (fraude ou atentado à democracia) ou pedido expresso, sem apatridia."),
    ("Igualdade e concursos", "Idade, altura e psicotécnico só com lei e justificados pelo cargo. Tatuagem não impede. Cotas são constitucionais."),
    ("Reunião e associação", "Reunião: pacífica, sem armas, sem autorização, com aviso prévio. Associação: dissolução só por decisão judicial transitada em julgado."),
    ("Saúde", "Entes solidários (Tema 793). Remédio fora do SUS só excepcionalmente (Tema 6; SV 61); experimental nunca (Tema 500)."),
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
       ["<b>3/5, 2 turnos, cada Casa</b>", "Rito para tratado de direitos humanos valer como emenda (art. 5º, § 3º)"],
       ["<b>10 / 15 dias</b>", "Silêncio da Administração que permite o <i>habeas data</i> (acesso / retificação e anotação)"],
       ["<b>120 dias</b>", "Prazo decadencial do mandado de segurança"],
       ["<b>1 ano</b>", "Funcionamento mínimo da associação para MS coletivo e MI coletivo; residência para naturalização de quem vem de país lusófono"],
       ["<b>5 anos</b>", "Prazo da ação popular"],
       ["<b>15 anos</b>", "Residência para a naturalização extraordinária"],
       ["<b>18 anos</b>", "Idade a partir da qual se faz a opção pela nacionalidade (art. 12, I, \"c\")"],
       ["<b>10 anos</b>", "Tempo de naturalização para ser dono de empresa jornalística e de rádio e TV (art. 222)"],
       ["<b>6 cidadãos natos</b>", "Integrantes do Conselho da República indicados pelo Presidente, Senado e Câmara (art. 89, VII)"],
       ["<b>5h às 21h</b>", "Período em que o mandado de busca pode ser cumprido sem configurar abuso de autoridade (Lei 13.869/2019)"],
       ["<b>4 a 17 anos</b>", "Educação básica obrigatória e gratuita (art. 208, I)"],
       ["<b>210 salários mínimos</b>", "Custo anual que leva a ação de medicamento não incorporado à Justiça Federal (Tema 1.234; SV 60)"],
       ["<b>30%</b>", "Reserva de vagas nos concursos federais para pretos, pardos, indígenas e quilombolas (Lei 15.142/2025)"],
       ["<b>79 incisos</b>", "Tamanho do art. 5º, desde a EC 115/2022 (proteção de dados)"]],
      [0.3, 0.7])

H1("Os conceitos em uma página", "c9-conc", kicker="Capítulo IX · Para ler na véspera")
conceito("<b>Teoria geral.</b> Direitos fundamentais são universais e históricos, mas não absolutos; valem contra o Estado e entre "
         "particulares; têm aplicação imediata; tratados de direitos humanos com 3/5 valem como emenda, sem isso, são supralegais.")
conceito("<b>Igualdade.</b> Tratar desigualmente os desiguais na medida da desigualdade. Ações afirmativas são válidas; restrições em "
         "concurso só com lei e justificativa no cargo.")
conceito("<b>Liberdades.</b> Expressão sem censura e sem anonimato; Estado laico; reunião com aviso, sem autorização; associação "
         "dissolvida só pelo Judiciário, com trânsito em julgado; profissão livre, salvo qualificações exigidas por lei para atividades de risco.")
conceito("<b>Domicílio e sigilos.</b> Casa é todo espaço privado; entra-se sem consentimento só em flagrante, desastre, socorro ou, "
         "de dia, com ordem judicial. Interceptação só com juiz, para fins penais.")
conceito("<b>Garantias.</b> Presunção de inocência até o trânsito em julgado, salvo o júri; prisão civil só do devedor de alimentos; "
         "imprescritíveis só o racismo e a ação de grupos armados.")
conceito("<b>Remédios.</b> HC para a locomoção, HD para os próprios dados, MI para a falta de norma, ação popular para o patrimônio "
         "público, MS para o resto que se prova por documentos.")
conceito("<b>Saúde.</b> Direito de todos e dever do Estado; entes solidários; remédio fora do SUS só em caráter excepcional; "
         "experimental, nunca.")
conceito("<b>Nacionalidade.</b> Nato pelo solo ou pelo sangue com serviço, registro ou opção; naturalizado por 1 ou 15 anos; só a "
         "Constituição distingue; perda só por cancelamento judicial ou pedido expresso.")

H1("Verso dos cartões", "verso", kicker="Respostas dos flashcards", new_page=True)
P("Cada verso traz a pergunta e a resposta. Use o link <b>‹ VOLTAR AO CARTÃO</b> para retornar à frente da carta.", "small")
card_backs()
