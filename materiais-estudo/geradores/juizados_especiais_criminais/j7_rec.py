# -*- coding: utf-8 -*-
# CAPÍTULO VII — RECURSOS NO JUIZADO
opener("VII", "Capítulo VII", "Recursos<br/>no Juizado",
       ["O tema que <b>mais caiu</b> nas últimas provas. O Juizado tem um sistema de recursos próprio e enxuto: <b>apelação em 10 dias</b>, "
        "já com as razões, e embargos de declaração em 5 dias, julgados por uma <b>Turma Recursal</b> de juízes de 1º grau.",
        "A FGV troca a apelação do Juizado pelo RESE e pelos prazos do CPP (5 + 8). Quem guarda o \"10 dias, com razões, à Turma Recursal\" "
        "acerta a questão."],
       [("A apelação do Juizado", "c7-ap"), ("Embargos de declaração", "c7-ed"), ("Turma Recursal e tribunais superiores", "c7-tr"),
        ("Flashcards do capítulo", "fc7")],
       "steps", "Cap. VII · Recursos no Juizado", "cap7")

# ---------------------------------------------------------------------
H1("A apelação do Juizado", "c7-ap", kicker="Capítulo VII · Lei 9.099/1995, arts. 76, § 5º, e 82")
H2("Contra o que cabe", "c7-ap-a", "altissima")
P("Da decisão de <b>rejeição da denúncia ou queixa</b> e da <b>sentença</b> caberá <b>apelação</b>, que poderá ser julgada por turma composta "
  "de três juízes em exercício no primeiro grau de jurisdição, reunidos na sede do Juizado (art. 82). Também cabe apelação da sentença que "
  "<b>homologa a transação penal</b> (art. 76, § 5º).")
table([["Decisão no Juizado", "Recurso", "No processo comum (CPP), seria..."],
       ["<b>Rejeição</b> da denúncia ou da queixa", "<b>Apelação</b>, 10 dias", "RESE (art. 581, I)"],
       ["<b>Sentença</b> que condena ou absolve", "<b>Apelação</b>, 10 dias", "Apelação, 5 + 8 dias"],
       ["Sentença que <b>homologa a transação</b>", "<b>Apelação</b>, 10 dias", "Não existe no CPP"],
       ["Sentença que homologa a <b>composição dos danos</b>", "<b>Irrecorrível</b>", "Não existe no CPP"]],
      [0.4, 0.25, 0.35])
callout("pal", ["Repare na primeira linha: no processo comum, rejeitar a denúncia dá <b>RESE</b>; no Juizado, dá <b>apelação</b>. É a troca que "
                "a FGV mais explora. No Juizado, quase tudo que encerra o caso vai por apelação."])
H2("Como se interpõe", "c7-ap-b", "altissima")
B("<b>Prazo de 10 dias</b>, contados da ciência da sentença, por <b>petição escrita</b> da qual constarão <b>as razões e o pedido</b> do "
  "recorrente (art. 82, § 1º). Interposição e razões vão <b>juntas</b>, numa peça só.")
B("O recorrido é intimado para oferecer <b>resposta escrita</b> (contrarrazões) em <b>10 dias</b> (§ 2º).")
B("Se a Turma <b>confirmar</b> a sentença pelos próprios fundamentos, a súmula do julgamento serve de <b>acórdão</b> (§ 5º).")
ill("Apelação no CPP × apelação no Juizado", 125, flowbox_fn([
    ("CPP: interposição", "5 dias, pode ser por termo nos autos"),
    ("CPP: razões", "mais 8 dias, depois de interposta"),
    ("Juizado: uma peça só", "10 dias, petição escrita com razões e pedido"),
    ("Juizado: Turma Recursal", "três juízes de 1º grau julgam")], dark=2),
    caption="No Juizado não existe a separação entre interpor e arrazoar.")
callout("fgv", [
    "<b>As quatro questões das últimas provas:</b>",
    "- <b>40º Exame</b>: queixa por exercício arbitrário das próprias razões rejeitada na audiência. Resposta: <b>apelação</b>, interposta no "
    "Juizado, <b>já com as razões</b>, dirigidas à <b>Turma Recursal</b>. Erradas: RESE e apelação com razões apresentadas depois.",
    "- <b>41º Exame</b>: Marilda condenada por desacato (6 meses a 2 anos) pelo juízo originariamente competente, o Juizado. Resposta: <b>apelação, "
    "com as razões, em 10 dias</b>. Erradas: 5 + 8 dias, 5 + 3 dias e \"recurso inominado\".",
    "- <b>44º Exame</b>: rejeição da queixa por injúria (1 a 6 meses). Resposta: <b>apelação</b>. Erradas: agravo, recurso inominado e RESE.",
    "- <b>46º Exame</b>: queixa rejeitada no Juizado por decadência. Resposta: <b>apelação</b>. Erradas: recurso inominado, carta testemunhável e RESE."])
callout("corr", ["<b>\"Recurso inominado\"</b> é o nome do recurso do <b>Juizado Cível</b> (Lei 9.099, art. 41). No Juizado <b>Criminal</b>, o recurso "
                 "contra sentença e rejeição se chama <b>apelação</b>. A FGV pôs o recurso inominado como alternativa errada em três provas."])
callout("caso", ["Rafael foi processado pela lesão leve e condenado a 4 meses de detenção, substituídos por prestação de serviços. A sentença sai "
                 "na própria audiência. Seu advogado tem <b>10 dias</b> para protocolar, no Juizado, uma única petição de <b>apelação com as "
                 "razões</b>, dirigida à <b>Turma Recursal</b>. O MP responde em 10 dias, e três juízes de 1º grau julgam o recurso."],
        title="CASO-GUIA · LÚCIA × RAFAEL")
conceito("No Juizado, a <b>rejeição</b> da denúncia ou queixa, a <b>sentença</b> e a homologação da <b>transação</b> desafiam <b>apelação</b>: "
         "<b>10 dias</b>, numa só petição <b>com as razões</b>, julgada pela <b>Turma Recursal</b>.")

# ---------------------------------------------------------------------
H1("Embargos de declaração", "c7-ed", kicker="Capítulo VII · Lei 9.099/1995, art. 83")
H2("Cinco dias e interrupção", "c7-ed-a", "alta")
P("Cabem embargos de declaração quando, em sentença ou acórdão, houver <b>obscuridade, contradição ou omissão</b> (art. 83).")
B("Prazo de <b>5 dias</b>, contados da ciência da decisão, por escrito ou <b>oralmente</b> (§ 1º).")
B("Os embargos <b>interrompem</b> o prazo para a interposição de recurso (§ 2º, com a redação do CPC de 2015).")
B("Os <b>erros materiais</b>, como um nome ou um número trocado, podem ser corrigidos de ofício (§ 3º).")
callout("pal", ["<b>Interromper</b>: o prazo da apelação volta a zero e recomeça inteiro (10 dias) depois do julgamento dos embargos. Antes de 2015, "
                "a lei dizia \"suspender\" (pausar e continuar de onde parou); hoje é interromper, como no processo comum."])
callout("mem", ["Embargos de declaração: <b>CPP, 2 dias</b>; <b>Juizado, 5 dias</b>. No Juizado, os vícios são três: <b>obscuridade, contradição "
                "e omissão</b> (a \"dúvida\" saiu da lei em 2015)."])
conceito("Embargos de declaração no Juizado: <b>5 dias</b>, por escrito ou oralmente, contra obscuridade, contradição ou omissão. "
         "<b>Interrompem</b> o prazo da apelação.")

# ---------------------------------------------------------------------
H1("Turma Recursal e tribunais superiores", "c7-tr", kicker="Capítulo VII · Súmulas 640 e 690 do STF; 203 e 376 do STJ")
H2("Para onde vai cada pedido", "c7-tr-a", "media")
table([["Situação", "Para onde vai", "Base"],
       ["Apelação e embargos contra decisão do juiz do Juizado", "<b>Turma Recursal</b>", "Lei 9.099, arts. 82 e 83"],
       ["Mandado de segurança contra ato do juiz do Juizado", "<b>Turma Recursal</b>", "Súmula 376 do STJ"],
       ["Habeas corpus contra ato do juiz do Juizado", "<b>Turma Recursal</b>", "Jurisprudência"],
       ["Habeas corpus contra ato da <b>Turma Recursal</b>", "<b>TJ</b> ou <b>TRF</b>", "STF; a Súmula 690 (que mandava ao STF) está superada"],
       ["Recurso <b>extraordinário</b> contra acórdão da Turma", "<b>Cabe</b>, ao STF", "Súmula 640 do STF"],
       ["Recurso <b>especial</b> contra acórdão da Turma", "<b>Não cabe</b>", "Súmula 203 do STJ"]],
      [0.45, 0.22, 0.33])
callout("pal", ["O <b>recurso especial</b> só cabe contra decisões de <b>tribunais</b> (CF, art. 105, III), e a Turma Recursal não é tribunal. Já o "
                "<b>recurso extraordinário</b> cabe contra decisões em <b>única ou última instância</b> (CF, art. 102, III), sem exigir que "
                "venham de tribunal. Por isso um cabe e o outro não."])
callout("low", ["Se o acórdão da Turma Recursal estadual contrariar súmula ou tese repetitiva do STJ, cabe <b>reclamação</b> às Câmaras Reunidas ou "
                "à Seção Especializada do próprio Tribunal de Justiça (Resolução STJ/GP 3/2016). Tema de baixa incidência."])
conceito("A Turma Recursal julga apelação, embargos, MS e HC contra o juiz do Juizado. Contra a Turma: HC no <b>TJ ou TRF</b>, <b>RE</b> ao STF "
         "(Súmula 640) e <b>nunca REsp</b> (Súmula 203).")

flashcards("fc7", [
    ("No Juizado, qual recurso contra a rejeição da queixa?",
     "<b>Apelação</b> (art. 82), e não RESE."),
    ("Qual o prazo da apelação no Juizado? E as razões?",
     "<b>10 dias</b>, com as razões <b>na mesma petição</b>."),
    ("Quem julga a apelação do Juizado Criminal?",
     "A <b>Turma Recursal</b>: três juízes de 1º grau."),
    ("\"Recurso inominado\" é o recurso do Juizado Criminal?",
     "<b>Não</b>. É do Juizado <b>Cível</b>; no Criminal, é apelação."),
    ("Qual o prazo dos embargos de declaração no Juizado?",
     "<b>5 dias</b>; interrompem o prazo da apelação (art. 83)."),
    ("Cabe recurso especial contra acórdão de Turma Recursal?",
     "<b>Não</b> (Súmula 203 do STJ). Cabe RE (Súmula 640 do STF)."),
    ("Quem julga HC contra ato de Turma Recursal?",
     "O <b>TJ</b> ou o <b>TRF</b>."),
])
