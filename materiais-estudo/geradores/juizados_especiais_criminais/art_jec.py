# -*- coding: utf-8 -*-
"""Capa, ícones e ilustrações do guia de Juizados Especiais Criminais (nº 09)."""
from lib import *
import lib
import art
from art import tracked, para_at, arrow
import math

art.COVER.update({"num": "09", "t1": "Juizados", "t2": "Especiais Criminais",
                  "sub": "Lei 9.099/1995: consenso, rito sumaríssimo e recursos",
                  "area": "DIREITO PROCESSUAL PENAL",
                  "l1": "Guia didático e interativo para a 1ª fase do Exame de Ordem",
                  "l2": "Lei 9.099/1995, Lei 10.259/2001, súmulas e teses do STF e do STJ",
                  "src": "Conteúdo revisto pela legislação e jurisprudência vigentes na data do edital do 48º Exame (21/09/2026).",
                  "brand": "JUIZADOS ESPECIAIS CRIMINAIS"})
COVER = art.COVER
ICONS = art.ICONS


# ---------------------------------------------------------------- capa
def mesa(c, cx, by, s=1.0, col=GOLD):
    """A mesa da audiência preliminar: conciliador ao centro, autor do fato e vítima frente a frente."""
    c.saveState()
    base = by + 60 * s
    c.setStrokeColor(col)
    c.setStrokeAlpha(0.32); c.setLineWidth(0.45)
    for k in range(19):
        a = math.radians(10 + k * 160 / 18)
        c.line(cx + 120 * s * math.cos(a), base + 120 * s * math.sin(a),
               cx + 185 * s * math.cos(a), base + 185 * s * math.sin(a))
    c.setStrokeAlpha(1)
    # mesa
    c.setLineWidth(1.1); c.setFillColor(CHAR)
    c.ellipse(cx - 110 * s, base - 22 * s, cx + 110 * s, base + 22 * s, fill=1, stroke=1)
    c.setLineWidth(0.6)
    c.ellipse(cx - 92 * s, base - 15 * s, cx + 92 * s, base + 15 * s, fill=0, stroke=1)
    # três pessoas (cabeça + ombros)
    for dx, dy, lab in [(-150, 0, "AUTOR DO FATO"), (0, 48, "CONCILIADOR"), (150, 0, "VÍTIMA")]:
        px, py = cx + dx * s, base + dy * s
        c.setLineWidth(1.1); c.setFillColor(CHAR)
        c.circle(px, py + 26 * s, 10 * s, fill=1, stroke=1)
        p = c.beginPath()
        p.moveTo(px - 20 * s, py - 4 * s); p.curveTo(px - 18 * s, py + 14 * s, px + 18 * s, py + 14 * s, px + 20 * s, py - 4 * s)
        c.drawPath(p, fill=0, stroke=1)
        tracked(c, lab, px, py - 18 * s if dy == 0 else py + 46 * s, size=5.8 * s, col=col, space=1.6, anchor="c")
    # acordo sobre a mesa: dois anéis entrelaçados
    c.setLineWidth(1.0)
    c.circle(cx - 9 * s, base, 9 * s, fill=0, stroke=1)
    c.circle(cx + 9 * s, base, 9 * s, fill=0, stroke=1)
    c.setLineWidth(0.4)
    for i, f in enumerate([0.9, 0.7, 0.5, 0.32]):
        c.setStrokeAlpha(0.55 - i * 0.12)
        c.line(cx - 180 * s * f, by - (7 + i * 6) * s, cx + 180 * s * f, by - (7 + i * 6) * s)
    c.setStrokeAlpha(1)
    c.restoreState()
    tracked(c, "CONSENSO", cx - 120 * s, by - 40 * s, size=6.2, col=col, space=2, anchor="c")
    tracked(c, "CELERIDADE", cx, by - 40 * s, size=6.2, col=col, space=2, anchor="c")
    tracked(c, "REPARAÇÃO", cx + 120 * s, by - 40 * s, size=6.2, col=col, space=2, anchor="c")


def cover(c, doc):
    c.saveState()
    c.setFillColor(CHAR); c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setStrokeColor(GOLD); c.setLineWidth(0.6); c.rect(1.1 * cm, 1.1 * cm, W - 2.2 * cm, H - 2.2 * cm)
    c.setLineWidth(0.25); c.rect(1.25 * cm, 1.25 * cm, W - 2.5 * cm, H - 2.5 * cm)
    tracked(c, "DOSSIÊ DE ESTUDO  ·  Nº " + COVER["num"], W / 2, H - 2.6 * cm, size=7.2, col=GOLD, space=2.6, anchor="c")
    tracked(c, COVER["area"], W / 2, H - 3.15 * cm, size=7.2, col=SOFT, space=2.6, anchor="c")
    mesa(c, W / 2, H - 13.4 * cm, s=0.95)
    c.setFillColor(PAPER); c.setFont("BD", 54)
    c.drawCentredString(W / 2, H - 17.2 * cm, COVER["t1"])
    c.setFont("BD", 40)
    c.drawCentredString(W / 2, H - 19.2 * cm, COVER["t2"])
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


# ---------------------------------------------------------------- ícones
def icon_table(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.ellipse(x + s * 0.2, y + s * 0.34, x + s * 0.8, y + s * 0.54, fill=0, stroke=1)
    for px in (0.1, 0.9):
        c.circle(x + s * px, y + s * 0.62, s * 0.07, fill=0, stroke=1)
    c.circle(x + s * 0.5, y + s * 0.78, s * 0.07, fill=0, stroke=1)


def icon_ruler(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.rect(x + s * 0.06, y + s * 0.38, s * 0.88, s * 0.24, fill=0, stroke=1)
    for i in range(1, 8):
        hh = 0.12 if i % 2 else 0.07
        c.line(x + s * (0.06 + i * 0.11), y + s * 0.62, x + s * (0.06 + i * 0.11), y + s * (0.62 - hh))


def icon_rings(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.circle(x + s * 0.38, y + s * 0.5, s * 0.22, fill=0, stroke=1)
    c.circle(x + s * 0.62, y + s * 0.5, s * 0.22, fill=0, stroke=1)


def icon_pause(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.circle(x + s * 0.5, y + s * 0.5, s * 0.4, fill=0, stroke=1)
    c.rect(x + s * 0.38, y + s * 0.32, s * 0.08, s * 0.36, fill=0, stroke=1)
    c.rect(x + s * 0.54, y + s * 0.32, s * 0.08, s * 0.36, fill=0, stroke=1)


def icon_bolt(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    p = c.beginPath()
    p.moveTo(x + s * 0.58, y + s * 0.92); p.lineTo(x + s * 0.3, y + s * 0.46); p.lineTo(x + s * 0.5, y + s * 0.46)
    p.lineTo(x + s * 0.4, y + s * 0.08); p.lineTo(x + s * 0.72, y + s * 0.56); p.lineTo(x + s * 0.52, y + s * 0.56); p.close()
    c.drawPath(p, fill=0, stroke=1)


ICONS.update({"table": icon_table, "ruler": icon_ruler, "rings": icon_rings, "pause": icon_pause, "bolt": icon_bolt})


# ---------------------------------------------------------------- ilustrações
def ruler_fn(c, w, h):
    """Régua das penas: onde cada instituto 'corta'."""
    x0, x1 = 30, w - 30
    y = h / 2 - 4
    mx = 5.0
    def X(v): return x0 + (x1 - x0) * v / mx
    c.setStrokeColor(INK); c.setLineWidth(1.0); c.line(x0, y, x1, y)
    for v in range(0, 6):
        c.line(X(v), y - 4, X(v), y + 4)
        c.setFillColor(MUTED); c.setFont("UI", 7); c.drawCentredString(X(v), y - 14, "%d ano%s" % (v, "" if v == 1 else "s"))
    marks = [(1, "SURSIS PROCESSUAL", "pena MÍNIMA até 1 ano", HX("#2E6A4F"), -1),
             (2, "MENOR POTENCIAL OFENSIVO", "pena MÁXIMA até 2 anos", OX, 1),
             (4, "ANPP", "pena MÍNIMA menor que 4 anos", GOLD_D, -1)]
    for v, t, sub, col, side in marks:
        c.setStrokeColor(col); c.setLineWidth(2.2); c.line(X(v), y - 2, X(v), y + side * 26)
        ty = y + side * 34 if side > 0 else y - 40
        tracked(c, t, X(v), ty, size=6.6, col=col, space=1.2, anchor="c")
        c.setFillColor(INK); c.setFont("G-I", 7.6); c.drawCentredString(X(v), ty + (-10 if side > 0 else -10), sub)
    c.setFillColor(OX); c.setFillAlpha(0.10); c.rect(x0, y - 2, X(2) - x0, 4, fill=1, stroke=0); c.setFillAlpha(1)


def flowbox_fn(items, dark=None):
    """Caixas lado a lado com setas: items=[(título, texto)]."""
    def fn(c, w, h):
        n = len(items); gap = 22
        bw = (w - gap * (n - 1)) / n
        for i, (t, s) in enumerate(items):
            x = i * (bw + gap)
            if dark is not None and i == dark:
                c.setFillColor(CHAR); c.roundRect(x, 4, bw, h - 8, 5, fill=1, stroke=0); tc, sc = GOLD_L, SOFT
            else:
                c.setFillColor(CARD); c.setStrokeColor(GOLD); c.setLineWidth(0.8)
                c.roundRect(x, 4, bw, h - 8, 5, fill=1, stroke=1); tc, sc = OX, MUTED
            c.setFillColor(tc); c.setFont("BD-B", 16); c.drawCentredString(x + bw / 2, h - 28, "%d" % (i + 1))
            st0 = ParagraphStyle("fb0", fontName="UI-SB", fontSize=7.4, leading=9, textColor=tc, alignment=TA_CENTER)
            hh = para_at(c, t.upper(), x + 6, h - 36, bw - 12, st0)
            st = ParagraphStyle("fb", fontName="G-I", fontSize=7.8, leading=10, textColor=sc, alignment=TA_CENTER)
            para_at(c, s, x + 7, h - 40 - hh, bw - 14, st)
            if i < n - 1:
                arrow(c, x + bw + 3, h / 2, x + bw + gap - 3, h / 2)
    return fn
