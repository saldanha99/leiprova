# -*- coding: utf-8 -*-
"""Capa, ícones, caixa de conceito final e ilustrações do guia de Direitos Fundamentais."""
from lib import *
import lib
import art
from art import tracked, para_at, arrow

art.COVER.update({"num": "06", "t1": "Direitos", "t2": "Fundamentais", "sub": "o que a FGV mais cobra do art. 5º ao art. 12",
                  "area": "DIREITO CONSTITUCIONAL",
                  "l1": "Guia didático e interativo para a 1ª fase do Exame de Ordem",
                  "l2": "Constituição, súmulas vinculantes, teses de repercussão geral e leis dos remédios",
                  "src": "Conteúdo revisto pela legislação e jurisprudência vigentes na data do edital do 48º Exame (21/09/2026).",
                  "brand": "DIREITOS FUNDAMENTAIS"})
COVER = art.COVER
ICONS = art.ICONS

KIND["fim"] = ("#7A1E2A", "#F4ECDD", "CONCEITO PARA FECHAR")
lib.KIND["fim"] = KIND["fim"]


def conceito(text):
    """Caixa final de cada tema: o conceito em uma ou duas frases."""
    callout("fim", [text])


# ---------------------------------------------------------------- ícones
def icon_house(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.rect(x + s * 0.18, y + s * 0.04, s * 0.64, s * 0.5, fill=0, stroke=1)
    p = c.beginPath(); p.moveTo(x + s * 0.06, y + s * 0.5); p.lineTo(x + s * 0.5, y + s * 0.92); p.lineTo(x + s * 0.94, y + s * 0.5)
    c.drawPath(p, fill=0, stroke=1)
    c.rect(x + s * 0.42, y + s * 0.04, s * 0.16, s * 0.28, fill=0, stroke=1)
    c.circle(x + s * 0.55, y + s * 0.18, s * 0.015, fill=0, stroke=1)
    c.rect(x + s * 0.24, y + s * 0.3, s * 0.12, s * 0.12, fill=0, stroke=1)
    c.rect(x + s * 0.64, y + s * 0.3, s * 0.12, s * 0.12, fill=0, stroke=1)
    c.rect(x + s * 0.68, y + s * 0.66, s * 0.08, s * 0.18, fill=0, stroke=1)


def icon_cross(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    cx, cy, r = x + s / 2, y + s / 2, s * 0.46
    c.circle(cx, cy, r, fill=0, stroke=1)
    a, b = s * 0.1, s * 0.3
    p = c.beginPath()
    pts = [(-a, b), (a, b), (a, a), (b, a), (b, -a), (a, -a), (a, -b), (-a, -b), (-a, -a), (-b, -a), (-b, a), (-a, a)]
    p.moveTo(cx + pts[0][0], cy + pts[0][1])
    for dx, dy in pts[1:]:
        p.lineTo(cx + dx, cy + dy)
    p.close(); c.drawPath(p, fill=0, stroke=1)


def icon_passport(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.roundRect(x + s * 0.2, y + s * 0.02, s * 0.6, s * 0.9, s * 0.04, fill=0, stroke=1)
    c.line(x + s * 0.26, y + s * 0.02, x + s * 0.26, y + s * 0.92)
    cx, cy, r = x + s * 0.53, y + s * 0.56, s * 0.15
    c.circle(cx, cy, r, fill=0, stroke=1)
    c.setLineWidth(0.6)
    c.ellipse(cx - r * 0.45, cy - r, cx + r * 0.45, cy + r, fill=0, stroke=1)
    c.line(cx - r, cy, cx + r, cy)
    c.setLineWidth(0.8)
    tracked(c, "BRASIL", x + s * 0.53, y + s * 0.2, size=s * 0.07, col=GOLD, space=1, anchor="c")


ICONS.update({"house": icon_house, "cross": icon_cross, "passport": icon_passport})


# ---------------------------------------------------------------- capa
def book(c, cx, by, s=1.0, col=GOLD):
    """Constituição aberta com raios: os direitos que irradiam do texto."""
    c.saveState()
    c.setStrokeColor(col); c.setLineWidth(1.0)
    top = by + 150 * s
    c.setStrokeAlpha(0.5); c.setLineWidth(0.5)
    for k in range(19):                                     # raios
        a = math.radians(10 + k * 160 / 18)
        c.line(cx + 70 * s * math.cos(a), by + 96 * s + 70 * s * math.sin(a),
               cx + 175 * s * math.cos(a), by + 96 * s + 175 * s * math.sin(a))
    c.setStrokeAlpha(1); c.setLineWidth(1.0)
    w, h = 150 * s, 120 * s
    for side in (-1, 1):                                    # páginas
        p = c.beginPath()
        p.moveTo(cx, by + 10 * s)
        p.curveTo(cx + side * 50 * s, by + 26 * s, cx + side * 100 * s, by + 18 * s, cx + side * w, by + 4 * s)
        p.lineTo(cx + side * w, by + 4 * s + h)
        p.curveTo(cx + side * 100 * s, by + 18 * s + h, cx + side * 50 * s, by + 26 * s + h, cx, by + 10 * s + h)
        p.close(); c.setFillColor(CHAR); c.drawPath(p, fill=1, stroke=1)
        c.setLineWidth(0.35)
        for j in range(9):
            yy = by + (34 + j * 9.5) * s
            x1, x2 = (cx + side * 16 * s, cx + side * (w - 14 * s))
            c.line(x1, yy + (8 if j else 0) * 0, x2, yy - 6 * s)
        c.setLineWidth(1.0)
    c.line(cx, by + 10 * s, cx, by + 10 * s + h)
    c.setFillColor(CHAR); c.circle(cx, top + 18 * s, 22 * s, fill=1, stroke=1)
    c.setFillColor(col); c.setFont("BD", 20 * s); c.drawCentredString(cx, top + 11 * s, "5º")
    c.setLineWidth(0.4)
    for i, f in enumerate([0.9, 0.7, 0.5, 0.32]):
        c.setStrokeAlpha(0.55 - i * 0.12)
        c.line(cx - 180 * s * f, by - (7 + i * 6) * s, cx + 180 * s * f, by - (7 + i * 6) * s)
    c.setStrokeAlpha(1)
    c.restoreState()
    tracked(c, "LIBERDADE", cx - 120 * s, by - 40 * s, size=6.2, col=col, space=2, anchor="c")
    tracked(c, "IGUALDADE", cx, by - 40 * s, size=6.2, col=col, space=2, anchor="c")
    tracked(c, "FRATERNIDADE", cx + 120 * s, by - 40 * s, size=6.2, col=col, space=2, anchor="c")


def cover(c, doc):
    c.saveState()
    c.setFillColor(CHAR); c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setStrokeColor(GOLD); c.setLineWidth(0.6); c.rect(1.1 * cm, 1.1 * cm, W - 2.2 * cm, H - 2.2 * cm)
    c.setLineWidth(0.25); c.rect(1.25 * cm, 1.25 * cm, W - 2.5 * cm, H - 2.5 * cm)
    tracked(c, "DOSSIÊ DE ESTUDO  ·  Nº " + COVER["num"], W / 2, H - 2.6 * cm, size=7.2, col=GOLD, space=2.6, anchor="c")
    tracked(c, COVER["area"], W / 2, H - 3.15 * cm, size=7.2, col=SOFT, space=2.6, anchor="c")
    book(c, W / 2, H - 13.4 * cm, s=0.95)
    c.setFillColor(PAPER); c.setFont("BD", 56)
    c.drawCentredString(W / 2, H - 17.2 * cm, COVER["t1"])
    c.drawCentredString(W / 2, H - 19.4 * cm, COVER["t2"])
    c.setFillColor(GOLD_L); c.setFont("BD-I", 15)
    c.drawCentredString(W / 2, H - 20.6 * cm, COVER["sub"])
    c.setStrokeColor(GOLD); c.setLineWidth(0.8); c.line(W / 2 - 1.4 * cm, H - 21.3 * cm, W / 2 + 1.4 * cm, H - 21.3 * cm)
    c.setFillColor(SOFT); c.setFont("UI-L", 10.5)
    c.drawCentredString(W / 2, H - 22.2 * cm, COVER["l1"])
    c.drawCentredString(W / 2, H - 22.8 * cm, COVER["l2"])
    tracked(c, "48º EXAME DE ORDEM  ·  FGV  ·  10 DE JANEIRO DE 2027", W / 2, 3.0 * cm, size=7.4, col=GOLD, space=2.2, anchor="c")
    c.setFillColor(HX("#7F838B")); c.setFont("G-I", 8)
    c.drawCentredString(W / 2, 2.2 * cm, COVER["src"])
    c.restoreState()
