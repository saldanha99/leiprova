# -*- coding: utf-8 -*-
"""Gera o guia 'Processo Legislativo - OAB 2027'. Uso: python build.py saida.pdf"""
import sys
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame
from reportlab.platypus.tableofcontents import TableOfContents
from lib import *
from art import *

OUT = sys.argv[1]


def opener(roman, label, title, intro, sections, icon, short, key):
    story.append(NextPageTemplate("opener"))
    story.append(PageBreak())
    story.append(Opener(roman, label, title, intro, sections, icon, short, key))
    story.append(NextPageTemplate("main"))


def grid(cells, ncols, style_extra=None, heights=None):
    w = CW / ncols
    rows = [cells[i:i + ncols] for i in range(0, len(cells), ncols)]
    t = Table(rows, colWidths=[w] * ncols, rowHeights=heights)
    st = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 9),
          ("RIGHTPADDING", (0, 0), (-1, -1), 9), ("TOPPADDING", (0, 0), (-1, -1), 8),
          ("BOTTOMPADDING", (0, 0), (-1, -1), 9)]
    t.setStyle(TableStyle(st + (style_extra or [])))
    return t


# =====================================================================
# CAPA E SUMÁRIO
# =====================================================================
story.append(NextPageTemplate("main"))
story.append(PageBreak())
h = Heading('<a name="sumario"/>Sumário', ParagraphStyle("sumt", parent=ss["h1"], fontSize=34, leading=38))
h.toc_level, h.key, h.plain, h.no_toc = 0, "sumario", "Sumário", True
story.append(Label("ÍNDICE INTERATIVO", 7.4, GOLD_D, after=4))
story.append(h)
story.append(Table([[""]], colWidths=[2.4 * cm], rowHeights=[1.6], hAlign="LEFT", style=[("BACKGROUND", (0, 0), (-1, -1), GOLD)]))
story.append(Spacer(1, 8))
P("Toque em qualquer linha para ir direto ao assunto. Em todas as páginas, o link <b>SUMÁRIO ↑</b>, no alto à direita, "
  "traz você de volta. O painel de marcadores do leitor de PDF mostra o mesmo índice com os subtópicos.", "small")
toc = TableOfContents()
toc.dotsMinLevel = 1
toc.levelStyles = [
    ParagraphStyle("toc0", fontName="BD", fontSize=13.5, leading=19, textColor=INK, spaceBefore=9),
    ParagraphStyle("toc1", fontName="G", fontSize=9.2, leading=13.4, leftIndent=16, textColor=HX("#3A3C42")),
]
story.append(toc)

# =====================================================================
# INTRODUÇÃO
# =====================================================================
opener("§", "Introdução", "Antes de abrir<br/>o dossiê",
       ["Toda lei do país passa pelo mesmo caminho: alguém propõe, o Congresso discute e vota, o Presidente concorda ou "
        "discorda e, por fim, a lei é anunciada a todos. Conhecer esse caminho é saber onde ele pode dar errado.",
        "É exatamente isso que a FGV pergunta: em qual etapa a regra foi quebrada. Esta introdução mostra como usar o guia, "
        "o mapa da matéria e tudo o que mudou desde que o material foi escrito."],
       [("Como usar este guia", "como-usar"), ("O mapa: a lei como uma fábrica", "mapa"),
        ("O que mudou e o que corrigir no material", "mudou")],
       "doc", "Introdução", "intro")

H1("Como usar este guia", "como-usar", kicker="Introdução")
P("Este guia explica, sem juridiquês, <b>todo</b> o conteúdo do material <i>Poder Legislativo — Processo Legislativo</i> "
  "(RSC Online, atualizado em 16/12/2024), na mesma ordem dele. Nada foi cortado. O que tem pouca chance de cair na "
  "OAB aparece de forma curta e avisada, para você saber onde gastar energia.", "lead")
H3("O peso de cada tema")
table([["Etiqueta", "O que significa", "Como estudar"],
       ['<font color="#7A1E2A"><b>INCIDÊNCIA ALTA</b></font>', "Cai com frequência na 1ª fase.", "Estude com calma, refaça os exemplos e os flashcards."],
       ['<font color="#A9874F"><b>INCIDÊNCIA MÉDIA</b></font>', "Cai de vez em quando.", "Entenda a ideia e a regra principal."],
       ['<font color="#8A8E96"><b>INCIDÊNCIA BAIXA</b></font>', "Quase não cai na 1ª fase.", "Leia uma vez e siga em frente."]],
      [0.26, 0.34, 0.40])
H3("As caixas de leitura")
desc = {"key": "o conceito que você precisa entender primeiro.",
        "ex": "uma situação concreta que mostra a regra funcionando.",
        "fgv": "como o tema aparece na prova e a pegadinha mais comum.",
        "corr": "um ponto do material original que está errado ou impreciso.",
        "upd": "decisão do STF posterior ao material.",
        "mem": "macetes, siglas e números para decorar.",
        "low": "conteúdo que a OAB quase não cobra, explicado de forma curta."}
for k in ["key", "ex", "fgv", "corr", "upd", "mem", "low"]:
    edge, bg, label = KIND[k]
    B('<font name="UI-SB" size="7.6" color="%s">%s</font>  —  %s' % (edge, sp(label), desc[k]))
H3("A parte interativa")
B("O <b>sumário</b> e os itens de cada abertura de capítulo são clicáveis.")
B("As ilustrações marcadas <b>FIXE NA MEMÓRIA</b> resumem em uma imagem o que o texto explica. Olhe para elas antes de reler o texto.")
B("Cada capítulo termina com <b>flashcards</b> no formato de cartas de baralho. Toque na carta para ir ao verso, com a resposta, e use o link do verso para voltar.")
callout("key", ["Aviso honesto: leis e julgados mudam. Antes da prova, confira a lei seca no site do Planalto. "
                "Este guia é material de estudo e não substitui a leitura da Constituição."])

H1("O mapa: a lei como uma fábrica", "mapa", kicker="Introdução")
P("Pense na lei como um produto de fábrica. Ela tem uma linha de produção com cinco estações, e cada estação tem "
  "um responsável e um prazo. Quase toda questão sobre o tema conta uma história em que alguém pulou ou errou uma estação.", "lead")
ill("A linha de produção de uma lei", 128, steps([
    ("Iniciativa", "alguém apresenta o projeto"),
    ("Discussão e votação", "Câmara e Senado analisam"),
    ("Sanção ou veto", "o Presidente concorda ou não"),
    ("Promulgação", "a certidão de nascimento da lei"),
    ("Publicação", "o aviso a todos, no Diário Oficial")],
    phases=[(0, 0, "Introdutória"), (1, 2, "Constitutiva"), (3, 4, "Complementar")]),
    caption="As três fases clássicas (introdutória, constitutiva e complementar) cobrem as mesmas cinco estações.")
callout("fgv", ["As questões costumam começar assim: \"um deputado apresentou…\", \"o Presidente vetou depois do prazo…\", "
                "\"o Senado alterou o texto e não o devolveu à Câmara…\". A pergunta é sempre a mesma: <b>em qual estação está o erro?</b>"])

H1("O que mudou e o que corrigir no material", "mudou", kicker="Introdução")
P("O material foi atualizado em 16/12/2024. Conferi o que mudou desde então e o que está impreciso nele. "
  "Os pontos abaixo voltam a aparecer, no lugar certo, ao longo do guia.", "lead")
H3("Legislação")
P("Nenhuma emenda constitucional alterou os arts. 59 a 69 depois do material. A regra de MP e impostos (art. 62, § 2º) "
  "também não foi alterada pela Reforma Tributária (EC 132/2023).")
H3("Decisões novas do STF (2025)")
callout("upd", [
    "- <b>ADI 6.085 (agosto/2025):</b> se a Casa revisora muda o <b>conteúdo</b> do projeto, ele <b>tem que voltar</b> à Casa "
    "iniciadora (art. 65, parágrafo único). Sem o retorno, o vício é formal e insanável. O STF manteve a norma por 18 meses para o Congresso refazer a votação.",
    "- <b>ADI 7.145 (outubro/2025):</b> é inconstitucional a lei nascida de emenda parlamentar sobre matéria reservada ao Chefe do "
    "Executivo. Também é inconstitucional a que aumenta despesa <b>sem estimativa de impacto orçamentário</b> (art. 113 do ADCT)."])
H3("Erros e imprecisões do material")
table([["Página", "O material diz", "O correto"],
       ["p. 20", "Um projeto pode ser aprovado \"sem jamais haver sido apreciado pelo <b>Senado</b>\".",
        "Erro de digitação. É \"sem passar pelo <b>Plenário</b>\": a comissão decide no lugar do Plenário, mas as duas Casas votam."],
       ["p. 36", "A comissão mista da MP é \"meramente opinativa\".",
        "O parecer não obriga o Plenário, mas é <b>obrigatório existir</b>. O relator não pode pular a comissão (ADI 4.029, 2012)."],
       ["p. 43", "A conversão da MP em lei \"supera\" a falta de urgência e faz a ADI perder o objeto.",
        "Posição mais segura hoje: a <b>lei de conversão não conserta os vícios da MP</b>. A ação segue e deve ser <b>aditada</b>."],
       ["p. 43", "Uma liminar em ADI suspende o prazo da MP.", "Sem base sólida. Não leve para a prova."],
       ["p. 33, nota 16", "\"já se admitiu <b>emenda</b>\" em direito penal favorável ao réu.",
        "É <b>medida provisória</b>: o STF admitiu MP penal que beneficia o réu (RE 254.818)."],
       ["p. 48", "O decreto autônomo é delegável \"aos ministros de estado\".",
        "Incompleto. Também ao <b>PGR</b> e ao <b>AGU</b> (art. 84, parágrafo único)."],
       ["p. 13", "Normas originárias da Constituição Estadual podem tratar de temas de iniciativa reservada.",
        "Controvertido. Na OAB, siga a regra: <b>a simetria vale</b> e a CE não tira a iniciativa do Governador."],
       ["p. 58", "PEC rejeitada pode voltar em sessão <b>extraordinária</b> do mesmo ano.",
        "Posição só doutrinária. A FGV cobra a letra: <b>não pode na mesma sessão legislativa</b>."]],
      [0.13, 0.40, 0.47])
H3("O que falta no material e foi acrescentado")
B("<b>Tema 917 do STF</b>: lei de iniciativa parlamentar que cria despesa não é inconstitucional só por isso.")
B("<b>Súmula 5 do STF superada</b>: a sanção não conserta o vício de iniciativa.")
B("<b>ADI 5.127</b>: os \"jabutis\" nas leis de conversão de MP.")
B("<b>Voto obrigatório não é cláusula pétrea.</b>")
B("<b>Mutação constitucional do art. 52, X</b> e da união homoafetiva.")

# =====================================================================
# CAPÍTULO I — FUNDAMENTOS
# =====================================================================
opener("I", "Capítulo I", "Os fundamentos",
       ["Antes de seguir a lei pela fábrica, é preciso saber onde ela mora: em que andar fica na pirâmide das normas, "
        "quem está acima dela e quem está ao lado.",
        "Este capítulo traz a hierarquia das leis, o conceito de processo legislativo e as classificações que a doutrina usa."],
       [("Hierarquia das leis", "c1-hier"), ("Conceito de processo legislativo", "c1-conc"),
        ("Classificações", "c1-class"), ("Flashcards do capítulo", "fc1")],
       "pyramid", "Cap. I · Fundamentos", "cap1")

H1("Hierarquia das leis", "c1-hier", kicker="Capítulo I · Material, item 1")
H2("Quem está acima de quem", "c1-hier-a", "media")
P("Quase tudo que está no art. 59 da Constituição tem o <b>mesmo nível hierárquico</b>: lei complementar, lei ordinária, "
  "lei delegada, medida provisória, decreto legislativo e resolução. Acima delas está apenas a <b>Constituição</b>, com as suas emendas.")
ill("A pirâmide das normas", 170, pyramid_fn,
    caption="Leis de entes diferentes (União, Estado, Município) não ficam em andares diferentes: cada uma vale no seu campo de competência.")
H2("Lei complementar x lei ordinária", "c1-hier-b", "alta")
P("Não existe hierarquia entre as duas. A diferença está só em dois pontos:")
B("<b>a matéria</b>: a Constituição diz expressamente quando o assunto exige lei complementar;")
B("<b>o quórum</b>: a lei complementar exige maioria absoluta.")
callout("ex", ["Uma LC tratou de um assunto que poderia ser tratado por lei ordinária. Depois, uma lei ordinária muda esse trecho. "
               "<b>Pode</b>: aquela LC era \"complementar só no nome\" (o STF chama de LC apenas formal).",
               "O caminho inverso <b>não pode</b>: lei ordinária tratando de assunto reservado à LC é <b>formalmente inconstitucional</b>."])
callout("fgv", ["\"Lei ordinária revogou dispositivo de lei complementar que tratava de matéria não reservada à LC.\" A resposta é: <b>válida</b>."])
H2("Leis de entes diferentes", "c1-hier-c", "media")
P("Uma lei federal não vale \"mais\" que uma lei municipal. Cada ente tem a sua competência. Se o Município legisla sobre "
  "interesse local, a lei municipal vale, mesmo que exista lei federal sobre o assunto.")
H2("Tratados internacionais", "c1-hier-d", "media")
table([["Tipo de tratado", "Status"],
       ["Tratado comum", "Lei ordinária"],
       ["Direitos humanos, sem o rito de emenda", "<b>Supralegal</b>: acima das leis e abaixo da Constituição. Por isso caiu a prisão do depositário infiel."],
       ["Direitos humanos, aprovado com 3/5 em dois turnos", "<b>Emenda constitucional</b> (art. 5º, § 3º)"]],
      [0.42, 0.58])
H2("Outros pontos do item", "c1-hier-e", "baixa")
B("<b>Normas constitucionais originárias</b> não têm hierarquia entre si, nem em relação ao ADCT. Não existe \"norma constitucional originária inconstitucional\".")
B("<b>Constituições Estaduais</b> ficam abaixo da Federal; <b>Leis Orgânicas municipais</b>, abaixo da Estadual.")
B("<b>Decreto regulamentar</b> fica abaixo da lei.")
callout("low", ["A discussão sobre tratados de direito tributário (art. 98 do CTN: supralegais ou com força de lei ordinária) e sobre a "
                "natureza dos regimentos internos dos tribunais quase não cai. Basta saber que o Regimento Interno do STF anterior a 1988 "
                "foi recepcionado com força de lei, o que justifica regras processuais como a do art. 331 do RISTF."])

H1("Conceito de processo legislativo", "c1-conc", kicker="Capítulo I · Material, item 2")
H2("O que é e por que importa", "c1-conc-a", "media")
P("O processo legislativo é o <b>conjunto de regras</b> (da Constituição, das leis e dos regimentos) para criar as normas "
  "que vêm direto da Constituição, os chamados <b>atos normativos primários</b>. As regras constitucionais do processo valem "
  "também para Estados, DF e Municípios.")
callout("key", ["Se a regra do processo não for seguida, a norma tem <b>inconstitucionalidade formal</b>: o problema está no "
                "<b>como</b> ela foi feita, não no conteúdo."])
B("O parlamentar tem <b>direito de participar de um processo regular</b>. Por isso pode impetrar <b>mandado de segurança</b> "
  "para corrigir um vício durante a tramitação (Capítulo V).")
B("As espécies do art. 59 são sete: emenda constitucional, lei complementar, lei ordinária, lei delegada, medida provisória, "
  "decreto legislativo e resolução.")
B("Decreto legislativo e resolução não têm o rito detalhado na Constituição; ele fica nos regimentos.")
B("Um ato pode ser <b>formalmente</b> primário (vem direto da Constituição) ou <b>materialmente</b> primário (o conteúdo se apoia "
  "direto na Constituição). Essa ideia serve para saber o que pode ser objeto de controle de constitucionalidade.")
B("As regras do processo das leis <b>não são cláusula pétrea</b> e podem mudar. O <b>processo de emenda</b>, sim, tem proteção implícita (Capítulo V).")

H1("Classificações", "c1-class", kicker="Capítulo I · Material, item 3")
H2("Quanto à participação do povo e quanto ao rito", "c1-class-a", "baixa")
table([["Critério", "Tipo", "Em palavras simples"],
       ["Participação do povo", "Autocrático", "O governante faz a lei sozinho."],
       ["", "Direto", "O próprio povo vota a lei."],
       ["", "Representativo", "O povo elege representantes que fazem a lei."],
       ["", "Semidireto", "Representantes, com consulta ao povo por plebiscito ou referendo. <b>É o modelo do Brasil.</b>"],
       ["Rito", "Ordinário", "Sem prazos rígidos. É o da lei ordinária."],
       ["", "Sumário", "Igual ao ordinário, mas com prazos: é a urgência do Presidente."],
       ["", "Especial", "Todas as espécies que não são lei ordinária: PEC, MP, lei delegada etc."]],
      [0.24, 0.2, 0.56])
callout("low", ["Basta reconhecer os termos. Alguns autores (André Ramos Tavares, Pedro Lenza) dividem o processo em cinco fases em vez de três; o conteúdo é o mesmo."])

flashcards("fc1", [
    ("Lei ordinária pode revogar um dispositivo de lei complementar?",
     "Pode, se o dispositivo tratar de matéria <b>não reservada</b> à LC: ela era complementar só no nome. Se a matéria for reservada à LC, não pode, e haveria inconstitucionalidade formal."),
    ("Uma lei federal vale mais do que uma lei municipal?",
     "Não. Não há hierarquia entre leis de entes diferentes. O conflito se resolve pela <b>competência</b> de cada ente."),
    ("Qual o status de um tratado de direitos humanos aprovado sem o rito de emenda?",
     "<b>Supralegal</b>: acima das leis, abaixo da Constituição. Se aprovado com 3/5 em dois turnos em cada Casa, equivale a emenda constitucional (art. 5º, § 3º)."),
    ("Desrespeitar uma regra do processo legislativo gera que tipo de vício?",
     "<b>Inconstitucionalidade formal</b>: o defeito está na forma de produção da norma, não no seu conteúdo."),
])

# =====================================================================
# CAPÍTULO II — INICIATIVA
# =====================================================================
opener("II", "Capítulo II", "A iniciativa",
       ["Toda lei começa com uma pergunta: <b>quem pode propor?</b> A Constituição dá a palavra a várias pessoas e órgãos, "
        "mas reserva alguns assuntos a donos certos.",
        "É o tema que mais cai deste material. Quando um projeto nasce da mão errada, nem a sanção do Presidente salva a lei."],
       [("Quem pode apresentar projeto", "c2-quem"), ("Espécies de iniciativa e a Casa de entrada", "c2-esp"),
        ("Iniciativa popular", "c2-pop"), ("Iniciativa privativa do Presidente", "c2-priv"),
        ("Tribunais, tributos e Ministério Público", "c2-trib"), ("Prazos e emendas parlamentares", "c2-emen"),
        ("Flashcards do capítulo", "fc2")],
       "doc", "Cap. II · A iniciativa", "cap2")

H1("Quem pode apresentar projeto", "c2-quem", kicker="Capítulo II · Material, item 4.1")
H2("Os legitimados do art. 61", "c2-quem-a", "alta")
P("Podem apresentar projeto de lei ordinária ou complementar:")
grid_cells = []
for t in ["Qualquer deputado ou senador", "Comissões da Câmara, do Senado ou do Congresso", "Presidente da República",
          "STF", "Tribunais Superiores", "Procurador-Geral da República", "Cidadãos (iniciativa popular)", "TCU, só sobre a própria organização"]:
    grid_cells.append(Paragraph('<font name="SYM" color="#A9874F">♦</font>  ' + t, ss["cell"]))
story.append(grid(grid_cells, 2, [("BACKGROUND", (0, 0), (-1, -1), CARD), ("LINEBELOW", (0, 0), (-1, -1), 0.4, RULE)]))
story.append(Spacer(1, 8))
B("<b>O TCU não está no art. 61</b>, mas tem iniciativa para leis sobre <b>a sua organização</b>, pelos arts. 73 e 96. Isso inclui o Ministério Público que atua junto a ele.")
callout("ex", ["Um deputado estadual propõe lei reorganizando os cargos do Tribunal de Contas do Estado. A lei é <b>inconstitucional</b>: a iniciativa é do próprio tribunal (ADI 3.223)."])
B("<b>Câmara e Senado</b> têm iniciativa da lei que fixa a remuneração dos seus próprios cargos.")
B("<b>Retirada do projeto</b>: quem apresentou pode pedir para retirá-lo, mas a Casa precisa <b>deferir</b>. Não é ato unilateral.")

H1("Espécies de iniciativa e a Casa de entrada", "c2-esp", kicker="Capítulo II · Material, itens 4.1.1 e 4.1.2")
H2("As três duplas de classificação", "c2-esp-a", "media")
table([["Dupla", "Primeira", "Segunda"],
       ["Parlamentar x extraparlamentar", "Dos membros do Congresso. É a regra.", "De quem está fora: Presidente, tribunais, PGR, cidadãos."],
       ["Geral x reservada", "Pode propor sobre quase tudo: parlamentares, Presidente e cidadãos. Ninguém tem iniciativa ilimitada.",
        "Só aquele órgão pode propor sobre o tema (privativa)."],
       ["Concorrente x vinculada", "Mais de um legitimado pode propor. Ex.: organização do MPU, pelo Presidente ou pelo PGR.",
        "O legitimado é <b>obrigado</b> a propor. Ex.: leis orçamentárias."]],
      [0.26, 0.37, 0.37])
callout("key", ["<b>Regra de ouro: o vício de iniciativa não se conserta com a sanção.</b> A antiga Súmula 5 do STF, que dizia o contrário, está <b>superada</b>. "
                "A matéria reservada proposta pela pessoa errada é nula, mesmo sancionada."])
callout("ex", ["Um deputado apresenta projeto criando cargos no Executivo. O Presidente gosta da ideia e sanciona. A lei continua <b>formalmente inconstitucional</b>."])
B("As regras de iniciativa da Constituição Federal valem também nas Constituições Estaduais, pelo princípio da simetria. Violá-las gera <b>inconstitucionalidade formal subjetiva</b> (o \"sujeito\" errado propôs).")
H2("Por qual Casa o projeto começa", "c2-esp-b", "alta")
table([["Quem propõe", "Onde começa"],
       ["Deputado", "Câmara"],
       ["Senador", "Senado"],
       ["Presidente, STF, Tribunais Superiores, PGR e cidadãos", "<b>Sempre na Câmara</b> (arts. 61, § 2º, e 64)"],
       ["Comissão mista do Congresso", "Alternadamente em uma Casa e na outra"]],
      [0.6, 0.4])
callout("mem", ["A <b>Câmara é a porta de entrada</b> de quem não é parlamentar."])

H1("Iniciativa popular", "c2-pop", kicker="Capítulo II · Material, item 4.1.3")
H2("Os três números", "c2-pop-a", "alta")
P("A iniciativa é do <b>cidadão</b> (o eleitor), não do \"povo\" em geral. O projeto é apresentado à <b>Câmara</b> e precisa reunir:")
ill("Iniciativa popular (art. 61, § 2º)", 96, popular_fn,
    caption="Exemplo real: a Lei da Ficha Limpa (LC 135/2010) nasceu de iniciativa popular.")
H2("Regras do projeto popular", "c2-pop-b", "alta")
B("Trata de <b>um só assunto</b>.")
B("<b>Não pode ser rejeitado por vício de forma</b>: a Câmara corrige a redação (Lei 9.709/98).")
B("<b>Não pode tratar de matéria de iniciativa reservada</b> nem propor emenda à Constituição Federal.")
B("Segue o rito da lei ordinária e <b>pode ser emendado e rejeitado</b> no mérito, como qualquer projeto.")
callout("fgv", ["A Constituição <b>Estadual</b> pode prever iniciativa popular para emenda à própria CE, ampliando o modelo federal (ADI 825, Informativo 921)."])

H1("Iniciativa privativa do Presidente", "c2-priv", kicker="Capítulo II · Material, item 4.1.4")
H2("A lista do art. 61, § 1º", "c2-priv-a", "altissima")
P("É o ponto que mais cai deste material. Só o Presidente pode propor leis que tratem de:")
table([["Tema", "O que entra"],
       ["Forças Armadas", "Fixar ou modificar os efetivos; militares, seu regime, promoções, remuneração e reserva."],
       ["Cargos públicos", "Criação de cargos, funções ou empregos na administração direta e autárquica, ou <b>aumento da remuneração</b>."],
       ["Territórios", "Organização administrativa e judiciária, matéria tributária e orçamentária, serviços públicos e pessoal."],
       ["Servidores da União", "Regime jurídico, provimento de cargos, estabilidade e aposentadoria."],
       ["MPU e DPU", "Organização do MPU e da DPU e <b>normas gerais</b> para os MPs e Defensorias dos Estados e do DF."],
       ["Estrutura do governo", "Criação e extinção de Ministérios e órgãos da administração."]],
      [0.26, 0.74], first_col_bold=True)
callout("key", ["<b>Princípio da simetria:</b> a mesma lista vale para o <b>Governador</b> e o <b>Prefeito</b> nas leis estaduais e municipais."])
H2("O que o STF decidiu", "c2-priv-b", "alta")
table([["Caso", "Resultado"],
       ["Lei parlamentar que <b>cria órgão público</b> (ADI 4.726)", "Inconstitucional"],
       ["Lei parlamentar que cria <b>conselho da sociedade civil</b> no Legislativo para fiscalizar o Executivo (Tema 1.040)", "Constitucional: não cria cargo no Executivo"],
       ["Lei parlamentar que cria <b>conselhos de fiscalização profissional</b> (ADI 3.428)", "Inconstitucional"],
       ["Emenda à Constituição do RJ com <b>revisão automática</b> dos salários dos servidores (ADI 3.848)", "Inconstitucional"]],
      [0.68, 0.32])
B("<b>Aumento de despesa</b> não é admitido em projeto de iniciativa exclusiva do Presidente (art. 63, I). A exceção são as emendas ao orçamento que seguem o art. 166, §§ 3º e 4º.")
B("A <b>Constituição Estadual</b> não pode tratar de assunto de iniciativa do Governador: seria um drible na iniciativa dele.")
callout("upd", ["<b>Tema 917 do STF</b> (falta no material e cai muito). Lei de iniciativa parlamentar que <b>cria despesa</b> para a Administração "
                "<b>não é inconstitucional só por isso</b>. Ela só invade a iniciativa do Executivo se mexer na <b>estrutura</b> ou nas "
                "<b>atribuições dos órgãos</b>, ou no <b>regime jurídico dos servidores</b>.",
                "No mesmo sentido, o Tema 1.326 (2024): as hipóteses de iniciativa reservada <b>não se interpretam de forma ampliada</b>."],
        title="ATUALIZAÇÃO · TEMA 917")
callout("ex", ["Um vereador propõe lei obrigando a instalar <b>câmeras de segurança nas escolas</b> municipais. A lei gera gasto, mas é "
               "<b>constitucional</b>: não cria cargo, não muda a estrutura de órgão, não trata de servidores."])
callout("corr", ["O material (p. 13) diz que normas <b>originárias</b> das Constituições Estaduais podem tratar de temas de iniciativa reservada. "
                 "A afirmação é controvertida. Na OAB, siga a regra geral: a simetria vale e a CE não pode tirar a iniciativa do Governador."])

H1("Tribunais, tributos e Ministério Público", "c2-trib", kicker="Capítulo II · Material, itens 4.1.5 a 4.1.7")
H2("Iniciativa dos tribunais", "c2-trib-a", "media")
B("<b>Estatuto da Magistratura</b>: lei complementar de iniciativa do <b>STF</b> (art. 93).")
B("STF, Tribunais Superiores e TJs propõem leis sobre número de membros dos tribunais, cargos e remuneração dos serviços auxiliares, "
  "subsídios dos juízes, criação e extinção de tribunais inferiores e organização judiciária (art. 96, II).")
B("A organização judiciária do Estado é de iniciativa do <b>TJ</b> (art. 125, § 1º).")
B("A <b>conta única de depósitos judiciais</b> é de iniciativa do Judiciário, não do Executivo.")
B("Lei de iniciativa parlamentar sobre <b>isenção de custas judiciais</b> é inconstitucional (ADI 3.629).")
H2("Matéria tributária: a pegadinha clássica", "c2-trib-b", "alta")
P("O art. 61, § 1º, II, \"b\" fala em \"matéria tributária\" como iniciativa do Presidente, mas esse trecho vale <b>só para os Territórios</b>.")
callout("key", ["Para União, Estados, DF e Municípios, a iniciativa em matéria tributária é <b>comum</b>. Deputado ou vereador pode propor lei que reduz ou cria tributo (STF, Tema 682)."])
callout("ex", ["Um vereador propõe isenção de IPTU para aposentados. <b>Não há vício de iniciativa.</b> Pode existir outro problema, como a falta de estimativa de impacto orçamentário, mas não esse."])
H2("Organização do Ministério Público", "c2-trib-c", "media")
table([["Matéria", "Quem propõe a lei"],
       ["Organização do <b>MPU</b>, incluindo o <b>MPDFT</b>", "Concorrente: Presidente <b>ou</b> PGR, no Congresso."],
       ["Organização do <b>MP Estadual</b>", "Concorrente: Governador <b>ou</b> PGJ. Dar iniciativa <b>privativa</b> ao Governador é inconstitucional (ADI 400)."],
       ["<b>Normas gerais</b> para os MPs dos Estados", "<b>Privativa do Presidente</b>"],
       ["Cargos, serviços auxiliares e remuneração do próprio MP", "<b>Privativa do próprio MP</b>"],
       ["<b>MP junto ao Tribunal de Contas</b>", "Lei ordinária de iniciativa do <b>Tribunal de Contas</b>"]],
      [0.45, 0.55])

H1("Prazos e emendas parlamentares", "c2-emen", kicker="Capítulo II · Material, itens 4.1.8 e 4.1.9")
H2("Ninguém fixa prazo para quem tem iniciativa reservada", "c2-emen-a", "media")
B("Nem o Legislativo nem o Judiciário podem fixar prazo para o Presidente ou o Governador apresentar projeto. A iniciativa é escolha política (ADI 4.052).")
B("O Judiciário pode apenas <b>declarar a mora</b>, por ADO ou mandado de injunção, sem obrigar o envio do projeto.")
B("A exceção são os prazos que a própria Constituição fixa, como os das leis orçamentárias.")
H2("Emenda parlamentar em projeto de iniciativa reservada", "c2-emen-b", "alta")
P("O Congresso <b>pode emendar e pode rejeitar</b> o projeto do Presidente, desde que a emenda cumpra duas condições:")
N(["<b>não aumentar a despesa</b> prevista;", "<b>ter pertinência temática</b>, ou seja, tratar do mesmo assunto do projeto."])
callout("key", ["Emenda fora do assunto é o <b>\"contrabando legislativo\"</b>, também chamado de <b>\"jabuti\"</b>: um tema estranho enfiado no meio do texto."])
callout("ex", ["O Governador envia projeto sobre a carreira dos professores. A Assembleia insere um artigo sobre o salário dos policiais. "
               "É <b>inconstitucional</b>, por falta de pertinência e por aumento de despesa (ADI 2.944; ADI 7.230, de 2024)."])
B("<b>Em MP vale o mesmo:</b> o \"jabuti\" na lei de conversão é proibido (ADI 5.127, de 2015). A emenda com relação ao tema é válida (ADI 6.928).")
B("<b>A sanção não conserta emenda viciada</b>, reforçado pela ADI 7.145, de outubro de 2025.")
B("<b>Exceção ao aumento de despesa:</b> as emendas ao orçamento (art. 166, §§ 3º e 4º), desde que indiquem de onde sai o dinheiro, por anulação de outra despesa.")
B("Também cabem emendas, com pertinência e sem aumento de despesa, em projetos sobre a organização dos serviços da Câmara, do Senado, dos tribunais e do MP.")

flashcards("fc2", [
    ("O Presidente sancionou lei de iniciativa parlamentar que criou cargos no Executivo. A sanção salvou a lei?",
     "Não. O <b>vício de iniciativa não é convalidado pela sanção</b>. A Súmula 5 do STF está superada."),
    ("Um vereador pode propor lei que concede isenção de IPTU?",
     "Pode. Matéria tributária tem iniciativa <b>comum</b>. A reserva do art. 61, § 1º, II, \"b\" vale só para os Territórios (Tema 682)."),
    ("Lei de vereador obriga câmeras nas escolas e gera gasto. É inconstitucional?",
     "Não (<b>Tema 917</b>). Criar despesa não basta. Seria inconstitucional se mexesse na estrutura ou nas atribuições dos órgãos, ou no regime dos servidores."),
    ("Quais são os números da iniciativa popular?",
     "<b>1%</b> do eleitorado nacional, distribuído por pelo menos <b>5 estados</b>, com no mínimo <b>0,3%</b> dos eleitores de cada um. É apresentada à Câmara."),
    ("Um projeto do STF começa em qual Casa?",
     "Na <b>Câmara</b>, a porta de entrada de quem não é parlamentar: Presidente, STF, Tribunais Superiores, PGR e cidadãos."),
    ("Quais os dois requisitos para emenda parlamentar a projeto de iniciativa reservada?",
     "<b>Pertinência temática</b> e <b>não aumentar a despesa</b> prevista. Exceção: emendas ao orçamento do art. 166, §§ 3º e 4º."),
    ("A Assembleia pode fixar prazo para o Governador enviar projeto de sua iniciativa?",
     "Não: fere a separação dos Poderes (ADI 4.052). O Judiciário só pode reconhecer a mora, por ADO ou mandado de injunção."),
    ("Quem propõe a lei de organização do MP Estadual?",
     "É <b>concorrente</b>: Governador ou Procurador-Geral de Justiça. Dar iniciativa privativa ao Governador é inconstitucional (ADI 400)."),
])

# =====================================================================
# CAPÍTULO III — VOTAÇÃO, SANÇÃO, VETO, PUBLICAÇÃO
# =====================================================================
opener("III", "Capítulo III", "Votação, sanção<br/>e veto",
       ["Proposto o projeto, começa o jogo político: as comissões opinam, os plenários votam, uma Casa revisa a outra e, no fim, "
        "o Presidente decide se assina ou se veta.",
        "Este capítulo traz os quóruns, o vaivém entre Câmara e Senado, os prazos do veto, a promulgação, a publicação e o regime de urgência."],
       [("Comissões e votação no Plenário", "c3-vot"), ("Sanção e veto", "c3-veto"),
        ("Promulgação e publicação", "c3-prom"), ("Regime de urgência do Presidente", "c3-urg"),
        ("Flashcards do capítulo", "fc3")],
       "seal", "Cap. III · Votação, sanção e veto", "cap3")

H1("Comissões e votação no Plenário", "c3-vot", kicker="Capítulo III · Material, itens 4.2 a 4.2.4")
P("A fase constitutiva tem dois atores: o <b>Congresso</b>, que discute e vota nas duas Casas, e o <b>Chefe do Executivo</b>, que sanciona ou veta.", "lead")
H2("Não existe aprovação por decurso de prazo", "c3-vot-a", "media")
P("O silêncio do Congresso <b>não aprova</b> nada. O único silêncio que vale é o do <b>Presidente</b>: depois de 15 dias úteis sem resposta, ocorre a <b>sanção tácita</b>.")
H2("As comissões", "c3-vot-b", "media")
B("O projeto passa pela <b>comissão temática</b>, que analisa o mérito (por exemplo, a Comissão de Saúde), e pela <b>CCJ</b>, que analisa a constitucionalidade.")
B("O parecer temático é <b>opinativo</b>: não obriga o Plenário.")
B("O parecer da CCJ é <b>terminativo</b>: se considerar o projeto inconstitucional, ele é arquivado. Se não for unânime, <b>1/10 dos membros da Casa</b> pode recorrer ao Plenário.")
callout("low", ["A regra da CCJ está no regimento interno, não na Constituição. A FGV pouco cobra."])
H2("Quórum de votação", "c3-vot-c", "alta")
B("<b>Lei ordinária:</b> maioria <b>simples</b>, a maioria dos <b>presentes</b>. A sessão só abre com a <b>maioria absoluta</b> presente (art. 47).")
B("<b>Lei complementar:</b> maioria <b>absoluta</b>, a maioria do <b>total de membros</b>.")
ill("Quantos votos são necessários?", 222, hemi_fn,
    caption="Cada ponto é uma cadeira. Lei ordinária: maioria dos presentes. Lei complementar: 257 e 41, não importa quantos estejam presentes.")
callout("ex", ["Estão presentes 300 deputados. A <b>lei ordinária</b> passa com 151 votos, a maioria desses 300. A <b>lei complementar</b> precisa de <b>257</b>."])
H2("O vaivém entre as duas Casas", "c3-vot-d", "alta")
ill("Casa iniciadora e Casa revisora", 150, bicameral_fn,
    caption="Rejeitado em qualquer das Casas, o projeto é arquivado.")
N(["A Casa iniciadora aprova e envia para a revisora. Se rejeitar, o projeto é arquivado.",
   "Se a revisora aprova <b>sem mudanças</b>, o projeto vai para sanção ou veto.",
   "Se a revisora aprova <b>com emendas</b>, ele volta à iniciadora, que vota <b>só as emendas</b> e dá a palavra final. A iniciadora \"manda mais\".",
   "Se a revisora rejeita, o projeto é arquivado."])
callout("upd", ["- Mudanças que <b>só corrigem a redação</b> não precisam voltar à iniciadora (ADI 7.442, 2024).",
                "- Mudanças de <b>conteúdo</b> precisam voltar. Sem o retorno, o vício formal é insanável (<b>ADI 6.085, agosto/2025</b>)."])
callout("key", ["<b>Princípio da irrepetibilidade (art. 67).</b> Projeto rejeitado só volta <b>na mesma sessão legislativa</b> (o mesmo ano legislativo) "
                "se houver proposta da <b>maioria absoluta</b> de qualquer das Casas. Por isso se chama irrepetibilidade <b>relativa</b>."])
B("<b>Autógrafo</b> é o documento com o texto final aprovado, que segue para o Presidente.")
H2("Deliberação conclusiva nas comissões (art. 58, § 2º, I)", "c3-vot-e", "baixa")
P("O regimento pode permitir que a comissão aprove o projeto <b>sem passar pelo Plenário</b>. Se 1/10 dos membros da Casa recorrer, o projeto vai ao Plenário.")
callout("corr", ["O material diz que o projeto pode ser aprovado \"sem jamais haver sido apreciado pelo <b>Senado</b>\". É erro: o certo é <b>Plenário</b>. As duas Casas continuam votando."])

H1("Sanção e veto", "c3-veto", kicker="Capítulo III · Material, item 4.2.5")
H2("O relógio do veto", "c3-veto-a", "altissima")
ill("Do recebimento à derrubada do veto (art. 66)", 120, veto_fn,
    caption="Depois da sanção tácita ou da derrubada: 48 h para o Presidente promulgar; senão, 48 h para o Presidente do Senado; depois, o Vice do Senado, obrigatoriamente.")
table([["Ato", "Prazo"],
       ["Presidente sanciona ou veta", "<b>15 dias úteis</b> do recebimento"],
       ["Comunicar os motivos do veto ao <b>Presidente do Senado</b>", "<b>48 horas</b>"],
       ["Congresso analisar o veto, em <b>sessão conjunta</b>", "<b>30 dias</b>"],
       ["Promulgar após sanção tácita ou veto derrubado", "48 h Presidente · 48 h Presidente do Senado · depois o Vice do Senado"]],
      [0.55, 0.45])
H2("Sanção", "c3-veto-b", "alta")
B("<b>Expressa:</b> o Presidente assina, concordando. <b>Tácita:</b> fica em silêncio por 15 dias úteis.")
B("<b>A sanção não é indispensável:</b> quando o veto é derrubado, a lei nasce sem sanção.")
H2("Veto: as características", "c3-veto-c", "altissima")
grid_cells = []
for t, s in [("Sempre expresso", "Não existe veto tácito. Silêncio é sanção."),
             ("Escrito e motivado", "As razões vão ao Presidente do Senado."),
             ("Irretratável", "Comunicado, não pode ser desfeito nem alterado."),
             ("Supressivo", "Só tira. O Presidente nunca acrescenta texto."),
             ("Só dispositivo inteiro", "Veto parcial: artigo, parágrafo, inciso ou alínea. Nunca uma palavra."),
             ("Político ou jurídico", "Interesse público ou inconstitucionalidade.")]:
    grid_cells.append([Label(t.upper(), 6.9, GOLD_L, space=1.2, after=0),
                       Spacer(1, 3),
                       Paragraph(s, ParagraphStyle("gy", fontName="G-I", fontSize=8.6, leading=11.6, textColor=SOFT))])
story.append(grid(grid_cells, 3, [("BACKGROUND", (0, 0), (-1, -1), CHAR), ("LINEAFTER", (0, 0), (-2, -1), 0.4, FAINT),
                                  ("LINEBELOW", (0, 0), (-1, -2), 0.4, FAINT)]))
story.append(Spacer(1, 8))
callout("ex", ["Por que o veto parcial não pode atingir uma palavra? Tirar o \"não\" de \"<i>não</i> será cobrada taxa\" inverteria o sentido da lei aprovada pelo Congresso."])
B("O <b>veto jurídico</b> é controle <b>preventivo</b> de constitucionalidade feito pelo Executivo.")
B("O Presidente <b>pode vetar até o texto que ele mesmo enviou</b>, mesmo sem mudanças no Congresso.")
B("O veto é um <b>ato composto</b>: a discordância do Presidente mais a comunicação fundamentada ao Presidente do Senado.")
B("O veto parcial não pode desfigurar o projeto nem tornar ilógico o que sobra.")
H2("Controle judicial do veto", "c3-veto-d", "media")
B("O Judiciário <b>não controla os motivos</b> do veto, jurídico ou político, porque é ato político.")
B("O Judiciário <b>controla o prazo</b>: veto feito depois dos 15 dias úteis é inválido, e a lei já estava sancionada tacitamente (ADPF 893, 2022).")
B("<b>Não existe \"novo veto\"</b> depois de sancionar e publicar: o Presidente não pode republicar a lei com vetos adicionais (ADPF 714, Informativo 1005).")
H2("Derrubada do veto", "c3-veto-e", "altissima")
B("Exige <b>maioria absoluta dos deputados (257) E dos senadores (41)</b>, em <b>sessão conjunta</b>.")
B("A votação é <b>aberta</b> desde a EC 76/2013. Antes era secreta, e a FGV gosta de explorar a mudança.")
B("O Congresso <b>pode derrubar só parte</b> do veto.")
B("Passados os 30 dias, o veto <b>tranca a pauta da sessão conjunta</b>, e não a da Câmara nem a do Senado.")
B("Veto mantido: a matéria é arquivada e vale a irrepetibilidade relativa do art. 67.")
B("No <b>veto parcial</b>, a parte sancionada pode ser promulgada e publicada logo, sem esperar a análise do veto (Tema 595).")
callout("fgv", ["\"O Presidente vetou a expressão 'exceto servidores' de um artigo.\" A resposta é: <b>inconstitucional</b>. Veto parcial não atinge palavra ou expressão isolada."])

H1("Promulgação e publicação", "c3-prom", kicker="Capítulo III · Material, item 4.3")
H2("Promulgação: a certidão de nascimento", "c3-prom-a", "media")
P("A lei <b>nasce</b> com a sanção (ou com a derrubada do veto). A promulgação <b>atesta</b> que ela existe e lhe dá força executória.")
B("Em regra é feita pelo <b>Presidente</b>. Na sanção expressa, sanção e promulgação acontecem no mesmo ato.")
B("Na sanção tácita e no veto derrubado, se o Presidente não promulgar em 48 h, promulga o Presidente do Senado; depois, o Vice do Senado.")
B("É do próprio Legislativo, originariamente: <b>emenda constitucional</b> (Mesas da Câmara <b>e</b> do Senado), <b>decreto legislativo</b> (Presidente do Senado) e <b>resolução</b> (Presidente da Casa).")
callout("mem", ["O Legislativo promulga em alguns casos, mas <b>nunca sanciona</b>."])
H2("Publicação: o aviso a todos", "c3-prom-b", "media")
B("É a <b>condição para a lei produzir efeitos</b>. Hoje é feita no Diário Oficial.")
B("A Constituição <b>não fixa prazo</b> para publicar.")
B("Se a lei não disser nada, entra em vigor <b>45 dias</b> depois de publicada (art. 1º da LINDB). Esse período se chama <i>vacatio legis</i>.")
H2("Existência, validade, vigência, eficácia e efetividade", "c3-prom-c", "baixa")
table([["Conceito", "Em palavras simples"],
       ["Existência", "A lei existe a partir da sanção ou da derrubada do veto. Para alguns autores, só depois da promulgação."],
       ["Validade", "A lei está de acordo com a Constituição, na forma e no conteúdo."],
       ["Vigência", "A lei já pode ser aplicada. Começa na publicação ou no fim da <i>vacatio legis</i>."],
       ["Eficácia", "A lei produz efeitos na prática."],
       ["Efetividade", "A lei atinge o resultado que se esperava na sociedade."]],
      [0.24, 0.76], first_col_bold=True)

H1("Regime de urgência do Presidente", "c3-urg", kicker="Capítulo III · Material, item 5 · art. 64")
H2("O processo sumário", "c3-urg-a", "alta")
P("A única diferença para o processo ordinário são os <b>prazos</b>. Só o Presidente pode pedir, e <b>só para projetos dele</b>, de iniciativa privativa ou comum.")
ill("Os prazos da urgência constitucional", 92, urg_fn)
callout("fgv", ["Não confunda as pautas trancadas: a <b>urgência</b> tranca a pauta <b>da Casa</b>; o <b>veto</b> tranca a pauta <b>da sessão conjunta</b>.",
                "O Presidente pede urgência para um projeto de Código? <b>Não pode</b>: Código não admite urgência constitucional."])

flashcards("fc3", [
    ("Qual o prazo para sancionar ou vetar? A quem vão os motivos do veto?",
     "<b>15 dias úteis</b> do recebimento. Os motivos vão ao <b>Presidente do Senado</b>, em 48 horas."),
    ("Existe veto tácito?",
     "Não. O silêncio do Presidente por 15 dias úteis gera <b>sanção tácita</b>. O veto é sempre expresso, escrito e motivado."),
    ("O Presidente pode vetar só a palavra \"não\" de um artigo?",
     "Não. O veto parcial abrange <b>texto integral</b> de artigo, parágrafo, inciso ou alínea."),
    ("Qual o quórum para derrubar um veto?",
     "<b>Maioria absoluta</b> dos deputados (257) e dos senadores (41), em <b>sessão conjunta</b> e voto aberto (EC 76/2013)."),
    ("Passados 30 dias sem análise do veto, qual pauta tranca?",
     "A da <b>sessão conjunta</b> do Congresso. Não tranca a pauta da Câmara nem a do Senado."),
    ("O Senado mudou o conteúdo de um projeto da Câmara e o mandou direto à sanção. Há problema?",
     "Sim: <b>vício formal insanável</b>. Mudança de conteúdo volta à Casa iniciadora (ADI 6.085, 2025). Só ajuste de redação dispensa o retorno."),
    ("Regime de urgência: quais os prazos e qual pauta tranca?",
     "<b>45 dias</b> na Câmara e <b>45</b> no Senado, mais <b>10</b> para a Câmara votar emendas. Tranca a pauta da própria Casa. Não corre no recesso nem vale para Códigos."),
    ("Lei sem prazo de vigência expresso entra em vigor quando?",
     "<b>45 dias</b> depois de publicada (art. 1º da LINDB)."),
])

# =====================================================================
# CAPÍTULO IV — ESPÉCIES NORMATIVAS
# =====================================================================
opener("IV", "Capítulo IV", "As espécies<br/>normativas",
       ["Nem toda norma nasce pelo caminho comum. A emenda à Constituição exige mais votos, a medida provisória nasce pronta "
        "na mesa do Presidente, a lei delegada depende de autorização do Congresso.",
        "Aqui estão as sete espécies do art. 59 e o decreto autônomo. A medida provisória é, de longe, o tema mais cobrado do material."],
       [("Lei ordinária e lei complementar", "c4-lolc"), ("Emenda à Constituição", "c4-pec"),
        ("Medidas provisórias", "c4-mp"), ("Lei delegada", "c4-ld"),
        ("Decreto legislativo, resolução e decreto autônomo", "c4-dl"), ("Flashcards do capítulo", "fc4")],
       "hourglass", "Cap. IV · Espécies normativas", "cap4")

H1("Lei ordinária e lei complementar", "c4-lolc", kicker="Capítulo IV · Material, itens 6 e 7")
H2("Lei ordinária", "c4-lolc-a", "media")
P("É a lei comum. Trata de <b>tudo o que a Constituição não reservou</b> a outra espécie. É aprovada por maioria simples, com a maioria absoluta presente para abrir a sessão.")
H2("Lei complementar", "c4-lolc-b", "alta")
P("A Constituição reservou à lei complementar temas que quis deixar mais estáveis. A diferença para a lei ordinária está só em dois pontos: a <b>matéria reservada</b> e o quórum de <b>maioria absoluta</b>.")
B("Lei ordinária sobre matéria de LC é <b>formalmente inconstitucional</b>. LC sobre matéria de lei ordinária é válida, mas pode ser alterada por lei ordinária.")
B("Lei ordinária anterior a 1988 sobre tema hoje reservado à LC foi recebida <b>como LC</b>, e só outra LC pode alterá-la. Exemplos: o <b>CTN</b> e a <b>Lei 4.320/64</b>.")
B("O conflito entre as duas se resolve pela <b>matéria</b>, não pela hierarquia.")
B("Tratado comum não pode tratar de matéria de LC, porque tem status de lei ordinária.")
callout("key", ["A <b>Constituição Estadual não pode criar novas exigências de LC</b> além das da Constituição Federal (ADI 5.003, Informativo 962). "
                "A CE de Santa Catarina exigia LC para o regime dos servidores, a organização da PM, o sistema de educação e plebiscito; foi declarada inconstitucional. "
                "O material avisa que há julgado antigo em sentido contrário (Informativo 790), mas vale o da ADI 5.003."])

H1("Emenda à Constituição", "c4-pec", kicker="Capítulo IV · Material, item 8.1 · art. 60")
H2("Quem propõe e como se aprova", "c4-pec-a", "altissima")
table([["Etapa", "Regra"],
       ["Quem propõe (lista fechada)", "<b>1/3 da Câmara</b> (171) ou <b>1/3 do Senado</b> (27) · <b>Presidente</b> · <b>mais da metade das Assembleias</b> (14 de 27, contando a Câmara Legislativa do DF), cada uma pela maioria simples dos membros"],
       ["Quem não propõe", "Cidadãos, Municípios, um deputado sozinho, o STF"],
       ["Votação", "<b>Dois turnos em cada Casa</b>, com <b>3/5 dos membros</b> em cada turno: <b>308 deputados</b> e <b>49 senadores</b>"],
       ["Promulgação", "Pelas <b>Mesas da Câmara e do Senado</b>, com número de ordem. <b>Sem sanção nem veto</b>"],
       ["Rejeitada ou prejudicada", "Não volta na <b>mesma sessão legislativa</b>, em hipótese alguma: irrepetibilidade <b>absoluta</b>"],
       ["Quando não pode haver emenda", "Durante <b>intervenção federal</b>, <b>estado de defesa</b> ou <b>estado de sítio</b>"]],
      [0.28, 0.72], first_col_bold=True)
callout("fgv", ["Diferença que cai: na <b>lei</b>, o projeto rejeitado pode voltar no mesmo ano com a maioria absoluta (irrepetibilidade relativa). Na <b>PEC</b>, não existe essa saída."])
H2("Decisões do STF sobre PEC", "c4-pec-b", "media")
B("A Constituição Estadual não pode exigir quórum diferente de 3/5 para as emendas a ela. A de Rondônia exigia 2/3 e caiu (ADI 6.453, Informativo 1043).")
B("Mudar a <b>posição</b> de um dispositivo entre os turnos, sem mudar o conteúdo, não gera vício. Foi o que o STF decidiu na <b>ADI 2.135, em novembro de 2024</b>, ao validar a EC 19/98: "
  "acabou a exigência de Regime Jurídico Único para os servidores, com efeitos daqui para frente e sem mudar o regime de quem já é servidor. Essa decisão também cai em Direito Administrativo.")

H1("Medidas provisórias", "c4-mp", kicker="Capítulo IV · Material, item 8.2 · art. 62")
P("A medida provisória é o tema mais cobrado deste material. Vale estudar cada item com calma.", "lead")
H2("O que é e de onde veio", "c4-mp-a", "alta")
P("É um ato do Presidente, com <b>força de lei</b>, para casos de <b>relevância E urgência</b>, que deve ser enviado <b>de imediato</b> ao Congresso. "
  "Substituiu o antigo <b>decreto-lei</b> e se inspira no modelo italiano, que é parlamentarista. A <b>EC 32/2001</b> criou os limites atuais e acabou com as reedições sem fim.")
callout("low", ["A crítica de Nelson Nery Jr. (a MP seria típica do parlamentarismo, onde seu mau uso derruba o Primeiro-Ministro) é só contexto histórico."])
H2("O que a MP não pode tratar", "c4-mp-b", "altissima")
P("Use o macete <b>NA·DI·PE·PRO·JU·OR·PO·CO·PE</b> (art. 62, § 1º):")
tiles = [("NA", "Nacionalidade e cidadania"), ("DI", "Direitos políticos, partidos e direito eleitoral"),
         ("PE", "Direito penal"), ("PRO", "Processo penal e processo civil"),
         ("JU", "Organização do Judiciário e do MP, carreira e garantias"), ("OR", "Orçamento: PPA, LDO, LOA, créditos (salvo extraordinário)"),
         ("PO", "Poupança: detenção ou sequestro de bens e ativos"), ("CO", "Matéria de lei complementar"),
         ("PE", "Projeto pendente de sanção ou veto")]
cells = []
for big, small in tiles:
    cells.append([Paragraph('<font name="BD" size="21" color="#D9C59C">%s</font>' % big,
                            ParagraphStyle("tb", fontName="BD", fontSize=21, leading=24, alignment=TA_CENTER)),
                  Paragraph(small, ParagraphStyle("ts", fontName="UI", fontSize=7.6, leading=9.8, textColor=SOFT, alignment=TA_CENTER))])
story.append(KeepTogether([grid(cells, 3, [("BACKGROUND", (0, 0), (-1, -1), CHAR), ("LINEAFTER", (0, 0), (-2, -1), 0.4, FAINT),
                                           ("LINEBELOW", (0, 0), (-1, -2), 0.4, FAINT)])]))
story.append(Spacer(1, 8))
B("<b>Penal benéfica:</b> o STF admitiu MP penal que <b>beneficia</b> o réu (RE 254.818).")
B("<b>Crédito extraordinário</b> por MP é permitido, para guerra, comoção interna ou calamidade (art. 167, § 3º).")
B("<b>Poupança</b> é o \"trauma do Plano Collor\": o confisco de 1990 explica a proibição.")
B("Também não pode: matéria de competência <b>exclusiva</b> do Congresso ou das Casas, nem matéria de <b>iniciativa reservada</b> a outros Poderes.")
callout("key", ["<b>O que a MP pode tratar:</b> direito tributário, civil, do trabalho e direitos individuais. "
                "<b>Meio ambiente</b>, só para proteger: MP que reduz a proteção, como a que diminui unidade de conservação, é inconstitucional, por limite implícito (ADI 4.717)."])
callout("corr", ["A nota 16 do material diz que \"já se admitiu <b>emenda</b>\" em matéria penal favorável ao réu. O certo é <b>medida provisória</b>."])
H2("Como a MP tramita", "c4-mp-c", "alta")
ill("O caminho da MP no Congresso", 96, flow_fn([
    ("Presidente edita", "efeito imediato, com força de lei", True),
    ("Comissão mista", "parecer obrigatório, mas não vinculante", False),
    ("Câmara", "vota primeiro, em sessão separada", True),
    ("Senado", "vota depois, em sessão separada", True)]))
N(["<b>Aprovada sem mudanças:</b> o Presidente da Mesa do Congresso promulga. Não há sanção, porque o texto já é do Presidente.",
   "<b>Aprovada com mudanças:</b> vira <b>projeto de lei de conversão</b> e vai para sanção ou veto. Enquanto isso, a MP continua valendo como foi editada (§ 12).",
   "<b>Rejeitada</b>, expressa ou tacitamente (por perda do prazo): perde os efeitos <b>desde o início</b> (<i>ex tunc</i>)."])
callout("corr", ["O material chama a comissão mista de \"meramente opinativa\". O parecer <b>não obriga</b> o Plenário, mas é <b>obrigatório existir</b>: "
                 "o relator não pode pular a comissão e levar a MP direto ao Plenário (ADI 4.029, 2012)."])
H2("Prazo de eficácia e trancamento da pauta", "c4-mp-d", "altissima")
ill("O relógio da medida provisória", 126, mp_fn,
    caption="O prazo para no recesso do Congresso: de 18 a 31 de julho e de 23 de dezembro a 1º de fevereiro.")
table([["Prazo", "O que acontece"],
       ["<b>45 dias</b> da publicação", "A MP entra em regime de urgência e <b>tranca a pauta da Casa</b> onde estiver."],
       ["<b>60 + 60 dias</b>", "Prazo de vida da MP. A prorrogação é automática e única."]],
      [0.3, 0.7])
B("Antes da EC 32/2001, o prazo era de 30 dias e a MP podia ser reeditada sem limite (<b>Súmula Vinculante 54</b>).")
callout("key", ["<b>O trancamento é parcial (MS 27.931).</b> Ficam travados só os projetos de <b>lei ordinária</b> sobre temas que uma MP poderia tratar. "
                "A Casa continua votando PEC, lei complementar, resolução, decreto legislativo e lei ordinária sobre temas proibidos à MP."])
B("Se a Câmara demorou, a MP chega ao Senado <b>já trancando a pauta</b>. Não há nova contagem de 45 dias. Se o Senado emendar, a volta à Câmara também tranca a pauta dela.")
callout("ex", ["Uma MP é publicada em 1º de março. Por volta de 15 de abril, sem votação, a pauta da Câmara tranca. "
               "Sem conversão, a MP morre em cerca de 120 dias, descontado o recesso."])
H2("Se a MP cair: o decreto legislativo", "c4-mp-e", "alta")
B("O Congresso tem <b>60 dias</b> para editar um <b>decreto legislativo</b> regulando as relações jurídicas que nasceram enquanto ela valeu.")
B("Se não editar, as relações <b>já constituídas</b> durante a vigência continuam regidas pela MP (§ 11).")
callout("ex", ["Uma MP permitiu que empresas abrissem centros aduaneiros. Várias empresas <b>só protocolaram o pedido</b>, e a MP caiu. "
               "O protocolo <b>não</b> é relação jurídica constituída: elas não têm direito à análise pela MP (ADPF 216). "
               "Quem <b>já tinha recebido</b> a autorização continua com ela."])
H2("Reedição", "c4-mp-f", "alta")
B("É proibido reeditar, <b>na mesma sessão legislativa</b>, MP <b>rejeitada</b> ou que <b>perdeu a eficácia</b> pelo prazo (§ 10).")
B("Vale também para o <b>conteúdo</b>: nova MP com o mesmo conteúdo é reedição disfarçada (ADI 5.717, Informativo 935).")
callout("ex", ["A MP 886/2019 tentou de novo levar a demarcação de terras indígenas para o Ministério da Agricultura. "
               "O Congresso já tinha rejeitado isso na MP 870, no mesmo ano. Foi declarada inconstitucional (ADI 6.062, Informativo 946)."])
B("No ano legislativo seguinte, pode. E também não pode editar MP sobre matéria de <b>projeto de lei rejeitado</b> na mesma sessão legislativa (art. 67).")
H2("O Judiciário controla a relevância e a urgência?", "c4-mp-g", "alta")
B("<b>Em regra, não</b>: é juízo político do Presidente, controlado pelo Congresso.")
B("<b>Excepcionalmente, sim</b>, quando a falta de urgência é <b>evidente</b> (ADI 5.599). Exemplos: MP que mudava a ação rescisória a favor do poder público (ADI 1.910); "
  "MP que esvaziou leis de apoio à cultura logo depois de o Congresso derrubar vetos sobre elas (ADI 7.232, 2022).")
B("Em MP de matéria tipicamente financeira e tributária, prevalece em regra o juízo do Executivo (ADI 1.055).")
B("A MP <b>pode ser objeto de ADI</b>, porque já é norma em vigor.")
callout("corr", ["O material diz que a conversão em lei \"supera\" o vício e faz a ADI perder o objeto, e que uma liminar suspende o prazo da MP. "
                 "A posição mais segura é que <b>a lei de conversão não conserta os vícios da MP</b> e a ADI deve ser <b>aditada</b>. "
                 "A suspensão do prazo por liminar não tem base sólida."])
H2("MP nos Estados e Municípios", "c4-mp-h", "media")
B("<b>Estados</b> podem ter MP se a Constituição Estadual previr, seguindo o modelo federal.")
B("<b>Municípios</b>: a doutrina (Alexandrino) admite, se a Lei Orgânica previr.")
H2("MP e tributos", "c4-mp-i", "alta")
B("MP pode tratar de tributo, exceto do que exige <b>lei complementar</b>.")
B("<b>Regra do § 2º:</b> MP que <b>cria ou aumenta imposto</b> só produz efeitos no ano seguinte se for <b>convertida em lei até 31/12</b> do ano em que foi editada.")
B("Ficam fora os impostos que não seguem a anterioridade anual: <b>II, IE, IPI, IOF e o imposto extraordinário de guerra</b>.")
B("A regra vale só para <b>impostos</b>. Nas <b>contribuições</b>, a noventena conta da publicação da MP.")
callout("ex", ["Uma MP de novembro de 2026 aumenta o Imposto de Renda. Convertida até 31/12/2026, vale em 2027. "
               "Se a conversão só ocorrer em fevereiro de 2027, o aumento só vale em <b>2028</b>."])
H2("MP e a lei anterior; MP x lei delegada", "c4-mp-j", "media")
P("A MP <b>não revoga</b> a lei anterior: <b>suspende</b>. Convertida, a <b>lei de conversão</b> revoga a lei antiga. Se a MP cair, a lei antiga volta a valer.")
table([["", "Medida provisória", "Lei delegada"],
       ["Autorização do Congresso", "Não precisa", "Precisa, por <b>resolução</b>"],
       ["Relevância e urgência", "Exige", "Não exige"],
       ["Duração", "Temporária: 60 + 60 dias", "Sem prazo de validade"],
       ["Proibições", "Art. 62, § 1º", "Art. 68, § 1º (não são idênticas)"]],
      [0.3, 0.35, 0.35], first_col_bold=True)

H1("Lei delegada", "c4-ld", kicker="Capítulo IV · Material, item 8.3 · art. 68")
H2("Como funciona", "c4-ld-a", "media")
P("O Presidente <b>pede</b> a delegação, e o Congresso concede por <b>resolução</b>, que define o conteúdo e os limites. Delegação genérica, um \"cheque em branco\", é inconstitucional.")
H3("O que não pode ser delegado")
B("Atos de competência <b>exclusiva</b> do Congresso e <b>privativa</b> da Câmara ou do Senado.")
B("Matéria de <b>lei complementar</b>.")
B("Organização do <b>Judiciário e do MP</b>, carreira e garantias de seus membros.")
B("<b>Nacionalidade, cidadania e direitos individuais, políticos e eleitorais</b>.")
B("<b>PPA, diretrizes orçamentárias e orçamentos</b>.")
table([["Delegação", "Como funciona"],
       ["Típica (a regra)", "O Presidente elabora, promulga e publica sozinho."],
       ["Atípica", "A resolução exige que o Congresso vote o projeto: <b>votação única, sem emendas</b>. Aprova ou rejeita por inteiro."]],
      [0.28, 0.72], first_col_bold=True)
B("O Presidente <b>pode desistir</b> e não editar a lei delegada.")
B("O Congresso <b>pode legislar sobre o tema</b> mesmo durante o prazo, ou <b>revogar a delegação</b>.")
B("Se o Presidente exceder os limites, o Congresso <b>susta</b> o ato por decreto legislativo (art. 49, V). O ato de sustação pode ser controlado pelo STF.")

H1("Decreto legislativo, resolução e decreto autônomo", "c4-dl", kicker="Capítulo IV · Material, itens 8.4 a 8.6")
H2("Decreto legislativo", "c4-dl-a", "media")
P("Ato do Congresso para matérias da sua <b>competência exclusiva</b> (art. 49). <b>Não tem sanção</b>, é aprovado por <b>maioria simples</b> e "
  "<b>promulgado pelo Presidente do Senado</b>. Principais usos:")
B("aprovar <b>tratados</b> que gerem encargos ao patrimônio nacional;")
B("autorizar o Presidente a <b>declarar guerra</b> e celebrar a paz;")
B("autorizar o Presidente e o Vice a <b>sair do país por mais de 15 dias</b>;")
B("<b>aprovar</b> estado de defesa e intervenção federal; <b>autorizar</b> estado de sítio;")
B("<b>sustar atos do Executivo</b> que exorbitem do poder regulamentar ou da delegação;")
B("fixar os <b>subsídios</b> de parlamentares, Presidente, Vice e Ministros;")
B("<b>julgar as contas</b> do Presidente; convocar <b>plebiscito</b> e autorizar <b>referendo</b>; regular os efeitos de MP rejeitada.")
callout("mem", ["Atenção aos verbos: estado de defesa e intervenção são <b>aprovados</b> depois; o estado de sítio é <b>autorizado</b> antes."])
H2("Resoluções", "c4-dl-b", "media")
table([["Matéria", "Quem decide"],
       ["Autorizar, por <b>2/3</b>, processo contra Presidente, Vice e Ministros", "Câmara"],
       ["Regimento interno", "Cada Casa"],
       ["Julgar o Presidente por crime de responsabilidade (e ministros do STF, PGR, AGU, CNJ, CNMP)", "Senado"],
       ["Suspender lei declarada inconstitucional pelo STF (art. 52, X)", "Senado"],
       ["Delegar poderes ao Presidente (lei delegada)", "Congresso"],
       ["Tomar as contas do Presidente não prestadas em 60 dias", "Câmara"]],
      [0.74, 0.26])
B("Promulgação: pelo Presidente da Casa. Resolução do Congresso: pelo <b>Presidente do Senado</b>.")
H2("Decreto autônomo (art. 84, VI)", "c4-dl-c", "alta")
P("O Presidente pode, <b>sem lei</b>:")
B("<b>extinguir cargos ou funções VAGOS</b>;")
B("dispor sobre <b>organização e funcionamento</b> da administração federal, <b>sem aumentar despesa</b> nem <b>criar ou extinguir órgãos</b>.")
callout("corr", ["O material diz que é delegável só aos Ministros. Pode ser delegado aos <b>Ministros, ao PGR e ao AGU</b> (art. 84, parágrafo único)."])
callout("ex", ["Um decreto que extingue cargos <b>ocupados</b> é inválido. Para isso é preciso <b>lei</b>. Esse tema também cai em Direito Administrativo."])

flashcards("fc4", [
    ("Qual o quórum e quantos turnos tem uma PEC?",
     "<b>3/5 dos membros</b> (308 deputados e 49 senadores), em <b>dois turnos em cada Casa</b>. Promulgação pelas Mesas, sem sanção."),
    ("Cidadãos podem propor emenda à Constituição Federal?",
     "Não. Propõem: 1/3 da Câmara ou do Senado, o Presidente e mais da metade das Assembleias. A CE pode prever iniciativa popular para emenda estadual (ADI 825)."),
    ("MP pode tratar de direito penal?",
     "Em regra, <b>não</b> (art. 62, § 1º, I, \"b\"). O STF admitiu MP penal <b>benéfica</b> ao réu."),
    ("Quando a MP tranca a pauta e quando morre?",
     "Tranca no <b>45º dia</b>, só para projetos de lei ordinária sobre temas possíveis de MP. Vive <b>60 + 60 dias</b>, com o prazo parado no recesso. Sem conversão, perde a eficácia desde a edição."),
    ("MP de novembro aumenta o IR e só é convertida em fevereiro. Quando o aumento vale?",
     "Só no ano seguinte ao da conversão. Para impostos, a conversão tem que ocorrer até 31/12 do ano da edição (exceto II, IE, IPI, IOF e imposto de guerra)."),
    ("MP rejeitada em março pode ser reeditada em outubro do mesmo ano?",
     "Não: é vedada a reedição na <b>mesma sessão legislativa</b> (art. 62, § 10). No ano seguinte, pode."),
    ("Decreto autônomo pode extinguir cargos ocupados?",
     "Não. Só cargos e funções <b>vagos</b>. Também organiza a administração, sem aumentar despesa nem criar ou extinguir órgãos."),
    ("Na lei delegada atípica, o Congresso pode emendar o projeto?",
     "Não. É <b>votação única, sem emendas</b>: aprova ou rejeita por inteiro."),
])

# =====================================================================
# CAPÍTULO V — CONTROLE E MUDANÇA DA CONSTITUIÇÃO
# =====================================================================
opener("V", "Capítulo V", "Controle e mudança<br/>da Constituição",
       ["A Constituição precisa mudar sem se romper. Ela pode ser emendada, mas tem um núcleo que nenhuma maioria pode abolir: as cláusulas pétreas.",
        "Este capítulo mostra como o Judiciário vigia o processo legislativo, as formas de mudar a Constituição e os limites desse poder."],
       [("Demais entes e controle judicial", "c5-ctrl"), ("Mutação e revisão", "c5-mut"),
        ("Reforma e seus limites", "c5-ref"), ("Cláusulas pétreas", "c5-pet"),
        ("Controle da emenda e direito adquirido", "c5-ctrl2"), ("Flashcards do capítulo", "fc5")],
       "temple", "Cap. V · Controle e mudança da Constituição", "cap5")

H1("Demais entes e controle judicial", "c5-ctrl", kicker="Capítulo V · Material, itens 9 e 10")
H2("O processo nos Estados e Municípios", "c5-ctrl-a", "media")
P("Pela <b>simetria</b>, as <b>regras básicas</b> do modelo federal são obrigatórias para os outros entes, principalmente a reserva de iniciativa, "
  "os quóruns de emenda e os limites ao poder de emenda. Como as Assembleias e as Câmaras Municipais têm uma Casa só, as regras de \"Casa revisora\" não se aplicam a elas.")
H2("Controle judicial durante a tramitação", "c5-ctrl-b", "alta")
ill("O controle preventivo pelo Judiciário", 96, flow_fn([
    ("Parlamentar", "só o da Casa onde o projeto tramita", True),
    ("Mandado de segurança", "não cabe ADI: ainda não há norma", False),
    ("STF", "no processo federal, julga originariamente", True)]),
    caption="Aprovado o projeto, o mandado de segurança perde o objeto e o parlamentar perde a legitimidade.")
B("Não podem impetrar: partido sozinho, cidadão, OAB.")
B("O Judiciário analisa <b>só vício formal</b>: desrespeito às regras <b>constitucionais</b> do processo.")
B("<b>Não analisa o conteúdo</b> de projeto de lei (MS 32.033). Se a lei for aprovada, cabe ADI depois.")
B("<b>Exceção:</b> PEC tendente a abolir cláusula pétrea. A própria votação já é proibida, então o MS pode atacá-la.")
callout("key", ["<b>Regimento interno não é controlado pelo Judiciário.</b> Briga sobre interpretação do regimento é <b>interna corporis</b> (Tema 1.120). "
                "Também é interna corporis a adoção do rito de urgência regimental (ADI 6.968). Só cabe controle se houver violação da Constituição."])
callout("fgv", ["Na <b>2ª fase</b> de Constitucional, o mandado de segurança do parlamentar no STF contra PEC tendente a abolir cláusula pétrea é peça clássica."])

H1("Mutação e revisão", "c5-mut", kicker="Capítulo V · Material, itens 11, 11.1.1 e 11.1.2")
H2("Por que a Constituição muda", "c5-mut-a", "baixa")
P("A Constituição precisa acompanhar a sociedade sem se romper. Ela é <b>rígida</b>, mais difícil de alterar que uma lei, e é isso que garante a sua <b>supremacia</b>. "
  "Há duas formas de mudança: a <b>formal</b> (reforma por emendas, e a revisão) e a <b>informal</b> (mutação).")
callout("low", ["José Afonso da Silva defende iniciativa popular de PEC federal por analogia ao art. 61, § 2º. A posição majoritária, que vale na prova, é que <b>não cabe</b>."])
H2("Mutação constitucional", "c5-mut-b", "media")
P("O <b>texto</b> continua o mesmo, mas a <b>interpretação</b> muda. É obra do chamado \"poder constituinte difuso\". "
  "A nova interpretação tem que <b>caber nas palavras</b> do texto; se não couber, é só uma interpretação inconstitucional.")
mt = Table([
    [Paragraph('<font name="UI-SB" size="7" color="#A9874F">%s</font><br/><font name="BD-I" size="12.5" color="#1D1E22">'
               '"…é reconhecida a união estável entre o homem e a mulher como entidade familiar…"</font><br/>'
               '<font name="G-I" size="8" color="#6B6F78">Art. 226, § 3º. O texto não mudou desde 1988.</font>' % sp("O MESMO TEXTO"),
               ParagraphStyle("mq", alignment=TA_CENTER, leading=17)), ""],
    [Paragraph('<font name="UI-SB" size="7" color="#6B6F78">%s</font><br/><font name="G" size="9">Família protegida: só a união entre homem e mulher.</font>' % sp("LEITURA ANTIGA"),
               ParagraphStyle("ma", alignment=TA_CENTER, leading=13)),
     Paragraph('<font name="UI-SB" size="7" color="#7A1E2A">%s</font><br/><font name="G" size="9">A união homoafetiva também é entidade familiar (ADI 4.277 e ADPF 132, 2011).</font>' % sp("LEITURA ATUAL"),
               ParagraphStyle("mb", alignment=TA_CENTER, leading=13))]],
    colWidths=[CW / 2, CW / 2])
mt.setStyle(TableStyle([("SPAN", (0, 0), (1, 0)), ("BACKGROUND", (0, 0), (-1, 0), CARD), ("BOX", (0, 0), (-1, -1), 0.5, RULE),
                        ("LINEABOVE", (0, 0), (-1, 0), 1.6, GOLD), ("LINEABOVE", (0, 1), (-1, 1), 0.5, RULE),
                        ("LINEAFTER", (0, 1), (0, 1), 0.5, RULE), ("BACKGROUND", (0, 1), (-1, 1), HX("#EFEAE0")),
                        ("TOPPADDING", (0, 0), (-1, -1), 11), ("BOTTOMPADDING", (0, 0), (-1, -1), 11),
                        ("LEFTPADDING", (0, 0), (-1, -1), 14), ("RIGHTPADDING", (0, 0), (-1, -1), 14)]))
story.append(Label("FIXE NA MEMÓRIA", 6.8, GOLD_D, align="c", space=2, after=3))
story.append(Paragraph("Mutação: o texto fica, o sentido muda", ss["illt"]))
story.append(Spacer(1, 4))
story.append(KeepTogether([mt]))
story.append(Spacer(1, 10))
H3("Outros exemplos")
B("<b>Art. 52, X:</b> o STF passou a entender que a decisão em controle difuso já vale para todos, e a resolução do Senado serve só para dar publicidade (ADI 3.406 e 3.470, de 2017).")
B("Do material: a progressão de regime nos crimes hediondos, os efeitos do mandado de injunção e a Súmula Vinculante 21 (depósito prévio em recurso administrativo).")
B("Formas apontadas pela doutrina: atos que complementam a Constituição, interpretação, práticas e costumes, \"construção\" constitucional. A <b>prática inconstitucional</b> não é mutação legítima.")
B("A mutação pode vir do Legislativo (ao regulamentar e depois mudar a lei) ou do Judiciário (ao definir o alcance da norma).")
callout("low", ["<b>Mutação pura x impura</b> é classificação doutrinária do material, e a OAB não cobra. A pura nasce de uma mudança de valores da "
                "sociedade como um todo; a impura, da pressão de grupos ou de práticas do governo, do Legislativo ou do Judiciário, sem refletir uma mudança social geral."])
H2("Revisão constitucional (art. 3º do ADCT)", "c5-mut-c", "media")
table([["Característica", "Como foi"],
       ["Quando", "<b>Uma única vez</b>, cinco anos após a promulgação (1993–1994)."],
       ["Rito simplificado", "<b>Maioria absoluta</b>, <b>turno único</b>, <b>sessão unicameral</b>. Promulgação pela <b>Mesa do Congresso</b>."],
       ["Resultado", "6 Emendas Constitucionais de Revisão, em 1994."],
       ["Hoje", "<b>Não pode ser repetida</b>. As Constituições Estaduais também não podem prever revisão."]],
      [0.26, 0.74], first_col_bold=True)

H1("Reforma e seus limites", "c5-ref", kicker="Capítulo V · Material, item 11.1.3")
H2("O caminho das emendas", "c5-ref-a", "alta")
P("A reforma é um processo legislativo especial e permanente: proposta por um legitimado, votação em <b>dois turnos em cada Casa com 3/5</b> e promulgação pelas <b>Mesas</b>.")
H2("Os quatro tipos de limite", "c5-ref-b", "altissima")
lim = [("Temporal", "Não existe na CF/88: ela pôde ser emendada desde o primeiro dia."),
       ("Circunstancial", "Nenhuma emenda durante intervenção federal, estado de defesa ou estado de sítio. Intervenção de Estado em Município não impede."),
       ("Formal", "Só os legitimados propõem; 2 turnos com 3/5; sem Casa revisora; promulgação pelas Mesas; rejeitada não volta na mesma sessão legislativa."),
       ("Material", "As cláusulas pétreas, explícitas (art. 60, § 4º) e implícitas.")]
cells = []
for t, s in lim:
    cells.append([Paragraph('<font name="BD" size="16" color="#D9C59C">%s</font>' % t, ParagraphStyle("lt", leading=20)),
                  Spacer(1, 4),
                  Paragraph(s, ParagraphStyle("ls", fontName="G-I", fontSize=8.7, leading=12, textColor=SOFT))])
story.append(KeepTogether([Label("FIXE NA MEMÓRIA", 6.8, GOLD_D, align="c", space=2, after=3), Paragraph("Os limites ao poder de reforma", ss["illt"]), Spacer(1, 4),
                           grid(cells, 2, [("BACKGROUND", (0, 0), (-1, -1), CHAR), ("LINEAFTER", (0, 0), (0, -1), 0.4, FAINT),
                                           ("LINEBELOW", (0, 0), (-1, 0), 0.4, FAINT), ("TOPPADDING", (0, 0), (-1, -1), 12),
                                           ("BOTTOMPADDING", (0, 0), (-1, -1), 13), ("LEFTPADDING", (0, 0), (-1, -1), 14)])]))
story.append(Spacer(1, 10))
H3("Detalhes dos limites formais")
B("A iniciativa de PEC é <b>sempre concorrente</b>: ninguém tem iniciativa privativa. Não há iniciativa popular nem dos Municípios.")
B("<b>Tempo entre os turnos:</b> a Constituição não exige intervalo mínimo. Duas sessões no mesmo dia, com menos de uma hora de diferença, foram aceitas (EC 62, ADI 4.357). O que não pode é votar os dois turnos em uma única sessão.")
B("<b>Não existe Casa revisora</b> na PEC: as duas Casas precisam concordar com o mesmo texto. Mudança só de redação não obriga a voltar.")
B("<b>\"PEC paralela\":</b> pode-se promulgar a parte já aprovada pelas duas Casas, se for autônoma em relação ao resto.")
B("<b>Substitutivo rejeitado</b> não impede a análise da proposta original (MS 22.503).")
callout("corr", ["O material diz (p. 58) que a PEC rejeitada poderia voltar numa sessão legislativa <b>extraordinária</b> do mesmo ano. É posição só doutrinária. "
                 "A FGV cobra a letra da Constituição: <b>não pode na mesma sessão legislativa</b>."])
H2("Limites implícitos", "c5-ref-c", "media")
P("Uma emenda <b>não pode</b>:")
B("tirar do <b>povo</b> a titularidade do poder constituinte;")
B("mudar <b>quem</b> altera a Constituição (por exemplo, deixando o Presidente emendar sozinho);")
B("<b>facilitar o processo de emenda</b>, como reduzir o quórum de 3/5;")
B("tornar os <b>mandatos eternos</b>;")
B("<b>criar novas cláusulas pétreas</b>: só pode reforçar as que existem;")
B("fazer a <b>\"dupla revisão\"</b>: revogar primeiro o art. 60, § 4º para depois abolir uma cláusula pétrea. Não é aceita no Brasil.")
callout("low", ["A discussão filosófica do material (Thomas Jefferson e a ideia de que cada geração deveria ser livre para refazer a Constituição) é só contexto. "
                "O argumento que prevalece: o poder originário é superior ao de reforma e pode proteger um núcleo; quem quiser mudá-lo precisa de uma nova Constituição."])

H1("Cláusulas pétreas", "c5-pet", kicker="Capítulo V · Material, itens 11.1.3.2 a 11.1.3.4")
H2("As quatro colunas do art. 60, § 4º", "c5-pet-a", "altissima")
ill("As cláusulas pétreas explícitas", 282, temple_fn,
    caption="Macete FO·VO·SE·DI. Mudar a redação sem atingir o núcleo é permitido: a Constituição proíbe a emenda \"tendente a abolir\".")
H3("Forma federativa")
B("<b>Pode</b> mudar a divisão de competências, desde que preserve a autonomia dos entes. <b>Não pode</b> acabar com os Estados nem permitir a separação de um deles.")
callout("ex", ["Uma emenda permitia à União cobrar o IPMF de Estados e Municípios. Feriu a <b>imunidade recíproca</b> e, com ela, a Federação (ADI 939)."])
H3("Separação dos Poderes")
B("Não pode suprimir a independência de um Poder. Uma emenda que implantasse o <b>parlamentarismo</b> é problemática, porque o povo escolheu o presidencialismo no plebiscito de 1993.")
H3("Voto direto, secreto, universal e periódico")
B("Não pode criar <b>eleição indireta</b> para Presidente nem acabar com o <b>voto secreto</b>.")
B("Não pode tirar o voto do <b>analfabeto</b> ou de quem tem <b>16 e 17 anos</b>.")
B("Não pode criar <b>cargos vitalícios ou hereditários</b>, como uma monarquia.")
callout("fgv", ["Pegadinha que falta no material: o <b>voto OBRIGATÓRIO não é cláusula pétrea</b>. Uma emenda pode tornar o voto facultativo."])
H3("Direitos e garantias individuais")
B("<b>Todo o art. 5º</b> é protegido, inclusive os tratados de direitos humanos aprovados com o rito de emenda.")
B("Direitos fora do art. 5º também: a <b>anterioridade tributária</b> (ADI 939) e a <b>anterioridade eleitoral</b> do art. 16 (ADI 3.685).")
B("Do art. 6º ao art. 17, só o <b>núcleo essencial</b> é protegido, avaliado caso a caso.")
callout("ex", ["Uma emenda que permitisse lei penal <b>retroagir</b> para punir, por exemplo no assédio sexual, é proibida."])
H2("Como as cláusulas pétreas são protegidas", "c5-pet-b", "alta")
B("<b>Antes da votação:</b> cabe MS de parlamentar contra a tramitação da PEC, porque a Constituição proíbe até a <b>deliberação</b> (MS 20.257). "
  "Nesse caso, o STF entendeu que prorrogar mandatos de 2 para 4 anos, para coincidir eleições, não abolia a periodicidade.")
B("<b>Depois da promulgação:</b> a emenda pode ser atacada por ADI no STF ou em qualquer processo, perante qualquer juiz.")
H2("Direitos sociais são cláusula pétrea?", "c5-pet-c", "media")
table([["Visão", "O que defende"],
       ["Doutrina mais ampla", "José Afonso, Barroso e Bonavides: sim, os direitos sociais também são protegidos."],
       ["Posição equilibrada (a melhor para a prova)", "As regras podem mudar, aumentar ou diminuir, <b>sem atingir o núcleo essencial</b>. As reformas da Previdência (ECs 20 e 41) foram mantidas pelo STF."]],
      [0.32, 0.68], first_col_bold=True)
callout("ex", ["Uma emenda que <b>extinguisse o SUS</b> ou o ensino público provavelmente seria inconstitucional. Extinguir o <b>salário-família</b>, havendo outros benefícios às famílias, provavelmente não."])
B("<b>Efeito cliquet</b> ou <b>vedação ao retrocesso social</b>: os direitos sociais conquistados não podem ser simplesmente desfeitos. A análise considera o sistema como um todo, e não cada benefício isolado.")

H1("Controle da emenda e direito adquirido", "c5-ctrl2", kicker="Capítulo V · Material, item 12")
H2("Controle judicial da PEC e da emenda promulgada", "c5-ctrl2-a", "alta")
B("<b>PEC em tramitação:</b> só MS de parlamentar. Se a emenda for promulgada, o MS perde o objeto (MS 24.430).")
B("<b>Emenda promulgada:</b> controle difuso ou concentrado, sobre a forma e o conteúdo.")
callout("key", ["<b>O vício não some com o tempo.</b> Não existe \"usucapião de constitucionalidade\": uma norma inconstitucional não vira válida por estar em vigor há anos (ADI 4.451)."])
H2("Emenda x direito adquirido", "c5-ctrl2-b", "media")
B("<b>Doutrina majoritária:</b> a emenda não pode atingir direito adquirido, porque o art. 5º, XXXVI, combinado com o art. 60, § 4º, IV, torna essa garantia cláusula pétrea.")
B("<b>STF, na prática:</b> não existe direito adquirido a <b>regime jurídico</b>. O teto remuneratório da EC 41 alcançou até quem já ganhava acima dele (Tema 480).")
B("<b>Retroatividade:</b> as emendas têm retroatividade <b>mínima</b> (alcançam os efeitos futuros de atos passados). Retroatividade média ou máxima só vale para norma <b>originária</b> e se estiver expressa.")
callout("ex", ["Um contrato foi assinado antes de uma emenda. As <b>parcelas futuras</b> seguem a regra nova; as já vencidas, não."])

flashcards("fc5", [
    ("Quem pode impetrar MS contra a tramitação de um projeto inconstitucional?",
     "Só o <b>parlamentar da Casa</b> onde tramita, no STF, e só por vício formal, ou contra PEC tendente a abolir cláusula pétrea."),
    ("O voto obrigatório é cláusula pétrea?",
     "<b>Não.</b> São pétreos o voto direto, secreto, universal e periódico."),
    ("Pode haver emenda constitucional durante intervenção federal?",
     "Não, nem durante estado de defesa ou de sítio. É o limite <b>circunstancial</b>."),
    ("O que é mutação constitucional? Dê um exemplo.",
     "Mudança de <b>sentido</b> sem mudança do <b>texto</b>. Ex.: a união homoafetiva como entidade familiar (ADI 4.277) e o novo papel do Senado no art. 52, X."),
    ("Uma lei inconstitucional em vigor há 20 anos se torna válida?",
     "Não. Não existe \"<b>usucapião de constitucionalidade</b>\" (ADI 4.451)."),
    ("Uma emenda pode reduzir o quórum de 3/5 para aprovar PEC?",
     "Não. É limite <b>implícito</b>: o processo de reforma não pode ser facilitado."),
    ("A revisão constitucional pode ser feita de novo?",
     "Não. Foi única (1993–1994), por maioria absoluta em sessão unicameral, e gerou 6 emendas de revisão."),
    ("Um MS contra a votação de uma PEC foi impetrado, mas a emenda foi promulgada. E agora?",
     "O MS <b>perde o objeto</b> (MS 24.430). A via passa a ser a ADI ou o controle difuso."),
])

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


# =====================================================================
# DOCUMENTO
# =====================================================================
class Doc(BaseDocTemplate):
    def beforeDocument(self):
        STATE["chap"] = ""

    def afterFlowable(self, f):
        lvl = getattr(f, "toc_level", None)
        if lvl is None:
            return
        try:
            self.canv.addOutlineEntry(f.plain, f.key, level=lvl, closed=(lvl >= 1))
        except ValueError:
            pass
        if lvl <= 1 and not getattr(f, "no_toc", False):
            self.notify("TOCEntry", (lvl, f.plain, self.page, f.key))


doc = Doc(OUT, pagesize=A4, leftMargin=LM, rightMargin=RM, topMargin=2.1 * cm, bottomMargin=1.9 * cm,
          title="Processo Legislativo — Guia OAB 2027", author="Guia de estudo",
          subject="Direito Constitucional — Processo legislativo (OAB 1ª fase, FGV)")
fr = Frame(LM, 1.9 * cm, CW, H - 4.0 * cm, id="f")
full = Frame(0, 0, W, H, id="o", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
doc.addPageTemplates([PageTemplate("cover", [Frame(0, 0, W, H, id="c")], onPage=cover),
                      PageTemplate("main", [fr], onPage=page),
                      PageTemplate("opener", [full], onPage=opener_page)])
doc.multiBuild(story)
print("ok", OUT)
