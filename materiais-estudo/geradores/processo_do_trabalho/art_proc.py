# -*- coding: utf-8 -*-
"""Capa, ícones e ilustrações do guia de Processo do Trabalho."""
from lib import *
import art
from art import tracked, para_at, arrow

art.COVER.update({"num": "05", "t1": "Processo do", "t2": "Trabalho", "sub": "os temas que mais caem na 1ª fase",
                  "area": "DIREITO PROCESSUAL DO TRABALHO",
                  "l1": "Guia didático e interativo para a 1ª fase do Exame de Ordem",
                  "l2": "CLT, CPC aplicado, súmulas, OJs e teses vinculantes do TST e do STF",
                  "src": "Conteúdo revisto pela legislação e jurisprudência vigentes na data do edital do 48º Exame (21/09/2026).",
                  "brand": "PROCESSO DO TRABALHO"})
COVER = art.COVER
ICONS = art.ICONS


# ---------------------------------------------------------------- ícones
def icon_stairs(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    p = c.beginPath(); p.moveTo(x + s * 0.04, y + s * 0.06)
    for k in range(4):
        p.lineTo(x + s * (0.04 + k * 0.22), y + s * (0.06 + (k + 1) * 0.16))
        p.lineTo(x + s * (0.04 + (k + 1) * 0.22), y + s * (0.06 + (k + 1) * 0.16))
    p.lineTo(x + s * 0.92, y + s * 0.06); p.close()
    c.drawPath(p, fill=0, stroke=1)
    arrow(c, x + s * 0.12, y + s * 0.5, x + s * 0.62, y + s * 0.94, col=GOLD, lw=1.0, head=s * 0.07)


def icon_gavel(c, x, y, s):
    c.saveState()
    c.setStrokeColor(GOLD); c.setLineWidth(1); c.setFillColor(CHAR)
    c.rect(x + s * 0.08, y + s * 0.04, s * 0.56, s * 0.1, fill=1, stroke=1)
    c.rect(x + s * 0.16, y + s * 0.14, s * 0.4, s * 0.06, fill=1, stroke=1)
    c.translate(x + s * 0.56, y + s * 0.56); c.rotate(-40)
    c.rect(-s * 0.03, -s * 0.06, s * 0.5, s * 0.07, fill=1, stroke=1)
    c.roundRect(-s * 0.16, -s * 0.2, s * 0.16, s * 0.36, s * 0.03, fill=1, stroke=1)
    c.line(-s * 0.16, -s * 0.12, 0, -s * 0.12); c.line(-s * 0.16, s * 0.08, 0, s * 0.08)
    c.restoreState()


ICONS.update({"stairs": icon_stairs, "gavel": icon_gavel})


# ---------------------------------------------------------------- capa
def courthouse(c, cx, by, s=1.0, col=GOLD):
    """Fórum em traço: escadaria, colunas, frontão com balança."""
    c.saveState()
    c.setStrokeColor(col); c.setLineWidth(1.0)
    for k in range(4):                                         # escadaria
        ww = (190 - k * 8) * s
        c.rect(cx - ww, by + k * 6 * s, 2 * ww, 6 * s, fill=0, stroke=1)
    top = by + 24 * s
    c.rect(cx - 160 * s, top, 320 * s, 6 * s, fill=0, stroke=1)
    ch = 104 * s
    for k in range(8):                                         # colunas
        xc = cx - 147 * s + k * 42 * s
        c.rect(xc - 9 * s, top + 6 * s, 18 * s, 5 * s, fill=0, stroke=1)
        c.rect(xc - 7 * s, top + 11 * s, 14 * s, ch, fill=0, stroke=1)
        c.setLineWidth(0.3)
        for j in (-3.5, 0, 3.5):
            c.line(xc + j * s, top + 13 * s, xc + j * s, top + 9 * s + ch)
        c.setLineWidth(1.0)
        c.rect(xc - 9 * s, top + 11 * s + ch, 18 * s, 5 * s, fill=0, stroke=1)
    ent = top + 16 * s + ch
    c.rect(cx - 166 * s, ent, 332 * s, 14 * s, fill=0, stroke=1)
    tracked(c, "JUSTIÇA DO TRABALHO", cx, ent + 4.6 * s, size=6.4 * s, col=col, space=2.4, anchor="c")
    p = c.beginPath(); p.moveTo(cx - 172 * s, ent + 14 * s); p.lineTo(cx, ent + 74 * s); p.lineTo(cx + 172 * s, ent + 14 * s); p.close()
    c.drawPath(p, fill=0, stroke=1)
    p = c.beginPath(); p.moveTo(cx - 150 * s, ent + 19 * s); p.lineTo(cx, ent + 66 * s); p.lineTo(cx + 150 * s, ent + 19 * s); p.close()
    c.setLineWidth(0.4); c.drawPath(p, fill=0, stroke=1); c.setLineWidth(1.0)
    bx, byy = cx, ent + 22 * s                                 # balança no frontão
    c.line(bx, byy, bx, byy + 34 * s); c.line(bx - 30 * s, byy + 30 * s, bx + 30 * s, byy + 30 * s)
    for sx in (-30, 30):
        c.line(bx + sx * s, byy + 30 * s, bx + (sx - 7) * s, byy + 14 * s)
        c.line(bx + sx * s, byy + 30 * s, bx + (sx + 7) * s, byy + 14 * s)
        c.arc(bx + (sx - 9) * s, byy + 8 * s, bx + (sx + 9) * s, byy + 20 * s, 180, 180)
    c.line(bx - 8 * s, byy, bx + 8 * s, byy)
    c.setLineWidth(0.4)
    for i, f in enumerate([0.9, 0.7, 0.5, 0.32]):
        c.setStrokeAlpha(0.55 - i * 0.12)
        c.line(cx - 190 * s * f, by - (7 + i * 6) * s, cx + 190 * s * f, by - (7 + i * 6) * s)
    c.setStrokeAlpha(1)
    c.restoreState()
    tracked(c, "AUDIÊNCIA", cx - 110 * s, by - 40 * s, size=6.2, col=col, space=2, anchor="c")
    tracked(c, "RECURSO", cx, by - 40 * s, size=6.2, col=col, space=2, anchor="c")
    tracked(c, "EXECUÇÃO", cx + 110 * s, by - 40 * s, size=6.2, col=col, space=2, anchor="c")


def cover(c, doc):
    c.saveState()
    c.setFillColor(CHAR); c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setStrokeColor(GOLD); c.setLineWidth(0.6); c.rect(1.1 * cm, 1.1 * cm, W - 2.2 * cm, H - 2.2 * cm)
    c.setLineWidth(0.25); c.rect(1.25 * cm, 1.25 * cm, W - 2.5 * cm, H - 2.5 * cm)
    tracked(c, "DOSSIÊ DE ESTUDO  ·  Nº " + COVER["num"], W / 2, H - 2.6 * cm, size=7.2, col=GOLD, space=2.6, anchor="c")
    tracked(c, COVER["area"], W / 2, H - 3.15 * cm, size=7.2, col=SOFT, space=2.6, anchor="c")
    courthouse(c, W / 2, H - 13.6 * cm, s=0.95)
    c.setFillColor(PAPER); c.setFont("BD", 58)
    c.drawCentredString(W / 2, H - 17.2 * cm, COVER["t1"])
    c.drawCentredString(W / 2, H - 19.4 * cm, COVER["t2"])
    c.setFillColor(GOLD_L); c.setFont("BD-I", 16)
    c.drawCentredString(W / 2, H - 20.6 * cm, COVER["sub"])
    c.setStrokeColor(GOLD); c.setLineWidth(0.8); c.line(W / 2 - 1.4 * cm, H - 21.3 * cm, W / 2 + 1.4 * cm, H - 21.3 * cm)
    c.setFillColor(SOFT); c.setFont("UI-L", 10.5)
    c.drawCentredString(W / 2, H - 22.2 * cm, COVER["l1"])
    c.drawCentredString(W / 2, H - 22.8 * cm, COVER["l2"])
    tracked(c, "48º EXAME DE ORDEM  ·  FGV  ·  10 DE JANEIRO DE 2027", W / 2, 3.0 * cm, size=7.4, col=GOLD, space=2.2, anchor="c")
    c.setFillColor(HX("#7F838B")); c.setFont("G-I", 8)
    c.drawCentredString(W / 2, 2.2 * cm, COVER["src"])
    c.restoreState()
