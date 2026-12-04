# -*- coding: utf-8 -*-
"""Capa, ícones, caixa de conceito final e ilustrações do guia de Ética Profissional."""
from lib import *
import lib
import art
from art import tracked, para_at, arrow

art.COVER.update({"num": "08", "t1": "Recursos", "t2": "no Processo Penal", "sub": "apelação, RESE, agravo, embargos, revisão criminal e habeas corpus",
                  "area": "DIREITO PROCESSUAL PENAL",
                  "l1": "Guia didático e interativo para a 1ª fase do Exame de Ordem",
                  "l2": "Código de Processo Penal, Lei de Execução Penal, súmulas e teses do STF e do STJ",
                  "src": "Conteúdo revisto pela legislação e jurisprudência vigentes na data do edital do 48º Exame (21/09/2026).",
                  "brand": "RECURSOS NO PROCESSO PENAL"})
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
    """Escadaria das instâncias: o recurso sobe; no alto, a corrente partida do habeas corpus."""
    c.saveState()
    c.setStrokeColor(col); c.setLineWidth(1.0)
    base = by + 4 * s
    c.setStrokeAlpha(0.35); c.setLineWidth(0.45)
    for k in range(17):
        a = math.radians(15 + k * 150 / 16)
        c.line(cx + 125 * s * math.cos(a), base + 70 * s + 125 * s * math.sin(a),
               cx + 185 * s * math.cos(a), base + 70 * s + 185 * s * math.sin(a))
    c.setStrokeAlpha(1); c.setLineWidth(1.0); c.setFillColor(CHAR)
    labels = ["1º GRAU", "TRIBUNAL", "STJ · STF"]
    w0, hstep = 240 * s, 38 * s
    for i in range(3):
        w = w0 - i * 70 * s
        c.setStrokeColor(col); c.setFillColor(CHAR); c.setLineWidth(1.0)
        c.rect(cx - w / 2, base + i * hstep, w, hstep, fill=1, stroke=1)
        tracked(c, labels[i], cx, base + i * hstep + 14 * s, size=6.4 * s, col=col, space=2, anchor="c")
    c.setStrokeColor(col)
    ax = cx + w0 / 2 + 22 * s
    arrow(c, ax, base + 6 * s, ax, base + 3 * hstep - 4 * s, col=col, lw=0.9)
    top = base + 3 * hstep + 30 * s
    c.setLineWidth(1.1)
    for k, dx in enumerate([-46, -16, 16, 46]):
        rx = 13 * s
        c.ellipse(cx + dx * s - rx, top - 7 * s, cx + dx * s + rx, top + 7 * s, fill=0, stroke=1)
    c.setStrokeColor(col); c.setFillColor(CHAR); c.rect(cx - 4 * s, top - 12 * s, 8 * s, 24 * s, fill=1, stroke=0)
    c.line(cx - 6 * s, top + 10 * s, cx - 12 * s, top + 20 * s); c.line(cx + 6 * s, top - 10 * s, cx + 12 * s, top - 20 * s)
    c.setLineWidth(0.4)
    for i, f in enumerate([0.9, 0.7, 0.5, 0.32]):
        c.setStrokeAlpha(0.55 - i * 0.12)
        c.line(cx - 180 * s * f, by - (7 + i * 6) * s, cx + 180 * s * f, by - (7 + i * 6) * s)
    c.setStrokeAlpha(1)
    c.restoreState()
    tracked(c, "DUPLO GRAU", cx - 120 * s, by - 40 * s, size=6.2, col=col, space=2, anchor="c")
    tracked(c, "AMPLA DEFESA", cx, by - 40 * s, size=6.2, col=col, space=2, anchor="c")
    tracked(c, "LIBERDADE", cx + 120 * s, by - 40 * s, size=6.2, col=col, space=2, anchor="c")


def icon_steps(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    for i in range(3):
        c.rect(x + s * (0.1 + i * 0.12), y + s * (0.12 + i * 0.22), s * (0.8 - i * 0.24), s * 0.22, fill=0, stroke=1)
    arrow(c, x + s * 0.86, y + s * 0.3, x + s * 0.86, y + s * 0.9, col=GOLD, lw=1)


def icon_chainbreak(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.roundRect(x + s * 0.06, y + s * 0.38, s * 0.3, s * 0.2, s * 0.1, fill=0, stroke=1)
    c.roundRect(x + s * 0.64, y + s * 0.38, s * 0.3, s * 0.2, s * 0.1, fill=0, stroke=1)
    c.arc(x + s * 0.3, y + s * 0.36, x + s * 0.46, y + s * 0.6, 90, 180)
    c.arc(x + s * 0.54, y + s * 0.36, x + s * 0.7, y + s * 0.6, -90, 180)
    for a, b, cc, d in [(0.48, 0.66, 0.44, 0.8), (0.52, 0.66, 0.56, 0.8), (0.48, 0.3, 0.44, 0.16), (0.52, 0.3, 0.56, 0.16)]:
        c.line(x + s * a, y + s * b, x + s * cc, y + s * d)


ICONS.update({"steps": icon_steps, "chainbreak": icon_chainbreak})


# ---------------------------------------------------------------- ícones novos
def icon_megaphone(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    p = c.beginPath(); p.moveTo(x + s * 0.2, y + s * 0.42); p.lineTo(x + s * 0.72, y + s * 0.18)
    p.lineTo(x + s * 0.72, y + s * 0.82); p.lineTo(x + s * 0.2, y + s * 0.58); p.close(); c.drawPath(p, fill=0, stroke=1)
    c.rect(x + s * 0.08, y + s * 0.42, s * 0.12, s * 0.16, fill=0, stroke=1)
    c.line(x + s * 0.26, y + s * 0.4, x + s * 0.32, y + s * 0.16)
    for k in range(3):
        c.arc(x + s * (0.66 + k * 0.08), y + s * (0.3 - k * 0.06), x + s * (0.9 + k * 0.08), y + s * (0.7 + k * 0.06), -40, 80)


def icon_key(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.circle(x + s * 0.28, y + s * 0.62, s * 0.18, fill=0, stroke=1)
    c.circle(x + s * 0.28, y + s * 0.62, s * 0.06, fill=0, stroke=1)
    c.line(x + s * 0.41, y + s * 0.5, x + s * 0.86, y + s * 0.12)
    c.line(x + s * 0.72, y + s * 0.24, x + s * 0.8, y + s * 0.34)
    c.line(x + s * 0.8, y + s * 0.17, x + s * 0.88, y + s * 0.27)


def icon_idcard(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.roundRect(x + s * 0.06, y + s * 0.2, s * 0.88, s * 0.6, s * 0.05, fill=0, stroke=1)
    c.rect(x + s * 0.14, y + s * 0.32, s * 0.24, s * 0.32, fill=0, stroke=1)
    c.circle(x + s * 0.26, y + s * 0.53, s * 0.06, fill=0, stroke=1)
    for k in range(4):
        c.line(x + s * 0.46, y + s * (0.62 - k * 0.08), x + s * (0.86 - k * 0.06), y + s * (0.62 - k * 0.08))
    tracked(c, "OAB", x + s * 0.5, y + s * 0.07, size=s * 0.08, col=GOLD, space=1.5, anchor="c")


def icon_briefcase(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.roundRect(x + s * 0.08, y + s * 0.14, s * 0.84, s * 0.56, s * 0.05, fill=0, stroke=1)
    c.roundRect(x + s * 0.36, y + s * 0.7, s * 0.28, s * 0.12, s * 0.03, fill=0, stroke=1)
    c.line(x + s * 0.08, y + s * 0.44, x + s * 0.92, y + s * 0.44)
    c.rect(x + s * 0.45, y + s * 0.38, s * 0.1, s * 0.12, fill=0, stroke=1)


def icon_ballot(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.rect(x + s * 0.14, y + s * 0.08, s * 0.72, s * 0.5, fill=0, stroke=1)
    c.line(x + s * 0.34, y + s * 0.58, x + s * 0.66, y + s * 0.58)
    c.rect(x + s * 0.34, y + s * 0.5, s * 0.32, s * 0.04, fill=0, stroke=1)
    c.rect(x + s * 0.38, y + s * 0.56, s * 0.24, s * 0.34, fill=0, stroke=1)
    c.line(x + s * 0.43, y + s * 0.74, x + s * 0.48, y + s * 0.68); c.line(x + s * 0.48, y + s * 0.68, x + s * 0.57, y + s * 0.82)


def icon_gavel2(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.saveState(); c.translate(x + s * 0.45, y + s * 0.6); c.rotate(-40)
    c.rect(-s * 0.22, -s * 0.09, s * 0.44, s * 0.18, fill=0, stroke=1)
    c.rect(-s * 0.04, -s * 0.5, s * 0.08, s * 0.41, fill=0, stroke=1)
    c.restoreState()
    c.rect(x + s * 0.5, y + s * 0.06, s * 0.4, s * 0.08, fill=0, stroke=1)


ICONS.update({"megaphone": icon_megaphone, "key": icon_key, "idcard": icon_idcard, "briefcase": icon_briefcase,
              "ballot": icon_ballot, "gavel2": icon_gavel2})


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
