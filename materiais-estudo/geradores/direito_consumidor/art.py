# -*- coding: utf-8 -*-
"""Ilustrações vetoriais, capa e aberturas de capítulo."""
from lib import *

STATE = {"chap": "", "key": ""}
COVER = {"num": "02", "t1": "Processo", "t2": "Legislativo", "sub": "da iniciativa à cláusula pétrea",
         "l1": "Guia didático e interativo para a 1ª fase do Exame de Ordem",
         "l2": "Arts. 59 a 69 e art. 60 da Constituição Federal",
         "src": "Conteúdo do material RSC Online (atualizado em 16/12/2024), revisto com a jurisprudência do STF até 2025.",
         "brand": "PROCESSO LEGISLATIVO"}


# ---------------------------------------------------------------- ícones (traço dourado)
def congress(c, cx, by, s=1.0, col=GOLD):
    c.saveState()
    c.setStrokeColor(col); c.setLineWidth(1.0)
    c.rect(cx - 175 * s, by, 350 * s, 4 * s, fill=0, stroke=1)                       # plataforma
    for x0 in (cx - 15 * s, cx + 4 * s):                                               # torres
        c.rect(x0, by + 4 * s, 11 * s, 128 * s, fill=0, stroke=1)
        for k in range(1, 16):
            c.setLineWidth(0.25); c.line(x0 + 1.5 * s, by + 4 * s + k * 8 * s, x0 + 9.5 * s, by + 4 * s + k * 8 * s)
        c.setLineWidth(1.0)
    c.rect(cx - 4 * s, by + 62 * s, 8 * s, 9 * s, fill=0, stroke=1)                   # passarela
    c.arc(cx - 122 * s, by + 4 * s - 27 * s, cx - 68 * s, by + 4 * s + 27 * s, 0, 180)  # cúpula do Senado
    c.line(cx - 122 * s, by + 4 * s, cx - 68 * s, by + 4 * s)
    bc = (cx + 98 * s, by + 50 * s)                                                     # cuia da Câmara
    c.arc(bc[0] - 44 * s, bc[1] - 44 * s, bc[0] + 44 * s, bc[1] + 44 * s, 180, 180)
    c.line(bc[0] - 44 * s, bc[1], bc[0] + 44 * s, bc[1])
    c.line(bc[0] - 5 * s, by + 4 * s, bc[0] - 5 * s, bc[1] - 43.7 * s)
    c.line(bc[0] + 5 * s, by + 4 * s, bc[0] + 5 * s, bc[1] - 43.7 * s)
    c.setLineWidth(0.4)                                                                 # espelho d'água
    for i, f in enumerate([0.9, 0.7, 0.5, 0.32]):
        c.setStrokeAlpha(0.55 - i * 0.12)
        c.line(cx - 175 * s * f, by - (7 + i * 6) * s, cx + 175 * s * f, by - (7 + i * 6) * s)
    c.setStrokeAlpha(1)
    c.restoreState()
    tracked(c, "SENADO", cx - 95 * s, by - 40 * s, size=6.2, col=col, space=2, anchor="c")
    tracked(c, "CÂMARA", cx + 98 * s, by - 40 * s, size=6.2, col=col, space=2, anchor="c")


def icon_pyramid(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    p = c.beginPath(); p.moveTo(x, y); p.lineTo(x + s, y); p.lineTo(x + s / 2, y + s * 0.9); p.close()
    c.drawPath(p, fill=0, stroke=1)
    for f in (0.28, 0.55, 0.78):
        hh = s * 0.9 * f; half = (s / 2) * (1 - f)
        c.line(x + s / 2 - half, y + hh, x + s / 2 + half, y + hh)


def icon_doc(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    p = c.beginPath(); p.moveTo(x, y); p.lineTo(x + s * 0.62, y); p.lineTo(x + s * 0.62, y + s * 0.72)
    p.lineTo(x + s * 0.46, y + s * 0.88); p.lineTo(x, y + s * 0.88); p.close(); c.drawPath(p, fill=0, stroke=1)
    c.line(x + s * 0.46, y + s * 0.88, x + s * 0.46, y + s * 0.72); c.line(x + s * 0.46, y + s * 0.72, x + s * 0.62, y + s * 0.72)
    c.setLineWidth(0.6)
    for k in range(5):
        c.line(x + s * 0.08, y + s * (0.6 - k * 0.11), x + s * 0.5, y + s * (0.6 - k * 0.11))
    c.setLineWidth(1)
    c.line(x + s * 0.55, y + s * 0.12, x + s * 0.98, y + s * 0.78)               # pena
    c.line(x + s * 0.62, y + s * 0.1, x + s * 1.0, y + s * 0.7)
    c.line(x + s * 0.55, y + s * 0.12, x + s * 0.62, y + s * 0.1)


def icon_seal(c, x, y, s):
    cx, cy, r = x + s / 2, y + s * 0.55, s * 0.36
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    p = c.beginPath(); p.moveTo(cx - r * 0.5, cy - r * 0.6); p.lineTo(cx - r * 0.8, y); p.lineTo(cx - r * 0.45, y + s * 0.08)
    p.lineTo(cx - r * 0.2, y); p.lineTo(cx, cy - r * 0.7); c.drawPath(p, fill=0, stroke=1)
    p = c.beginPath(); p.moveTo(cx + r * 0.5, cy - r * 0.6); p.lineTo(cx + r * 0.8, y); p.lineTo(cx + r * 0.45, y + s * 0.08)
    p.lineTo(cx + r * 0.2, y); p.lineTo(cx, cy - r * 0.7); c.drawPath(p, fill=0, stroke=1)
    c.setFillColor(CHAR); c.circle(cx, cy, r, fill=1, stroke=1); c.circle(cx, cy, r * 0.78, fill=0, stroke=1)
    c.setFillColor(GOLD); c.setFont("BD-B", s * 0.2); c.drawCentredString(cx, cy - s * 0.07, "LEX")


def icon_hourglass(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.line(x + s * 0.15, y, x + s * 0.85, y); c.line(x + s * 0.15, y + s, x + s * 0.85, y + s)
    p = c.beginPath(); p.moveTo(x + s * 0.22, y + s * 0.95); p.lineTo(x + s * 0.78, y + s * 0.95)
    p.lineTo(x + s * 0.53, y + s * 0.5); p.lineTo(x + s * 0.78, y + s * 0.05); p.lineTo(x + s * 0.22, y + s * 0.05)
    p.lineTo(x + s * 0.47, y + s * 0.5); p.close(); c.drawPath(p, fill=0, stroke=1)
    c.setFillColor(GOLD)
    p = c.beginPath(); p.moveTo(x + s * 0.3, y + s * 0.07); p.lineTo(x + s * 0.7, y + s * 0.07); p.lineTo(x + s * 0.5, y + s * 0.25); p.close()
    c.drawPath(p, fill=1, stroke=0)
    p = c.beginPath(); p.moveTo(x + s * 0.36, y + s * 0.8); p.lineTo(x + s * 0.64, y + s * 0.8); p.lineTo(x + s * 0.5, y + s * 0.62); p.close()
    c.drawPath(p, fill=1, stroke=0)
    c.setLineWidth(0.5); c.line(x + s * 0.5, y + s * 0.5, x + s * 0.5, y + s * 0.25)


def icon_temple(c, x, y, s, labels=None):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.rect(x, y, s, s * 0.05, fill=0, stroke=1); c.rect(x + s * 0.04, y + s * 0.05, s * 0.92, s * 0.05, fill=0, stroke=1)
    c.rect(x + s * 0.02, y + s * 0.68, s * 0.96, s * 0.07, fill=0, stroke=1)
    p = c.beginPath(); p.moveTo(x, y + s * 0.75); p.lineTo(x + s, y + s * 0.75); p.lineTo(x + s / 2, y + s * 0.95); p.close()
    c.drawPath(p, fill=0, stroke=1)
    for i in range(4):
        cx = x + s * (0.17 + i * 0.22)
        c.rect(cx - s * 0.05, y + s * 0.1, s * 0.1, s * 0.58, fill=0, stroke=1)


def icon_scales(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    cx = x + s / 2
    c.line(cx, y + s * 0.05, cx, y + s * 0.9); c.line(cx - s * 0.2, y + s * 0.05, cx + s * 0.2, y + s * 0.05)
    c.line(x + s * 0.08, y + s * 0.78, x + s * 0.92, y + s * 0.78)
    c.circle(cx, y + s * 0.9, s * 0.03, fill=0, stroke=1)
    for px in (x + s * 0.14, x + s * 0.86):
        c.line(px, y + s * 0.78, px - s * 0.12, y + s * 0.42); c.line(px, y + s * 0.78, px + s * 0.12, y + s * 0.42)
        c.arc(px - s * 0.14, y + s * 0.3, px + s * 0.14, y + s * 0.54, 180, 180)
        c.line(px - s * 0.14, y + s * 0.42, px + s * 0.14, y + s * 0.42)


ICONS = {"pyramid": icon_pyramid, "doc": icon_doc, "seal": icon_seal, "hourglass": icon_hourglass,
         "temple": icon_temple, "scales": icon_scales}


# ---------------------------------------------------------------- capa
def cover(c, doc):
    c.saveState()
    c.setFillColor(CHAR); c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setStrokeColor(GOLD); c.setLineWidth(0.6); c.rect(1.1 * cm, 1.1 * cm, W - 2.2 * cm, H - 2.2 * cm)
    c.setLineWidth(0.25); c.rect(1.25 * cm, 1.25 * cm, W - 2.5 * cm, H - 2.5 * cm)
    tracked(c, "DOSSIÊ DE ESTUDO  ·  Nº " + COVER["num"], W / 2, H - 2.6 * cm, size=7.2, col=GOLD, space=2.6, anchor="c")
    tracked(c, "DIREITO CONSTITUCIONAL", W / 2, H - 3.15 * cm, size=7.2, col=SOFT, space=2.6, anchor="c")
    congress(c, W / 2, H - 13.4 * cm, s=0.95)
    c.setFillColor(PAPER); c.setFont("BD", 58)
    c.drawCentredString(W / 2, H - 17.2 * cm, COVER["t1"])
    c.drawCentredString(W / 2, H - 19.4 * cm, COVER["t2"])
    c.setFillColor(GOLD_L); c.setFont("BD-I", 16)
    c.drawCentredString(W / 2, H - 20.6 * cm, COVER["sub"])
    c.setStrokeColor(GOLD); c.setLineWidth(0.8); c.line(W / 2 - 1.4 * cm, H - 21.3 * cm, W / 2 + 1.4 * cm, H - 21.3 * cm)
    c.setFillColor(SOFT); c.setFont("UI-L", 10.5)
    c.drawCentredString(W / 2, H - 22.2 * cm, COVER["l1"])
    c.drawCentredString(W / 2, H - 22.8 * cm, COVER["l2"])
    tracked(c, "EXAME DE ORDEM  ·  FGV  ·  10 DE JANEIRO DE 2027", W / 2, 3.0 * cm, size=7.4, col=GOLD, space=2.2, anchor="c")
    c.setFillColor(HX("#7F838B")); c.setFont("G-I", 8)
    c.drawCentredString(W / 2, 2.2 * cm, COVER["src"])
    c.restoreState()


def opener_page(c, doc):
    c.saveState()
    c.setFillColor(CHAR); c.rect(0, 0, W, H, fill=1, stroke=0)
    c.restoreState()


# ---------------------------------------------------------------- abertura de capítulo
class Opener(Flowable):
    def __init__(self, roman, label, title, intro, sections, icon, short, key):
        super().__init__()
        self.roman, self.label, self.title, self.intro = roman, label, title, intro
        self.sections, self.icon, self.short, self.key = sections, icon, short, key
        self.toc_level, self.plain = 0, "%s  ·  %s" % (label, title.replace("-<br/>", "").replace("<br/>", " "))

    def wrap(self, aw, ah):
        return aw, ah - 1

    def draw(self):
        c = self.canv
        c.bookmarkPage(self.key)
        STATE["chap"] = self.short
        c.setFillColor(FAINT); c.setFont("BD", 260)
        c.drawRightString(W - 1.6 * cm, 2.4 * cm, self.roman)
        tracked(c, self.label.upper(), LM, H - 4.6 * cm, size=7.6, col=GOLD, space=2.6)
        st = ParagraphStyle("ot", fontName="BD", fontSize=38, leading=42, textColor=PAPER)
        th = para_at(c, self.title, LM, H - 5.1 * cm, CW * 0.74, st)
        y = H - 5.1 * cm - th - 16
        c.setFillColor(GOLD); c.rect(LM, y, 2.4 * cm, 1.4, fill=1, stroke=0)
        y -= 20
        st = ParagraphStyle("oi", fontName="G-I", fontSize=11.2, leading=17.4, textColor=SOFT)
        ih = 0
        for par in self.intro:
            ph = para_at(c, par, LM, y - ih, 13.6 * cm, st)
            ih += ph + 8
        y -= ih + 18
        tracked(c, "NESTE CAPÍTULO", LM, y, size=7, col=GOLD, space=2.4)
        y -= 20
        for i, (t, k) in enumerate(self.sections, 1):
            c.setFillColor(GOLD); c.setFont("BD-B", 11); c.drawString(LM, y, "%02d" % i)
            c.setFillColor(PAPER); c.setFont("G", 10.4); c.drawString(LM + 26, y, t)
            tw = c.stringWidth(t, "G", 10.4)
            c.setStrokeColor(FAINT); c.setLineWidth(0.4)
            c.line(LM + 26, y - 5, LM + 26 + tw, y - 5)
            c.linkRect("", k, (LM - 2, y - 6, LM + 30 + tw, y + 12), relative=1, thickness=0)
            y -= 19
        ICONS[self.icon](c, W - RM - 2.4 * cm, H - 7.0 * cm, 2.4 * cm)
        tracked(c, COVER["brand"] + "  ·  GUIA OAB 2027", LM, 2.0 * cm, size=6.4, col=HX("#5E626A"), space=2)


# ---------------------------------------------------------------- página comum
def page(c, doc):
    c.saveState()
    c.setFillColor(PAPER); c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setStrokeColor(RULE); c.setLineWidth(0.5)
    c.line(LM, H - 1.45 * cm, W - RM, H - 1.45 * cm)
    tracked(c, (STATE["chap"] or COVER["brand"]).upper(), LM, H - 1.2 * cm, size=6.6, col=MUTED, space=1.8)
    label = "SUMÁRIO ↑"
    w = tracked(c, label, W - RM, H - 1.2 * cm, font="UI-SB", size=6.6, col=OX, space=1.8, anchor="r")
    c.linkRect("", "sumario", (W - RM - w - 3, H - 1.35 * cm, W - RM + 3, H - 0.9 * cm), relative=0, thickness=0)
    c.setFillColor(INK); c.setFont("BD", 10.5)
    c.drawCentredString(W / 2, 1.05 * cm, str(doc.page))
    c.setStrokeColor(GOLD); c.setLineWidth(0.5)
    c.line(W / 2 - 1.1 * cm, 1.15 * cm, W / 2 - 0.45 * cm, 1.15 * cm)
    c.line(W / 2 + 0.45 * cm, 1.15 * cm, W / 2 + 1.1 * cm, 1.15 * cm)
    c.restoreState()


# ---------------------------------------------------------------- ilustrações
def pyramid_fn(c, w, h):
    layers = [("Constituição e emendas", "e tratados de DH com rito de emenda", OX),
              ("Tratados de direitos humanos", "sem o rito de emenda: status supralegal", GOLD_D),
              ("Atos normativos primários: todos no mesmo nível", "LC · LO · lei delegada · MP · decreto legislativo · resolução · tratados comuns", CHAR2),
              ("Atos infralegais", "decretos regulamentares, portarias, instruções normativas", HX("#8B8F97"))]
    top_w, bot_w = w * 0.36, w * 0.94
    n = len(layers)
    lh = (h - 6) / n
    for i, (t, s, col) in enumerate(layers):
        y1 = h - i * lh; y0 = y1 - lh + 3
        f1 = i / n; f0 = (i + 1) / n
        w1 = top_w + (bot_w - top_w) * f1; w0 = top_w + (bot_w - top_w) * f0
        p = c.beginPath()
        p.moveTo(w / 2 - w0 / 2, y0); p.lineTo(w / 2 + w0 / 2, y0); p.lineTo(w / 2 + w1 / 2, y1); p.lineTo(w / 2 - w1 / 2, y1); p.close()
        c.setFillColor(col); c.drawPath(p, fill=1, stroke=0)
        c.setFillColor(PAPER); c.setFont("UI-SB", 8.6); c.drawCentredString(w / 2, y0 + lh * 0.55, t)
        c.setFillColor(HX("#E9E3D6")); c.setFont("G-I", 7.6); c.drawCentredString(w / 2, y0 + lh * 0.22, s)


def popular_fn(c, w, h):
    items = [("1%", "do eleitorado nacional"), ("5", "estados, no mínimo"), ("0,3%", "dos eleitores de cada um")]
    bw = (w - 60) / 3
    for i, (big, small) in enumerate(items):
        x = i * (bw + 30)
        c.setFillColor(CHAR); c.roundRect(x, 8, bw, h - 16, 5, fill=1, stroke=0)
        c.setFillColor(GOLD_L); c.setFont("BD", 34); c.drawCentredString(x + bw / 2, h * 0.46, big)
        tracked(c, small.upper(), x + bw / 2, 22, size=6.2, col=SOFT, space=1.1, anchor="c")
        if i < 2:
            c.setFillColor(GOLD); c.setFont("BD", 22); c.drawCentredString(x + bw + 15, h / 2 - 7, "+")


def bicameral_fn(c, w, h):
    bw, bh = w * 0.30, 62
    y = h - bh - 6
    for x, t, s in [(0, "CASA INICIADORA", "Câmara, se o projeto vier de fora do Congresso"),
                    (w - bw, "CASA REVISORA", "a outra Casa")]:
        c.setFillColor(CHAR); c.roundRect(x, y, bw, bh, 5, fill=1, stroke=0)
        tracked(c, t, x + bw / 2, y + bh - 20, size=7.4, col=GOLD_L, space=1.6, anchor="c")
        st = ParagraphStyle("b", fontName="G-I", fontSize=7.8, leading=10, textColor=SOFT, alignment=TA_CENTER)
        para_at(c, s, x + 8, y + bh - 28, bw - 16, st)
    arrow(c, bw + 8, y + bh - 16, w - bw - 8, y + bh - 16)
    c.setFillColor(INK); c.setFont("UI-SB", 7.6); c.drawCentredString(w / 2, y + bh - 10, "aprova e envia")
    arrow(c, w - bw - 8, y + 14, bw + 8, y + 14, col=OX)
    c.setFillColor(OX); c.setFont("UI-SB", 7.6); c.drawCentredString(w / 2, y + 20, "mudou o conteúdo? volta")
    c.setFillColor(MUTED); c.setFont("G-I", 7.4); c.drawCentredString(w / 2, y + 3, "a iniciadora vota só as emendas e dá a palavra final")
    px = w / 2 - w * 0.17
    c.setStrokeColor(GOLD); c.setLineWidth(0.8); c.setFillColor(CARD)
    c.roundRect(px, 4, w * 0.34, 40, 5, fill=1, stroke=1)
    tracked(c, "PRESIDENTE", w / 2, 27, size=7.4, col=INK, space=1.6, anchor="c")
    c.setFillColor(MUTED); c.setFont("G-I", 7.6); c.drawCentredString(w / 2, 13, "sanção ou veto em 15 dias úteis")
    arrow(c, bw / 2, y - 2, px - 4, 26)


def hemi_fn(c, w, h):
    cx1, cy = w * 0.36, 62
    hemicycle(c, cx1, cy, 52, 150, 513, [(257, GOLD_D), (51, GOLD_L)], rows=12)
    tracked(c, "CÂMARA · 513", cx1, cy - 18, size=7, col=INK, space=1.6, anchor="c")
    c.setFillColor(INK); c.setFont("BD", 22); c.drawCentredString(cx1, cy + 12, "513")
    cx2 = w * 0.83
    hemicycle(c, cx2, cy, 30, 72, 81, [(41, GOLD_D), (8, GOLD_L)], rows=5, dot=3.0)
    tracked(c, "SENADO · 81", cx2, cy - 18, size=7, col=INK, space=1.6, anchor="c")
    c.setFillColor(INK); c.setFont("BD", 18); c.drawCentredString(cx2, cy + 8, "81")
    for i, (col, t) in enumerate([(GOLD_D, "Maioria absoluta: 257 deputados · 41 senadores (LC, derrubada de veto)"),
                                  (GOLD_L, "Até 3/5: 308 deputados · 49 senadores (PEC, dois turnos)")]):
        yy = 22 - i * 13
        tw = c.stringWidth(t, "G", 7.6)
        lx = (w - tw) / 2
        c.setFillColor(col); c.circle(lx - 9, yy + 3, 4, fill=1, stroke=0)
        c.setFillColor(INK); c.setFont("G", 7.6); c.drawString(lx, yy, t)


def timeline(c, w, h, marks, segs=None, y=None):
    """marks=[(pos 0..1, rotulo, sub, cor)]"""
    y = y if y is not None else h / 2 + 6
    x0, x1 = 24, w - 24
    c.setStrokeColor(RULE); c.setLineWidth(3); c.line(x0, y, x1, y)
    if segs:
        for a, b, col, lab in segs:
            c.setStrokeColor(col); c.setLineWidth(3); c.line(x0 + a * (x1 - x0), y, x0 + b * (x1 - x0), y)
            tracked(c, lab.upper(), x0 + (a + b) / 2 * (x1 - x0), y - 14, size=6.4, col=col, space=1.2, anchor="c")
    for i, (p, t, s, col) in enumerate(marks):
        x = x0 + p * (x1 - x0)
        c.setFillColor(col); c.circle(x, y, 5.5, fill=1, stroke=0)
        c.setFillColor(PAPER); c.circle(x, y, 2, fill=1, stroke=0)
        up = i % 2 == 0
        ww = 104
        xx = min(max(x - ww / 2, 0), w - ww)
        st = ParagraphStyle("tl", fontName="UI-SB", fontSize=7.8, leading=9.6, textColor=col, alignment=TA_CENTER)
        st2 = ParagraphStyle("tl2", fontName="G-I", fontSize=7.3, leading=9, textColor=MUTED, alignment=TA_CENTER)
        if up:
            p2 = Paragraph(fix(s), st2); _, h2 = p2.wrap(ww, 200)
            p1 = Paragraph(fix(t), st); _, h1 = p1.wrap(ww, 200)
            p2.drawOn(c, xx, y + 12); p1.drawOn(c, xx, y + 14 + h2)
        else:
            hh = para_at(c, t, xx, y - 24, ww, st)
            para_at(c, s, xx, y - 26 - hh, ww, st2)


def mp_fn(c, w, h):
    timeline(c, w, h, [
        (0.0, "Dia 0: publicação", "a MP já vale como lei", CHAR2),
        (45 / 120, "Dia 45: tranca a pauta", "regime de urgência na Casa onde estiver", OX),
        (0.5, "Dia 60: prorroga", "automaticamente, uma única vez", GOLD_D),
        (1.0, "Dia 120: perde a eficácia", "desde a edição (ex tunc), se não convertida", OX),
    ], segs=[(0, 0.5, GOLD_D, "60 dias"), (0.5, 1, GOLD_L, "+ 60 dias")], y=h / 2 + 2)


def veto_fn(c, w, h):
    timeline(c, w, h, [
        (0.0, "Recebe o projeto", "o autógrafo chega ao Presidente", CHAR2),
        (0.28, "15 dias úteis", "sanciona, veta ou silencia (sanção tácita)", GOLD_D),
        (0.5, "48 horas", "motivos do veto ao Presidente do Senado", GOLD_D),
        (0.74, "30 dias", "sessão conjunta; depois tranca a pauta dela", OX),
        (1.0, "Derrubada", "257 deputados + 41 senadores, voto aberto", OX),
    ], y=h / 2 + 4)


def urg_fn(c, w, h):
    segs = [("CÂMARA", 45, CHAR2), ("SENADO", 45, GOLD_D), ("CÂMARA (EMENDAS)", 10, OX)]
    x = 0; y = h - 46; tot = 100
    for t, d, col in segs:
        bw = (w - 4) * d / tot
        c.setFillColor(col); c.rect(x, y, bw - 2, 30, fill=1, stroke=0)
        c.setFillColor(PAPER); c.setFont("BD", 15 if d > 20 else 11)
        c.drawCentredString(x + bw / 2, y + 10, "%d dias" % d if d > 20 else "%d" % d)
        tracked(c, t, x + bw / 2, y - 13, size=6.4, col=col, space=1.2, anchor="c")
        x += bw
    c.setFillColor(INK); c.setFont("G-I", 8.2)
    c.drawCentredString(w / 2, 8, "Total máximo: 100 dias. Estourou o prazo, tranca a pauta da própria Casa. Não corre no recesso nem vale para Códigos.")


def flow_fn(items):
    def fn(c, w, h):
        n = len(items)
        gap = 26
        bw = (w - gap * (n - 1)) / n
        for i, (t, s, dark) in enumerate(items):
            x = i * (bw + gap)
            if dark:
                c.setFillColor(CHAR); c.roundRect(x, 4, bw, h - 8, 5, fill=1, stroke=0)
                tc, sc = GOLD_L, SOFT
            else:
                c.setFillColor(CARD); c.setStrokeColor(GOLD); c.setLineWidth(0.8)
                c.roundRect(x, 4, bw, h - 8, 5, fill=1, stroke=1)
                tc, sc = OX, MUTED
            tracked(c, t.upper(), x + bw / 2, h - 24, size=7.2, col=tc, space=1.4, anchor="c")
            st = ParagraphStyle("fl", fontName="G-I", fontSize=8, leading=10.4, textColor=sc, alignment=TA_CENTER)
            para_at(c, s, x + 8, h - 32, bw - 16, st)
            if i < n - 1:
                arrow(c, x + bw + 4, h / 2, x + bw + gap - 4, h / 2)
    return fn


def temple_fn(c, w, h):
    s = 250
    x = (w - s) / 2
    y = 48
    c.setStrokeColor(GOLD); c.setLineWidth(1.1)
    c.setFillColor(CHAR)
    p = c.beginPath(); p.moveTo(x - 10, y + 175); p.lineTo(x + s + 10, y + 175); p.lineTo(x + s / 2, y + 222); p.close()
    c.drawPath(p, fill=1, stroke=1)
    c.setFillColor(GOLD_L); c.setFont("UI-SB", 7.4); c.drawCentredString(x + s / 2, y + 186, "ART. 60, § 4º")
    c.setFillColor(CHAR); c.rect(x - 6, y + 160, s + 12, 15, fill=1, stroke=1)
    tracked(c, "NÃO SERÁ OBJETO DE DELIBERAÇÃO A PROPOSTA TENDENTE A ABOLIR", x + s / 2, y + 164.5, size=5.2, col=SOFT, space=0.8, anchor="c")
    labels = [("FO", "Forma federativa"), ("VO", "Voto direto, secreto, universal, periódico"),
              ("SE", "Separação dos Poderes"), ("DI", "Direitos e garantias individuais")]
    for i, (k, t) in enumerate(labels):
        cx = x + s * (0.125 + i * 0.25)
        c.setFillColor(CARD); c.rect(cx - 17, y + 22, 34, 138, fill=1, stroke=1)
        c.setLineWidth(0.3)
        for f in (-9, 0, 9):
            c.line(cx + f, y + 28, cx + f, y + 154)
        c.setLineWidth(1.1)
        c.setFillColor(CARD); c.rect(cx - 21, y + 154, 42, 6, fill=1, stroke=1); c.rect(cx - 21, y + 22, 42, 6, fill=1, stroke=1)
        c.setFillColor(OX); c.setFont("BD-B", 15); c.drawCentredString(cx, y + 86, k)
        st = ParagraphStyle("tp", fontName="UI-SB", fontSize=6.2, leading=7.6, textColor=INK, alignment=TA_CENTER)
        para_at(c, t.upper(), cx - 29, y - 1, 58, st)
    c.setFillColor(CHAR); c.rect(x - 14, y + 14, s + 28, 8, fill=1, stroke=1); c.rect(x - 22, y + 6, s + 44, 8, fill=1, stroke=1)
