# -*- coding: utf-8 -*-
"""Capa, ícones e ilustrações do guia de Direito do Consumidor (nº 10)."""
from lib import *
import lib
import art
from art import tracked, para_at, arrow
import math

art.COVER.update({"num": "10", "t1": "Direito do", "t2": "Consumidor",
                  "sub": "Contratos, práticas comerciais, vícios, prazos e defesa em juízo",
                  "area": "DIREITO DO CONSUMIDOR",
                  "l1": "Guia didático e interativo para a 1ª fase do Exame de Ordem",
                  "l2": "Lei 8.078/1990 (CDC), Lei 14.181/2021, súmulas e teses do STF e do STJ",
                  "src": "Conteúdo revisto pela legislação e jurisprudência vigentes na data do edital do 48º Exame (21/09/2026).",
                  "brand": "DIREITO DO CONSUMIDOR"})
COVER = art.COVER
ICONS = art.ICONS


# ---------------------------------------------------------------- capa
def balanca(c, cx, by, s=1.0, col=GOLD):
    """Balança reequilibrada pelo CDC: fornecedor de um lado, consumidor do outro, escudo ao centro."""
    c.saveState()
    base = by + 40 * s
    c.setStrokeColor(col)
    c.setStrokeAlpha(0.30); c.setLineWidth(0.45)
    for k in range(21):
        a = math.radians(8 + k * 164 / 20)
        c.line(cx + 140 * s * math.cos(a), base + 40 * s + 140 * s * math.sin(a),
               cx + 200 * s * math.cos(a), base + 40 * s + 200 * s * math.sin(a))
    c.setStrokeAlpha(1)
    top = base + 150 * s
    c.setLineWidth(1.2)
    c.line(cx, base, cx, top)                      # coluna
    c.line(cx - 40 * s, base, cx + 40 * s, base)   # pé
    c.line(cx - 130 * s, top - 6 * s, cx + 130 * s, top - 6 * s)  # travessão
    c.circle(cx, top + 6 * s, 5 * s, fill=0, stroke=1)
    for side in (-1, 1):
        px = cx + side * 130 * s
        py = top - 70 * s
        c.setLineWidth(0.6)
        c.line(px, top - 6 * s, px - 32 * s, py); c.line(px, top - 6 * s, px + 32 * s, py)
        c.setLineWidth(1.1)
        p = c.beginPath(); p.moveTo(px - 38 * s, py); p.curveTo(px - 30 * s, py - 16 * s, px + 30 * s, py - 16 * s, px + 38 * s, py)
        p.close(); c.setFillColor(CHAR); c.drawPath(p, fill=1, stroke=1)
        if side < 0:  # fábrica = fornecedor
            c.rect(px - 22 * s, py, 30 * s, 16 * s, fill=0, stroke=1)
            c.rect(px + 10 * s, py, 8 * s, 30 * s, fill=0, stroke=1)
            for k in range(3):
                c.line(px - 22 * s + k * 10 * s, py + 16 * s, px - 17 * s + k * 10 * s, py + 22 * s)
            tracked(c, "FORNECEDOR", px, py - 26 * s, size=5.8 * s, col=col, space=1.6, anchor="c")
        else:         # sacola = consumidor
            c.rect(px - 14 * s, py, 28 * s, 22 * s, fill=0, stroke=1)
            p = c.beginPath(); p.moveTo(px - 7 * s, py + 22 * s); p.curveTo(px - 7 * s, py + 34 * s, px + 7 * s, py + 34 * s, px + 7 * s, py + 22 * s)
            c.drawPath(p, fill=0, stroke=1)
            tracked(c, "CONSUMIDOR", px, py - 26 * s, size=5.8 * s, col=col, space=1.6, anchor="c")
    # escudo do CDC no centro
    sy = base + 62 * s
    p = c.beginPath(); p.moveTo(cx - 24 * s, sy + 30 * s); p.lineTo(cx + 24 * s, sy + 30 * s); p.lineTo(cx + 24 * s, sy + 6 * s)
    p.curveTo(cx + 24 * s, sy - 14 * s, cx + 6 * s, sy - 24 * s, cx, sy - 28 * s)
    p.curveTo(cx - 6 * s, sy - 24 * s, cx - 24 * s, sy - 14 * s, cx - 24 * s, sy + 6 * s); p.close()
    c.setFillColor(CHAR); c.setLineWidth(1.1); c.drawPath(p, fill=1, stroke=1)
    c.setFillColor(col); c.setFont("BD-B", 12 * s); c.drawCentredString(cx, sy + 2 * s, "CDC")
    c.setLineWidth(0.4)
    for i, f in enumerate([0.9, 0.7, 0.5, 0.32]):
        c.setStrokeAlpha(0.55 - i * 0.12)
        c.line(cx - 180 * s * f, by - (7 + i * 6) * s, cx + 180 * s * f, by - (7 + i * 6) * s)
    c.setStrokeAlpha(1)
    c.restoreState()
    tracked(c, "VULNERABILIDADE", cx - 125 * s, by - 40 * s, size=6.2, col=col, space=2, anchor="c")
    tracked(c, "BOA-FÉ", cx, by - 40 * s, size=6.2, col=col, space=2, anchor="c")
    tracked(c, "REPARAÇÃO", cx + 125 * s, by - 40 * s, size=6.2, col=col, space=2, anchor="c")


def cover(c, doc):
    c.saveState()
    c.setFillColor(CHAR); c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setStrokeColor(GOLD); c.setLineWidth(0.6); c.rect(1.1 * cm, 1.1 * cm, W - 2.2 * cm, H - 2.2 * cm)
    c.setLineWidth(0.25); c.rect(1.25 * cm, 1.25 * cm, W - 2.5 * cm, H - 2.5 * cm)
    tracked(c, "DOSSIÊ DE ESTUDO  ·  Nº " + COVER["num"], W / 2, H - 2.6 * cm, size=7.2, col=GOLD, space=2.6, anchor="c")
    tracked(c, COVER["area"], W / 2, H - 3.15 * cm, size=7.2, col=SOFT, space=2.6, anchor="c")
    balanca(c, W / 2, H - 13.6 * cm, s=0.95)
    c.setFillColor(PAPER); c.setFont("BD", 54)
    c.drawCentredString(W / 2, H - 17.2 * cm, COVER["t1"])
    c.setFont("BD", 46)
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
def icon_wallet(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.roundRect(x + s * 0.12, y + s * 0.24, s * 0.76, s * 0.5, s * 0.06, fill=0, stroke=1)
    c.roundRect(x + s * 0.58, y + s * 0.4, s * 0.3, s * 0.18, s * 0.04, fill=0, stroke=1)
    c.circle(x + s * 0.67, y + s * 0.49, s * 0.03, fill=0, stroke=1)
    c.line(x + s * 0.2, y + s * 0.74, x + s * 0.7, y + s * 0.86); c.line(x + s * 0.7, y + s * 0.86, x + s * 0.76, y + s * 0.74)


def icon_wrench(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.saveState(); c.translate(x + s * 0.5, y + s * 0.5); c.rotate(-45)
    c.rect(-s * 0.06, -s * 0.38, s * 0.12, s * 0.52, fill=0, stroke=1)
    c.circle(0, s * 0.26, s * 0.14, fill=0, stroke=1)
    c.setFillColor(CHAR); c.rect(-s * 0.05, s * 0.3, s * 0.1, s * 0.12, fill=1, stroke=0)
    c.restoreState()


def icon_bag(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.rect(x + s * 0.22, y + s * 0.14, s * 0.56, s * 0.52, fill=0, stroke=1)
    p = c.beginPath(); p.moveTo(x + s * 0.36, y + s * 0.66); p.curveTo(x + s * 0.36, y + s * 0.9, x + s * 0.64, y + s * 0.9, x + s * 0.64, y + s * 0.66)
    c.drawPath(p, fill=0, stroke=1)


ICONS.update({"wallet": icon_wallet, "wrench": icon_wrench, "bag": icon_bag})


# ---------------------------------------------------------------- ilustrações
def prazos_fn(c, w, h):
    """Linha do tempo da decadência: 30/90 dias, início e obstação."""
    x0, x1 = 40, w - 30
    y = h / 2 + 4
    def X(v): return x0 + (x1 - x0) * v / 100.0
    c.setStrokeColor(INK); c.setLineWidth(1.0); c.line(x0, y, x1, y)
    for v in (0, 30, 90):
        c.line(X(v), y - 4, X(v), y + 4)
        c.setFillColor(MUTED); c.setFont("UI", 7); c.drawCentredString(X(v), y - 14, "%d dias" % v if v else "dia 0")
    c.setStrokeColor(HX("#2E6A4F")); c.setLineWidth(3); c.line(X(0), y + 10, X(30), y + 10)
    tracked(c, "NÃO DURÁVEL · 30 DIAS", X(15), y + 18, size=6.4, col=HX("#2E6A4F"), space=1.2, anchor="c")
    c.setStrokeColor(OX); c.setLineWidth(3); c.line(X(0), y + 32, X(90), y + 32)
    tracked(c, "DURÁVEL · 90 DIAS", X(45), y + 40, size=6.4, col=OX, space=1.2, anchor="c")
    c.setFillColor(INK); c.setFont("G-I", 7.6)
    c.drawString(x0 - 30, y - 30, "Começa: vício aparente, da entrega do produto ou fim do serviço;  vício oculto, de quando o vício aparece.")
    c.drawString(x0 - 30, y - 42, "Para (obsta): reclamação ao fornecedor até a resposta negativa  ·  inquérito civil até o encerramento.")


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
