# -*- coding: utf-8 -*-
"""Gera o guia Juizados Especiais Criminais - OAB 2027. Uso: python build.py saida.pdf"""
import sys
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame
from reportlab.platypus.tableofcontents import TableOfContents
from lib import *
from art import *
from art_trab import *
from art_rec import *
from art_jec import *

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
# CAPÍTULOS (um arquivo por parte)
# =====================================================================
import os
_here = os.path.dirname(os.path.abspath(__file__))
for _part in ["j0_intro", "j1_base", "j2_comp", "j3_prelim", "j4_trans", "j5_sursis", "j6_rito", "j7_rec", "j8_rev"]:
    if os.path.exists(os.path.join(_here, _part + ".py")):
        exec(compile(open(os.path.join(_here, _part + ".py"), encoding="utf-8").read(), _part, "exec"))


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
          title="Juizados Especiais Criminais — Guia OAB 2027", author="Guia de estudo",
          subject="Processo Penal · Juizados Especiais Criminais (Lei 9.099/1995) — temas de maior incidência (OAB 1ª fase, FGV)")
fr = Frame(LM, 1.9 * cm, CW, H - 4.0 * cm, id="f")
full = Frame(0, 0, W, H, id="o", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
doc.addPageTemplates([PageTemplate("cover", [Frame(0, 0, W, H, id="c")], onPage=cover),
                      PageTemplate("main", [fr], onPage=page),
                      PageTemplate("opener", [full], onPage=opener_page)])
doc.multiBuild(story)
print("ok", OUT)
