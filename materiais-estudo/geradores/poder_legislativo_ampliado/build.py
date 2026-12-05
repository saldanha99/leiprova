# -*- coding: utf-8 -*-
"""Gera o guia 'Poder Legislativo (parte geral) - OAB 2027'. Uso: python build.py saida.pdf"""
import sys
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame
from reportlab.platypus.tableofcontents import TableOfContents
from lib import *
from art import *

OUT = sys.argv[1]

COVER.update({"num": "03", "t1": "Poder", "t2": "Legislativo",
              "sub": "do Congresso ao Tribunal de Contas",
              "l1": "Guia didático e interativo para a 1ª fase do Exame de Ordem",
              "l2": "Arts. 2º e 44 a 75 da Constituição Federal",
              "src": "Conteúdo do material RSC Online (atualizado em 24/06/2025), revisto com a jurisprudência do STF até 2026.",
              "brand": "PODER LEGISLATIVO"})


# ---------------------------------------------------------------- ícones novos
def icon_lens(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.circle(x + s * 0.4, y + s * 0.58, s * 0.3, fill=0, stroke=1)
    c.circle(x + s * 0.4, y + s * 0.58, s * 0.24, fill=0, stroke=1)
    c.setLineWidth(2.2); c.line(x + s * 0.62, y + s * 0.36, x + s * 0.92, y + s * 0.06)
    c.setLineWidth(0.6)
    for k in range(3):
        c.line(x + s * 0.26, y + s * (0.66 - k * 0.08), x + s * 0.54, y + s * (0.66 - k * 0.08))


def icon_shield(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    for f in (1.0, 0.82):
        cx, top, wd = x + s / 2, y + s * (0.95 - (1 - f) * 0.1), s * 0.8 * f
        p = c.beginPath(); p.moveTo(cx - wd / 2, top); p.lineTo(cx + wd / 2, top)
        p.curveTo(cx + wd / 2, y + s * 0.4, cx + wd * 0.2, y + s * 0.15, cx, y + s * (0.02 + (1 - f) * 0.1))
        p.curveTo(cx - wd * 0.2, y + s * 0.15, cx - wd / 2, y + s * 0.4, cx - wd / 2, top)
        c.drawPath(p, fill=0, stroke=1)
    c.setFillColor(GOLD); c.setFont("BD-B", s * 0.2); c.drawCentredString(x + s / 2, y + s * 0.48, "53")


def icon_ledger(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.rect(x + s * 0.06, y + s * 0.05, s * 0.88, s * 0.82, fill=0, stroke=1)
    c.line(x + s * 0.5, y + s * 0.05, x + s * 0.5, y + s * 0.87)
    c.setLineWidth(0.5)
    for k in range(6):
        yy = y + s * (0.72 - k * 0.11)
        c.line(x + s * 0.12, yy, x + s * 0.44, yy); c.line(x + s * 0.56, yy, x + s * 0.88, yy)
    c.setLineWidth(1)
    c.circle(x + s * 0.78, y + s * 0.92, s * 0.08, fill=0, stroke=1)
    c.setFillColor(GOLD); c.setFont("BD-B", s * 0.12); c.drawCentredString(x + s * 0.78, y + s * 0.885, "$")


def icon_dome(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.line(x, y + s * 0.15, x + s, y + s * 0.15)
    c.arc(x + s * 0.02, y + s * 0.15 - s * 0.3, x + s * 0.46, y + s * 0.15 + s * 0.3, 0, 180)
    c.arc(x + s * 0.52, y + s * 0.15 - s * 0.0, x + s * 0.98, y + s * 0.15 + s * 0.46, 180, 180)
    c.line(x + s * 0.52, y + s * 0.38, x + s * 0.98, y + s * 0.38)
    c.rect(x + s * 0.44, y + s * 0.15, s * 0.05, s * 0.8, fill=0, stroke=1)
    c.rect(x + s * 0.51, y + s * 0.15, s * 0.05, s * 0.8, fill=0, stroke=1)


ICONS.update({"lens": icon_lens, "shield": icon_shield, "ledger": icon_ledger, "dome": icon_dome})


# ---------------------------------------------------------------- ilustrações novas
def two_panels(left, right, lcol=CHAR, rcol=OX):
    """left/right = (titulo, [linhas])"""
    def fn(c, w, h):
        gap = 16
        bw = (w - gap) / 2
        for i, ((t, lines), col) in enumerate([(left, lcol), (right, rcol)]):
            x = i * (bw + gap)
            c.setFillColor(col); c.roundRect(x, 4, bw, h - 8, 5, fill=1, stroke=0)
            tracked(c, t.upper(), x + 14, h - 24, size=7.4, col=GOLD_L, space=1.6)
            c.setStrokeColor(GOLD); c.setLineWidth(0.6); c.line(x + 14, h - 31, x + 50, h - 31)
            yy = h - 42
            st = ParagraphStyle("tp", fontName="G", fontSize=8.4, leading=11.2, textColor=HX("#ECE6DA"))
            for ln in lines:
                c.setFillColor(GOLD_L); c.setFont("SYM", 6.5); c.drawString(x + 14, yy - 8, "♦")
                hh = para_at(c, ln, x + 26, yy, bw - 40, st)
                yy -= hh + 4
    return fn


def boxes(items, sep="+", big=30):
    """items=[(grande, pequeno)] em caixas escuras lado a lado"""
    def fn(c, w, h):
        n = len(items)
        g = 30
        bw = (w - g * (n - 1)) / n
        for i, (bg, sm) in enumerate(items):
            x = i * (bw + g)
            c.setFillColor(CHAR); c.roundRect(x, 8, bw, h - 16, 5, fill=1, stroke=0)
            c.setFillColor(GOLD_L); c.setFont("BD", big if len(bg) < 6 else big * 0.62)
            c.drawCentredString(x + bw / 2, h * 0.46, bg)
            st = ParagraphStyle("bx", fontName="UI-SB", fontSize=6.6, leading=8.4, textColor=SOFT, alignment=TA_CENTER)
            para_at(c, sm.upper(), x + 8, 30, bw - 16, st)
            if i < n - 1 and sep:
                c.setFillColor(GOLD); c.setFont("BD", 22); c.drawCentredString(x + bw + g / 2, h / 2 - 7, sep)
    return fn


def houses_fn(c, w, h):
    gap = 16
    bw = (w - gap) / 2
    data = [("CÂMARA DOS DEPUTADOS", "513", "representa o povo",
             ["Sistema <b>proporcional</b>", "Mandato de <b>4 anos</b> (uma legislatura)",
              "Número por estado em <b>lei complementar</b>: de <b>8 a 70</b>", "Território: <b>4</b> deputados", "Idade mínima: <b>21 anos</b>"]),
            ("SENADO FEDERAL", "81", "representa os Estados e o DF",
             ["Sistema <b>majoritário</b> simples", "Mandato de <b>8 anos</b> (duas legislaturas)",
              "<b>3</b> por Estado e DF, cada um com <b>2 suplentes</b>", "Renovação de <b>1/3 e 2/3</b> a cada 4 anos", "Idade mínima: <b>35 anos</b>"])]
    for i, (t, n, s, lines) in enumerate(data):
        x = i * (bw + gap)
        c.setFillColor(CHAR); c.roundRect(x, 4, bw, h - 8, 5, fill=1, stroke=0)
        tracked(c, t, x + bw / 2, h - 22, size=7.2, col=GOLD_L, space=1.6, anchor="c")
        c.setFillColor(PAPER); c.setFont("BD", 30); c.drawCentredString(x + bw / 2, h - 56, n)
        c.setFillColor(SOFT); c.setFont("G-I", 8); c.drawCentredString(x + bw / 2, h - 70, s)
        c.setStrokeColor(GOLD); c.setLineWidth(0.6); c.line(x + bw / 2 - 18, h - 78, x + bw / 2 + 18, h - 78)
        yy = h - 88
        st = ParagraphStyle("hs", fontName="G", fontSize=8.2, leading=10.8, textColor=HX("#ECE6DA"))
        for ln in lines:
            c.setFillColor(GOLD_L); c.setFont("SYM", 6.5); c.drawString(x + 16, yy - 8, "♦")
            hh = para_at(c, ln, x + 28, yy, bw - 42, st)
            yy -= hh + 3


def session_fn(c, w, h):
    timeline(c, w, h, [
        (0.0, "2 de fevereiro", "abre a sessão legislativa", CHAR2),
        (0.44, "17 de julho", "só encerra com a LDO aprovada", OX),
        (0.5, "1º de agosto", "começa o 2º período", CHAR2),
        (1.0, "22 de dezembro", "fim da sessão legislativa", OX),
    ], segs=[(0, 0.44, GOLD_D, "1º período"), (0.44, 0.5, OX, "recesso"), (0.5, 1, GOLD_D, "2º período")], y=h / 2 + 2)


def tcu_fn(c, w, h):
    cx = w * 0.30
    cy = h / 2 + 4
    cols = [GOLD_D] * 6 + [OX, OX, CHAR2]
    import math
    for i, col in enumerate(cols):
        a = math.pi / 2 - i * 2 * math.pi / 9
        x, y = cx + 52 * math.cos(a), cy + 52 * math.sin(a)
        c.setFillColor(col); c.circle(x, y, 11, fill=1, stroke=0)
        c.setFillColor(PAPER); c.setFont("BD-B", 9); c.drawCentredString(x, y - 3, str(i + 1))
    c.setFillColor(INK); c.setFont("BD", 18); c.drawCentredString(cx, cy - 6, "9")
    lx = w * 0.56
    leg = [(GOLD_D, "6 escolhidos pelo <b>Congresso Nacional</b> (2/3)"),
           (OX, "2 indicados pelo Presidente, <b>alternadamente</b> entre <b>auditores</b> e <b>membros do MP junto ao TCU</b>, em lista tríplice do tribunal"),
           (CHAR2, "1 de <b>livre escolha</b> do Presidente"),
           (GOLD_L, "Os 3 do Presidente dependem de <b>aprovação do Senado</b>")]
    yy = h - 26
    st = ParagraphStyle("tc", fontName="G", fontSize=8.2, leading=10.8, textColor=INK)
    for col, t in leg:
        c.setFillColor(col); c.circle(lx - 9, yy - 6, 4.5, fill=1, stroke=0)
        hh = para_at(c, t, lx, yy, w - lx - 4, st)
        yy -= hh + 7


def accounts_fn(c, w, h):
    rows = [("CONTAS DO PRESIDENTE", [("Presidente presta contas", "60 dias após abrir a sessão legislativa", False),
                                      ("TCU: parecer prévio", "em 60 dias; é opinião, não julgamento", True),
                                      ("Congresso julga", "decreto legislativo (art. 49, IX)", False)]),
            ("CONTAS DOS DEMAIS GESTORES", [("Gestor público", "administração direta e indireta", False),
                                            ("TCU julga", "decisão técnica, com força de título executivo", True),
                                            ("Débito ou multa", "executados pela AGU, não pelo TCU", False)])]
    rh = (h - 10) / 2
    for r, (lab, items) in enumerate(rows):
        y0 = h - (r + 1) * rh
        tracked(c, lab, 0, y0 + rh - 10, size=6.8, col=GOLD_D, space=1.6)
        n = len(items); g = 22; bw = (w - g * (n - 1)) / n; bh = rh - 22
        for i, (t, s, dark) in enumerate(items):
            x = i * (bw + g)
            if dark:
                c.setFillColor(CHAR); c.roundRect(x, y0 + 2, bw, bh, 5, fill=1, stroke=0); tc, sc = GOLD_L, SOFT
            else:
                c.setFillColor(CARD); c.setStrokeColor(GOLD); c.setLineWidth(0.8)
                c.roundRect(x, y0 + 2, bw, bh, 5, fill=1, stroke=1); tc, sc = OX, MUTED
            tracked(c, t.upper(), x + bw / 2, y0 + bh - 16, size=6.8, col=tc, space=1.2, anchor="c")
            st = ParagraphStyle("ac", fontName="G-I", fontSize=7.8, leading=10, textColor=sc, alignment=TA_CENTER)
            para_at(c, s, x + 8, y0 + bh - 24, bw - 16, st)
            if i < n - 1:
                arrow(c, x + bw + 3, y0 + 2 + bh / 2, x + bw + g - 3, y0 + 2 + bh / 2)


def sectors_fn(c, w, h):
    data = [("1º SETOR", "O Estado", "Controle <b>pleno</b>: administração direta, autarquias, fundações e estatais."),
            ("2º SETOR", "Mercado", "Empresa privada <b>não presta contas</b>. Controla-se a <b>licitação</b> e o <b>contrato</b> (concessões, PPPs)."),
            ("3º SETOR", "Entidades sem fins lucrativos", "Prestam contas <b>só do dinheiro público</b> que recebem: Sistema S, OS, OSCIP.")]
    g = 14; bw = (w - 2 * g) / 3
    for i, (t, s, d) in enumerate(data):
        x = i * (bw + g)
        col = [CHAR, CHAR2, HX("#33363E")][i]
        c.setFillColor(col); c.roundRect(x, 4, bw, h - 8, 5, fill=1, stroke=0)
        tracked(c, t, x + bw / 2, h - 22, size=7.4, col=GOLD_L, space=1.8, anchor="c")
        c.setFillColor(PAPER); c.setFont("BD-I", 12); c.drawCentredString(x + bw / 2, h - 40, s)
        c.setStrokeColor(GOLD); c.setLineWidth(0.6); c.line(x + bw / 2 - 16, h - 48, x + bw / 2 + 16, h - 48)
        st = ParagraphStyle("se", fontName="G", fontSize=8, leading=10.6, textColor=HX("#ECE6DA"), alignment=TA_CENTER)
        para_at(c, d, x + 10, h - 56, bw - 20, st)


def opener(roman, label, title, intro, sections, icon, short, key):
    story.append(NextPageTemplate("opener"))
    story.append(PageBreak())
    story.append(Opener(roman, label, title, intro, sections, icon, short, key))
    story.append(NextPageTemplate("main"))


def grid(cells, ncols, style_extra=None):
    w = CW / ncols
    rows = [cells[i:i + ncols] for i in range(0, len(cells), ncols)]
    t = Table(rows, colWidths=[w] * ncols)
    st = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 9),
          ("RIGHTPADDING", (0, 0), (-1, -1), 9), ("TOPPADDING", (0, 0), (-1, -1), 8),
          ("BOTTOMPADDING", (0, 0), (-1, -1), 9)]
    t.setStyle(TableStyle(st + (style_extra or [])))
    return t


def dark_grid(pairs, ncols=3):
    cells = []
    for t, s in pairs:
        cells.append([Label(t.upper(), 6.9, GOLD_L, space=1.2, after=0), Spacer(1, 3),
                      Paragraph(fix(s), ParagraphStyle("gy", fontName="G-I", fontSize=8.6, leading=11.6, textColor=SOFT))])
    while len(cells) % ncols:
        cells.append("")
    story.append(grid(cells, ncols, [("BACKGROUND", (0, 0), (-1, -1), CHAR), ("LINEAFTER", (0, 0), (-2, -1), 0.4, FAINT),
                                     ("LINEBELOW", (0, 0), (-1, -2), 0.4, FAINT)]))
    story.append(Spacer(1, 8))


UPD = "ATUALIZAÇÃO 2025–2026"

# =====================================================================
# SUMÁRIO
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
       ["O guia anterior seguiu a lei pela fábrica. Este mostra a própria fábrica: quem trabalha no Congresso, como ele se "
        "organiza, que poderes tem para investigar e julgar e que proteções os parlamentares carregam.",
        "Fecha com o Tribunal de Contas, o órgão que confere as contas de quem gasta dinheiro público."],
       [("Como usar este guia", "como-usar"), ("Pequeno dicionário do Legislativo", "dic"), ("O mapa: o Congresso em três chapéus", "mapa"),
        ("O que mudou e o que corrigir no material", "mudou")],
       "doc", "Introdução", "intro")

H1("Como usar este guia", "como-usar", kicker="Introdução")
P("Este guia explica, sem juridiquês, <b>todo</b> o conteúdo do material <i>Poder Legislativo</i> (RSC Online, atualizado em "
  "24/06/2025), na mesma ordem dele. Nada foi cortado. O que tem pouca chance de cair na OAB aparece de forma curta e avisada, "
  "para você saber onde gastar energia. O processo legislativo (arts. 59 a 69) está no guia nº 02.", "lead")
P("Esta é a <b>edição ampliada</b>. Os temas importantes vêm explicados em camadas: primeiro o sentido da regra, em palavras simples; "
  "depois uma comparação com o dia a dia; então a regra técnica; e, por fim, um caso prático e os julgados do STF contados como histórias. "
  "O texto ficou mais longo porque foi escrito para ser lido com calma, como uma aula, e não só revisado.")
H3("O peso de cada tema")
table([["Etiqueta", "O que significa", "Como estudar"],
       ['<font color="#7A1E2A"><b>INCIDÊNCIA ALTA</b></font>', "Cai com frequência na 1ª fase.", "Estude com calma, refaça os exemplos e os flashcards."],
       ['<font color="#A9874F"><b>INCIDÊNCIA MÉDIA</b></font>', "Cai de vez em quando.", "Entenda a ideia e a regra principal."],
       ['<font color="#8A8E96"><b>INCIDÊNCIA BAIXA</b></font>', "Quase não cai na 1ª fase.", "Leia uma vez e siga em frente."]],
      [0.26, 0.34, 0.40])
callout("fgv", [
    "<b>O que caiu nas 10 últimas provas (38º a 47º Exame).</b> A prova é a mesma no Brasil inteiro e tem 6 questões de Constitucional. "
    "Das 60 questões dessas provas, <b>4</b> foram de Poder Legislativo, em <b>4 das 10</b> provas (o processo legislativo, guia nº 02, teve outras 8):",
    "- <b>Imunidades do deputado estadual</b> (38º) e <b>subsídio do deputado estadual</b>, limitado a 75% do federal (42º).",
    "- <b>Comissão que convoca Ministro de Estado</b> (43º).",
    "- <b>Tribunal de Contas</b>: a decisão que imputa débito é título executivo (46º).",
    "Ou seja: o tema reveza com outros na prova. Priorize imunidades, comissões e Tribunal de Contas.",
    "Os números vêm da leitura das 60 questões de Constitucional do 38º ao 47º Exame no acervo público das provas. A classificação "
    "por tema é deste guia, e não da FGV."])
H3("As caixas de leitura")
desc = {"pal": "os termos jurídicos traduzidos para o português do dia a dia, com exemplo.",
        "key": "o conceito que você precisa entender primeiro.",
        "ex": "uma situação concreta que mostra a regra funcionando.",
        "fgv": "como o tema aparece na prova e a pegadinha mais comum.",
        "corr": "um ponto do material original que está errado ou impreciso.",
        "upd": "decisão do STF ou fato posterior ao material.",
        "mem": "macetes, siglas e números para decorar.",
        "low": "conteúdo que a OAB quase não cobra, explicado de forma curta."}
for k in ["pal", "key", "ex", "fgv", "corr", "upd", "mem", "low"]:
    edge, bg, label = KIND[k]
    if k == "upd":
        label = UPD
    B('<font name="UI-SB" size="7.6" color="%s">%s</font>  —  %s' % (edge, label, desc[k]))
H3("As caixas da explicação em camadas")
desc2 = {"ana": "a comparação com o dia a dia, com o papel de cada personagem entre aspas.",
         "caso": "uma história jurídica, às vezes fictícia, contada como se tivesse acontecido.",
         "stf": "o julgado narrado: qual era o caso, o que aconteceu e o que o Supremo decidiu.",
         "cor": "as posições majoritária e minoritária, e qual delas levar para a prova."}
for k in ["ana", "caso", "stf", "cor"]:
    edge, bg, label = KIND[k]
    B('<font name="UI-SB" size="7.6" color="%s">%s</font>  —  %s' % (edge, sp(label), desc2[k]))
H3("A parte interativa")
B("O <b>sumário</b> e os itens de cada abertura de capítulo são clicáveis.")
B("As ilustrações marcadas <b>FIXE NA MEMÓRIA</b> resumem em uma imagem o que o texto explica.")
B("Cada capítulo termina com <b>flashcards</b> em forma de carta de baralho. Toque na carta para ir ao verso, com a resposta, e use o link do verso para voltar.")
callout("key", ["Aviso honesto: leis e julgados mudam. Antes da prova, confira a lei seca no site do Planalto. "
                "Este guia é material de estudo e não substitui a leitura da Constituição."])

# ---------------------------------------------------------------------
H1("Pequeno dicionário do Legislativo", "dic", kicker="Introdução · Para quem está vendo o Poder Legislativo pela primeira vez")
P("O Poder Legislativo tem vocabulário próprio, e muita questão derruba o candidato só porque ele não entendeu uma palavra. Leia esta "
  "página antes de começar e volte a ela sempre que um termo travar a leitura.", "lead")
table([["Termo", "O que quer dizer", "Exemplo"],
       ["<b>Congresso Nacional</b>", "A soma das duas Casas: <b>Câmara dos Deputados</b> (representa o povo) e <b>Senado</b> (representa os Estados)", "513 deputados e 81 senadores"],
       ["<b>Bicameralismo</b>", "Sistema com <b>duas Casas</b> que se conferem", "O projeto aprovado na Câmara vai ao Senado"],
       ["<b>Legislatura</b> / <b>sessão legislativa</b>", "Legislatura: período de <b>4 anos</b>. Sessão legislativa: o <b>ano de trabalho</b> (2/2 a 17/7 e 1º/8 a 22/12)", "A 57ª legislatura vai de 2023 a 2027"],
       ["<b>Mesa</b>", "A <b>diretoria</b> de cada Casa: presidente, vices e secretários", "O Presidente da Câmara comanda a Mesa da Câmara"],
       ["<b>Quórum</b>", "O <b>número mínimo</b> de presentes ou de votos", "Sem metade dos deputados presentes, não há votação"],
       ["<b>CPI</b>", "<b>Comissão Parlamentar de Inquérito</b>: grupo de parlamentares que <b>investiga</b> um fato", "CPI da Pandemia, de 2021"],
       ["<b>Reserva de jurisdição</b>", "O que <b>só um juiz</b> pode determinar, nem a CPI pode", "Grampo telefônico e prisão preventiva"],
       ["<b>Imunidade material</b>", "O parlamentar <b>não responde</b> por opiniões, palavras e votos ligados ao mandato", "Deputado critica um ministro na tribuna"],
       ["<b>Imunidade formal</b>", "Proteções quanto à <b>prisão</b> e ao <b>andamento do processo</b>", "Só prisão em flagrante de crime inafiançável"],
       ["<b>Foro por prerrogativa de função</b>", "O direito de ser julgado <b>direto por um tribunal</b> por causa do cargo", "Deputado federal é julgado pelo STF"],
       ["<b>Crime de responsabilidade</b>", "Infração <b>política</b> de autoridade, que leva ao <b>impeachment</b>", "Atentar contra a lei orçamentária"],
       ["<b>Sabatina</b>", "A <b>entrevista</b> do Senado antes de aprovar um nome indicado", "Indicado ao STF é sabatinado na CCJ"],
       ["<b>Tribunal de Contas</b>", "Órgão técnico que <b>fiscaliza o dinheiro público</b> e ajuda o Legislativo", "TCU analisa as contas do Presidente"],
       ["<b>Parecer prévio</b>", "Opinião técnica do Tribunal de Contas, que <b>outro órgão</b> usa para julgar", "O Congresso julga as contas do Presidente"]],
      [0.24, 0.46, 0.30])
callout("pal", ["Ao longo do guia, a caixa <b>EM PALAVRAS SIMPLES</b> repete essa tradução no ponto em que o termo aparece, sempre com um "
                "exemplo. Se a regra técnica parecer difícil, leia primeiro essa caixa e só depois volte à regra."])
H1("O mapa: o Congresso em três chapéus", "mapa", kicker="Introdução")
P("Imagine o Congresso Nacional como uma pessoa que usa três chapéus. Quase toda questão deste tema pergunta qual chapéu "
  "ele está usando e se o chapéu cabe na situação.", "lead")
callout("ana", [
    "Pense no <b>conselho de um condomínio</b>. Ele aprova as regras da convivência, confere as contas do síndico e, se for o caso, "
    "decide se o síndico deve ser destituído. São três atividades diferentes feitas pelo mesmo grupo de pessoas.",
    "- <b>\"Aprovar as regras\"</b> é <b>legislar</b>: fazer leis e emendar a Constituição.",
    "- <b>\"Conferir as contas do síndico\"</b> é <b>fiscalizar</b>: CPIs, pedidos de informação e o controle feito com o Tribunal de Contas.",
    "- <b>\"Decidir sobre a destituição\"</b> é <b>julgar</b>: o impeachment do Presidente.",
    "E o conselho ainda cuida da própria sala de reuniões e dos funcionários dela: é a função de <b>administrar</b>."])
ill("Os três chapéus do Legislativo", 118, flow_fn([
    ("Legislar", "fazer as leis e emendar a Constituição", True),
    ("Fiscalizar", "CPIs, pedidos de informação e controle de contas com o Tribunal de Contas", False),
    ("Julgar e administrar", "funções atípicas: julgar o impeachment e cuidar dos próprios servidores", True)]),
    caption="Legislar e fiscalizar são as funções típicas. Julgar e administrar são atípicas.")
P("O material percorre sete blocos, e o guia segue a mesma ordem:")
N(["separação dos Poderes e estrutura do Congresso (Capítulo I);",
   "órgãos, funcionamento e reuniões (Capítulo II);",
   "Comissões Parlamentares de Inquérito (Capítulo III);",
   "competências do Congresso, da Câmara e do Senado (Capítulo IV);",
   "estatuto dos congressistas: imunidades, foro, incompatibilidades e perda do mandato (Capítulo V);",
   "Tribunal de Contas (Capítulo VI);",
   "revisão final (Capítulo VII)."])
callout("fgv", ["Os temas campeões da FGV neste material são três: <b>imunidades parlamentares</b>, <b>CPI</b> (o que pode e o que não pode) "
                "e <b>Tribunal de Contas</b> (parecer prévio x julgamento de contas)."])

H1("O que mudou e o que corrigir no material", "mudou", kicker="Introdução")
P("O material foi atualizado em 24/06/2025. Conferi o que mudou desde então, até novembro de 2026, e o que está impreciso nele. "
  "Os pontos abaixo voltam a aparecer, no lugar certo, ao longo do guia.", "lead")
H3("Legislação")
P("Nenhuma emenda constitucional alterou os arts. 44 a 75 depois do material. Duas propostas importantes <b>não</b> viraram regra:")
B("<b>PEC da Blindagem:</b> aprovada pela Câmara, foi rejeitada por unanimidade na CCJ do Senado e <b>arquivada em setembro de 2025</b>. As imunidades continuam como estão no art. 53.")
B("<b>Aumento para 531 deputados</b> (PLP 177/2023): <b>vetado</b> integralmente em julho de 2025. O STF manteve as <b>513</b> cadeiras e a distribuição de 2022 para a eleição de 2026, e adiou a redistribuição para 2030 (ADO 38, outubro de 2025).")
H3("Decisões novas do STF")
callout("upd", [
    "- <b>Tema 950 (outubro/2025):</b> o Estado <b>não indeniza</b> a vítima de ofensa protegida pela imunidade material. Se o parlamentar passou dos limites, quem responde é <b>ele</b>, pessoalmente.",
    "- <b>Caso Ramagem (maio/2025):</b> a Casa só pode sustar a ação penal pelos crimes cometidos <b>depois da diplomação</b>, e só em favor do parlamentar.",
    "- <b>CPMI do INSS (MS 40.799, março/2026):</b> a <b>prorrogação</b> de CPI é decisão interna do Parlamento. Não é direito automático da minoria.",
    "- <b>Quebras de sigilo \"em bloco\" (2026):</b> decisão do Min. Flávio Dino anulou quebras votadas em lote pela CPMI do INSS, sem fundamentação individual. O Plenário ainda não concluiu o julgamento.",
    "- <b>Súmula 347 reinterpretada (MS 25.888, 2023):</b> o Tribunal de Contas pode deixar de aplicar uma lei no caso concreto, mas só se ela for claramente inconstitucional ou contrariar a jurisprudência do STF. Controle abstrato, nunca."],
    title=UPD)
H3("Erros e imprecisões do material")
table([["Página", "O material diz", "O correto"],
       ["p. 9", "A proibição de recondução da Mesa não vale obrigatoriamente para os outros entes.",
        "Desatualizado. Desde 2021–2022 o STF exige que Assembleias e Câmaras Municipais permitam <b>no máximo uma reeleição consecutiva</b> para o mesmo cargo da Mesa."],
       ["p. 8", "A tomada de contas ocorre se o Presidente não as prestar \"até 15 de abril\".",
        "O prazo é de <b>60 dias da abertura da sessão legislativa</b> (2 de fevereiro), ou seja, início de abril."],
       ["p. 26", "\"Deputado Federal <b>Eduardo</b> Silveira\".", "O nome é <b>Daniel</b> Silveira (Inq 4.781 e AP 1.044)."],
       ["p. 38", "A inelegibilidade de 8 anos após a cassação vem do art. 52, parágrafo único, com o art. 55, § 4º.",
        "Vem da <b>Lei da Ficha Limpa</b> (LC 64/90, art. 1º, I, \"b\" e \"k\"). O art. 52 trata do impeachment."],
       ["p. 46", "O TCU não pode fazer controle prévio de editais.",
        "Impreciso. O TC não pode exigir que <b>todos</b> os editais lhe sejam enviados antes, mas pode <b>pedir</b> editais específicos para exame (RE 547.063; Lei 14.133/2021)."],
       ["p. 47", "O Plenário do STF seguiu Alexandre de Moraes: o TCU não pode afastar leis.",
        "Superado em parte. Em 2023 (MS 25.888) a Súmula 347 foi mantida, com limites: afastar no caso concreto norma claramente inconstitucional ou contrária ao STF."]],
      [0.11, 0.42, 0.47])
H3("O que falta no material e foi acrescentado")
B("<b>CPI não pode convocar Governador</b> (ADPF 848, 2021).")
B("<b>Súmula 4 do STF cancelada</b>: o parlamentar que vira Ministro perde a imunidade.")
B("<b>Tema 469</b>: a imunidade do vereador exige ligação com o mandato e vale na circunscrição do Município.")
B("<b>Tema 835</b>: contas de prefeito para fins de inelegibilidade são julgadas pela Câmara Municipal.")
B("<b>Tema 899</b>: a execução de débito imposto pelo Tribunal de Contas prescreve.")
B("<b>EC 122/2022</b>: a idade máxima para ministro do TCU passou de 65 para 70 anos (o material já traz o texto novo).")

# =====================================================================
# CAPÍTULO I — SEPARAÇÃO DOS PODERES E ESTRUTURA
# =====================================================================
opener("I", "Capítulo I", "Separação<br/>e estrutura",
       ["Antes de entrar no Congresso, é preciso entender por que ele existe: para que o poder não fique todo na mão de uma pessoa só.",
        "Este capítulo traz a separação dos Poderes, as funções do Legislativo, o bicameralismo e a composição da Câmara e do Senado."],
       [("A separação dos Poderes", "c1-sep"), ("Funções e estrutura do Legislativo", "c1-est"),
        ("Câmara, Senado e número de cadeiras", "c1-cas"), ("Flashcards do capítulo", "fc1")],
       "temple", "Cap. I · Separação e estrutura", "cap1")

H1("A separação dos Poderes", "c1-sep", kicker="Capítulo I · Material, item 1 · art. 2º")
H2("De Aristóteles a Montesquieu", "c1-sep-a", "baixa")
P("O art. 2º diz que Legislativo, Executivo e Judiciário são Poderes da União <b>independentes e harmônicos entre si</b>. "
  "A ideia tem uma longa história:")
table([["Autor", "Contribuição"],
       ["Aristóteles", "Identificou três tipos de atos do Estado (deliberar, executar e julgar), mas todos na mão do soberano."],
       ["Maquiavel", "Pensou um parlamento, um rei e um Judiciário independente."],
       ["John Locke", "Governo limitado por um contrato social. Quatro funções em dois órgãos, com o Legislativo como poder maior."],
       ["Montesquieu", "O nome principal. Quem tem poder tende a abusar; por isso <b>o poder deve frear o poder</b>, em três esferas."]],
      [0.2, 0.8], first_col_bold=True)
callout("low", ["A história da teoria quase não cai na 1ª fase. Basta lembrar que o nome-chave é <b>Montesquieu</b>."])
H2("Independência, harmonia, típicas e atípicas", "c1-sep-b", "media")
P("Separar os Poderes não significa colocá-los em salas fechadas, sem contato. Significa dar a cada um uma <b>vocação principal</b> e "
  "garantir que nenhum deles mande nos outros. Ao mesmo tempo, a Constituição permite que cada Poder faça, em pequena escala, tarefas que "
  "seriam do outro, quando isso é necessário para ele funcionar com autonomia.")
callout("ana", [
    "Num <b>restaurante</b>, a cozinha prepara os pratos, o salão atende os clientes e o caixa cuida do dinheiro. Cada setor tem a sua "
    "tarefa principal. Mas o salão também monta uma salada simples na hora, e a cozinha também organiza o próprio estoque.",
    "- <b>\"Preparar os pratos\"</b>, para a cozinha, é a <b>função típica</b>: a vocação do setor.",
    "- <b>\"A salada montada no salão\"</b> é a <b>função atípica</b>: uma tarefa de outro setor, feita em escala menor e porque a regra permite.",
    "- <b>\"Nenhum setor manda no outro\"</b> é a <b>independência</b>; <b>\"todos trabalham para o mesmo cliente\"</b> é a <b>harmonia</b>."])
B("<b>Independentes:</b> um Poder não se submete ao outro.")
B("<b>Harmônicos:</b> convivem com cortesia e colaboração.")
B("Cada Poder tem <b>funções típicas</b>, a sua vocação, e <b>atípicas</b>, que normalmente seriam de outro Poder:")
table([["Poder", "Típica", "Atípica (exemplos)"],
       ["Legislativo", "Legislar e fiscalizar", "Julgar o Presidente por crime de responsabilidade; administrar os próprios servidores"],
       ["Executivo", "Administrar e governar", "Legislar por medida provisória e lei delegada"],
       ["Judiciário", "Julgar", "Nomear os próprios servidores; elaborar o regimento interno"]],
      [0.2, 0.25, 0.55], first_col_bold=True)
callout("pal", ["<b>Função típica</b> é o trabalho principal de cada Poder; <b>atípica</b> é o trabalho \"emprestado\" de outro. O Legislativo faz leis e fiscaliza (típicas), mas também administra seus servidores e julga o Presidente no impeachment (atípicas). Exemplo: quando o Senado julga o Presidente, ele age como um tribunal."])
H2("Freios e contrapesos", "c1-sep-c", "media")
callout("ana", [
    "O <b>cofre de um banco</b> só abre com <b>duas chaves</b>, guardadas por pessoas diferentes. Nenhuma das duas, sozinha, consegue "
    "abri-lo. Não é falta de confiança em uma delas: é um sistema pensado para que ninguém tenha poder total.",
    "- <b>\"As chaves\"</b> são os <b>Poderes</b>.",
    "- <b>\"Precisar das duas\"</b> são os <b>freios e contrapesos</b>: o Presidente indica, mas o Senado aprova; o Congresso aprova a lei, mas o STF pode anulá-la."])
P("Os Poderes são independentes, mas a Constituição criou pontos em que um <b>controla</b> o outro, para evitar abusos (<i>checks and balances</i>). Exemplos:")
B("o STF declara inconstitucional uma lei aprovada pelo Congresso;")
B("o Senado julga o Presidente por crime de responsabilidade;")
B("o Presidente indica e o Senado aprova os ministros do STF;")
B("o Congresso julga as contas do Presidente;")
B("o Congresso susta atos do Presidente que passem do poder regulamentar (art. 49, V).")
callout("caso", [
    "<i>Caso fictício.</i> A Assembleia Legislativa de um Estado aprova lei determinando que o Governador só poderá nomear secretários depois "
    "de aprovação prévia dos deputados. A lei é <b>inconstitucional</b>: o modelo federal não prevê aprovação legislativa para a nomeação de "
    "Ministros, e criar esse controle extra quebra a independência do Executivo. Os freios e contrapesos são os que a Constituição criou, e não "
    "outros inventados pelo legislador estadual."])
H2("Poder uno e Poderes constituídos", "c1-sep-d", "baixa")
B("O poder do Estado é <b>uno e indivisível</b>. Tecnicamente, o que se divide em três são as <b>funções</b>.")
B("Legislativo, Executivo e Judiciário são <b>poderes constituídos</b>: foram criados pelo Poder Constituinte Originário.")
B("As atribuições são <b>indelegáveis</b>, salvo quando a própria Constituição autoriza (ex.: lei delegada).")
callout("low", ["Conceitos teóricos, de cobrança rara na OAB. Separação dos Poderes aparece mais como cláusula pétrea (art. 60, § 4º, III)."])

H1("Funções e estrutura do Legislativo", "c1-est", kicker="Capítulo I · Material, itens 2 a 2.3")
H2("Bicameralismo federativo", "c1-est-a", "media")
P("O Brasil é uma <b>federação</b>: uma união de Estados autônomos. Por isso o Congresso tem duas Casas com papéis distintos. Uma delas "
  "representa as <b>pessoas</b>, e cresce conforme a população de cada Estado. A outra representa os <b>Estados</b> em si, todos com o mesmo "
  "peso, para que os mais populosos não decidam tudo sozinhos.")
callout("ana", [
    "Imagine um <b>condomínio com vários prédios</b> de tamanhos diferentes. Para que as decisões sejam justas, ele tem dois conselhos. "
    "No primeiro, cada prédio tem representantes em número proporcional aos apartamentos. No segundo, cada prédio tem <b>três</b> "
    "representantes, seja grande ou pequeno.",
    "- <b>\"O primeiro conselho\"</b> é a <b>Câmara</b>: representação proporcional ao povo.",
    "- <b>\"O segundo conselho\"</b> é o <b>Senado</b>: 3 senadores por Estado e pelo DF.",
    "- <b>\"Os prédios\"</b> são os <b>Estados</b>. As lojas do térreo, que não têm voto em nenhum conselho, seriam os <b>Municípios</b>."])
P("No plano federal, o Legislativo é <b>bicameral</b>: o Congresso Nacional tem duas Casas. A <b>Câmara</b> representa o povo e o "
  "<b>Senado</b> representa os Estados e o DF.")
callout("key", ["<b>Os Municípios não participam</b> da formação da vontade do Congresso. Não existe \"senador do Município\"."])
B("Estados, DF e Municípios têm Legislativo <b>unicameral</b>: Assembleia Legislativa, Câmara Legislativa e Câmara de Vereadores.")
B("O bicameralismo combina com a federação, mas não depende dela: o Reino Unido é Estado unitário e tem duas câmaras.")
B("O argumento a favor vem de Montesquieu: com duas Casas, fica mais difícil unir o Legislativo para oprimir o povo, e a segunda Casa modera a primeira.")
callout("pal", ["<b>Bicameralismo federativo</b> quer dizer duas Casas com papéis diferentes: a <b>Câmara</b> representa o <b>povo</b> (mais deputados onde há mais gente) e o <b>Senado</b> representa os <b>Estados</b> (3 senadores para cada um, seja São Paulo ou Roraima). Exemplo: o Acre e São Paulo têm o mesmo peso no Senado."])
H2("Como as Casas trabalham juntas", "c1-est-b", "media")
P("Em regra, Câmara e Senado trabalham <b>separados</b>, em momentos diferentes. Há duas exceções:")
table([["Forma", "Como funciona", "Quando acontece"],
       ["<b>Sessão conjunta</b>", "As duas Casas se reúnem ao mesmo tempo, mas <b>cada uma vota separadamente</b>.",
        "Inaugurar a sessão legislativa; dar posse ao Presidente e ao Vice; elaborar o regimento comum; <b>apreciar vetos</b>; votar o <b>orçamento</b>."],
       ["<b>Sessão unicameral</b>", "As duas Casas votam <b>como se fossem uma</b>, somando os votos.", "Raríssima. Foi usada na revisão constitucional de 1993–1994."]],
      [0.22, 0.38, 0.40])
callout("fgv", ["Pegadinha clássica: na <b>sessão conjunta</b> os votos <b>não se somam</b>. Para derrubar um veto, é preciso a maioria absoluta da Câmara <b>e</b> a do Senado."])
H2("Os cinco grupos de atribuições", "c1-est-c", "media")
P("O Congresso não faz só leis. José Afonso da Silva divide as atividades em cinco grupos:")
table([["Grupo", "O que é", "Exemplo"],
       ["Legislativas", "Fazer leis, com sanção do Presidente (art. 48).", "Lei sobre o sistema tributário."],
       ["Deliberativas", "Atos concretos, por decreto legislativo ou resolução, <b>sem sanção</b> (art. 49).", "Autorizar o Presidente a sair do país por mais de 15 dias."],
       ["Fiscalização e controle", "Pedidos de informação, CPIs, controle externo com o TCU, tomada de contas.", "Convocar Ministro para explicar um gasto."],
       ["Julgamento", "Crimes de responsabilidade.", "Impeachment do Presidente."],
       ["Constituintes", "Emendar a Constituição.", "Aprovar uma PEC."]],
      [0.22, 0.48, 0.30], first_col_bold=True)
H2("Pedidos de informação", "c1-est-d", "alta")
P("As <b>Mesas</b> da Câmara e do Senado podem pedir informações por escrito a Ministros e a titulares de órgãos ligados à Presidência. "
  "Recusar, não responder em <b>30 dias</b> ou mentir é <b>crime de responsabilidade</b>.")
callout("key", ["Quem pede é a <b>Mesa</b>, não o parlamentar sozinho (RMS 28.251). Por isso o STF derrubou a Constituição do RJ, "
                "que dava esse poder \"a qualquer Deputado\" (ADI 4.700, 2021)."])
callout("ex", ["Um deputado estadual manda ofício ao Secretário de Saúde exigindo dados em 30 dias, sob pena de crime de responsabilidade. "
               "A exigência não vale: o pedido precisa vir da <b>Mesa</b> da Assembleia."])
callout("stf", [
    "<b>ADI 4.700 (2021): o pedido de informação \"de qualquer deputado\".</b> A Constituição do Rio de Janeiro permitia que <b>qualquer deputado</b> "
    "estadual requisitasse informações a secretários de Estado, sob pena de crime de responsabilidade. O Governador questionou a regra.",
    "O STF a declarou inconstitucional. Pelo modelo federal (art. 50, § 2º), o pedido é um ato <b>da Mesa</b>, órgão colegiado, e não de cada "
    "parlamentar. Dar esse poder a cada deputado individualmente multiplicaria os pedidos sob ameaça de crime e desequilibraria a relação entre "
    "os Poderes. Pela simetria, os Estados devem seguir o modelo."])
H2("Julgamento de crimes de responsabilidade", "c1-est-e", "alta")
P("Para o <b>Presidente, o Vice, os Ministros e os Comandantes</b> (nos crimes conexos com os do Presidente), o processo tem duas etapas: "
  "a <b>Câmara</b> autoriza e o <b>Senado</b> julga, sob a presidência do <b>Presidente do STF</b>.")
P("Para os <b>ministros do STF, membros do CNJ e do CNMP, o PGR e o AGU</b>, o Senado julga <b>direto</b>, sem autorização da Câmara.")

H1("Câmara, Senado e número de cadeiras", "c1-cas", kicker="Capítulo I · Material, itens 2.4 a 2.6")
H2("As duas Casas lado a lado", "c1-cas-a", "alta")
P("As duas Casas são diferentes em quase tudo: quem representam, como são eleitos os seus membros, quanto tempo dura o mandato e como se "
  "renovam. A <b>Câmara</b> é eleita pelo sistema <b>proporcional</b> (as cadeiras se dividem conforme os votos de cada partido) e se renova "
  "inteira a cada 4 anos. O <b>Senado</b> é eleito pelo sistema <b>majoritário</b> (vence quem tem mais votos) e se renova em partes, "
  "1/3 e 2/3, alternadamente, porque o mandato de 8 anos atravessa duas eleições.")
ill("Câmara x Senado", 200, houses_fn,
    caption="Reeleições sucessivas são permitidas nas duas Casas.")
H2("Legislatura não é mandato", "c1-cas-b", "media")
B("<b>Legislatura</b>: período de <b>4 anos</b>, que coincide com o mandato dos deputados (art. 44, parágrafo único).")
B("O senador exerce mandato por <b>duas legislaturas</b>.")
B("<b>Sessão legislativa</b> é o ano de trabalho dentro da legislatura (Capítulo II).")
callout("pal", ["<b>Legislatura</b> é o período de <b>4 anos</b> que coincide com o mandato do deputado. O <b>senador</b> tem mandato de <b>8 anos</b>, ou seja, duas legislaturas; por isso o Senado se renova em <b>1/3</b> e <b>2/3</b>, alternadamente, a cada 4 anos. Exemplo: em 2022 cada Estado elegeu 1 senador; em 2026, elege 2."])
H2("Número de deputados", "c1-cas-c", "media")
P("A Constituição fixa o número de <b>senadores</b> (3 por Estado e DF), mas não o de deputados. O total e a divisão por Estado "
  "ficam para <b>lei complementar</b>, proporcional à população, com ajustes no ano anterior às eleições e o limite de <b>8 a 70</b> por Estado. Hoje vale a LC 78/93.")
callout("upd", ["O STF mandou o Congresso atualizar a distribuição pelo Censo de 2022 (ADO 38). O Congresso aprovou subir para <b>531</b>, mas o "
                "projeto foi <b>vetado</b> em julho de 2025. Em outubro de 2025 o STF manteve <b>513 deputados</b> e a distribuição de 2022 para 2026, "
                "e adiou a redistribuição para 2030. <b>Para a prova: 513.</b>"], title=UPD)
callout("mem", ["Câmara: <b>4</b> anos, <b>proporcional</b>, <b>8 a 70</b>, Território <b>4</b>. Senado: <b>8</b> anos, <b>majoritário</b>, <b>3</b> por Estado, <b>2</b> suplentes."])

flashcards("fc1", [
    ("Quem representa os Municípios no Congresso Nacional?",
     "<b>Ninguém.</b> A Câmara representa o povo e o Senado, os Estados e o DF. Os Municípios não participam da vontade do Congresso."),
    ("Na sessão conjunta os votos de deputados e senadores se somam?",
     "Não. As Casas se reúnem juntas, mas <b>votam separadamente</b>. Somar votos só ocorre na sessão unicameral, como na revisão de 1993–1994."),
    ("Um deputado sozinho pode exigir informações de um Ministro sob pena de crime de responsabilidade?",
     "Não. O pedido é das <b>Mesas</b> da Câmara ou do Senado (art. 50, § 2º). Norma estadual que dá esse poder a qualquer deputado é inconstitucional (ADI 4.700)."),
    ("Quantos anos dura o mandato de senador e como o Senado se renova?",
     "<b>8 anos</b> (duas legislaturas). O Senado se renova a cada 4 anos, alternadamente, por <b>1/3 e 2/3</b>."),
    ("Qual o mínimo e o máximo de deputados por Estado? E por Território?",
     "Mínimo de <b>8</b> e máximo de <b>70</b> por Estado; <b>4</b> por Território. O total é fixado em lei complementar."),
    ("Quem julga o Procurador-Geral da República por crime de responsabilidade? Precisa de autorização da Câmara?",
     "O <b>Senado</b> julga, <b>direto</b>, sem autorização da Câmara. O mesmo vale para ministros do STF, membros do CNJ e do CNMP e o AGU."),
])

# =====================================================================
# CAPÍTULO II — ÓRGÃOS E FUNCIONAMENTO
# =====================================================================
opener("II", "Capítulo II", "Órgãos e<br/>funcionamento",
       ["Por dentro, o Congresso funciona como uma grande repartição: tem uma direção (a Mesa), equipes especializadas (as comissões) "
        "e uma assembleia geral (o Plenário).",
        "Este capítulo mostra quem dirige as Casas, como se decide, quando o Congresso trabalha e quem pode chamá-lo nas férias."],
       [("Mesa, comissões e Plenário", "c2-org"), ("Quórum e funcionamento", "c2-fun"),
        ("Reuniões e sessões extraordinárias", "c2-reu"), ("Flashcards do capítulo", "fc2")],
       "hourglass", "Cap. II · Órgãos e funcionamento", "cap2")

H1("Mesa, comissões e Plenário", "c2-org", kicker="Capítulo II · Material, item 2.7")
H2("Mesa Diretora", "c2-org-a", "alta")
callout("ana", [
    "Num <b>grêmio estudantil</b>, todos os alunos votam nas assembleias, mas há uma <b>diretoria</b> que organiza as reuniões, decide a pauta, "
    "abre e fecha a sessão e cuida dos papéis. A diretoria não decide pelos alunos: ela conduz o trabalho.",
    "- <b>\"A diretoria do grêmio\"</b> é a <b>Mesa</b>.",
    "- <b>\"A assembleia dos alunos\"</b> é o <b>Plenário</b>.",
    "- <b>\"O mandato da diretoria\"</b> é de <b>2 anos</b>, e a mesma pessoa não pode repetir o cargo seguidamente dentro da mesma legislatura."])
P("A Mesa cuida da administração e conduz os trabalhos de cada Casa. A <b>Mesa do Congresso</b> é presidida pelo <b>Presidente do Senado</b>; "
  "os outros cargos são ocupados, alternadamente, pelos ocupantes de cargos equivalentes na Câmara e no Senado (art. 57, § 5º).")
B("Mandato de <b>2 anos</b>, com eleição em sessões preparatórias a partir de <b>1º de fevereiro</b> do primeiro ano da legislatura.")
B("A composição respeita, tanto quanto possível, a <b>proporcionalidade partidária</b>.")
B("É <b>vedada a recondução para o mesmo cargo na eleição imediatamente seguinte</b> (art. 57, § 4º).")
callout("key", ["O STF leu a regra assim (ADI 6.524, 2020): <b>dentro da mesma legislatura</b>, o Presidente da Câmara ou do Senado não pode ser reeleito. "
                "<b>Em nova legislatura</b>, pode. A EC 16/97, que permitiu a reeleição no Executivo, não mudou o art. 57, § 4º."])
callout("ex", ["João preside a Câmara em 2023–2024. Não pode presidir em 2025–2026, porque é a mesma legislatura (2023–2026). "
               "Pedro preside em 2025–2026, é reeleito deputado e pode presidir de novo em 2027–2028: começou outra legislatura."])
callout("corr", ["O material diz (p. 9) que a proibição não vale obrigatoriamente nos Estados e Municípios. Está desatualizado. Desde 2021–2022 "
                 "o STF fixou que Assembleias e Câmaras Municipais podem permitir a reeleição da Mesa, mas <b>só uma vez seguida</b> para o mesmo cargo "
                 "(ADIs sobre as Assembleias e ADPF 871, sobre Câmara Municipal)."])
callout("stf", [
    "<b>ADI 6.524 (dezembro/2020): a reeleição de Maia e Alcolumbre.</b> No fim de 2020, discutia-se se os então presidentes da Câmara e do "
    "Senado poderiam ser reeleitos para mais dois anos dentro da mesma legislatura. Um partido pediu ao STF que dissesse qual era a leitura "
    "correta do art. 57, § 4º, e houve votos defendendo que a regra poderia ser flexibilizada.",
    "A maioria do Tribunal decidiu que <b>não</b>: dentro da mesma legislatura, é vedada a recondução para o mesmo cargo da Mesa. A regra só "
    "\"zera\" quando começa uma nova legislatura. Os dois não puderam concorrer, e novas eleições escolheram outros presidentes em 2021."])
H2("Mesa das Assembleias: eleições na época certa", "c2-org-b", "media")
B("A Constituição Estadual <b>não pode</b> marcar, no início da legislatura, a eleição das Mesas dos <b>dois biênios</b> de uma vez (ADI 7.350, 2024).")
B("A eleição do segundo biênio só pode ocorrer <b>a partir de outubro do ano anterior</b> ao novo mandato (ADI 7.733, 2024).")
callout("key", ["A lógica é a mesma das eleições gerais: o voto deve estar perto do mandato, para refletir a vontade atual da Casa e permitir avaliar quem está no cargo."])
callout("pal", ["<b>Mesa</b> é a <b>diretoria</b> da Casa: o presidente, os vice-presidentes e os secretários, eleitos para <b>2 anos</b>, sem reeleição para o mesmo cargo na eleição seguinte (dentro da mesma legislatura). Exemplo: o Presidente da Câmara, que decide o que entra na pauta, é o chefe da Mesa."])
H2("Comissões", "c2-org-c", "media")
P("São grupos menores de parlamentares que estudam os projetos e dão parecer. Também fazem audiências públicas, convocam Ministros e ouvem autoridades e cidadãos.")
B("<b>Permanentes:</b> atravessam as legislaturas. Ex.: Comissão de Constituição e Justiça.")
B("<b>Temporárias:</b> têm prazo e objetivo certos. Ex.: as CPIs.")
B("<b>Deliberação conclusiva:</b> o regimento pode permitir que a comissão aprove o projeto <b>sem ir ao Plenário</b>. Se <b>1/10</b> dos membros da Casa recorrer, o Plenário decide (art. 58, § 2º, I).")
H2("Plenário", "c2-org-d", "baixa")
P("É o órgão máximo de cada Casa, formado por todos os seus membros. Câmara e Senado têm cada um o seu.")

H1("Quórum e funcionamento", "c2-fun", kicker="Capítulo II · Material, item 2.8 · art. 47")
H2("Dois quóruns diferentes", "c2-fun-a", "alta")
P("Para <b>abrir</b> a sessão é preciso a presença da <b>maioria absoluta</b> dos membros. Para <b>aprovar</b>, basta a <b>maioria dos votos</b>, "
  "com a maioria absoluta presente, salvo quando a Constituição exigir outro número (art. 47).")
callout("ex", ["Na Câmara (513), a sessão só começa com 257 presentes. Se estiverem 300 e o projeto for de lei ordinária, ganha a proposta com mais votos."])
callout("key", ["\"Maioria de votos\" é a proposta que recebe <b>mais votos</b>. Com abstenções, brancos ou mais de duas opções, ela pode vencer sem chegar à metade mais um dos presentes."])
B("O fim da <b>legislatura</b> encerra as CPIs que estiverem em andamento.")

callout("caso", [
    "<i>Caso fictício.</i> No Senado (81 membros), estão presentes 45 senadores e se vota um projeto de lei ordinária. O resultado é 20 votos a "
    "favor, 15 contra e 10 abstenções. O projeto está <b>aprovado</b>: havia maioria absoluta presente (mais de 41) e a proposta recebeu "
    "mais votos favoráveis do que contrários. Se o projeto fosse de <b>lei complementar</b>, estaria rejeitado: precisaria de 41 votos \"sim\"."])
callout("pal", ["São dois números diferentes. Para <b>abrir a votação</b>, precisa estar presente a <b>maioria absoluta</b> (257 deputados). Para <b>aprovar</b>, basta a <b>maioria dos votos</b> de quem está ali. Exemplo: com 300 deputados presentes, o projeto de lei ordinária passa com 151 votos \"sim\"; com 200 presentes, nem se vota."])
H1("Reuniões e sessões extraordinárias", "c2-reu", kicker="Capítulo II · Material, itens 2.9 e 2.9.1 · art. 57")
H2("O calendário do Congresso", "c2-reu-a", "alta")
P("O Congresso trabalha num calendário anual, como uma escola: tem dois \"semestres\" e duas pausas. Os períodos de trabalho formam a "
  "<b>sessão legislativa ordinária</b>; as pausas são os <b>recessos</b>. Nas pausas, o Congresso só se reúne se for convocado, e aí o "
  "trabalho se chama <b>sessão legislativa extraordinária</b>.")
ill("A sessão legislativa ordinária", 112, session_fn,
    caption="Entre os períodos ficam os recessos. A sessão não é interrompida sem a aprovação da LDO.")
B("A <b>sessão legislativa ordinária</b> é o ano de trabalho: de <b>2 de fevereiro a 17 de julho</b> e de <b>1º de agosto a 22 de dezembro</b>.")
B("O primeiro período não termina sem a aprovação do projeto de <b>Lei de Diretrizes Orçamentárias</b>.")
B("Nos recessos, o Congresso pode ser chamado em <b>sessão legislativa extraordinária</b>.")
callout("pal", ["<b>Recesso</b> é a pausa entre os períodos da sessão legislativa (de 18 a 31 de julho e de 23 de dezembro a 1º de fevereiro). <b>Sessão extraordinária</b> é o Congresso trabalhar no recesso, só para o assunto da convocação, <b>sem receber nada a mais</b> por isso. Exemplo: em janeiro, o Presidente convoca o Congresso para votar uma reforma urgente; a convocação precisa ser aprovada pela maioria absoluta de cada Casa."])
H2("Quem convoca e quando", "c2-reu-b", "alta")
table([["Quem convoca", "Para quê", "Precisa de confirmação?"],
       ["<b>Presidente do Senado</b>", "Estado de defesa, intervenção federal, pedido de estado de sítio; compromisso e posse do Presidente e do Vice",
        "<b>Não</b>: a convocação já basta."],
       ["Presidente da República, Presidentes da Câmara e do Senado, ou a maioria dos membros das duas Casas",
        "Urgência ou interesse público relevante", "<b>Sim</b>: aprovação da maioria absoluta de cada Casa (EC 50/2006)."]],
      [0.34, 0.40, 0.26])
callout("key", ["Na sessão extraordinária, o Congresso só vota <b>a matéria da convocação</b>. A exceção são as <b>medidas provisórias em vigor</b>, que entram na pauta automaticamente (art. 57, §§ 7º e 8º)."])
B("É <b>proibido pagar parcela indenizatória</b> (os antigos <i>jetons</i>) pela convocação extraordinária (EC 50/2006).")
callout("fgv", ["\"Convocado extraordinariamente, o Congresso aprovou também um projeto fora da pauta.\" A resposta é: <b>vício</b>. Fora da convocação, só as MPs em vigor."])

callout("caso", [
    "<i>Caso fictício.</i> Em 10 de janeiro, durante o recesso, o Presidente da República convoca o Congresso para votar um projeto urgente sobre "
    "socorro a cidades atingidas por enchentes. A convocação só vale se for <b>aprovada pela maioria absoluta</b> de cada Casa. Aprovada, o "
    "Congresso vota o projeto e as MPs em vigor. Um deputado aproveita para pôr em votação um projeto sobre o horário de verão: <b>não pode</b>, "
    "porque está fora da convocação. E nenhum parlamentar recebe pagamento extra pela convocação."])
flashcards("fc2", [
    ("O Presidente do Senado pode ser reeleito para o cargo dentro da mesma legislatura?",
     "Não (art. 57, § 4º; ADI 6.524). Em <b>nova legislatura</b>, pode."),
    ("Uma Assembleia Legislativa pode permitir reeleições ilimitadas da sua Mesa?",
     "Não. O STF admite reeleição nos Estados e Municípios, mas <b>só uma vez seguida</b> para o mesmo cargo."),
    ("Qual o quórum para abrir a sessão e qual o quórum para aprovar uma lei ordinária?",
     "Abrir: presença da <b>maioria absoluta</b>. Aprovar: <b>maioria dos votos</b>, presente a maioria absoluta (art. 47)."),
    ("Quais as datas da sessão legislativa ordinária?",
     "<b>2/2 a 17/7</b> e <b>1º/8 a 22/12</b>. O primeiro período só termina com a LDO aprovada."),
    ("Que convocação extraordinária dispensa a confirmação da maioria absoluta das Casas?",
     "A do <b>Presidente do Senado</b> para estado de defesa, intervenção federal, pedido de sítio ou posse do Presidente e do Vice."),
    ("Na sessão extraordinária, o que pode ser votado além da matéria da convocação?",
     "Só as <b>medidas provisórias em vigor</b>, que entram automaticamente na pauta."),
])

# =====================================================================
# CAPÍTULO III — CPI
# =====================================================================
opener("III", "Capítulo III", "Comissões<br/>de Inquérito",
       ["A CPI é o Congresso de lupa na mão. Ela investiga com poderes de juiz, mas não é juiz: não condena, não prende e não decide nada sobre culpa.",
        "É um dos temas mais cobrados da OAB. A pergunta quase sempre é a mesma: <b>a CPI podia fazer isso?</b>"],
       [("Criação da CPI", "c3-cri"), ("Poderes e direitos dos depoentes", "c3-pod"),
        ("O que a CPI não pode e o controle judicial", "c3-nao"), ("Flashcards do capítulo", "fc3")],
       "lens", "Cap. III · CPI", "cap3")

H1("Criação da CPI", "c3-cri", kicker="Capítulo III · Material, itens 2.10 e 2.10.1 · art. 58, § 3º")
H2("Os três requisitos", "c3-cri-a", "altissima")
P("A <b>Comissão Parlamentar de Inquérito</b> é a forma mais forte de fiscalização do Legislativo. Quando surge a suspeita de um problema "
  "grave na administração pública, um grupo de parlamentares pode criar uma comissão com poderes de investigação parecidos com os de um juiz: "
  "ouvir testemunhas, requisitar documentos, quebrar sigilos. Mas a CPI <b>não julga nem pune</b>: ela investiga e, se encontrar indícios "
  "de crime, envia as conclusões ao Ministério Público.")
callout("ana", [
    "Pense num <b>condomínio</b> que desconfia de desvio no dinheiro da reforma. Um grupo de moradores contrata um <b>detetive</b>, que pode "
    "examinar notas fiscais, conversar com funcionários e pedir extratos. No fim, ele entrega um relatório. Quem decide se alguém será "
    "processado não é o detetive: é a assembleia, e quem condena é o juiz.",
    "- <b>\"O detetive\"</b> é a <b>CPI</b>: investiga com poderes amplos.",
    "- <b>\"O grupo de moradores que contrata\"</b> é a <b>minoria parlamentar</b>: basta 1/3 da Casa.",
    "- <b>\"Quem recebe o relatório e decide processar\"</b> é o <b>Ministério Público</b>.",
    "- <b>\"Quem condena\"</b> é o <b>Judiciário</b>. A CPI nunca condena ninguém."])
P("As CPIs têm <b>poderes de investigação próprios das autoridades judiciais</b>. São criadas pela Câmara, pelo Senado ou pelas duas juntas "
  "(a <b>CPMI</b>, mista), e mandam as conclusões ao <b>Ministério Público</b>. Regula a matéria a Lei 1.579/1952. Para criar, bastam três coisas:")
ill("Os requisitos do art. 58, § 3º", 100, boxes([("1/3", "dos membros da Casa (ou de cada Casa, na CPMI)"),
                                                  ("Fato", "determinado"), ("Prazo", "certo")]),
    caption="Cumpridos os três, a CPI tem de ser criada.")
callout("key", ["A CPI é <b>direito da minoria</b>. Cumpridos os requisitos, o Presidente da Casa <b>tem de instalar</b>: não há votação nem escolha política "
                "(MS 37.760, 2021, caso da CPI da Covid). Estados, DF e Municípios <b>não podem criar outros requisitos</b>."])
callout("ex", ["Um terço dos senadores pede CPI para investigar compras de vacinas, com prazo de 90 dias. O Presidente do Senado diz que \"não é o momento\". "
               "Cabe <b>mandado de segurança no STF</b>, e a CPI deve ser instalada."])
callout("stf", [
    "<b>MS 24.831 (2005): a CPI dos Bingos.</b> Senadores reuniram 1/3 das assinaturas para criar uma CPI sobre casas de bingo, mas os líderes "
    "partidários da maioria simplesmente <b>não indicaram</b> os membros da comissão, e ela nunca começava. O STF decidiu que a CPI é um "
    "<b>direito da minoria</b>: se os líderes se omitem, o Presidente da Casa deve indicar os membros. Travar a CPI pela inércia é fraudar a Constituição.",
    "<b>MS 37.760 (2021): a CPI da Covid.</b> Com as assinaturas reunidas, o Presidente do Senado adiava a instalação, alegando que não era o "
    "momento, por causa da pandemia. Dois senadores impetraram mandado de segurança. O STF mandou instalar: cumpridos os três requisitos, a "
    "instalação é <b>obrigatória</b>, e o Presidente da Casa não faz juízo de conveniência."])
callout("pal", ["<b>CPI</b> é uma investigação feita por parlamentares, com <b>poderes de juiz para colher provas</b>. Para criar, bastam <b>1/3 das assinaturas</b> da Casa (171 deputados ou 27 senadores), um <b>fato determinado</b> e um <b>prazo certo</b>. A maioria não pode impedir: é um direito da minoria. Exemplo: a oposição colhe 27 assinaturas no Senado e a CPI precisa ser instalada."])
H2("Fato determinado", "c3-cri-b", "alta")
B("Pode ser um fato ou vários ligados por um ponto comum.")
B("A CPI pode investigar o que se liga, direta ou indiretamente, ao fato principal, mas <b>não pode ampliar</b> a investigação para outro assunto.")
B("A exigência serve para controlar a própria comissão.")
H2("Prazo certo", "c3-cri-c", "alta")
B("O prazo pode ser <b>prorrogado</b>, mas nunca além do fim da <b>legislatura</b>.")
callout("upd", ["<b>CPMI do INSS (MS 40.799, março/2026):</b> por 8 a 2, o STF decidiu que a <b>prorrogação</b> depende de decisão interna do Parlamento. "
                "<b>Criar</b> a CPI é direito da minoria; <b>prorrogar</b> não é automático."], title=UPD)
H2("Outras regras de criação", "c3-cri-d", "media")
B("Pode haver <b>várias CPIs ao mesmo tempo</b> na mesma Casa.")
B("<b>Colegialidade:</b> as decisões são da comissão, pela maioria, e não de um membro isolado. Toda decisão precisa ser <b>fundamentada</b>.")
B("Para deliberar, é preciso a presença da maioria absoluta dos membros da comissão (regimentos da Câmara e do Senado).")

H1("Poderes e direitos dos depoentes", "c3-pod", kicker="Capítulo III · Material, itens 2.10.2 a 2.10.4")
H2("O que a CPI pode fazer", "c3-pod-a", "altissima")
ill("A CPI pode x a CPI não pode", 205, two_panels(
    ("A CPI pode", ["Convocar particulares e autoridades para depor",
                    "Mandar conduzir <b>testemunha</b> que falta, com a polícia",
                    "Determinar perícias, exames e diligências; requisitar documentos e informações",
                    "Quebrar sigilo <b>bancário, fiscal e de dados telefônicos</b> (a lista de ligações)",
                    "Prender em <b>flagrante</b>, como qualquer pessoa"]),
    ("A CPI não pode", ["Decretar prisão, salvo em flagrante",
                        "<b>Interceptação telefônica</b> (escuta)",
                        "<b>Busca e apreensão</b> em domicílio",
                        "Medidas cautelares, como <b>indisponibilidade de bens</b>",
                        "Anular atos do Executivo ou investigar atos jurisdicionais"])),
    caption="O que fica do lado direito está sob reserva de jurisdição: só um juiz pode determinar.")
callout("key", ["<b>Reserva de jurisdição</b> é o conjunto de medidas que só um juiz pode decretar. A CPI tem poderes \"de juiz\" para investigar, mas não entra nessa reserva."])
callout("ex", ["Uma CPI quer ouvir as conversas telefônicas de um empresário. Não pode: a escuta é interceptação e depende de juiz. "
               "Ela pode, com decisão fundamentada, pedir à operadora a <b>lista das ligações</b> feitas e recebidas: é quebra de sigilo de dados."])
B("A quebra de sigilo precisa de <b>fundamentação individual</b>: apontar a conduta, os indícios, a utilidade da medida e quais dados se buscam (MS 38.130 AgR, 2022).")
callout("upd", ["Em 2026, o Min. Flávio Dino anulou quebras de sigilo votadas <b>\"em bloco\"</b> pela CPMI do INSS, sem análise de cada caso. O Plenário ainda não concluiu o julgamento. "
                "A ideia já é segura para a prova: <b>cada quebra precisa da sua justificativa</b>."], title=UPD)
callout("stf", [
    "<b>MS 23.452 (1999): o limite da fundamentação.</b> Uma CPI do Senado quebrou os sigilos bancário, fiscal e telefônico de um investigado "
    "sem explicar por quê. No julgamento, o STF traçou o mapa que vale até hoje: a CPI <b>pode</b> quebrar esses sigilos por autoridade própria, "
    "sem ordem judicial, mas a decisão precisa ser <b>fundamentada</b>, apontando fatos concretos que justifiquem a medida, como faria um juiz. "
    "Sem fundamentação, a quebra é nula. E a CPI não pode praticar os atos sob reserva de jurisdição."])
callout("caso", [
    "<i>Caso fictício.</i> A CPI da Merenda, numa Assembleia Legislativa, aprova em uma única votação a quebra do sigilo bancário de 40 "
    "pessoas, com a justificativa genérica \"para apurar os fatos\". Um dos atingidos é um cozinheiro de escola sem relação com contratos. "
    "Ele pode ir ao Tribunal de Justiça: a quebra é nula para ele, porque não houve <b>fundamentação individual</b>. Para o empresário cuja "
    "empresa recebeu os pagamentos suspeitos, com indícios descritos na decisão, a quebra seria válida."])
callout("pal", ["<b>Quebrar o sigilo</b> é ter acesso a dados que a pessoa guarda em segredo: extratos bancários, declarações de imposto, lista de ligações feitas. A CPI pode, com decisão fundamentada. Já <b>escutar a conversa</b> (interceptação telefônica) é <b>reserva de jurisdição</b>: só o juiz manda. Exemplo: a CPI pode saber para quem o investigado ligou, mas não o que ele disse."])
H2("CPIs de Estados e Municípios", "c3-pod-b", "media")
B("<b>CPI estadual</b> tem os mesmos poderes da federal, por simetria, e pode quebrar sigilo bancário (ACO 730, 2004).")
B("Sobre a <b>CPI municipal</b>, há ministros que negam a quebra de sigilo bancário, porque o Município não tem Judiciário próprio. É tema controvertido.")
callout("upd", ["Falta no material: a CPI <b>não pode convocar Governador</b> para depor, nem como testemunha (ADPF 848, 2021, CPI da Covid). Fere a autonomia dos Estados."],
        title="O QUE FALTA NO MATERIAL")
callout("cor", [
    "- <b>Posição mais aceita:</b> a CPI estadual tem os mesmos poderes da federal, incluindo a quebra de sigilo bancário (ACO 730).",
    "- <b>Sobre a CPI municipal, há duas leituras.</b> Uma parte entende que ela também pode quebrar sigilos, pela simetria. Outra, "
    "com votos de ministros do STF, nega, porque o Município não tem Poder Judiciário e a CPI tem \"poderes de autoridade judicial\". "
    "Não há decisão do Plenário fechando a questão; a FGV costuma evitar o tema ou cobrar a posição de que é controvertido."])
H2("Testemunha x investigado", "c3-pod-c", "altissima")
table([["", "Testemunha", "Investigado"],
       ["Precisa comparecer?", "<b>Sim</b>. Se faltar sem motivo, pode ser <b>conduzida coercitivamente</b>.",
        "<b>Não</b>, segundo a 2ª Turma (HC 171.438, 2019). Não pode haver condução coercitiva."],
       ["Pode ficar calado?", "Sim, sobre o que possa incriminá-la ou estiver protegido por sigilo profissional.", "Sim: tem direito ao silêncio."],
       ["Advogado", "Pode ser assistida e consultá-lo durante o depoimento.", "Idem."]],
      [0.22, 0.39, 0.39], first_col_bold=True)
P("Todo depoente pode:")
N(["ficar calado no interrogatório, mesmo como testemunha, quando a resposta puder incriminá-lo;",
   "recusar-se a responder para proteger o <b>sigilo profissional</b>;",
   "não produzir prova contra si mesmo;",
   "ser assistido por <b>advogado</b>, de forma ativa;",
   "recorrer ao Judiciário se seus direitos forem violados."])
B("Os depoentes <b>não têm direito ao contraditório</b> na CPI: ela investiga, não acusa.")
B("Algumas autoridades podem combinar <b>dia, hora e local</b> razoáveis. Na prática, a CPI oferece opções e a autoridade escolhe.")
callout("fgv", ["\"Convocado como investigado, Fulano não compareceu, e a CPI determinou a condução coercitiva.\" A resposta é: <b>ilegal</b>. Se fosse testemunha, seria válida."])

callout("cor", [
    "- <b>Posição da 2ª Turma (HC 171.438, 2019):</b> o <b>investigado</b> não é obrigado a comparecer, porque o direito de não se incriminar "
    "inclui o de não participar do ato. Por isso não pode ser conduzido à força.",
    "- <b>Posição de outros ministros, frequente na CPI da Covid:</b> a pessoa convocada deve comparecer, mas pode ficar calada sobre o que a "
    "incrimine. Vários habeas corpus de 2021 garantiram o silêncio, e não a ausência.",
    "- <b>Para a prova:</b> o que é pacífico é o <b>direito ao silêncio</b> e a assistência de advogado. Se a questão perguntar da condução "
    "coercitiva do investigado, a resposta esperada é que ela não cabe."])
callout("pal", ["<b>Direito ao silêncio</b> é não responder ao que possa incriminar a própria pessoa. <b>Testemunha</b> conta o que sabe e precisa dizer a verdade; <b>investigado</b> pode ficar calado sobre os fatos que o comprometem. Exemplo: um advogado acompanha o empresário investigado na CPI e o orienta a não responder sobre os pagamentos suspeitos; ele não pode ser preso por isso."])
H1("O que a CPI não pode e o controle judicial", "c3-nao", kicker="Capítulo III · Material, itens 2.10.5 a 2.10.7")
H2("As proibições", "c3-nao-a", "alta")
dark_grid([("Prisão", "Só em flagrante. Nenhuma outra espécie."),
           ("Cautelares", "Nenhuma medida cautelar penal ou civil."),
           ("Busca domiciliar", "Busca e apreensão em casa depende de juiz."),
           ("Escuta", "Interceptação telefônica é só com ordem judicial."),
           ("Atos do Executivo", "A CPI não anula nada: investiga."),
           ("Bens", "Não decreta indisponibilidade de bens.")])
B("A CPI também <b>não pode divulgar indevidamente</b> os dados sigilosos que obtiver.")
H2("Quem controla a CPI", "c3-nao-b", "alta")
B("A CPI é extensão da Casa que a criou. A CPI do Congresso é controlada <b>diretamente pelo STF</b>, por <b>mandado de segurança ou habeas corpus</b> (art. 102, I, \"d\" e \"i\").")
B("No MS, a autoridade coatora é o <b>Presidente da CPI</b>, e não a Mesa da Casa.")
B("Terminada a CPI, o MS e o HC <b>perdem o objeto</b>, tenha ou não sido aprovado o relatório final (regra geral).")
callout("ex", ["Uma CPI do Senado quebra o sigilo bancário de um empresário sem dizer por quê. O advogado impetra <b>mandado de segurança no STF</b> contra o <b>Presidente da CPI</b>."])
callout("pal", ["Quem controla a CPI é o <b>Judiciário</b>, pelo <b>mandado de segurança</b> (contra quebra de sigilo sem motivo) e pelo <b>habeas corpus</b> (contra ameaça à liberdade). CPI do Congresso é controlada pelo <b>STF</b>. Exemplo: o advogado do investigado impetra HC no STF para garantir que ele possa ficar calado e sair do depoimento."])
H2("Leis estaduais e a CPI", "c3-nao-c", "baixa")
P("Lei estadual não pode impor ao Ministério Público deveres de prioridade e de prestar contas à Assembleia sobre as conclusões das CPIs. "
  "Invade a competência da União para legislar sobre processo e a autonomia do MP (ADI 3.041).")
callout("low", ["Julgado pontual, de pouca cobrança. Guarde a ideia: as conclusões da CPI vão ao MP, que decide com independência o que fazer."])

flashcards("fc3", [
    ("Quais os três requisitos para criar uma CPI?",
     "Requerimento de <b>1/3</b> dos membros, <b>fato determinado</b> e <b>prazo certo</b> (art. 58, § 3º)."),
    ("Cumpridos os requisitos, o Presidente da Casa pode deixar de instalar a CPI?",
     "Não. É <b>direito da minoria</b> e ato vinculado (MS 37.760). Cabe MS no STF."),
    ("A CPI pode determinar interceptação telefônica?",
     "Não. Está sob <b>reserva de jurisdição</b>. Ela pode quebrar o sigilo dos <b>dados</b> telefônicos (a lista de ligações), com fundamentação."),
    ("A CPI pode decretar a indisponibilidade de bens de um investigado?",
     "Não. Medidas cautelares, penais ou civis, são exclusivas do Judiciário."),
    ("O investigado é obrigado a comparecer à CPI?",
     "Segundo a 2ª Turma do STF (HC 171.438), <b>não</b>, e não pode ser conduzido à força. A testemunha pode ser conduzida."),
    ("Quem julga MS contra ato de CPI do Senado? Quem é a autoridade coatora?",
     "O <b>STF</b>, originariamente. A autoridade coatora é o <b>Presidente da CPI</b>."),
    ("A prorrogação de uma CPI é direito da minoria?",
     "Não. Segundo o STF (MS 40.799, 2026), prorrogar depende de decisão interna da Casa, até o limite da legislatura. Só a <b>criação</b> é direito da minoria."),
    ("A CPI pode convocar Governador de Estado para depor?",
     "Não (ADPF 848, 2021). Fere a autonomia federativa."),
])

# =====================================================================
# CAPÍTULO IV — COMPETÊNCIAS
# =====================================================================
opener("IV", "Capítulo IV", "As competências",
       ["Cada Casa tem a sua lista de tarefas. Algumas dependem da assinatura do Presidente; outras o Congresso resolve sozinho, por decreto legislativo ou resolução.",
        "Este capítulo traz o art. 48 (com sanção), o art. 49 (sem sanção) e as listas privativas da Câmara (art. 51) e do Senado (art. 52), incluindo o impeachment."],
       [("Congresso: com e sem sanção", "c4-cn"), ("Câmara dos Deputados", "c4-cd"),
        ("Senado Federal", "c4-sf"), ("Flashcards do capítulo", "fc4")],
       "seal", "Cap. IV · Competências", "cap4")

H1("Congresso: com e sem sanção", "c4-cn", kicker="Capítulo IV · Material, item 2.11 · arts. 48 e 49")
H2("A diferença que mais importa", "c4-cn-a", "alta")
P("O Congresso decide de duas maneiras. Em alguns assuntos ele faz <b>leis</b>, e aí precisa do Presidente: o projeto vai à sanção ou ao veto. "
  "Em outros, a Constituição lhe deu a palavra <b>final e exclusiva</b>, e ele decide sozinho, por <b>decreto legislativo</b>. A pergunta que "
  "resolve quase toda questão é: <b>o Presidente participa ou não?</b>")
callout("ana", [
    "Num <b>condomínio</b>, algumas decisões da assembleia só valem depois que o <b>síndico</b> assina, porque ele vai executá-las, como mudar o "
    "regulamento da garagem. Outras são da assembleia sozinha, sem passar pelo síndico, como <b>aprovar as contas do próprio síndico</b>: seria "
    "estranho ele assinar a aprovação das próprias contas.",
    "- <b>\"Decisão que o síndico assina\"</b> é a <b>lei do art. 48</b>, com sanção.",
    "- <b>\"Decisão só da assembleia\"</b> é o <b>decreto legislativo do art. 49</b>, sem sanção.",
    "Repare na lógica: o art. 49 reúne justamente os temas em que o Congresso <b>controla o Presidente</b> (contas, viagens, estado de sítio, sustação de atos)."])
table([["", "Art. 48", "Art. 49"],
       ["Natureza", "Atribuições legislativas, \"não exclusivas\"", "Competência <b>exclusiva</b> do Congresso"],
       ["Instrumento", "<b>Lei</b>", "<b>Decreto legislativo</b>"],
       ["Sanção do Presidente", "<b>Sim</b>", "<b>Não</b>"],
       ["Quórum", "O da lei (em regra, maioria simples)", "Maioria simples nas duas Casas"]],
      [0.22, 0.39, 0.39], first_col_bold=True)
callout("mem", ["Art. <b>48</b> = lei, <b>com</b> o Presidente. Art. <b>49</b> = decreto legislativo, <b>sem</b> o Presidente."])
callout("pal", ["<b>Com sanção</b> (art. 48): o Congresso aprova uma <b>lei</b> e o Presidente concorda ou veta. <b>Sem sanção</b> (art. 49): o Congresso decide <b>sozinho</b>, por <b>decreto legislativo</b>. Exemplo: o salário do Presidente é fixado pelo Congresso, sem sanção, porque seria estranho o próprio Presidente vetar o próprio salário."])
H2("Art. 48: dispor sobre as matérias da União", "c4-cn-b", "media")
P("A lista é <b>exemplificativa</b> e trata de matérias de interesse da União. Os itens principais:")
table([["Tema", "Exemplos do art. 48"],
       ["Dinheiro", "Sistema tributário; PPA, LDO e orçamento; operações de crédito e dívida; moeda e seus limites de emissão; matéria financeira e cambial."],
       ["Território", "Limites do território, espaço aéreo e marítimo; incorporação ou desmembramento de Estados e Territórios, ouvidas as Assembleias; mudança temporária da sede do Governo."],
       ["Administração", "Criar e extinguir cargos e Ministérios (observado o art. 84, VI, \"b\"); organização do Judiciário, MP e Defensoria da União e dos Territórios."],
       ["Outros", "Efetivo das Forças Armadas; planos de desenvolvimento; <b>anistia</b>; telecomunicações; <b>subsídio dos ministros do STF</b>."]],
      [0.2, 0.8], first_col_bold=True)
callout("fgv", ["<b>Anistia</b> é dada por <b>lei</b> do Congresso (art. 48, VIII), com sanção. <b>Indulto e graça</b> são do Presidente, por decreto (art. 84, XII)."])
H2("Art. 49: o que o Congresso resolve sozinho", "c4-cn-c", "alta")
table([["Inciso", "Competência exclusiva"],
       ["I", "Resolver definitivamente sobre tratados que acarretem encargos ou compromissos gravosos ao patrimônio nacional."],
       ["II", "Autorizar o Presidente a declarar guerra, celebrar a paz e permitir trânsito de forças estrangeiras."],
       ["III", "Autorizar o Presidente e o Vice a se ausentarem do país por <b>mais de 15 dias</b>."],
       ["IV", "<b>Aprovar</b> o estado de defesa e a intervenção federal; <b>autorizar</b> o estado de sítio; suspender qualquer deles."],
       ["V", "<b>Sustar atos normativos do Executivo</b> que exorbitem do poder regulamentar ou da delegação legislativa."],
       ["VI", "Mudar temporariamente a sua sede."],
       ["VII e VIII", "Fixar o subsídio dos deputados e senadores (idêntico), do Presidente, do Vice e dos Ministros."],
       ["IX", "<b>Julgar anualmente as contas do Presidente</b> e apreciar os relatórios dos planos de governo."],
       ["X e XI", "Fiscalizar os atos do Executivo, inclusive da administração indireta; zelar pela própria competência legislativa."],
       ["XII", "Apreciar concessões e renovações de rádio e TV."],
       ["XIII", "Escolher <b>2/3 dos ministros do TCU</b>."],
       ["XIV a XVII", "Aprovar iniciativas nucleares; <b>autorizar referendo e convocar plebiscito</b>; autorizar mineração e uso de recursos hídricos em terras indígenas; aprovar alienação de terras públicas acima de <b>2.500 hectares</b>."],
       ["XVIII", "Decretar o estado de calamidade pública nacional (EC 109/2021)."]],
      [0.14, 0.86], first_col_bold=True)
callout("fgv", ["Atenção ao verbo: estado de defesa e intervenção são <b>aprovados depois</b>; o estado de sítio é <b>autorizado antes</b>.",
                "Ausência do Presidente por <b>até</b> 15 dias não precisa de autorização; <b>mais</b> de 15, precisa."])

callout("caso", [
    "<i>Caso fictício.</i> O Presidente da República faz uma viagem oficial de 20 dias à Ásia sem pedir autorização ao Congresso. Ele "
    "descumpriu o art. 49, III, que exige autorização para ausência de <b>mais de 15 dias</b>, e a conduta pode configurar crime de "
    "responsabilidade. Se a viagem fosse de 14 dias, não precisaria de autorização nenhuma. Repare que a autorização é dada por <b>decreto "
    "legislativo</b>: o próprio Presidente não participa da decisão sobre a sua viagem."])
H1("Câmara dos Deputados", "c4-cd", kicker="Capítulo IV · Material, item 2.12 · art. 51")
H2("A lista privativa", "c4-cd-a", "alta")
P("A Câmara exerce estas competências por <b>resolução</b>, sem sanção.")
table([["Inciso", "Competência privativa da Câmara"],
       ["I", "<b>Autorizar, por 2/3 dos membros</b>, a instauração de processo contra o Presidente, o Vice e os Ministros de Estado."],
       ["II", "<b>Tomada de contas</b> do Presidente, se ele não as apresentar em <b>60 dias</b> após a abertura da sessão legislativa."],
       ["III e IV", "Elaborar o regimento; dispor sobre organização, polícia e cargos; ter iniciativa da <b>lei</b> que fixa a remuneração dos seus servidores."],
       ["V", "Eleger membros do Conselho da República."]],
      [0.14, 0.86], first_col_bold=True)
callout("key", ["A autorização da Câmara vale para o Presidente e o Vice em <b>qualquer crime</b>, comum ou de responsabilidade. Para o <b>Ministro</b>, só é exigida no crime "
                "<b>conexo</b> com o do Presidente; no crime próprio, ele é julgado pelo STF sem autorização."])
B("A autorização da Câmara <b>não obriga</b> o Senado a processar o Presidente: no caso Dilma, o Senado fez novo juízo de admissibilidade. Também não obriga o STF a receber a denúncia por crime comum.")
B("A iniciativa de lei do inciso IV vale para a remuneração dos <b>servidores</b> da Câmara. O subsídio dos <b>deputados</b> é fixado por decreto legislativo (art. 49, VII).")
callout("corr", ["O material diz (p. 8) que o Presidente deve prestar contas \"até 15 de abril\". O prazo é de <b>60 dias contados da abertura da sessão legislativa</b> (2 de fevereiro), o que leva ao início de abril."])

callout("stf", [
    "<b>ADPF 378 (dezembro/2015): o rito do impeachment de Dilma Rousseff.</b> Aberto o processo na Câmara, surgiram dúvidas sobre o rito: "
    "a comissão especial podia ser eleita por chapa avulsa e voto secreto? Depois da autorização da Câmara, o Senado era obrigado a instaurar o processo?",
    "O STF fixou o roteiro. A <b>Câmara</b> apenas <b>autoriza</b>, por 2/3. O <b>Senado</b> faz o seu próprio juízo de admissibilidade, por "
    "maioria simples, e só então instaura o processo; o afastamento do Presidente por até 180 dias começa nesse momento. A votação da comissão "
    "deveria ser <b>aberta</b>, sem chapa avulsa. O roteiro foi seguido em 2016."])
callout("pal", ["No impeachment há duas etapas. A <b>Câmara autoriza</b> o processo por <b>2/3</b> (342 deputados): é como o porteiro que deixa entrar. O <b>Senado julga</b>, presidido pelo Presidente do STF; condena por <b>2/3</b> (54 senadores), com perda do cargo e <b>8 anos</b> de inabilitação. Exemplo: em 2016, a Câmara autorizou e o Senado condenou a Presidente Dilma Rousseff."])
H1("Senado Federal", "c4-sf", kicker="Capítulo IV · Material, item 2.13 · art. 52")
H2("O Senado como tribunal: o impeachment", "c4-sf-a", "altissima")
P("O <b>impeachment</b> é o processo pelo qual o Presidente pode perder o cargo por cometer <b>crime de responsabilidade</b>: uma infração "
  "política, como atentar contra a Constituição, contra a probidade ou contra a lei orçamentária. Não é um processo criminal. É um julgamento "
  "político, feito pelo Congresso em duas etapas, para que a decisão de afastar quem foi eleito pelo voto popular seja tomada com muito cuidado.")
callout("ana", [
    "Pense na <b>destituição do síndico</b> num grande condomínio. Primeiro, a assembleia geral vota, com maioria reforçada, se aceita abrir o "
    "processo. Depois, um conselho menor, com regras de tribunal e presidido por um mediador neutro, ouve a defesa e decide.",
    "- <b>\"A assembleia que aceita abrir\"</b> é a <b>Câmara</b>: 2/3 dos deputados.",
    "- <b>\"O conselho que julga\"</b> é o <b>Senado</b>: 2/3 dos senadores para condenar.",
    "- <b>\"O mediador neutro\"</b> é o <b>Presidente do STF</b>, que conduz a sessão de julgamento, mas não vota."])
ill("Impeachment do Presidente", 120, flow_fn([
    ("Câmara autoriza", "2/3 dos deputados (342): juízo de admissibilidade", False),
    ("Senado processa e julga", "sessão presidida pelo Presidente do STF", True),
    ("Condenação", "2/3 dos senadores (54): perda do cargo + inabilitação por 8 anos", False)]),
    caption="Os Ministros e Comandantes só passam por este rito no crime conexo com o do Presidente.")
B("O Senado julga <b>direto</b>, sem autorização da Câmara: ministros do STF, membros do CNJ e do CNMP, PGR e AGU (art. 52, II).")
B("A pena é <b>só política</b>: perda do cargo e inabilitação para função pública por <b>8 anos</b>, sem prejuízo das sanções judiciais.")
callout("ex", ["No impeachment de 2016, o Senado votou separadamente a perda do cargo e a inabilitação, e aplicou só a perda. O \"fatiamento\" foi muito criticado, mas o STF não o anulou. "
               "Para a prova, siga a letra: as duas sanções vêm juntas."])
callout("cor", [
    "- <b>Posição majoritária na doutrina:</b> a perda do cargo e a inabilitação por 8 anos são penas <b>inseparáveis</b>, porque o art. 52, "
    "parágrafo único, liga as duas com a palavra \"com\". Por isso o \"fatiamento\" de 2016 foi muito criticado.",
    "- <b>Posição que prevaleceu no Senado em 2016:</b> a Lei 1.079/1950 permitiria votações separadas. O STF não anulou a decisão, mas "
    "também não firmou tese a favor dela.",
    "- <b>Para a prova:</b> responda pela letra da Constituição: condenação = <b>perda do cargo + inabilitação</b>."])
callout("pal", ["<b>Crime de responsabilidade</b> não é crime comum: é uma <b>infração política</b>, que leva à perda do cargo, e não à prisão. Exemplo: atentar contra a lei orçamentária, contra o livre exercício do Judiciário ou contra a probidade na administração."])
H2("Aprovar nomes: as sabatinas", "c4-sf-b", "alta")
callout("ana", [
    "Numa empresa, o <b>diretor-geral escolhe</b> o novo gerente financeiro, mas a nomeação só vale depois que o <b>conselho de administração "
    "aprova</b> o nome, após uma entrevista pública com o candidato.",
    "- <b>\"O diretor-geral que escolhe\"</b> é o <b>Presidente</b>.",
    "- <b>\"O conselho que entrevista e aprova\"</b> é o <b>Senado</b>, na sabatina.",
    "- <b>\"Duas vontades para um só ato\"</b> é o <b>ato composto</b>."])
P("O Senado aprova, por <b>voto secreto</b> e após <b>arguição pública</b>, a escolha de:")
B("magistrados, nos casos da Constituição (ministros do STF e dos Tribunais Superiores, por exemplo);")
B("ministros do TCU indicados pelo Presidente;")
B("Governador de Território;")
B("presidente e diretores do <b>Banco Central</b>;")
B("<b>Procurador-Geral da República</b>;")
B("titulares de outros cargos que a <b>lei</b> indicar, como dirigentes de agências reguladoras.")
B("<b>Chefes de missão diplomática permanente</b>: voto secreto após arguição em sessão <b>secreta</b>.")
callout("key", ["Essas nomeações são <b>atos compostos</b>: o Presidente escolhe e o Senado aprova."])
callout("pal", ["<b>Sabatina</b> é a entrevista pública em que os senadores perguntam ao indicado antes de votar o nome dele. Exemplo: o Presidente indica um ministro do STF; o indicado responde às perguntas da Comissão de Constituição e Justiça e depois precisa da <b>maioria absoluta</b> do Senado (41 votos)."])
H2("Finanças e outros poderes", "c4-sf-c", "media")
B("Autorizar <b>operações externas</b> de natureza financeira de União, Estados, DF, Territórios e Municípios.")
B("Fixar, por proposta do Presidente, limites globais da dívida consolidada; dispor sobre limites de crédito e garantias da União; limitar a dívida mobiliária de Estados, DF e Municípios.")
B("<b>Suspender a execução</b> de lei declarada inconstitucional pelo STF em decisão definitiva no controle difuso (art. 52, X).")
B("Aprovar, por <b>maioria absoluta</b> e voto secreto, a <b>exoneração do PGR</b> antes do fim do mandato.")
B("Elaborar o regimento, cuidar da organização e dos cargos, eleger membros do Conselho da República.")
B("Avaliar periodicamente o Sistema Tributário Nacional e o desempenho das administrações tributárias (inciso XV, EC 42/2003).")
callout("mem", ["Secreto no Senado: sabatinas (III e IV) e exoneração do PGR (XI). <b>Aberto</b>: cassação de mandato (EC 76/2013) e derrubada de veto."])

flashcards("fc4", [
    ("Qual a diferença entre as competências dos arts. 48 e 49?",
     "Art. 48: <b>lei</b>, com sanção do Presidente. Art. 49: <b>decreto legislativo</b>, exclusivo do Congresso, sem sanção."),
    ("Anistia é concedida por quem e por qual instrumento?",
     "Pelo <b>Congresso</b>, por <b>lei</b> (art. 48, VIII). Indulto e graça são do Presidente, por decreto."),
    ("O Presidente vai viajar por 12 dias. Precisa de autorização do Congresso?",
     "Não. A autorização só é exigida para ausência de <b>mais de 15 dias</b> (art. 49, III)."),
    ("Estado de sítio é aprovado ou autorizado pelo Congresso?",
     "<b>Autorizado</b>, antes da decretação. Estado de defesa e intervenção federal são <b>aprovados</b> depois."),
    ("Qual o quórum da Câmara para autorizar processo contra o Presidente?",
     "<b>2/3</b> dos membros (342 deputados)."),
    ("Qual o quórum de condenação no impeachment e quais as penas?",
     "<b>2/3</b> do Senado (54). Perda do cargo e inabilitação por <b>8 anos</b>, sem prejuízo das sanções judiciais."),
    ("Ministro de Estado comete crime de responsabilidade sozinho, sem ligação com o Presidente. Quem julga?",
     "O <b>STF</b>, sem autorização da Câmara. Câmara e Senado só atuam no crime <b>conexo</b> com o do Presidente."),
    ("Quem aprova a exoneração do PGR antes do fim do mandato e com que quórum?",
     "O <b>Senado</b>, por <b>maioria absoluta</b> e voto secreto (art. 52, XI)."),
])

# =====================================================================
# CAPÍTULO V — ESTATUTO DOS CONGRESSISTAS
# =====================================================================
opener("V", "Capítulo V", "O estatuto dos<br/>congressistas",
       ["O parlamentar precisa falar e votar sem medo de retaliação. Por isso a Constituição lhe dá um escudo: as imunidades. "
        "Em troca, impõe proibições e prevê a perda do mandato.",
        "É o capítulo mais cobrado do material. Imunidade material e formal, foro, sustação do processo e perda do mandato aparecem em quase toda prova."],
       [("Prerrogativas e imunidade material", "c5-mat"), ("Imunidade formal: prisão e processo", "c5-for"),
        ("Foro, suplentes e afastamento", "c5-foro"), ("Incompatibilidades e perda do mandato", "c5-perda"),
        ("Deputados estaduais e vereadores", "c5-est"), ("Flashcards do capítulo", "fc5")],
       "shield", "Cap. V · Estatuto dos congressistas", "cap5")

H1("Prerrogativas e imunidade material", "c5-mat", kicker="Capítulo V · Material, itens 2.14 a 2.14.2 · art. 53")
H2("Prerrogativas: do cargo, não da pessoa", "c5-mat-a", "media")
callout("ana", [
    "O <b>colete do bombeiro</b> e a sirene da viatura dão a ele permissões especiais: passar no sinal vermelho, entrar em prédios. Mas essas "
    "permissões são da <b>função</b>, não da pessoa. Em dia de folga, dirigindo o próprio carro, ele não pode furar o sinal. E não pode "
    "abrir mão delas no meio de um resgate, porque existem para proteger a população.",
    "- <b>\"O colete e a sirene\"</b> são as <b>prerrogativas</b> do parlamentar.",
    "- <b>\"Ser da função\"</b> significa que são <b>de ordem pública</b> e <b>irrenunciáveis</b>.",
    "- <b>\"Proteger a população\"</b>: o objetivo é garantir a <b>independência do Parlamento</b>, não beneficiar o deputado."])
P("O estatuto dos congressistas reúne <b>prerrogativas e vedações</b> que garantem a independência do Legislativo. As prerrogativas são de "
  "<b>ordem pública</b> e <b>irrenunciáveis</b>: pertencem ao cargo, não a quem o ocupa.")
B("O parlamentar <b>não é obrigado a testemunhar</b> sobre informações recebidas ou prestadas em razão do mandato, nem sobre quem as deu (art. 53, § 6º).")
B("A <b>incorporação às Forças Armadas</b>, mesmo em tempo de guerra, depende de licença da Casa (art. 53, § 7º).")
B("Como <b>testemunha</b> ou <b>vítima</b>, pode combinar dia, hora e local para ser ouvido (art. 221 do CPP). Como <b>investigado ou réu</b>, não tem essa vantagem.")
B("Mesmo como réu, <b>não pode ser conduzido coercitivamente</b> ao interrogatório (Inq 2.839).")
B("Perde a prerrogativa de marcar a data quem deixa passar <b>mais de 30 dias</b> sem indicar data ou sem comparecer, sem justa causa (AP 421 QO).")
callout("pal", ["<b>Prerrogativa</b> é uma proteção dada ao <b>cargo</b>, para o parlamentar trabalhar sem medo; não é privilégio da pessoa. Por isso ela não pode ser <b>renunciada</b>. Exemplo: o deputado não pode abrir mão da imunidade para \"provar que é inocente\"."])
H2("Imunidade material: liberdade para falar", "c5-mat-b", "altissima")
P("\"Os Deputados e Senadores são <b>invioláveis, civil e penalmente</b>, por quaisquer de suas opiniões, palavras e votos\" (art. 53, <i>caput</i>).")
P("Em palavras simples: o parlamentar pode dizer o que pensa, criticar, denunciar e votar como quiser, sem medo de ser processado por "
  "calúnia, difamação ou injúria, nem de ser condenado a pagar indenização. Sem essa garantia, um governo poderia calar a oposição com "
  "processos. A proteção, porém, vale para o que tem <b>relação com o mandato</b>: ela protege o representante do povo, não a pessoa em "
  "qualquer briga particular.")
callout("ana", [
    "Na <b>assembleia de um condomínio</b>, o morador que pega o microfone pode criticar duramente a gestão do síndico, apontar gastos "
    "suspeitos e chamar a obra de desastre, sem que o síndico possa processá-lo por isso: a reunião existe para esse debate. Mas se, no "
    "estacionamento, ele xinga o vizinho por causa de uma vaga, a proteção não vale.",
    "- <b>\"O microfone na assembleia\"</b> é a <b>tribuna</b> e a atividade parlamentar.",
    "- <b>\"Criticar a gestão\"</b> são as <b>opiniões, palavras e votos</b> ligados ao mandato.",
    "- <b>\"A briga no estacionamento\"</b> é a ofensa <b>sem ligação com o mandato</b>: não protegida."])
callout("key", ["Para o STF, a imunidade material torna a conduta <b>atípica</b>: não há crime. Ela é <b>permanente</b>: protege o que foi dito no mandato, "
                "mesmo depois que ele acaba. Cobre a esfera <b>penal e a civil</b> (não cabe indenização)."])
ill("Onde a imunidade material protege", 165, two_panels(
    ("Dentro do Parlamento", ["Proteção <b>ampla</b>: a jurisprudência presume a ligação com o mandato",
                              "Continua sujeito ao <b>controle disciplinar</b> da própria Casa (quebra de decoro)",
                              "Quem é ofendido e revida na hora também pode ficar livre de punição (Inq 2.036)"]),
    ("Fora do Parlamento", ["Proteção <b>relativa</b>: só se a fala tiver <b>ligação com o mandato</b>",
                            "Entrevista sobre projeto em votação: protegida",
                            "Ofensa pessoal sem relação com a atividade política: não protegida"])),
    caption="A divulgação na internet de ofensas feitas na tribuna pode afastar a imunidade (PET 7.174, 2020).")
callout("pal", ["<b>Inviolabilidade</b> (imunidade material) é não responder, nem na esfera <b>penal</b> nem na <b>civil</b>, por <b>opiniões, palavras e votos</b>. Dentro do Congresso, a proteção é ampla; fora dele, só vale se a fala tiver <b>ligação com o mandato</b>. Exemplo: imagine que um advogado processe um deputado por danos morais por uma crítica feita num discurso no plenário: a ação não prospera."])
H2("Os limites que o STF impôs", "c5-mat-c", "alta")
B("<b>PET 7.174 (2020):</b> deputado chamou artistas de \"bandidos\" na tribuna e <b>publicou o vídeo na internet</b>. O STF recebeu a queixa-crime: não havia ligação com o debate público e a divulgação levou a ofensa para fora do Parlamento.")
B("<b>Caso Daniel Silveira (Inq 4.781, 2021, e AP 1.044, 2022):</b> vídeo com ameaças a ministros e defesa de medidas antidemocráticas. A imunidade <b>não protege ataques ao Estado Democrático de Direito</b>. Houve prisão em flagrante, por crime considerado inafiançável e permanente (o vídeo seguia no ar), e depois condenação.")
B("O indulto (graça) dado a ele pelo Presidente em 2022 foi declarado <b>inconstitucional</b> pelo STF (ADPFs 964 a 967, 2023).")
B("<b>HC 115.397 (2017):</b> deputado estadual que, defendendo a privatização de um banco, deu dados supostamente falsos sobre as dívidas dele estava protegido pela imunidade.")
B("O STJ admite que o juiz reconheça a imunidade <b>de ofício</b>, mesmo que a defesa não a alegue.")
callout("upd", ["<b>Tema 950 (outubro/2025):</b> a imunidade material afasta a responsabilidade do <b>Estado</b>. Ninguém pode cobrar indenização da União por fala protegida. "
                "Se o parlamentar passou dos limites, responde <b>pessoalmente</b>, com prova de culpa."], title=UPD)
callout("fgv", ["\"Senador, em entrevista à rádio sobre a reforma da previdência, chamou o Ministro de incompetente.\" A resposta é: <b>imune</b>, porque a fala tem ligação com o mandato.",
                "\"Deputado ofendeu o vizinho numa briga de condomínio.\" <b>Não imune</b>: não há relação com o mandato."])

callout("stf", [
    "<b>Inq 4.781 e AP 1.044 (2021–2022): o caso Daniel Silveira.</b> Um deputado federal publicou vídeo com ofensas e ameaças a ministros do "
    "STF e defesa do AI-5 e do fechamento do Tribunal. Ele alegou que tudo estava coberto pela imunidade material.",
    "O STF entendeu que a imunidade existe para proteger o debate democrático e <b>não protege ataques à própria democracia</b>, como ameaças e "
    "incitação contra as instituições. Considerou o crime permanente, porque o vídeo seguia no ar, e manteve a <b>prisão em flagrante</b>, "
    "confirmada pela Câmara. Depois, condenou o deputado."])
callout("cor", [
    "- <b>Visão tradicional:</b> dentro do Parlamento, a imunidade seria <b>absoluta</b>, sem necessidade de provar ligação com o mandato; o "
    "único freio seria o processo por quebra de decoro na própria Casa.",
    "- <b>Visão atual do STF:</b> mesmo dentro da Casa, a imunidade tem limites. Não cobre ataques ao Estado Democrático de Direito e pode ser "
    "afastada quando o parlamentar leva a ofensa para fora, como na divulgação em redes sociais (PET 7.174).",
    "- <b>Para a prova:</b> dentro do Parlamento a proteção é <b>ampla</b>, mas não ilimitada; fora dele, exige <b>ligação com o mandato</b>."])
H1("Imunidade formal: prisão e processo", "c5-for", kicker="Capítulo V · Material, itens 2.14.3 e 2.14.4 · art. 53, §§ 2º a 5º e 8º")
P("A imunidade formal <b>não afasta o crime</b>. Ela protege o parlamentar de duas coisas: de certas <b>prisões</b> e do <b>andamento</b> de certos processos.", "lead")
H2("Imunidade quanto à prisão", "c5-for-a", "altissima")
P("Por que um parlamentar não pode ser preso como qualquer pessoa? A razão é histórica. Governos autoritários costumavam prender opositores "
  "às vésperas de votações importantes, para tirá-los do Parlamento. A imunidade formal impede isso: o deputado só pode ser preso numa "
  "situação extrema e evidente (o flagrante de crime inafiançável), e, mesmo assim, a própria Casa decide em seguida se a prisão continua.")
callout("ana", [
    "Num <b>campeonato</b>, o técnico de um time não pode mandar retirar do jogo o capitão do adversário. Só se o capitão for flagrado numa "
    "agressão grave, a polícia pode retirá-lo do campo, e, mesmo assim, a <b>federação</b> decide no dia seguinte se ele continua afastado.",
    "- <b>\"O capitão\"</b> é o <b>parlamentar</b>.",
    "- <b>\"A agressão grave flagrada\"</b> é o <b>flagrante de crime inafiançável</b>.",
    "- <b>\"A federação que decide\"</b> é a <b>Casa</b>, em 24 horas, pela maioria absoluta e em voto aberto."])
P("Desde a <b>expedição do diploma</b> (antes mesmo da posse), o parlamentar só pode ser preso em <b>flagrante de crime inafiançável</b>.")
ill("Prisão de parlamentar (art. 53, § 2º)", 112, flow_fn([
    ("Flagrante", "só de crime inafiançável", True),
    ("24 horas", "os autos vão à Casa", False),
    ("A Casa decide", "maioria absoluta, voto aberto: mantém ou solta", True)]),
    caption="Sem a confirmação da Casa, o parlamentar deve ser solto.")
B("Também não cabe <b>prisão civil</b>.")
B("A imunidade <b>não impede a prisão após condenação definitiva</b>: o § 2º veda só as prisões cautelares (AP 396 QO, 2013).")
B("Em 2015, o STF decretou a prisão do senador Delcídio do Amaral, afastando a regra no caso concreto por <b>derrotabilidade</b>: circunstâncias excepcionais que a regra não previu.")
callout("stf", [
    "<b>AC 4.039 (2015): a prisão de Delcídio do Amaral.</b> O líder do governo no Senado foi gravado oferecendo dinheiro e um plano de fuga "
    "a um preso da Lava Jato para que ele não fizesse delação. O STF decretou a sua prisão, entendendo que havia flagrante de crime "
    "permanente (integrar organização criminosa) e que a situação era inafiançável na prática. O Senado votou em seguida e <b>manteve a prisão</b>.",
    "A decisão é citada como exemplo de <b>derrotabilidade</b>: a regra que só admite a prisão em flagrante de crime inafiançável foi "
    "afastada diante de uma situação excepcional que ela não tinha previsto. É um caso isolado, e não a regra."])
callout("pal", ["<b>Crime inafiançável</b> é aquele em que a lei não admite pagar fiança para responder solto (racismo, tortura, tráfico, terrorismo, crimes hediondos, ação de grupos armados contra a ordem constitucional). <b>Flagrante</b> é pegar a pessoa cometendo o crime ou logo depois. Exemplo: o deputado preso em flagrante tem os autos enviados à Casa em <b>24 horas</b>; a Casa decide, pela maioria de seus membros, se mantém a prisão."])
H2("Medidas cautelares diversas da prisão", "c5-for-b", "alta")
P("O STF pode impor ao parlamentar as medidas do art. 319 do CPP, como o afastamento do mandato (ADI 5.526, 2017, caso Aécio Neves). Mas:")
callout("key", ["Se a medida <b>impedir, direta ou indiretamente, o exercício do mandato</b>, o STF envia a decisão em <b>24 horas</b> à Casa, que pode <b>derrubá-la</b>. "
                "É a mesma lógica da prisão em flagrante, aplicada por analogia."])
callout("ex", ["O STF proíbe um senador de sair de casa à noite. Se isso o impede de participar das sessões noturnas, o Senado pode votar e <b>rejeitar</b> a medida."])
callout("stf", [
    "<b>ADI 5.526 (outubro/2017): o caso Aécio Neves.</b> A 1ª Turma do STF afastou o senador do mandato e determinou o seu recolhimento "
    "noturno. Discutiu-se se o Judiciário podia impor essas medidas a um parlamentar sem passar pela Casa.",
    "O Plenário, por 6 a 5, decidiu que o STF <b>pode</b> impor medidas cautelares diversas da prisão, mas, se elas impedirem o exercício do "
    "mandato, a decisão deve ser enviada em 24 horas à Casa, que pode <b>rejeitá-la</b>. Dias depois, o Senado votou e derrubou as medidas contra Aécio."])
H2("Imunidade quanto ao processo: a sustação", "c5-for-c", "altissima")
P("Desde a EC 35/2001, o STF <b>não precisa de autorização</b> para receber a denúncia. Mas a Casa pode <b>sustar</b> o andamento da ação:")
ill("Sustação da ação penal (art. 53, §§ 3º a 5º)", 140, steps([
    ("Crime após a diplomação", "antes dela, não há sustação"),
    ("STF recebe a denúncia", "e avisa a Casa"),
    ("Partido pede", "partido com representação na Casa"),
    ("Casa vota em 45 dias", "maioria absoluta, voto aberto, prazo improrrogável"),
    ("Ação suspensa", "a prescrição também fica suspensa")]),
    caption="A sustação pode ocorrer até a decisão final e dura enquanto durar o mandato.")
B("O prazo de <b>45 dias</b> é <b>improrrogável</b> e conta do recebimento do pedido pela Mesa.")
B("A <b>prescrição</b> fica suspensa enquanto durar a sustação, e volta a correr quando o mandato acabar.")
B("Se houver <b>corréu sem mandato</b>, o processo segue contra ele, na justiça comum competente.")
callout("upd", ["<b>Caso Ramagem (STF, 1ª Turma, maio/2025):</b> a Câmara sustou a ação inteira. O STF limitou: a sustação vale só para os crimes <b>cometidos depois da diplomação</b> "
                "e só em favor do <b>parlamentar</b>, sem alcançar os corréus."], title=UPD)
callout("fgv", ["Os três erros que a FGV mais usa: dizer que a Casa precisa <b>autorizar</b> o processo (não precisa desde 2001); que a sustação vale para crime <b>anterior</b> ao diploma (não vale); "
                "que a votação é <b>secreta</b> (é aberta)."])
callout("caso", [
    "<i>Caso fictício.</i> Em março de 2027, o STF recebe denúncia contra o deputado Carlos por corrupção passiva praticada em 2025, já no "
    "mandato, e por um estelionato de 2021, antes da diplomação. O partido de Carlos pede a sustação, e a Câmara aprova o pedido em 30 dias, "
    "por 290 votos em votação aberta.",
    "- A ação pela <b>corrupção de 2025</b> fica suspensa até o fim do mandato, e a prescrição também.",
    "- O <b>estelionato de 2021</b> não pode ser sustado: o crime é anterior à diplomação.",
    "- Se houvesse um <b>corréu sem mandato</b>, o processo dele continuaria normalmente."])
callout("pal", ["<b>Sustar a ação</b> é parar o processo penal. Depois que o STF recebe a denúncia por crime cometido <b>após a diplomação</b>, um <b>partido político</b> pode pedir e a Casa, pela <b>maioria</b> de seus membros, suspende o processo enquanto durar o mandato. A prescrição também para. Exemplo: o crime de antes da diplomação não pode ser sustado."])
H2("Estado de sítio", "c5-for-d", "media")
P("As imunidades <b>continuam</b> durante o estado de sítio. Só podem ser suspensas pelo voto de <b>2/3 da Casa</b>, e apenas por atos praticados <b>fora do recinto</b> do Congresso que sejam incompatíveis com a medida (art. 53, § 8º).")

H1("Foro, suplentes e afastamento", "c5-foro", kicker="Capítulo V · Material, itens 2.14.5, 2.14.6 e 2.15")
H2("Foro por prerrogativa de função", "c5-foro-a", "altissima")
P("Desde a expedição do diploma, deputados e senadores são julgados pelo <b>STF</b> nas <b>infrações penais comuns</b> (art. 53, § 1º). "
  "Ações cíveis, como a de improbidade, correm na primeira instância.")
table([["Momento", "Regra"],
       ["AP 937 QO (2018)", "Foro só para crimes <b>cometidos no cargo e em razão dele</b>. Crime sem relação com o mandato vai à 1ª instância."],
       ["Inq 4.619 AgR (2019)", "Exemplo: apropriação indébita sem relação com o mandato foi enviada à 1ª instância do TJDFT."],
       ["<b>HC 232.627 (março/2025)</b>", "O foro <b>continua depois que a pessoa deixa o cargo</b>, para crimes praticados no cargo e em razão dele, mesmo que a investigação comece depois. Aplicação imediata aos processos em curso."]],
      [0.28, 0.72])
callout("ex", ["Um senador recebe propina para votar um projeto em 2023 e não é reeleito. A denúncia só é oferecida em 2026. Pela tese de 2025, o caso fica no <b>STF</b>: o crime foi praticado no cargo e por causa dele."])
callout("fgv", ["Crime <b>anterior</b> à diplomação, ou sem ligação com o mandato: <b>1ª instância</b>. Crime no cargo e em razão dele: <b>STF</b>, mesmo após o fim do mandato."])
callout("stf", [
    "<b>AP 937 QO (2018): o fim do \"elevador processual\".</b> O caso envolvia um político acusado de compra de votos quando concorria a "
    "prefeito. Ao longo dos anos ele foi prefeito, depois deputado federal, depois prefeito de novo, e o processo subia e descia entre a "
    "Justiça Eleitoral, o TRE e o STF a cada mudança de cargo, sem nunca chegar ao fim.",
    "O STF restringiu o foro: ele vale só para crimes cometidos <b>durante o cargo e em razão dele</b>. Também fixou que, encerrada a instrução, "
    "a competência não muda mais, mesmo que o réu troque de cargo. Em 2025 (HC 232.627), o Tribunal acrescentou que o foro <b>continua</b> após "
    "a saída do cargo para os crimes funcionais."])
callout("pal", ["<b>Foro por prerrogativa</b> é ser julgado diretamente pelo tribunal, sem passar pelo juiz de primeira instância. Para deputados e senadores, o tribunal é o <b>STF</b>, e só para crimes cometidos <b>durante o mandato e em razão dele</b>. Exemplo: o deputado que bateu o carro e feriu alguém no fim de semana responde na Justiça comum."])
H2("Suplentes", "c5-foro-b", "media")
P("O <b>suplente</b> não tem as prerrogativas do titular: nem imunidades, nem foro no STF (Inq 2.800). Ele só as adquire se <b>assumir</b> o mandato.")
H2("Afastamento sem perda do mandato (art. 56)", "c5-foro-c", "alta")
P("Não perde o mandato o parlamentar:")
B("investido como <b>Ministro de Estado</b>, Governador de Território, <b>Secretário</b> de Estado, do DF, de Território ou de <b>Prefeitura de Capital</b>, ou chefe de missão diplomática temporária;")
B("licenciado por <b>doença</b>, ou para tratar de <b>interesse particular sem remuneração</b> por até <b>120 dias</b> por sessão legislativa.")
callout("key", ["Quem vira Ministro fica <b>afastado</b> e pode escolher entre os dois salários. Mas <b>perde as imunidades</b>, que são do exercício do cargo. A antiga Súmula 4 do STF, que dizia o contrário, foi <b>cancelada</b>.",
                "Pode ser processado por <b>quebra de decoro</b> mesmo afastado (caso Eduardo Cunha, AC 4.070)."])
callout("ex", ["Um deputado vira Secretário de Educação de <b>Campinas</b>, que não é capital. Perde o mandato. Se fosse Secretário da Prefeitura de <b>São Paulo</b>, capital, ficaria só afastado."])

H1("Incompatibilidades e perda do mandato", "c5-perda", kicker="Capítulo V · Material, itens 2.16 a 2.19 · arts. 54 a 56")
H2("Incompatibilidades (art. 54)", "c5-perda-a", "media")
table([["Desde a expedição do diploma", "Desde a posse"],
       ["Firmar ou manter contrato com pessoa jurídica de direito público, autarquia, empresa pública, sociedade de economia mista ou concessionária de serviço público, "
        "<b>salvo contrato de cláusulas uniformes</b> (ex.: conta de luz)",
        "Ser proprietário, controlador ou diretor de empresa que goze de favor de contrato com pessoa jurídica de direito público, ou nela exercer função remunerada"],
       ["Aceitar ou exercer cargo, função ou emprego remunerado nessas entidades, inclusive os demissíveis <i>ad nutum</i>",
        "Ocupar cargo ou função demissível <i>ad nutum</i> nessas entidades"],
       ["", "<b>Patrocinar causa</b> em que essas entidades sejam interessadas"],
       ["", "Ser titular de <b>mais de um cargo ou mandato eletivo</b>"]],
      [0.5, 0.5])
callout("mem", ["<b>D</b>iploma = <b>D</b>ois itens (contratos e cargos). <b>P</b>osse = <b>P</b>roprietário, <b>P</b>atrocínio, cargo <i>ad nutum</i> e mandato duplo."])
callout("pal", ["<b>Incompatibilidade</b> é o que o parlamentar <b>não pode fazer</b> enquanto ocupa o cargo, porque haveria conflito de interesses. Exemplo: ser dono de empresa que tem contrato com o governo, ou ocupar cargo de confiança demissível <i>ad nutum</i> (sem justificativa) numa estatal."])
H2("Perda do mandato (art. 55)", "c5-perda-b", "altissima")
P("O mandato pode acabar antes do tempo por seis motivos, listados no art. 55. A Constituição os dividiu em dois grupos. No primeiro, a "
  "perda envolve uma <b>avaliação política</b> (o parlamentar quebrou o decoro? a condenação justifica a cassação?), e por isso quem decide "
  "é o Plenário da Casa, pelo voto. No segundo, a perda decorre de um <b>fato objetivo</b> (as faltas, a perda dos direitos políticos, a "
  "decisão da Justiça Eleitoral), e a Mesa apenas constata e declara.")
callout("ana", [
    "Num <b>clube</b>, o sócio pode ser <b>expulso por mau comportamento</b>, mas isso exige votação do conselho, que avalia o caso. Já o "
    "sócio que <b>deixa de pagar</b> por seis meses é excluído pela secretaria, que só confere a inadimplência.",
    "- <b>\"A expulsão votada pelo conselho\"</b> é a perda <b>decidida pela Casa</b>: incompatibilidade, decoro, condenação criminal.",
    "- <b>\"A exclusão pela secretaria\"</b> é a perda <b>declarada pela Mesa</b>: faltas, direitos políticos, Justiça Eleitoral."])
ill("Quem decide a perda do mandato", 188, two_panels(
    ("A Casa decide (§ 2º)", ["Incompatibilidade (I)", "<b>Quebra de decoro</b> (II)", "<b>Condenação criminal</b> definitiva (VI)",
                              "Provocação da Mesa ou de partido", "<b>Maioria absoluta</b>, voto aberto, ampla defesa"]),
    ("A Mesa declara (§ 3º)", ["Faltar a <b>1/3 das sessões ordinárias</b> (III)", "Perda ou suspensão dos <b>direitos políticos</b> (IV)",
                               "Decisão da <b>Justiça Eleitoral</b> (V)", "De ofício ou por provocação de membro ou partido",
                               "Ato vinculado, com ampla defesa só para discutir os fatos"]),
    lcol=CHAR, rcol=CHAR2),
    caption="Na coluna da esquerda há julgamento político. Na da direita, a Mesa apenas constata e declara.")
B("O voto <b>aberto</b> na cassação veio com a EC 76/2013.")
B("O STF <b>não revê o mérito</b> da cassação por quebra de decoro, mas controla as garantias formais, como a ampla defesa.")
B("A decisão da <b>Justiça Eleitoral</b> que cassa o diploma deve ser cumprida <b>de imediato</b> pela Mesa, salvo se o recurso tiver efeito suspensivo (MS 27.613).")
callout("pal", ["Dois caminhos de perda. A Casa <b>decide</b> (votação pela maioria absoluta) nos casos de incompatibilidade, quebra de decoro e condenação criminal definitiva. A Mesa apenas <b>declara</b> (ato automático) nos casos de faltas, perda dos direitos políticos e decisão da Justiça Eleitoral. Exemplo: o deputado faltou a mais de 1/3 das sessões do ano; a Mesa declara a perda, sem votação do plenário."])
H2("Condenação criminal: a exceção das faltas", "c5-perda-c", "alta")
P("Em regra, condenação criminal definitiva leva à perda pela <b>Casa</b> (inciso VI), que vota. Mas o STF criou um atalho:")
callout("key", ["Se a pena em <b>regime fechado</b> obriga o parlamentar a faltar a <b>mais de 1/3 das sessões</b> (na prática, mais de 120 dias), a perda é <b>automática</b>, "
                "declarada pela <b>Mesa</b>, com base nas faltas (inciso III), e não na condenação (AP 694, caso Paulo Feijó, 2017)."])
B("Para <b>vereadores e chefes do Executivo</b>, a condenação definitiva extingue o mandato <b>automaticamente</b>, pela suspensão dos direitos políticos (art. 15, III).")
callout("cor", [
    "- <b>AP 470 (Mensalão, 2012):</b> por maioria apertada, o STF disse que a condenação criminal com perda dos direitos políticos levaria à "
    "<b>perda automática</b> do mandato, e a Casa apenas declararia.",
    "- <b>AP 565 (caso Ivo Cassol, 2013):</b> com nova composição, o STF voltou atrás: pela letra do art. 55, § 2º, quem decide é a <b>Casa</b>, pelo voto.",
    "- <b>AP 694 (2017), posição atual:</b> em regra, a Casa decide. Mas, se a pena em <b>regime fechado</b> impedir o comparecimento a mais de "
    "1/3 das sessões, a perda é declarada pela <b>Mesa</b>, com base nas faltas. É o meio-termo que a FGV cobra."])
H2("Renúncia", "c5-perda-d", "alta")
B("Antes de aberto o processo de perda, a renúncia é <b>plenamente válida</b>.")
B("Depois de aberto, os efeitos da renúncia ficam <b>suspensos</b> até a decisão final (art. 55, § 4º, EC de Revisão 6/1994).")
B("O processo se considera aberto quando a representação é recebida pela <b>Mesa</b>. A fase no Conselho de Ética é preliminar.")
callout("ex", ["O deputado sabe que a Mesa vai receber o pedido de cassação amanhã e renuncia hoje: a renúncia vale. Se renunciar depois, ela fica suspensa: cassado, ele perde o mandato e fica inelegível."])
callout("corr", ["O material (p. 38) liga a inelegibilidade de 8 anos ao art. 52, parágrafo único. O fundamento correto é a <b>Lei da Ficha Limpa</b> (LC 64/90, art. 1º, I, \"b\" para a cassação e \"k\" para a renúncia que tenta escapar dela)."])

callout("pal", ["<b>Renunciar</b> é desistir do mandato. Para evitar a fuga, a renúncia de quem já responde a processo que pode levar à perda do mandato fica com os efeitos <b>suspensos</b> até o fim do processo. Exemplo: o deputado acusado de quebra de decoro renuncia na véspera da votação; a votação acontece mesmo assim."])
H1("Deputados estaduais e vereadores", "c5-est", kicker="Capítulo V · Material, item 2.20 · arts. 27, § 1º, e 29, VIII")
H2("Deputados estaduais e distritais", "c5-est-a", "alta")
P("Têm as <b>mesmas prerrogativas</b> dos congressistas: imunidade material, imunidade formal, regras de perda do mandato, incompatibilidades (art. 27, § 1º). "
  "O foro é o Tribunal de Justiça (TRF nos crimes federais, TRE nos eleitorais).")
B("A Assembleia pode <b>soltar</b> deputado estadual preso em flagrante e sustar processos, como faz o Congresso (ADI 5.824 e 5.825, 2022).")
B("A regra da licença e da convocação do suplente (art. 56) é de observância obrigatória (ADI 7.253, 2023).")
B("É inconstitucional <b>vincular</b> o subsídio do deputado estadual ao do federal, com aumento automático (ADI 6.545, 2023). O teto é <b>75%</b> do subsídio do deputado federal, fixado por lei.")
callout("stf", [
    "<b>ADIs 5.824 e 5.825 (2022): a Assembleia pode soltar o deputado estadual.</b> Em 2017, o TRF da 2ª Região mandou prender deputados "
    "estaduais do Rio de Janeiro, e a Assembleia votou pela soltura deles. Questionou-se se as Assembleias tinham esse poder.",
    "O STF confirmou que <b>sim</b>: pelo art. 27, § 1º, os deputados estaduais têm as mesmas imunidades dos federais, incluindo a regra de que "
    "a Casa decide sobre a prisão em flagrante. Constituições Estaduais que previam isso eram válidas."])
H2("Vereadores", "c5-est-b", "altissima")
table([["Garantia", "Deputado federal e estadual", "Vereador"],
       ["Imunidade material", "Sim", "Sim, mas só na <b>circunscrição do Município</b> e com ligação com o mandato (Tema 469)"],
       ["Imunidade formal (prisão e sustação)", "Sim", "<b>Não</b>"],
       ["Foro por prerrogativa", "STF / TJ", "Só se a <b>Constituição Estadual</b> previr, no TJ"]],
      [0.32, 0.26, 0.42], first_col_bold=True)
callout("fgv", ["\"Vereador preso em flagrante por crime afiançável: a Câmara Municipal votou para soltá-lo.\" A resposta é: <b>inválido</b>. Vereador não tem imunidade formal."])

callout("stf", [
    "<b>Tema 469 (RE 600.063, 2015): a imunidade do vereador.</b> Um vereador foi processado por ofensas dirigidas a um adversário político, "
    "em discurso ligado à atuação na Câmara Municipal. Discutiu-se até onde ia a proteção do art. 29, VIII.",
    "O STF fixou a tese: o vereador é inviolável por opiniões, palavras e votos <b>no exercício do mandato</b> e <b>na circunscrição do "
    "Município</b>, desde que haja <b>ligação com o mandato</b>. Fora desses limites, responde como qualquer pessoa. E, diferentemente dos "
    "deputados, não tem imunidade formal: pode ser preso e processado sem nenhuma deliberação da Câmara."])
flashcards("fc5", [
    ("A imunidade material cobre a responsabilidade civil?",
     "Sim: o parlamentar é inviolável <b>civil e penalmente</b>. E o Estado também não indeniza a vítima (Tema 950, 2025)."),
    ("Ofensa feita fora do Parlamento é protegida pela imunidade material?",
     "Só se tiver <b>ligação com o mandato</b>. Dentro do Parlamento, a proteção é ampla, mas sujeita ao controle disciplinar da Casa."),
    ("Desde quando o parlamentar só pode ser preso em flagrante de crime inafiançável?",
     "Desde a <b>expedição do diploma</b>. Os autos vão em 24 h à Casa, que decide pela maioria absoluta."),
    ("A Casa precisa autorizar o STF a processar um deputado?",
     "Não, desde a EC 35/2001. A Casa pode <b>sustar</b> a ação por crime <b>posterior à diplomação</b>, a pedido de partido, por maioria absoluta, em 45 dias."),
    ("A sustação da ação penal suspende a prescrição?",
     "Sim, enquanto durar o mandato (art. 53, § 5º)."),
    ("O STF pode afastar um senador do mandato por medida cautelar?",
     "Pode (ADI 5.526), mas, se a medida impedir o exercício do mandato, a decisão vai em 24 h ao Senado, que pode rejeitá-la."),
    ("Ex-deputado é denunciado por crime cometido no cargo e em razão dele. Quem julga?",
     "O <b>STF</b>. O foro subsiste após deixar o cargo (HC 232.627, 2025)."),
    ("Deputado nomeado Ministro mantém as imunidades?",
     "Não. Fica afastado sem perder o mandato, mas <b>perde as imunidades</b> (Súmula 4 cancelada). Pode responder por quebra de decoro."),
    ("Faltar a 1/3 das sessões gera perda decidida pela Casa ou declarada pela Mesa?",
     "<b>Declarada pela Mesa</b> (art. 55, § 3º). A Casa decide nos casos de incompatibilidade, decoro e condenação criminal."),
    ("Vereador tem imunidade formal?",
     "Não. Tem só a material, na circunscrição do Município e com ligação com o mandato. Foro no TJ só se a Constituição Estadual previr."),
])

# =====================================================================
# CAPÍTULO VI — TRIBUNAL DE CONTAS
# =====================================================================
opener("VI", "Capítulo VI", "O Tribunal<br/>de Contas",
       ["Quem gasta dinheiro público tem de prestar contas. O Tribunal de Contas é o órgão técnico que confere essas contas, "
        "aponta irregularidades e aplica multas.",
        "Ele ajuda o Congresso no controle externo, mas não é subordinado a ele. E, embora se chame \"tribunal\", não faz parte do Judiciário."],
       [("Natureza e limites", "c6-nat"), ("As competências do art. 71", "c6-comp"),
        ("Quem o Tribunal fiscaliza", "c6-quem"), ("Composição e jurisprudência", "c6-jur"),
        ("Tribunais de Contas estaduais e municipais", "c6-est"), ("Flashcards do capítulo", "fc6")],
       "ledger", "Cap. VI · Tribunal de Contas", "cap6")

H1("Natureza e limites", "c6-nat", kicker="Capítulo VI · Material, item 2.21 · arts. 70 a 75")
H2("Órgão independente, não subordinado", "c6-nat-a", "alta")
callout("ana", [
    "Pense numa <b>empresa de auditoria</b> contratada por um condomínio para examinar as contas. Ela trabalha <b>para</b> a assembleia, "
    "entrega relatórios e aponta problemas, mas não é subordinada ao síndico nem aos conselheiros: só assim pode ser imparcial. Ela também "
    "não é um juiz: não manda prender ninguém.",
    "- <b>\"A empresa de auditoria\"</b> é o <b>Tribunal de Contas</b>.",
    "- <b>\"A assembleia que recebe os relatórios\"</b> é o <b>Congresso</b>, titular do controle externo.",
    "- <b>\"Não ser juiz\"</b>: apesar do nome \"tribunal\", ele <b>não integra o Judiciário</b>, e suas decisões não fazem coisa julgada judicial."])
P("O Tribunal de Contas é um <b>órgão independente</b>, que auxilia o Congresso no <b>controle externo</b>. Não está subordinado ao Legislativo "
  "e não é órgão do Judiciário. As suas competências vêm direto da Constituição.")
B("Prova disso: pelo art. 44, o Legislativo é exercido pelo Congresso, formado por Câmara e Senado. O TCU não entra nessa conta.")
B("O controle é, em regra, <b>posterior</b> (<i>a posteriori</i>), mas inspeções e auditorias podem ser feitas a qualquer tempo.")
B("O TCU <b>não é pessoa jurídica</b>: não tem personalidade nem capacidade processual própria.")
callout("key", ["As decisões do Tribunal de Contas <b>não são judiciais</b>. Ele examina a regularidade das contas; não condena ninguém criminal nem civilmente."])
callout("pal", ["O <b>Tribunal de Contas</b> não é um tribunal do Judiciário, apesar do nome. É um órgão técnico que <b>auxilia</b> o Legislativo a fiscalizar o dinheiro público, sem ser subordinado a ele. Exemplo: o TCU pode multar o gestor que pagou uma obra superfaturada, mas não pode mandá-lo para a prisão."])
H2("O que o Tribunal de Contas não pode", "c6-nat-b", "alta")
dark_grid([("Contrariar a coisa julgada", "Não manda cortar vantagem garantida por decisão judicial definitiva (MS 23.665; RE 475.101)."),
           ("Quebrar sigilo bancário", "Não está entre os que podem requisitar dados bancários (MS 22.934, 2012)."),
           ("Executar as próprias decisões", "Quem executa o débito é a AGU (ou PGE e PGM). O MP pode, em caráter extraordinário."),
           ("Controle abstrato", "Não declara lei inconstitucional em tese. Pode afastá-la no caso concreto, com limites."),
           ("Exigir todos os editais", "Não pode impor o envio prévio de todos os editais, mas pode pedir editais específicos."),
           ("Anular contrato", "Contrato é sustado pelo Congresso. O TC só decide se este e o Executivo ficarem inertes por 90 dias.")])
callout("stf", [
    "<b>O sigilo bancário e as operações do BNDES.</b> No MS 22.934 (2012), o STF disse que o TCU <b>não pode</b>, por conta própria, quebrar "
    "o sigilo bancário de particulares. Mas, no <b>MS 33.340 (2015)</b>, o BNDES se recusou a entregar ao TCU dados de empréstimos bilionários a "
    "um grande frigorífico, alegando sigilo. O STF obrigou a entrega: quando a operação envolve <b>dinheiro público</b>, a informação não é "
    "protegida contra o órgão que controla esse dinheiro. Guarde a distinção: dados de pessoas, não; operações com recursos públicos, sim."])
H2("Súmula 347: o TC e a Constituição", "c6-nat-c", "alta")
P("A Súmula 347 (1963) diz que o Tribunal de Contas pode apreciar a constitucionalidade das leis no exercício das suas atribuições. "
  "O material registra a posição crítica de Alexandre de Moraes, que a considerava superada pela Constituição de 1988.")
callout("upd", ["Em 2023 (<b>MS 25.888 AgR</b>), o STF manteve a súmula, com limites. O Tribunal de Contas pode deixar de aplicar uma norma <b>no caso concreto</b> quando ela "
                "for <b>claramente inconstitucional</b> ou contrariar a <b>jurisprudência do STF</b>. Nunca faz controle abstrato, e deve observar a reserva de plenário."], title=UPD)
callout("corr", ["O material dá a entender que o Plenário encerrou o tema contra o TCU. A posição de 2023 é a que vale: <b>súmula válida, com limites</b>."])

H1("As competências do art. 71", "c6-comp", kicker="Capítulo VI · Material, item 2.21.1 · arts. 71 e 72")
H2("Parecer prévio x julgamento", "c6-comp-a", "altissima")
P("Este é o ponto mais cobrado do capítulo, e a lógica é de equilíbrio entre Poderes. As contas do <b>Presidente</b> são contas de "
  "<b>governo</b>: mostram se o orçamento foi cumprido e as metas atingidas. Julgá-las é um ato político, e por isso cabe ao Congresso, "
  "representante do povo. O Tribunal de Contas só ajuda, com um parecer técnico. Já as contas dos <b>demais gestores</b>, como o diretor de um "
  "hospital federal que fez uma compra, são contas de <b>gestão</b>: o exame é técnico, e o próprio Tribunal julga.")
callout("ana", [
    "O <b>contador do condomínio</b> examina as contas anuais apresentadas pelo síndico e escreve um parecer, mas quem aprova ou rejeita é a "
    "<b>assembleia</b>. Já as contas do zelador que administra o caixinha de pequenas despesas o próprio conselho fiscal confere e decide.",
    "- <b>\"O parecer do contador\"</b> é o <b>parecer prévio</b> do TCU sobre as contas do Presidente.",
    "- <b>\"A assembleia que julga\"</b> é o <b>Congresso</b> (art. 49, IX).",
    "- <b>\"O conselho que decide sobre o caixinha\"</b> é o <b>TCU julgando</b> os demais administradores (art. 71, II)."])
ill("Duas formas de lidar com as contas", 190, accounts_fn,
    caption="Se o Presidente não presta contas no prazo, a Câmara faz a tomada de contas (art. 51, II).")
callout("key", ["Nas contas do <b>Presidente</b>, o TCU só dá um <b>parecer prévio</b> em 60 dias. Quem <b>julga</b> é o <b>Congresso</b> (art. 71, I).",
                "Nas contas dos <b>demais gestores</b>, o próprio TCU <b>julga</b> (art. 71, II)."])
callout("fgv", ["\"O TCU rejeitou as contas do Presidente da República.\" A resposta é: <b>errado</b>. O TCU emite parecer; quem julga é o Congresso."])
callout("caso", [
    "<i>Caso fictício.</i> O TCU examina as contas de 2026 do Presidente e emite parecer pela rejeição, por causa de despesas feitas sem "
    "autorização orçamentária. No mesmo mês, julga irregulares as contas do diretor de um hospital universitário federal que pagou por "
    "equipamentos nunca entregues, e lhe aplica multa e débito.",
    "- No caso do <b>Presidente</b>, o parecer não decide nada: as contas só serão rejeitadas se o <b>Congresso</b> as julgar assim.",
    "- No caso do <b>diretor</b>, a decisão do TCU já vale e tem força de <b>título executivo</b>: a AGU pode cobrar o débito na Justiça."])
callout("pal", ["<b>Parecer prévio</b> é uma opinião técnica: quem julga é <b>outro órgão</b>. As contas do Presidente recebem parecer do TCU e são <b>julgadas pelo Congresso</b>. Já as contas dos demais gestores (o diretor que assinou o contrato) são <b>julgadas pelo próprio Tribunal</b>. Exemplo: as contas do Prefeito recebem parecer do Tribunal de Contas e são julgadas pela Câmara Municipal, que só derruba o parecer com 2/3 dos vereadores."])
H2("Os incisos do art. 71", "c6-comp-b", "alta")
table([["Inciso", "Competência", "Em palavras simples"],
       ["I", "Apreciar as contas anuais do Presidente, por <b>parecer prévio</b> em 60 dias", "Opina; o Congresso julga."],
       ["II", "<b>Julgar</b> as contas dos administradores e de quem causar prejuízo ao erário", "Aqui ele decide."],
       ["III", "Apreciar, para <b>registro</b>, a legalidade de admissões de pessoal e de aposentadorias, reformas e pensões", "Cargos em comissão ficam de fora."],
       ["IV", "Fazer <b>inspeções e auditorias</b> nos três Poderes", "Inspeção: extraordinária, por denúncia. Auditoria: ordinária, programada."],
       ["V e VI", "Fiscalizar empresas supranacionais com capital da União e recursos repassados por <b>convênio</b> a Estados e Municípios", "Segue o dinheiro federal."],
       ["VII", "Prestar informações ao Congresso, às Casas e às comissões", ""],
       ["VIII", "Aplicar <b>sanções</b>, como multa proporcional ao dano", "Só sanções administrativas: multa e ressarcimento."],
       ["IX e X", "Dar <b>prazo</b> para corrigir ilegalidade e, se não atendido, <b>sustar</b> o ato", "Sustar é suspender, não anular."],
       ["XI", "Representar ao Poder competente sobre irregularidades", ""]],
      [0.11, 0.52, 0.37])
B("O STJ entende que a decisão do TC que nega registro a uma aposentadoria <b>vincula</b> a Administração (REsp 464.633).")
B("O TCU pode adotar <b>medidas cautelares</b> para evitar dano ao erário e garantir a eficácia das suas decisões.")
B("As decisões que imputam débito ou multa têm <b>eficácia de título executivo</b> (art. 71, § 3º).")
B("O TCU envia relatório de atividades ao Congresso, trimestral e anualmente (art. 71, § 4º).")
H2("A sustação de contratos (art. 71, §§ 1º e 2º)", "c6-comp-c", "media")
N(["No caso de <b>ato</b>, o próprio TCU susta (inciso X).",
   "No caso de <b>contrato</b>, quem susta é o <b>Congresso</b>, que pede ao Executivo as medidas cabíveis.",
   "Se Congresso e Executivo não agirem em <b>90 dias</b>, o Tribunal \"decidirá a respeito\"."])
P("O sentido de \"decidirá a respeito\" é discutido. Parte da doutrina, como Ricardo Lobo Torres, diz que o TC aplica multas e ressarcimentos, sem sustar o contrato; outros admitem a suspensão.")
callout("mem", ["<b>Ato</b>: o TC susta. <b>Contrato</b>: o Congresso susta; o TC entra depois de 90 dias de inércia."])
callout("pal", ["<b>Sustar</b> é suspender o efeito. Se o problema é um <b>ato</b> (uma nomeação, um edital), o próprio Tribunal susta. Se é um <b>contrato</b>, quem susta é o <b>Congresso</b>; só se ele e o Executivo ficarem parados por 90 dias o Tribunal decide. Exemplo: o TCU encontra sobrepreço num contrato de obra e comunica ao Congresso para sustá-lo."])
H2("Aposentadorias: registro e prazo de 5 anos", "c6-comp-d", "alta")
B("A aposentadoria é ato <b>complexo</b>: o órgão concede, e o ato só se completa com o registro no TC.")
B("No exame <b>inicial</b>, não há contraditório (Súmula Vinculante 3).")
B("Na <b>revisão</b> de um ato já registrado, o contraditório e a ampla defesa são obrigatórios.")
callout("key", ["<b>Tema 445 (RE 636.553, 2020):</b> o Tribunal de Contas tem <b>5 anos</b>, contados da chegada do processo a ele, para julgar a legalidade da "
                "aposentadoria, reforma ou pensão. Passado o prazo, o ato é considerado <b>registrado</b>."])
callout("ex", ["Uma aposentadoria chega ao TCU em março de 2019. Em 2025, o Tribunal quer negar o registro. Não pode mais: os 5 anos acabaram em março de 2024."])
callout("stf", [
    "<b>RE 636.553 (Tema 445, 2020): a aposentadoria que esperou demais.</b> Uma servidora se aposentou, e o processo foi enviado ao Tribunal "
    "de Contas para registro. Anos depois, o Tribunal concluiu que havia ilegalidade e negou o registro, cortando parte do benefício.",
    "O STF aplicou a <b>segurança jurídica</b>: o Tribunal de Contas tem <b>5 anos</b>, a partir da chegada do processo, para examinar a "
    "aposentadoria. Passado esse prazo, o ato se considera registrado, e a Administração só poderia revê-lo pelas vias próprias, com "
    "contraditório. O prazo foi tirado, por analogia, do Decreto 20.910/1932, que fixa a prescrição contra a Fazenda."])
callout("pal", ["<b>Registrar</b> a aposentadoria é o Tribunal de Contas conferir se ela é legal e dar o \"carimbo\" final. O Tribunal tem <b>5 anos</b>, contados da chegada do processo, para fazer isso; depois, a aposentadoria se torna definitiva (STF, Tema 445). Exemplo: uma servidora se aposentou em 2018; se o processo chegou ao Tribunal em 2018 e ele nada decidiu até 2023, não pode mais cortar o benefício."])
H2("Comissão mista de orçamento (art. 72)", "c6-comp-e", "baixa")
P("Diante de indícios de despesa não autorizada, a comissão mista pede explicações à autoridade em <b>5 dias</b>. Sem resposta satisfatória, pede parecer ao TCU em "
  "<b>30 dias</b>. Se o gasto for irregular e puder causar dano grave, a comissão propõe ao Congresso a sustação.")

H1("Quem o Tribunal fiscaliza", "c6-quem", kicker="Capítulo VI · Material, itens 2.21 e 2.21.1")
H2("Os três setores", "c6-quem-a", "media")
ill("Até onde vai o controle", 150, sectors_fn,
    caption="Regra do art. 70, parágrafo único: presta contas qualquer pessoa, pública ou privada, que use, guarde ou administre dinheiro público.")
B("<b>Estatais:</b> antes o STF afastava o controle, por terem patrimônio privado. Hoje admite: dano à estatal é dano ao erário (MS 25.092). A Lei 13.303/2016 (arts. 87 e 88) confirma.")
B("Parte da doutrina (Rafael Oliveira) defende que, nas estatais que exploram atividade econômica, o controle recaia sobre a atividade-meio, e não sobre a atividade-fim.")
B("<b>Fundação Banco do Brasil:</b> é privada e não integra a Administração. O TCU fiscaliza só os recursos vindos do Banco do Brasil, não os próprios (MS 32.703, 2018).")
B("O <b>Ministério Público</b> também é fiscalizado, como parte da administração direta.")
callout("upd", ["<b>A OAB não presta contas ao TCU</b> (RE 1.182.189, 2023). É tema de interesse direto para quem faz o Exame de Ordem."], title="CAI NA OAB")

H1("Composição e jurisprudência", "c6-jur", kicker="Capítulo VI · Material, itens 2.21.1 e 2.21.2 · art. 73")
H2("Os nove ministros do TCU", "c6-jur-a", "alta")
ill("Quem escolhe os ministros do TCU", 160, tcu_fn,
    caption="Sede no DF, quadro próprio de pessoal e jurisdição em todo o território nacional.")
P("Requisitos para ser ministro (art. 73, § 1º):")
N(["brasileiro, com <b>mais de 35 e menos de 70 anos</b> (limite elevado de 65 para 70 pela EC 122/2022);",
   "idoneidade moral e reputação ilibada;",
   "notórios conhecimentos jurídicos, contábeis, econômicos, financeiros ou de administração pública;",
   "<b>mais de 10 anos</b> de atividade que exija esses conhecimentos."])
B("Os ministros têm as garantias e impedimentos dos <b>ministros do STJ</b>, inclusive a vitaliciedade desde a posse.")
B("O <b>auditor</b> que substitui ministro tem as garantias do titular; nas demais funções, as de juiz de TRF.")
callout("pal", ["O TCU tem <b>9 ministros</b>: <b>1/3</b> (3) escolhidos pelo <b>Presidente</b>, com aprovação do Senado (2 deles alternadamente entre auditores e membros do Ministério Público de Contas), e <b>2/3</b> (6) escolhidos pelo <b>Congresso</b>. Nos Estados, são <b>7 conselheiros</b>: 4 pela Assembleia e 3 pelo Governador (Súmula 653)."])
H2("O que o STF decidiu", "c6-jur-b", "media")
table([["Decisão", "Resultado"],
       ["TC estadual pode mandar os controles internos dos Poderes fazerem auditorias? (ADI 5.705, 2025)", "<b>Não</b>"],
       ["TC julga as contas de <b>gestão</b> do prefeito que ordena despesas, para imputar débito, fora da esfera eleitoral? (ADPF 982, 2025)", "<b>Sim</b>, sem ratificação da Câmara"],
       ["Se o TC não der o parecer prévio no prazo, o Legislativo pode julgar as contas do Chefe do Executivo? (ADPF 366, 2025)", "<b>Sim</b>"],
       ["As sanções do TCU prescrevem? (MS 36.990 AgR, 2023; MS 32.201, 2017)", "<b>Sim</b>, em 5 anos (Lei 9.873/99)"],
       ["Terceiros afetados indiretamente por auditoria (pensionistas) têm de ser ouvidos? (MS 34.224, 2017)", "<b>Não</b>: o contraditório cabe ao órgão de origem"],
       ["O MP junto ao TC pode ajuizar reclamação no STF? (Rcl 24.156, 2017)", "<b>Não</b>"],
       ["Quem julga conselheiros de TCE e TCM nos crimes comuns e de responsabilidade?", "O <b>STJ</b>. A CE não pode passar à Assembleia."]],
      [0.72, 0.28])
callout("upd", ["Falta no material: <b>Tema 899 (2020)</b>. A execução de débito imposto pelo Tribunal de Contas <b>prescreve</b>. Imprescritível é só o ressarcimento por "
                "<b>ato doloso de improbidade</b> (Tema 897)."], title="O QUE FALTA NO MATERIAL")
B("Os conselheiros de TCE têm a <b>vitaliciedade</b> dos magistrados: só perdem o cargo por sentença judicial definitiva.")
B("Na fiscalização linear (auditoria geral), não se aplica o prazo de decadência de 5 anos da Lei 9.784/99 (MS 34.224).")

H1("Tribunais de Contas estaduais e municipais", "c6-est", kicker="Capítulo VI · Material, item 2.21.3 · arts. 31 e 75")
H2("Simetria obrigatória", "c6-est-a", "alta")
callout("ana", [
    "Uma <b>rede de franquias</b> exige que cada loja siga o mesmo manual de funcionamento da matriz: mesma estrutura, mesmo padrão de "
    "auditoria. A loja pode ter o seu próprio auditor, mas ele precisa ser escolhido do jeito que o manual manda.",
    "- <b>\"A matriz\"</b> é o <b>TCU</b>.",
    "- <b>\"As lojas\"</b> são os <b>Tribunais de Contas dos Estados</b>.",
    "- <b>\"O manual\"</b> é o <b>art. 75</b>: o modelo federal é de observância obrigatória, adaptado para 7 conselheiros."])
P("O modelo do TCU é de <b>observância obrigatória</b> para os Tribunais de Contas dos Estados (art. 75).")
ill("Composição do Tribunal de Contas do Estado", 100, boxes([("7", "conselheiros"), ("4", "escolhidos pela Assembleia"),
                                                             ("3", "pelo Governador: 1 auditor, 1 do MP de Contas, 1 livre")], sep=None),
    caption="Súmula 653 do STF. A CE não pode deixar o Governador escolher livremente se faltar auditor ou membro do MP (ADI 4.416).")
B("As contas do <b>Poder Legislativo estadual</b> são julgadas pelo <b>TCE</b>, não pela Assembleia (ADI 3.077).")
B("A CE <b>não pode dispensar</b> o parecer prévio se o TCE não o fizer em 180 dias (ADI 3.077).")
B("Os TCs estaduais podem editar <b>atos normativos</b> para regulamentar o procedimento das suas competências, sem inovar no Direito (ADI 4.872, 2023).")
B("A Constituição admite que a CE regule quem julga as contas do próprio TCE: o STF já validou entregar essa tarefa à Assembleia.")
H2("Municípios", "c6-est-b", "alta")
P("A fiscalização do Município é feita pela <b>Câmara Municipal</b>, com o auxílio do TCE ou do Tribunal ou Conselho de Contas dos Municípios, onde houver (art. 31).")
callout("key", ["O <b>Município não pode criar</b> Tribunal de Contas próprio (art. 31, § 4º). Os de <b>São Paulo e do Rio</b>, anteriores a 1988, foram mantidos.",
                "O <b>Estado</b> pode criar um Tribunal de Contas <b>dos</b> Municípios, órgão estadual, e também pode extingui-lo (ADI 5.763, 2017)."])
callout("key", ["O parecer prévio sobre as contas do <b>Prefeito</b> só deixa de prevalecer pelo voto de <b>2/3</b> da Câmara Municipal (art. 31, § 2º)."])
callout("upd", ["Falta no material: <b>Tema 835 (RE 848.826, 2016)</b>. Para fins de <b>inelegibilidade</b>, quem julga as contas do prefeito, de governo e de gestão, é a <b>Câmara Municipal</b>. "
                "A ADPF 982 (2025) completa: fora da esfera eleitoral, o TC pode imputar débito ao prefeito ordenador de despesas."], title="O QUE FALTA NO MATERIAL")
callout("ex", ["O TCE dá parecer pela rejeição das contas do Prefeito. Para derrubá-lo, a Câmara precisa de 2/3. Com 6 votos de 11 vereadores, o parecer prevalece e as contas são rejeitadas."])

callout("stf", [
    "<b>RE 848.826 (Tema 835, 2016): quem julga as contas do prefeito.</b> Um prefeito teve as contas de gestão (as despesas que ele mesmo "
    "ordenou) rejeitadas pelo Tribunal de Contas do Estado e, por isso, teve a candidatura barrada pela Lei da Ficha Limpa. Ele alegou que só "
    "a Câmara Municipal poderia julgar as suas contas.",
    "O STF, por 6 a 5, deu razão a ele: para fins de <b>inelegibilidade</b>, as contas do prefeito, de governo ou de gestão, são julgadas "
    "pela <b>Câmara Municipal</b>; o parecer do Tribunal só deixa de prevalecer por 2/3 dos vereadores."])
callout("cor", [
    "- <b>Tema 835 (2016):</b> para a inelegibilidade, quem julga é a <b>Câmara</b>.",
    "- <b>ADPF 982 (2025):</b> fora da esfera eleitoral, o <b>Tribunal de Contas</b> pode julgar as contas de gestão do prefeito ordenador de "
    "despesas para <b>imputar débito e multa</b>, sem ratificação da Câmara.",
    "- <b>Como conciliar na prova:</b> se a questão falar em <b>Ficha Limpa ou candidatura</b>, a resposta é a Câmara. Se falar em "
    "<b>ressarcimento ao erário</b>, o TC pode decidir."])
flashcards("fc6", [
    ("O TCU julga as contas do Presidente da República?",
     "Não. Emite <b>parecer prévio</b> em 60 dias. Quem julga é o <b>Congresso</b> (arts. 71, I, e 49, IX)."),
    ("O Tribunal de Contas é órgão do Legislativo ou do Judiciário?",
     "De nenhum dos dois. É <b>órgão independente</b>, que auxilia o Congresso no controle externo, sem subordinação."),
    ("O TCU pode quebrar sigilo bancário?",
     "Não (MS 22.934). Também não pode afrontar a coisa julgada."),
    ("Quem executa a multa aplicada pelo TCU?",
     "A <b>União, pela AGU</b>, porque o TCU não tem personalidade jurídica. O MP pode atuar em caráter extraordinário."),
    ("Um contrato irregular: quem susta?",
     "O <b>Congresso</b>. O TCU susta <b>atos</b>; em contratos, só decide se Congresso e Executivo ficarem inertes por 90 dias."),
    ("Qual o prazo do TC para examinar uma aposentadoria?",
     "<b>5 anos</b> da chegada do processo ao Tribunal. Depois, o ato é considerado registrado (Tema 445)."),
    ("Como se divide a escolha dos 9 ministros do TCU?",
     "<b>6</b> pelo Congresso; <b>3</b> pelo Presidente, com aprovação do Senado: 1 auditor, 1 do MP junto ao TCU (alternadamente, em lista tríplice) e 1 livre."),
    ("Município pode criar o próprio Tribunal de Contas?",
     "Não (art. 31, § 4º). O Estado pode criar Tribunal de Contas <b>dos</b> Municípios, como órgão estadual."),
    ("Qual o quórum para a Câmara Municipal derrubar o parecer prévio do TC sobre as contas do Prefeito?",
     "<b>2/3</b> dos vereadores (art. 31, § 2º)."),
    ("A OAB presta contas ao TCU?",
     "Não (RE 1.182.189, 2023)."),
])

# =====================================================================
# CAPÍTULO VII — REVISÃO FINAL
# =====================================================================
opener("VII", "Capítulo VII", "Revisão final",
       ["Tudo o que foi visto, condensado para a véspera da prova: os números que mais caem, os dez pontos campeões e o verso de todos os cartões.",
        "Se o tempo for curto, comece por aqui e volte aos capítulos só para o que não ficou claro."],
       [("Os números do Poder Legislativo", "c7-num"), ("Os 10 pontos que mais caem", "c7-top"),
        ("Verso dos cartões", "verso")],
       "scales", "Cap. VII · Revisão final", "cap7")

H1("Os números do Poder Legislativo", "c7-num", kicker="Capítulo VII · Revisão de véspera")
table([["Número", "Onde aparece"],
       ["<b>1/10</b>", "Recurso ao Plenário contra a deliberação conclusiva das comissões"],
       ["<b>1/3</b>", "Criar CPI; faltar a 1/3 das sessões ordinárias gera perda do mandato"],
       ["<b>Maioria absoluta</b>", "Abrir sessões; resolver sobre prisão em flagrante; sustar ação penal; cassar mandato; confirmar convocação extraordinária; exonerar o PGR"],
       ["<b>2/3</b>", "Câmara autoriza processo contra o Presidente; Senado condena no impeachment; suspender imunidades no estado de sítio; Câmara Municipal derruba parecer do TC"],
       ["<b>24 horas</b>", "Autos da prisão em flagrante à Casa; decisão cautelar do STF à Casa"],
       ["<b>30 dias</b>", "Responder a pedido de informação da Mesa"],
       ["<b>45 dias</b>", "Casa apreciar o pedido de sustação da ação penal (improrrogável)"],
       ["<b>60 dias</b>", "Presidente prestar contas; TCU emitir parecer prévio"],
       ["<b>90 dias</b>", "Inércia de Congresso e Executivo antes de o TC decidir sobre contrato"],
       ["<b>120 dias</b>", "Licença para interesse particular sem remuneração, por sessão legislativa"],
       ["<b>5 anos</b>", "Prazo do TC para registrar aposentadoria; prescrição das multas do TCU"],
       ["<b>8 anos</b>", "Mandato de senador; inabilitação após o impeachment"],
       ["<b>8 a 70</b>", "Deputados por Estado; <b>4</b> por Território; <b>513</b> no total"]],
      [0.22, 0.78])

H1("Os 10 pontos que mais caem", "c7-top", kicker="Capítulo VII · Revisão de véspera")
top = [
    ("Imunidade material", "Opiniões, palavras e votos; civil e penal; permanente. Dentro do Parlamento, ampla; fora, só com ligação com o mandato. Não protege ataques à democracia."),
    ("Imunidade formal: prisão", "Desde o diploma, só flagrante de crime inafiançável; autos em 24 h; a Casa decide por maioria absoluta. Cautelar que impede o mandato também vai à Casa."),
    ("Imunidade formal: processo", "Sem autorização prévia desde 2001. Sustação: crime após o diploma, pedido de partido, maioria absoluta, 45 dias, prescrição suspensa."),
    ("Foro", "STF nos crimes comuns no cargo e em razão dele. Desde 2025, o foro continua após o fim do mandato."),
    ("CPI: criação", "1/3, fato determinado, prazo certo. Direito da minoria: o Presidente da Casa tem de instalar."),
    ("CPI: limites", "Quebra sigilo bancário, fiscal e de dados com fundamentação individual. Não faz escuta, busca domiciliar, cautelares nem prisão fora do flagrante."),
    ("Perda do mandato", "Casa decide: incompatibilidade, decoro, condenação. Mesa declara: faltas, direitos políticos, Justiça Eleitoral. Regime fechado longo: perda pela Mesa."),
    ("Tribunal de Contas", "Parecer prévio nas contas do Presidente (o Congresso julga); julgamento nas contas dos demais. Susta atos, não contratos."),
    ("Vereador", "Só imunidade material, na circunscrição e ligada ao mandato. Sem imunidade formal; foro só se a CE previr."),
    ("Impeachment", "Câmara autoriza por 2/3; Senado julga, presidido pelo Presidente do STF; condenação por 2/3; perda do cargo e 8 anos de inabilitação."),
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
callout("fgv", ["<b>Para a 2ª fase de Constitucional:</b> o mandado de segurança no STF contra ato de CPI (quebra de sigilo sem fundamentação, condução de investigado) "
                "e o MS para instalar a CPI negada pelo Presidente da Casa são peças clássicas."], title="SEGUNDA FASE")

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
          title="Poder Legislativo — Guia OAB 2027", author="Guia de estudo",
          subject="Direito Constitucional — Poder Legislativo, parte geral (OAB 1ª fase, FGV)")
fr = Frame(LM, 1.9 * cm, CW, H - 4.0 * cm, id="f")
full = Frame(0, 0, W, H, id="o", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
doc.addPageTemplates([PageTemplate("cover", [Frame(0, 0, W, H, id="c")], onPage=cover),
                      PageTemplate("main", [fr], onPage=page),
                      PageTemplate("opener", [full], onPage=opener_page)])
doc.multiBuild(story)
print("ok", OUT)
