# -*- coding: utf-8 -*-
"""Base visual do guia Processo Legislativo (estilo dossiê escuro e dourado)."""
import math
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.platypus import (Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether,
                                CondPageBreak, Flowable, NextPageTemplate)

import os
FD = os.environ.get("GUIAS_FONT_DIR", "C:/Windows/Fonts/").rstrip("/\\") + "/"
for n, f in [("G", "georgia.ttf"), ("G-B", "georgiab.ttf"), ("G-I", "georgiai.ttf"), ("G-BI", "georgiaz.ttf"),
             ("BD", "BOD_R.TTF"), ("BD-B", "BOD_B.TTF"), ("BD-I", "BOD_I.TTF"),
             ("UI", "segoeui.ttf"), ("UI-B", "segoeuib.ttf"), ("UI-SB", "seguisb.ttf"), ("UI-L", "segoeuil.ttf"),
             ("UI-I", "segoeuii.ttf"), ("SYM", "seguisym.ttf")]:
    pdfmetrics.registerFont(TTFont(n, FD + f))
addMapping("G", 0, 0, "G"); addMapping("G", 1, 0, "G-B"); addMapping("G", 0, 1, "G-I"); addMapping("G", 1, 1, "G-BI")
addMapping("BD", 0, 0, "BD"); addMapping("BD", 1, 0, "BD-B"); addMapping("BD", 0, 1, "BD-I"); addMapping("BD", 1, 1, "BD-B")
addMapping("UI", 0, 0, "UI"); addMapping("UI", 1, 0, "UI-B"); addMapping("UI", 0, 1, "UI-I"); addMapping("UI", 1, 1, "UI-B")

HX = colors.HexColor
PAPER = HX("#F6F3EC"); CARD = HX("#FCFAF5")
INK = HX("#1D1E22"); MUTED = HX("#6B6F78")
GOLD = HX("#A9874F"); GOLD_L = HX("#D9C59C"); GOLD_D = HX("#7E6337")
OX = HX("#7A1E2A"); CHAR = HX("#15171B"); CHAR2 = HX("#24272E"); RULE = HX("#D8D0BF")
FAINT = HX("#2A2D34"); SOFT = HX("#C9C3B6")

W, H = A4
LM = RM = 2.2 * cm
CW = W - LM - RM

KIND = {
    "key": ("#A9874F", "#F0E9DA", "IDEIA-CHAVE"),
    "ex": ("#3D5A73", "#E6ECF0", "EXEMPLO PRÁTICO"),
    "fgv": ("#7A1E2A", "#F2E5E4", "COMO A FGV COBRA"),
    "corr": ("#A3362B", "#F5E2DC", "CORREÇÃO DO MATERIAL"),
    "upd": ("#2E6A4F", "#E2EEE6", "ATUALIZAÇÃO 2026"),
    "mem": ("#4A4E69", "#E8E7EE", "PARA FIXAR"),
    "low": ("#6B6F78", "#ECEAE4", "BAIXA INCIDÊNCIA NA OAB"),
    "ana": ("#8A6A2F", "#F6EFDF", "PARA ENTENDER · QUEM É QUEM"),
    "caso": ("#24272E", "#ECE9E2", "CASO PRÁTICO"),
    "stf": ("#2F4858", "#E4EAEE", "O STF JÁ DECIDIU"),
    "cor": ("#5E4B7A", "#ECE8F2", "CORRENTES DE ENTENDIMENTO"),
    "pal": ("#1F6F78", "#E2EFEF", "EM PALAVRAS SIMPLES"),
}

ss = {}
ss["body"] = ParagraphStyle("body", fontName="G", fontSize=9.7, leading=14.9, textColor=INK, spaceAfter=6)
ss["lead"] = ParagraphStyle("lead", parent=ss["body"], fontName="G-I", fontSize=11, leading=16.5, textColor=HX("#3A3C42"), spaceAfter=10)
ss["bullet"] = ParagraphStyle("bullet", parent=ss["body"], leftIndent=15, bulletIndent=3, spaceAfter=3,
                              bulletFontName="UI", bulletColor=GOLD, bulletFontSize=9)
ss["bullet2"] = ParagraphStyle("bullet2", parent=ss["bullet"], leftIndent=30, bulletIndent=18)
ss["h1"] = ParagraphStyle("h1", fontName="BD", fontSize=25, leading=29, textColor=INK, spaceBefore=2, spaceAfter=4)
ss["kicker"] = ParagraphStyle("kicker", fontName="UI-SB", fontSize=7.6, leading=10, textColor=GOLD_D, spaceAfter=2)
ss["h2"] = ParagraphStyle("h2", fontName="BD", fontSize=16.5, leading=20, textColor=INK, spaceBefore=13, spaceAfter=5)
ss["h3"] = ParagraphStyle("h3", fontName="UI-SB", fontSize=8.4, leading=11, textColor=OX, spaceBefore=8, spaceAfter=3)
ss["cell"] = ParagraphStyle("cell", fontName="G", fontSize=8.7, leading=12.2, textColor=INK)
ss["cellh"] = ParagraphStyle("cellh", fontName="UI-SB", fontSize=8, leading=11, textColor=PAPER)
ss["ctitle"] = ParagraphStyle("ctitle", fontName="UI-SB", fontSize=7.4, leading=10, spaceAfter=3)
ss["cbody"] = ParagraphStyle("cbody", parent=ss["body"], fontSize=9.3, leading=14, spaceAfter=3)
ss["cbullet"] = ParagraphStyle("cbullet", parent=ss["cbody"], leftIndent=12, bulletIndent=2,
                               bulletFontName="UI", bulletColor=GOLD)
ss["small"] = ParagraphStyle("small", parent=ss["body"], fontName="G-I", fontSize=8.4, leading=12, textColor=MUTED)
ss["cap"] = ParagraphStyle("cap", fontName="G-I", fontSize=8.3, leading=11.5, textColor=MUTED, alignment=TA_CENTER)
ss["illt"] = ParagraphStyle("illt", fontName="BD-I", fontSize=13.5, leading=16, textColor=INK, alignment=TA_CENTER, spaceAfter=2)
ss["illk"] = ParagraphStyle("illk", fontName="UI-SB", fontSize=7, leading=9, textColor=GOLD_D, alignment=TA_CENTER)

story = []
LINKC = "#7A1E2A"
INC = {"alta": ("#7A1E2A", "INCIDÊNCIA ALTA"), "altissima": ("#7A1E2A", "INCIDÊNCIA ALTÍSSIMA"),
       "media": ("#A9874F", "INCIDÊNCIA MÉDIA"), "baixa": ("#8A8E96", "INCIDÊNCIA BAIXA")}


def fix(t):
    for ch in "→↑↔":
        t = t.replace(ch, '<font name="UI">%s</font>' % ch)
    return t


def sp(t):
    return t


class Label(Flowable):
    """Rotulo de uma linha com letras espacadas."""
    def __init__(self, text, size=7.4, color=None, align="l", space=1.6, before=0, after=2, font="UI-SB"):
        super().__init__()
        self.text, self.size, self.color, self.align = text, size, color, align
        self.space, self.before, self.after, self.font = space, before, after, font

    def wrap(self, aw, ah):
        self.aw = aw
        return aw, self.size + 3 + self.before + self.after

    def draw(self):
        x = {"l": 0, "c": self.aw / 2, "r": self.aw}[self.align]
        tracked(self.canv, self.text, x, self.after + 2, font=self.font, size=self.size,
                col=self.color or GOLD, space=self.space, anchor=self.align)


def P(t, st="body"):
    story.append(Paragraph(fix(t), ss[st]))


def B(t, lvl=1):
    story.append(Paragraph(fix(t), ss["bullet" if lvl == 1 else "bullet2"], bulletText="•" if lvl == 1 else "–"))


def N(items):
    for i, t in enumerate(items, 1):
        story.append(Paragraph(fix(t), ss["bullet"], bulletText="%d." % i))


class Heading(Paragraph):
    pass


def H1(t, key, kicker=None, new_page=None):
    if new_page is None:
        new_page = bool(story) and isinstance(story[-1], NextPageTemplate)
    if new_page:
        story.append(PageBreak())
    else:
        story.append(CondPageBreak(9 * cm))
        story.append(Spacer(1, 16))
    fl = []
    if kicker:
        fl.append(Label(kicker.upper(), 7.4, GOLD_D, after=4))
    h = Heading('<a name="%s"/>%s' % (key, t), ss["h1"])
    h.toc_level, h.key, h.plain = 1, key, t
    fl.append(h)
    fl.append(Table([[""]], colWidths=[2.4 * cm], rowHeights=[1.6], hAlign="LEFT",
                    style=[("BACKGROUND", (0, 0), (-1, -1), GOLD)]))
    fl.append(Spacer(1, 10))
    story.append(KeepTogether(fl))


def H2(t, key, inc=None):
    story.append(CondPageBreak(3.6 * cm))
    tag = ""
    if inc:
        col, lab = INC[inc]
        tag = '  <font name="UI-SB" size="6.8" color="%s">%s</font>' % (col, sp(lab))
    h = Heading('<a name="%s"/>%s%s' % (key, fix(t), tag), ss["h2"])
    h.toc_level, h.key, h.plain = 2, key, t
    story.append(h)


def H3(t):
    story.append(CondPageBreak(2.4 * cm))
    story.append(Label(t.upper(), 7.8, OX, before=9, after=5))


def callout(kind, items, title=None):
    edge, bg, label = KIND[kind]
    st = ParagraphStyle("ct" + kind, parent=ss["ctitle"], textColor=HX(edge))
    flows = [Label(title or label, 7.0, HX(edge), space=1.4, after=4)]
    for it in items:
        if it.startswith("- "):
            flows.append(Paragraph(fix(it[2:]), ss["cbullet"], bulletText="•"))
        else:
            flows.append(Paragraph(fix(it), ss["cbody"]))
    head = [flows[0], flows[1]] if len(flows) > 1 else flows
    rows = [[head]] + [[f] for f in flows[2:]]
    t = Table(rows, colWidths=[CW], splitByRow=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), HX(bg)),
        ("LINEBEFORE", (0, 0), (0, -1), 2.2, HX(edge)),
        ("LEFTPADDING", (0, 0), (-1, -1), 13), ("RIGHTPADDING", (0, 0), (-1, -1), 11),
        ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, 0), 8), ("BOTTOMPADDING", (0, -1), (-1, -1), 8),
    ]))
    story.append(Spacer(1, 3))
    story.append(t)
    story.append(Spacer(1, 8))


def table(rows, widths, first_col_bold=False):
    data = []
    for i, r in enumerate(rows):
        row = []
        for j, c in enumerate(r):
            if i == 0:
                row.append(Label(c.upper(), 7.0, PAPER, space=1.3, after=0) if len(c) < 30 else Paragraph(c.upper(), ss["cellh"]))
            else:
                txt = "<b>%s</b>" % c if (first_col_bold and j == 0) else c
                row.append(Paragraph(fix(txt), ss["cell"]))
        data.append(row)
    t = Table(data, colWidths=[w * CW for w in widths], repeatRows=1)
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), CHAR),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("BACKGROUND", (0, 1), (-1, -1), CARD),
    ]
    t.setStyle(TableStyle(style))
    story.append(Spacer(1, 4))
    story.append(t)
    story.append(Spacer(1, 10))


def link(target, text):
    return '<a href="#%s" color="%s"><u>%s</u></a>' % (target, LINKC, text)


# ---------------------------------------------------------------- desenhos
class Draw(Flowable):
    def __init__(self, h, fn, w=None):
        super().__init__()
        self.h, self.fn, self.w = h, fn, w or CW

    def wrap(self, aw, ah):
        return self.w, self.h

    def draw(self):
        self.fn(self.canv, self.w, self.h)


def ill(title, h, fn, caption=None, kicker="Fixe na memória"):
    fl = [Spacer(1, 6), Label(kicker.upper(), 6.8, GOLD_D, align="c", space=2, after=3), Paragraph(title, ss["illt"]), Spacer(1, 4),
          Draw(h, fn)]
    if caption:
        fl += [Spacer(1, 4), Paragraph(fix(caption), ss["cap"])]
    fl.append(Spacer(1, 12))
    box = Table([[fl]], colWidths=[CW])
    box.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), CARD),
                             ("BOX", (0, 0), (-1, -1), 0.5, RULE),
                             ("LINEABOVE", (0, 0), (-1, 0), 1.6, GOLD),
                             ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                             ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]))
    story.append(Spacer(1, 4))
    story.append(KeepTogether([box]))
    story.append(Spacer(1, 10))


def para_at(c, txt, x, y_top, w, st):
    p = Paragraph(fix(txt), st)
    _, ph = p.wrap(w, 1000)
    p.drawOn(c, x, y_top - ph)
    return ph


def arrow(c, x1, y1, x2, y2, col=GOLD, lw=1.0, head=5):
    c.setStrokeColor(col); c.setFillColor(col); c.setLineWidth(lw)
    c.line(x1, y1, x2, y2)
    a = math.atan2(y2 - y1, x2 - x1)
    p = c.beginPath()
    p.moveTo(x2, y2)
    p.lineTo(x2 - head * math.cos(a - 0.42), y2 - head * math.sin(a - 0.42))
    p.lineTo(x2 - head * math.cos(a + 0.42), y2 - head * math.sin(a + 0.42))
    p.close()
    c.drawPath(p, fill=1, stroke=0)


def tracked(c, txt, x, y, font="UI-SB", size=7, col=GOLD, space=1.6, anchor="l"):
    c.setFont(font, size); c.setFillColor(col)
    w = c.stringWidth(txt, font, size) + space * (len(txt) - 1)
    if anchor == "c":
        x -= w / 2
    elif anchor == "r":
        x -= w
    t = c.beginText(x, y); t.setFont(font, size); t.setCharSpace(space); t.textOut(txt); t.setCharSpace(0)
    c.drawText(t)
    return w


def steps(items, phases=None):
    """Pontos numerados numa linha, com texto abaixo. items=[(titulo, sub)]"""
    def fn(c, w, h):
        n = len(items)
        m = 34
        xs = [m + i * (w - 2 * m) / (n - 1) for i in range(n)]
        y = h - (40 if phases else 22)
        if phases:
            for (a, b, lab) in phases:
                x1, x2 = xs[a] - 22, xs[b] + 22
                c.setStrokeColor(GOLD_L); c.setLineWidth(0.8)
                c.line(x1, h - 14, x2, h - 14); c.line(x1, h - 14, x1, h - 19); c.line(x2, h - 14, x2, h - 19)
                tracked(c, lab.upper(), (x1 + x2) / 2, h - 9, size=6.4, col=GOLD_D, space=1.2, anchor="c")
        c.setStrokeColor(GOLD); c.setLineWidth(0.9)
        c.line(xs[0], y, xs[-1], y)
        colw = (w - 2 * m) / (n - 1) - 6
        for i, (t, s) in enumerate(items):
            c.setFillColor(CHAR); c.circle(xs[i], y, 13, fill=1, stroke=0)
            c.setStrokeColor(GOLD); c.setLineWidth(0.8); c.circle(xs[i], y, 13, fill=0, stroke=1)
            c.setFillColor(GOLD_L); c.setFont("BD-B", 12); c.drawCentredString(xs[i], y - 4, str(i + 1))
            st = ParagraphStyle("st", fontName="UI-SB", fontSize=8.2, leading=10, textColor=INK, alignment=TA_CENTER)
            st2 = ParagraphStyle("st2", fontName="G-I", fontSize=7.6, leading=9.6, textColor=MUTED, alignment=TA_CENTER)
            ww = min(colw, 92)
            hh = para_at(c, t, xs[i] - ww / 2, y - 20, ww, st)
            para_at(c, s, xs[i] - ww / 2, y - 22 - hh, ww, st2)
    return fn


def hemicycle(c, cx, cy, r_in, r_out, n, marks, dot=None, rows=None):
    """marks = [(quantidade, cor)] na ordem; resto em cinza."""
    rows = rows or max(3, int(round(math.sqrt(n / 5))))
    radii = [r_in + (r_out - r_in) * i / (rows - 1) for i in range(rows)]
    tot = sum(radii)
    seats = [int(round(n * r / tot)) for r in radii]
    seats[-1] += n - sum(seats)
    pos = []
    for r, k in zip(radii, seats):
        for j in range(k):
            a = math.pi - math.pi * j / (k - 1) if k > 1 else math.pi / 2
            pos.append((a, r))
    pos.sort(key=lambda p: -p[0])
    sp_ = (r_out - r_in) / (rows - 1)
    d = dot or sp_ * 0.36
    cols = []
    for q, col in marks:
        cols += [col] * q
    for i, (a, r) in enumerate(pos):
        c.setFillColor(cols[i] if i < len(cols) else HX("#D6D1C6"))
        c.circle(cx + r * math.cos(a), cy + r * math.sin(a), d, fill=1, stroke=0)


# ---------------------------------------------------------------- cartões
SUITS = ["♠", "♥", "♦", "♣"]
CARDS = []  # (n, pergunta, resposta)


class Card(Flowable):
    def __init__(self, n, text, w, h, front=True):
        super().__init__()
        self.n, self.text, self.w, self.h, self.front = n, text, w, h, front

    def wrap(self, aw, ah):
        return self.w, self.h

    def draw(self):
        c = self.canv
        w, h = self.w, self.h
        suit = SUITS[(self.n - 1) % 4]
        if self.front:
            c.setFillColor(CHAR); c.roundRect(0, 0, w, h, 7, fill=1, stroke=0)
            c.setStrokeColor(GOLD); c.setLineWidth(0.6); c.roundRect(5, 5, w - 10, h - 10, 4, fill=0, stroke=1)
            c.setFillColor(GOLD); c.setFont("BD-B", 13); c.drawString(13, h - 24, "%02d" % self.n)
            c.setFont("SYM", 10); c.drawString(14, h - 37, suit)
            c.drawRightString(w - 14, 15, suit)
            st = ParagraphStyle("cf", fontName="BD", fontSize=12.2, leading=15.2, textColor=PAPER, alignment=TA_CENTER)
            p = Paragraph('<a name="fcf%d"/>%s' % (self.n, fix(self.text)), st)
            pw = w - 56
            _, ph = p.wrap(pw, h)
            p.drawOn(c, 28, (h - ph) / 2 + 6)
            tracked(c, "VIRAR O CARTÃO  ›", w / 2, 14, size=6.4, col=GOLD_L, space=1.3, anchor="c")
            c.linkRect("", "fcb%d" % self.n, (0, 0, w, h), relative=1, thickness=0)
        else:
            c.setFillColor(CARD); c.roundRect(0, 0, w, h, 7, fill=1, stroke=0)
            c.setStrokeColor(GOLD); c.setLineWidth(0.8); c.roundRect(0, 0, w, h, 7, fill=0, stroke=1)
            tracked(c, "VERSO  ·  Nº %02d" % self.n, 14, h - 20, size=6.6, col=GOLD_D, space=1.3)
            c.setFillColor(GOLD); c.setFont("SYM", 9); c.drawRightString(w - 14, h - 21, suit)
            st = ParagraphStyle("cb", fontName="G", fontSize=9, leading=13, textColor=INK)
            p = Paragraph('<a name="fcb%d"/>%s' % (self.n, fix(self.text)), st)
            p.wrap(w - 28, h)
            p.drawOn(c, 14, h - 28 - p.height)
            tracked(c, "‹  VOLTAR AO CARTÃO", 14, 12, size=6.4, col=OX, space=1.3)
            c.linkRect("", "fcf%d" % self.n, (0, 0, w, 24), relative=1, thickness=0)


def back_height(text, w):
    st = ParagraphStyle("cb", fontName="G", fontSize=9, leading=13)
    p = Paragraph(fix(text), st)
    _, ph = p.wrap(w - 28, 1000)
    return max(3.2 * cm, ph + 52)


def flashcards(title_key, cards):
    """cards = [(pergunta, resposta)]"""
    H1("Flashcards do capítulo", title_key, kicker="Revise antes de seguir", new_page=True)
    P("Leia a pergunta e responda de cabeça. Depois toque no cartão: ele leva ao <b>verso</b>, no fim do guia, "
      "e o verso traz o link para voltar. Repetir os cartões em dias diferentes é o que fixa a matéria.", "small")
    cw = (CW - 12) / 2
    ch = 5.0 * cm
    cells = []
    for q, a in cards:
        n = len(CARDS) + 1
        CARDS.append((n, q, a))
        cells.append(Card(n, q, cw, ch, True))
    rows = [cells[i:i + 2] + ([""] if len(cells[i:i + 2]) == 1 else []) for i in range(0, len(cells), 2)]
    t = Table(rows, colWidths=[cw + 6, cw + 6])
    t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
                           ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    story.append(t)


def card_backs():
    cw = (CW - 12) / 2
    rows = []
    for i in range(0, len(CARDS), 2):
        pair = CARDS[i:i + 2]
        hh = max(back_h_with_q(q, a, cw) for _, q, a in pair)
        row = [Card(n, "<b>%s</b><br/><br/>%s" % (q, a), cw, hh, False) for n, q, a in pair]
        if len(row) == 1:
            row.append("")
        rows.append(row)
    t = Table(rows, colWidths=[cw + 6, cw + 6])
    t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
                           ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                           ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    story.append(t)


def back_h_with_q(q, a, w):
    return back_height("<b>%s</b><br/><br/>%s" % (q, a), w)
