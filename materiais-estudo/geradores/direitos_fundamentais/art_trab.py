# -*- coding: utf-8 -*-
"""Capa, ícones e ilustrações do guia de Direito do Trabalho."""
from lib import *
import art
from art import tracked, para_at, timeline, arrow

art.COVER.update({"num": "04", "t1": "Direito do", "t2": "Trabalho", "sub": "os temas que mais caem na 1ª fase",
                  "area": "DIREITO DO TRABALHO",
                  "l1": "Guia didático e interativo para a 1ª fase do Exame de Ordem",
                  "l2": "CLT, leis especiais, súmulas, teses vinculantes do TST e STF",
                  "src": "Conteúdo revisto pela legislação e jurisprudência vigentes na data do edital do 48º Exame (21/09/2026).",
                  "brand": "DIREITO DO TRABALHO"})
COVER = art.COVER
ICONS = art.ICONS


# ---------------------------------------------------------------- ícones
def icon_clock(c, x, y, s):
    cx, cy, r = x + s / 2, y + s / 2, s * 0.46
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.circle(cx, cy, r, fill=0, stroke=1); c.circle(cx, cy, r * 0.88, fill=0, stroke=1)
    for k in range(12):
        a = math.radians(90 - k * 30)
        r0 = r * (0.7 if k % 3 == 0 else 0.76)
        c.setLineWidth(1.2 if k % 3 == 0 else 0.6)
        c.line(cx + r0 * math.cos(a), cy + r0 * math.sin(a), cx + r * 0.84 * math.cos(a), cy + r * 0.84 * math.sin(a))
    c.setLineWidth(1.3); c.line(cx, cy, cx, cy + r * 0.6)
    c.line(cx, cy, cx + r * 0.42, cy - r * 0.16)
    c.setFillColor(GOLD); c.circle(cx, cy, s * 0.025, fill=1, stroke=0)


def icon_contract(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.rect(x + s * 0.12, y + s * 0.02, s * 0.62, s * 0.86, fill=0, stroke=1)
    c.setLineWidth(0.6)
    for k in range(6):
        c.line(x + s * 0.2, y + s * (0.74 - k * 0.09), x + s * 0.66, y + s * (0.74 - k * 0.09))
    c.setLineWidth(1)
    p = c.beginPath(); p.moveTo(x + s * 0.2, y + s * 0.12)
    p.curveTo(x + s * 0.3, y + s * 0.26, x + s * 0.36, y + s * 0.02, x + s * 0.46, y + s * 0.16)
    p.curveTo(x + s * 0.52, y + s * 0.24, x + s * 0.58, y + s * 0.1, x + s * 0.66, y + s * 0.14)
    c.drawPath(p, fill=0, stroke=1)
    c.setFillColor(CHAR); c.circle(x + s * 0.8, y + s * 0.2, s * 0.13, fill=1, stroke=1)
    c.circle(x + s * 0.8, y + s * 0.2, s * 0.09, fill=0, stroke=1)


def icon_coins(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1); c.setFillColor(CHAR)
    for i in range(5):
        yy = y + s * 0.06 + i * s * 0.11
        c.ellipse(x + s * 0.06, yy, x + s * 0.5, yy + s * 0.12, fill=1, stroke=1)
    for i in range(3):
        yy = y + s * 0.06 + i * s * 0.11
        c.ellipse(x + s * 0.46, yy, x + s * 0.9, yy + s * 0.12, fill=1, stroke=1)
    c.circle(x + s * 0.68, y + s * 0.72, s * 0.2, fill=1, stroke=1)
    c.circle(x + s * 0.68, y + s * 0.72, s * 0.15, fill=0, stroke=1)
    c.setFillColor(GOLD); c.setFont("BD-B", s * 0.2); c.drawCentredString(x + s * 0.68, y + s * 0.65, "$")


def icon_pause(c, x, y, s):
    cx, cy, r = x + s / 2, y + s / 2, s * 0.44
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.circle(cx, cy, r, fill=0, stroke=1)
    c.rect(cx - s * 0.17, cy - s * 0.2, s * 0.1, s * 0.4, fill=0, stroke=1)
    c.rect(cx + s * 0.07, cy - s * 0.2, s * 0.1, s * 0.4, fill=0, stroke=1)


def icon_shield(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    cx = x + s / 2
    p = c.beginPath(); p.moveTo(cx, y + s * 0.95)
    p.curveTo(cx + s * 0.2, y + s * 0.86, cx + s * 0.34, y + s * 0.86, cx + s * 0.42, y + s * 0.84)
    p.curveTo(cx + s * 0.42, y + s * 0.4, cx + s * 0.3, y + s * 0.16, cx, y + s * 0.02)
    p.curveTo(cx - s * 0.3, y + s * 0.16, cx - s * 0.42, y + s * 0.4, cx - s * 0.42, y + s * 0.84)
    p.curveTo(cx - s * 0.34, y + s * 0.86, cx - s * 0.2, y + s * 0.86, cx, y + s * 0.95)
    c.drawPath(p, fill=0, stroke=1)
    c.setLineWidth(1.4)
    c.line(cx - s * 0.16, y + s * 0.48, cx - s * 0.03, y + s * 0.34)
    c.line(cx - s * 0.03, y + s * 0.34, cx + s * 0.2, y + s * 0.62)


def icon_door(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.rect(x + s * 0.18, y, s * 0.5, s * 0.92, fill=0, stroke=1)
    p = c.beginPath(); p.moveTo(x + s * 0.18, y); p.lineTo(x + s * 0.48, y + s * 0.1); p.lineTo(x + s * 0.48, y + s * 0.98)
    p.lineTo(x + s * 0.18, y + s * 0.92); p.close(); c.setFillColor(CHAR); c.drawPath(p, fill=1, stroke=1)
    c.circle(x + s * 0.42, y + s * 0.48, s * 0.025, fill=0, stroke=1)
    arrow(c, x + s * 0.6, y + s * 0.48, x + s * 1.0, y + s * 0.48, col=GOLD, lw=1.0, head=s * 0.07)


def icon_chain(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1.1)
    for i in range(3):
        cx = x + s * (0.2 + i * 0.3); cy = y + s * (0.3 + i * 0.2)
        c.roundRect(cx - s * 0.18, cy - s * 0.09, s * 0.36, s * 0.18, s * 0.09, fill=0, stroke=1)


def icon_people(c, x, y, s):
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    for i, (dx, sc) in enumerate([(0.2, 0.8), (0.8, 0.8), (0.5, 1.0)]):
        cx = x + s * dx
        r = s * 0.1 * sc
        base = y + s * (0.08 if i == 2 else 0.14)
        c.setFillColor(CHAR)
        c.circle(cx, base + s * 0.5 * sc, r, fill=1, stroke=1)
        c.arc(cx - s * 0.2 * sc, base - s * 0.15 * sc, cx + s * 0.2 * sc, base + s * 0.36 * sc, 0, 180)
        c.line(cx - s * 0.2 * sc, base + s * 0.105 * sc, cx + s * 0.2 * sc, base + s * 0.105 * sc)


ICONS.update({"clock": icon_clock, "contract": icon_contract, "coins": icon_coins, "pause": icon_pause,
              "shield": icon_shield, "door": icon_door, "chain": icon_chain, "people": icon_people})


# ---------------------------------------------------------------- capa
def factory(c, cx, by, s=1.0, col=GOLD):
    """Fábrica em traço com relógio no frontão."""
    c.saveState()
    c.setStrokeColor(col); c.setLineWidth(1.0)
    c.rect(cx - 180 * s, by, 360 * s, 4 * s, fill=0, stroke=1)
    x0 = cx - 160 * s
    for k in range(4):                                        # telhado em serra
        xa = x0 + k * 50 * s
        p = c.beginPath(); p.moveTo(xa, by + 70 * s); p.lineTo(xa, by + 100 * s); p.lineTo(xa + 50 * s, by + 70 * s)
        c.drawPath(p, fill=0, stroke=1)
        c.setLineWidth(0.3)
        for j in range(1, 5):
            c.line(xa + 2 * s, by + (70 + j * 5.5) * s, xa + (50 - j * 9) * s, by + 70 * s + 0.0)
        c.setLineWidth(1.0)
    c.rect(x0, by + 4 * s, 200 * s, 66 * s, fill=0, stroke=1)
    for k in range(5):                                        # janelas
        c.rect(x0 + (12 + k * 38) * s, by + 34 * s, 24 * s, 22 * s, fill=0, stroke=1)
        c.setLineWidth(0.3); c.line(x0 + (24 + k * 38) * s, by + 34 * s, x0 + (24 + k * 38) * s, by + 56 * s); c.setLineWidth(1.0)
    c.rect(x0 + 80 * s, by + 4 * s, 40 * s, 22 * s, fill=0, stroke=1)
    for xc in (cx + 52 * s, cx + 78 * s):                     # chaminés
        c.rect(xc, by + 4 * s, 14 * s, 128 * s, fill=0, stroke=1)
        for j in range(1, 14):
            c.setLineWidth(0.25); c.line(xc + 2 * s, by + (4 + j * 9) * s, xc + 12 * s, by + (4 + j * 9) * s)
        c.setLineWidth(1.0)
    c.setStrokeAlpha(0.6)                                     # fumaça
    for i, (dx, dy, r) in enumerate([(0, 146, 8), (10, 160, 11), (24, 176, 14), (44, 190, 17)]):
        c.circle(cx + 85 * s + dx * s, by + dy * s, r * s, fill=0, stroke=1)
    c.setStrokeAlpha(1)
    ccx, ccy, r = cx + 140 * s, by + 72 * s, 34 * s           # torre do relógio
    c.rect(ccx - 26 * s, by + 4 * s, 52 * s, 34 * s, fill=0, stroke=1)
    c.circle(ccx, ccy, r, fill=0, stroke=1); c.circle(ccx, ccy, r * 0.86, fill=0, stroke=1)
    for k in range(12):
        a = math.radians(90 - k * 30)
        c.setLineWidth(1.1 if k % 3 == 0 else 0.5)
        c.line(ccx + r * 0.68 * math.cos(a), ccy + r * 0.68 * math.sin(a), ccx + r * 0.8 * math.cos(a), ccy + r * 0.8 * math.sin(a))
    c.setLineWidth(1.2); c.line(ccx, ccy, ccx, ccy + r * 0.58); c.line(ccx, ccy, ccx + r * 0.42, ccy)
    c.setLineWidth(0.4)
    for i, f in enumerate([0.9, 0.7, 0.5, 0.32]):
        c.setStrokeAlpha(0.55 - i * 0.12)
        c.line(cx - 180 * s * f, by - (7 + i * 6) * s, cx + 180 * s * f, by - (7 + i * 6) * s)
    c.setStrokeAlpha(1)
    c.restoreState()
    tracked(c, "JORNADA", cx - 60 * s, by - 40 * s, size=6.2, col=col, space=2, anchor="c")
    tracked(c, "SALÁRIO", cx + 72 * s, by - 40 * s, size=6.2, col=col, space=2, anchor="c")
    tracked(c, "TEMPO", cx + 140 * s, by - 40 * s, size=6.2, col=col, space=2, anchor="c")


def cover(c, doc):
    c.saveState()
    c.setFillColor(CHAR); c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setStrokeColor(GOLD); c.setLineWidth(0.6); c.rect(1.1 * cm, 1.1 * cm, W - 2.2 * cm, H - 2.2 * cm)
    c.setLineWidth(0.25); c.rect(1.25 * cm, 1.25 * cm, W - 2.5 * cm, H - 2.5 * cm)
    tracked(c, "DOSSIÊ DE ESTUDO  ·  Nº " + COVER["num"], W / 2, H - 2.6 * cm, size=7.2, col=GOLD, space=2.6, anchor="c")
    tracked(c, COVER["area"], W / 2, H - 3.15 * cm, size=7.2, col=SOFT, space=2.6, anchor="c")
    factory(c, W / 2, H - 13.4 * cm, s=0.95)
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


# ---------------------------------------------------------------- ilustrações
def bars_fn(rows, total=None, unit=""):
    """Barras horizontais: rows=[(rótulo, valor, cor, texto_do_valor)]"""
    def fn(c, w, h):
        n = len(rows)
        lw = 150
        mx = total or max(r[1] for r in rows)
        bh = (h - 8) / n
        for i, (lab, v, col, txt) in enumerate(rows):
            y = h - (i + 1) * bh + 4
            c.setFillColor(INK); c.setFont("UI-SB", 8.2); c.drawRightString(lw - 10, y + bh * 0.32, lab)
            bw = (w - lw - 100) * v / mx
            c.setFillColor(col); c.rect(lw, y + 3, bw, bh - 9, fill=1, stroke=0)
            c.setFillColor(INK); c.setFont("BD", 11); c.drawString(lw + bw + 6, y + bh * 0.3, txt)
    return fn


def day_fn(c, w, h):
    """Um dia de trabalho com intervalo intrajornada e o interjornada."""
    x0, x1 = 20, w - 20
    y = h - 46
    tot = 24.0
    def X(hr): return x0 + (x1 - x0) * hr / tot
    segs = [(0, 8, HX("#8B8F97"), ""), (8, 12, CHAR2, "trabalho"), (12, 13, GOLD, "1h"), (13, 17, CHAR2, "trabalho"),
            (17, 19, OX, "+2h máx."), (19, 24, HX("#8B8F97"), "")]
    for a, b, col, lab in segs:
        c.setFillColor(col); c.rect(X(a), y, X(b) - X(a) - 1, 22, fill=1, stroke=0)
        if lab:
            c.setFillColor(PAPER); c.setFont("UI-SB", 7.2); c.drawCentredString((X(a) + X(b)) / 2, y + 8, lab)
    for hr in range(0, 25, 2):
        c.setFillColor(MUTED); c.setFont("UI", 6.6); c.drawCentredString(X(hr), y - 10, "%02dh" % (hr % 24))
    c.setStrokeColor(GOLD_D); c.setLineWidth(0.8)
    c.line(X(19), y - 22, X(24), y - 22); c.line(X(0), y - 22, X(6), y - 22)
    tracked(c, "INTERJORNADA: 11 HORAS SEGUIDAS ATÉ A PRÓXIMA ENTRADA (ART. 66)", w / 2, y - 34, size=6.4, col=GOLD_D, space=1.1, anchor="c")
    tracked(c, "INTRAJORNADA (ART. 71): MAIS DE 6H = 1 A 2H  ·  DE 4 A 6H = 15 MIN  ·  ATÉ 4H = NENHUM", w / 2, y + 34, size=6.4, col=OX, space=1.1, anchor="c")
    c.setFillColor(INK); c.setFont("G-I", 8.2)
    c.drawCentredString(w / 2, 6, "8h normais + no máximo 2h extras por dia (art. 59). Noturno urbano: 22h às 5h, hora de 52min30s, adicional de 20%.")


def ferias_fn(c, w, h):
    timeline(c, w, h, [
        (0.0, "Admissão", "começa o período aquisitivo", CHAR2),
        (0.5, "12 meses", "adquire o direito: começa o concessivo", GOLD_D),
        (0.75, "Gozo", "aviso com 30 dias; pagamento 2 dias antes", GOLD_D),
        (1.0, "24 meses", "não concedeu? paga em dobro (art. 137)", OX),
    ], segs=[(0, 0.5, CHAR2, "aquisitivo: 12 meses"), (0.5, 1, GOLD_D, "concessivo: 12 meses")], y=h / 2 + 2)


def presc_fn(c, w, h):
    timeline(c, w, h, [
        (0.0, "Mar/2019", "direitos mais antigos: prescritos", HX("#8B8F97")),
        (0.30, "Jun/2021", "limite dos 5 anos para trás", GOLD_D),
        (0.62, "Jan/2025", "fim do contrato: corre o prazo de 2 anos", CHAR2),
        (0.80, "Jun/2026", "ação ajuizada: cobra de jun/2021 em diante", OX),
        (1.0, "Jan/2027", "fim dos 2 anos: depois disso, tudo prescreve", OX),
    ], segs=[(0, 0.30, HX("#8B8F97"), "perdido"), (0.30, 0.80, GOLD_D, "5 anos contados da ação"),
             (0.62, 1.0, OX, "")], y=h / 2 + 4)


def chain_fn(c, w, h):
    """Ordem de cobrança: empresa → sócios atuais → sócio retirante."""
    items = [("Empresa devedora", "responde primeiro, com o seu patrimônio"),
             ("Sócios atuais", "depois, pela desconsideração da personalidade"),
             ("Sócio retirante", "por último, e só por ações ajuizadas até 2 anos da saída")]
    n = len(items); gap = 30
    bw = (w - gap * (n - 1)) / n
    for i, (t, s) in enumerate(items):
        x = i * (bw + gap)
        dark = i == 2
        if dark:
            c.setFillColor(CHAR); c.roundRect(x, 4, bw, h - 8, 5, fill=1, stroke=0); tc, sc = GOLD_L, SOFT
        else:
            c.setFillColor(CARD); c.setStrokeColor(GOLD); c.setLineWidth(0.8); c.roundRect(x, 4, bw, h - 8, 5, fill=1, stroke=1); tc, sc = OX, MUTED
        c.setFillColor(tc); c.setFont("BD-B", 18); c.drawCentredString(x + bw / 2, h - 30, "%dº" % (i + 1))
        tracked(c, t.upper(), x + bw / 2, h - 46, size=7.0, col=tc, space=1.3, anchor="c")
        st = ParagraphStyle("ch", fontName="G-I", fontSize=8, leading=10.4, textColor=sc, alignment=TA_CENTER)
        para_at(c, s, x + 8, h - 54, bw - 16, st)
        if i < n - 1:
            arrow(c, x + bw + 4, h / 2, x + bw + gap - 4, h / 2)


def grid_fn(cols, rows_data, head_h=26):
    """Quadro de símbolos: cols=[títulos], rows_data=[(rótulo, [True/False/str...])]"""
    def fn(c, w, h):
        lw = 150
        n = len(cols)
        cwid = (w - lw) / n
        rh = (h - head_h) / len(rows_data)
        c.setFillColor(CHAR); c.rect(0, h - head_h, w, head_h, fill=1, stroke=0)
        for j, t in enumerate(cols):
            st = ParagraphStyle("gh", fontName="UI-SB", fontSize=6.6, leading=8, textColor=GOLD_L, alignment=TA_CENTER)
            para_at(c, t, lw + j * cwid + 2, h - 5, cwid - 4, st)
        for i, (lab, vals) in enumerate(rows_data):
            y = h - head_h - (i + 1) * rh
            if i % 2 == 0:
                c.setFillColor(HX("#F1ECE1")); c.rect(0, y, w, rh, fill=1, stroke=0)
            c.setFillColor(INK); c.setFont("UI-SB", 7.8); c.drawString(6, y + rh * 0.36, lab)
            for j, v in enumerate(vals):
                cx = lw + j * cwid + cwid / 2
                if v is True:
                    c.setFillColor(HX("#2E6A4F")); c.setFont("SYM", 10.5); c.drawCentredString(cx, y + rh * 0.3, "✔")
                elif v is False:
                    c.setFillColor(OX); c.setFont("SYM", 10.5); c.drawCentredString(cx, y + rh * 0.3, "✘")
                else:
                    c.setFillColor(GOLD_D); c.setFont("UI-SB", 7.4); c.drawCentredString(cx, y + rh * 0.36, v)
    return fn
