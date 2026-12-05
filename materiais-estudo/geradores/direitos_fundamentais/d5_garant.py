# -*- coding: utf-8 -*-
# CAPÍTULO V — GARANTIAS PENAIS E PROCESSUAIS
opener("V", "Capítulo V", "Garantias penais<br/>e processuais",
       ["Uma parte grande do art. 5º trata de como o Estado pode acusar, julgar e punir alguém. São as garantias que impedem que o "
        "poder de punir vire arbítrio.",
        "A FGV cobra a letra de alguns incisos (inafiançáveis, imprescritíveis, penas proibidas) e as grandes decisões do STF sobre "
        "presunção de inocência, júri e prisão civil."],
       [("Acesso à Justiça e segurança jurídica", "c5-aces"), ("Tribunal do júri", "c5-juri"),
        ("Crimes inafiançáveis e imprescritíveis", "c5-crim"), ("Penas, prisão e presunção de inocência", "c5-pena"),
        ("Extradição", "c5-ext"), ("Flashcards do capítulo", "fc5")],
       "temple", "Cap. V · Garantias penais e processuais", "cap5")

# ---------------------------------------------------------------------
H1("Acesso à Justiça e segurança jurídica", "c5-aces", kicker="Capítulo V · Art. 5º, XXXIV a XXXVII, LIII a LVI, LXXIV a LXXVIII")
H2("As garantias processuais em um quadro", "c5-aces-a", "media")
table([["Garantia", "Regra", "O que cai"],
       ["<b>Inafastabilidade</b> (XXXV)", "A lei não excluirá da apreciação do Judiciário lesão ou ameaça a direito",
        "Não é preciso esgotar a via administrativa, salvo na <b>Justiça Desportiva</b> (art. 217, § 1º) e no <i>habeas data</i>"],
       ["<b>Segurança jurídica</b> (XXXVI)", "A lei não prejudicará o <b>direito adquirido</b>, o <b>ato jurídico perfeito</b> e a <b>coisa julgada</b>",
        "Não há direito adquirido a regime jurídico (o servidor não tem direito à manutenção das regras antigas)"],
       ["<b>Juiz natural</b> (XXXVII e LIII)", "Não haverá juízo ou tribunal de exceção; ninguém será processado nem sentenciado senão pela autoridade competente", "Tribunal criado depois do fato, para julgá-lo, é proibido"],
       ["<b>Devido processo</b> (LIV e LV)", "Ninguém será privado da liberdade ou de seus bens sem o devido processo legal; contraditório e ampla defesa",
        "Vale também no processo <b>administrativo</b>"],
       ["<b>Provas ilícitas</b> (LVI)", "São inadmissíveis, no processo, as provas obtidas por meios ilícitos",
        "Também as que delas derivam (frutos da árvore envenenada), salvo fonte independente"],
       ["<b>Assistência jurídica</b> (LXXIV)", "O Estado prestará assistência jurídica integral e gratuita aos que comprovarem insuficiência de recursos", "Função da Defensoria Pública"],
       ["<b>Duração razoável</b> (LXXVIII)", "Razoável duração do processo e meios que garantam a celeridade", "Incluído pela EC 45/2004"]],
      [0.24, 0.42, 0.34])
callout("stf", [
    "<b>SV 21 e SV 5: a defesa no processo administrativo.</b> Órgãos públicos exigiam depósito prévio para aceitar recurso "
    "administrativo, e outros diziam que o servidor precisava de advogado no processo disciplinar.",
    "O STF editou duas súmulas vinculantes: é <b>inconstitucional</b> exigir <b>depósito ou arrolamento prévio</b> de dinheiro ou bens "
    "para admitir recurso administrativo (SV 21); e a <b>falta de defesa técnica por advogado</b> no processo administrativo "
    "disciplinar <b>não ofende</b> a Constituição (SV 5)."])
conceito("Ninguém pode ser impedido de ir ao Judiciário, a lei nova respeita o direito adquirido, o ato jurídico perfeito e a coisa "
         "julgada, e todo processo, judicial ou administrativo, exige <b>contraditório</b>, <b>ampla defesa</b> e provas <b>lícitas</b>.")

# ---------------------------------------------------------------------
callout("pal", ["- <b>Inafastabilidade</b>: a lei não pode impedir ninguém de ir ao Judiciário.",
    "- <b>Juiz natural</b>: o juiz é definido antes do fato; não se cria tribunal para um caso.",
    "- <b>Provas ilícitas</b>: obtidas violando direitos, não valem no processo.",
    "- <b>Coisa julgada, direito adquirido e ato jurídico perfeito</b>: a lei nova não os atinge.",
    "Exemplo: a confissão obtida com tortura não pode ser usada contra o réu."])
H1("Tribunal do júri", "c5-juri", kicker="Capítulo V · Art. 5º, XXXVIII")
H2("Os quatro princípios", "c5-juri-a", "alta")
P("É reconhecida a instituição do júri, com a organização que lhe der a lei, assegurados:")
N(["a <b>plenitude de defesa</b> (mais ampla que a ampla defesa: admite argumentos não jurídicos, como os sociais e emocionais);",
   "o <b>sigilo das votações</b>;",
   "a <b>soberania dos veredictos</b>;",
   "a competência para o julgamento dos <b>crimes dolosos contra a vida</b>."])
B("A competência do júri prevalece sobre foro estabelecido <b>exclusivamente</b> pela Constituição estadual (SV 45). Mas quem tem foro "
  "na própria Constituição Federal (deputado federal, por exemplo) é julgado pelo seu tribunal.")
B("Latrocínio (roubo seguido de morte) <b>não</b> vai ao júri: é crime contra o patrimônio (Súmula 603 do STF).")
callout("stf", [
    "<b>RE 1.235.340, Tema 1.068 (2024): a prisão após a condenação pelo júri.</b> Condenados pelo júri recorriam em liberdade por anos, "
    "embora o tribunal de apelação não possa substituir a decisão dos jurados sobre os fatos.",
    "O STF decidiu que a <b>soberania dos veredictos</b> autoriza a <b>execução imediata</b> da pena imposta pelo júri, <b>qualquer que "
    "seja o total da pena</b>. É uma exceção à regra geral da presunção de inocência, que exige o trânsito em julgado."])
conceito("O júri julga os <b>crimes dolosos contra a vida</b>, com plenitude de defesa, sigilo das votações e <b>soberania dos "
         "veredictos</b>; por isso, a pena imposta pelo júri pode ser executada imediatamente.")

# ---------------------------------------------------------------------
callout("pal", ["O <b>júri</b> é o julgamento feito por <b>7 cidadãos comuns</b> (jurados), nos crimes <b>dolosos contra a vida</b>. Princípios: <b>plenitude de defesa</b> (mais que ampla: vale até argumento emocional), <b>sigilo das votações</b>, <b>soberania dos veredictos</b> (o tribunal não muda o mérito da decisão) e a <b>competência</b> mínima para esses crimes. Exemplo: o homicídio vai a júri; o latrocínio, que é crime contra o patrimônio, não."])
H1("Crimes inafiançáveis e imprescritíveis", "c5-crim", kicker="Capítulo V · Art. 5º, XLII a XLIV")
H2("O quadro que a FGV adora", "c5-crim-a", "alta")
ill("Inafiançável, imprescritível, sem graça e anistia", 140, grid_fn(
    ["INAFIANÇÁVEL", "IMPRESCRITÍVEL", "SEM GRAÇA E ANISTIA"],
    [("Racismo (XLII)", [True, True, False]),
     ("Ação de grupos armados contra o Estado (XLIV)", [True, True, False]),
     ("Tortura, tráfico, terrorismo e hediondos (XLIII)", [True, False, True])], head_h=28),
    caption="Racismo e ação de grupos armados: inafiançáveis e imprescritíveis. TTTH: inafiançáveis e insuscetíveis de graça ou anistia.")
callout("mem", [
    "<b>Imprescritíveis são só dois</b>: <b>R</b>acismo e <b>A</b>ção de grupos armados (\"RAÇÃO\": <b>RA</b>cismo + a<b>ÇÃO</b>).",
    "<b>Sem graça e anistia são os 3 T + H</b>: <b>T</b>ortura, <b>T</b>ráfico, <b>T</b>errorismo e <b>H</b>ediondos.",
    "<b>Todos</b> os cinco são <b>inafiançáveis</b>."])
B("O racismo é crime sujeito à pena de <b>reclusão</b> (XLII). O STF equiparou a <b>injúria racial</b> ao racismo, tornando-a "
  "imprescritível (HC 154.248, 2021), e a Lei 14.532/2023 a transferiu para a Lei do Racismo.")
conceito("Só dois crimes são <b>imprescritíveis</b>: racismo e ação de grupos armados contra a ordem constitucional. Tortura, tráfico, "
         "terrorismo e hediondos são <b>inafiançáveis</b> e <b>sem graça ou anistia</b>, mas prescrevem.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Inafiançável</b>: a lei não permite pagar fiança para responder solto. <b>Imprescritível</b>: pode ser punido a qualquer tempo. Só <b>dois</b> crimes são imprescritíveis: <b>racismo</b> e <b>ação de grupos armados</b> contra a ordem constitucional. <b>Tortura, tráfico, terrorismo e hediondos</b> são inafiançáveis e sem graça ou anistia, mas <b>prescrevem</b>. Exemplo: a injúria racial, equiparada ao racismo, pode ser punida 30 anos depois."])
H1("Penas, prisão e presunção de inocência", "c5-pena", kicker="Capítulo V · Art. 5º, XXXIX, XL, XLV a L, LVII, LXI a LXVII")
H2("As regras sobre penas", "c5-pena-a", "media")
B("Não há crime sem lei <b>anterior</b> que o defina, nem pena sem prévia cominação legal (XXXIX). A lei penal <b>não retroage</b>, "
  "salvo para <b>beneficiar</b> o réu (XL).")
B("Nenhuma pena passará da pessoa do condenado; a obrigação de reparar o dano e a perda de bens podem ser estendidas aos "
  "<b>sucessores</b>, até o limite do patrimônio transferido (XLV).")
B("Não haverá penas: de <b>morte</b>, salvo em caso de <b>guerra declarada</b>; de caráter <b>perpétuo</b>; de <b>trabalhos forçados</b>; "
  "de <b>banimento</b>; e <b>cruéis</b> (XLVII).")
B("Às presidiárias são asseguradas condições para que possam permanecer com seus filhos durante a <b>amamentação</b> (L).")
callout("pal", ["São proibidas as penas de <b>morte</b> (salvo guerra declarada), de caráter <b>perpétuo</b>, de <b>trabalhos forçados</b>, de <b>banimento</b> e as <b>cruéis</b>. A única <b>prisão civil</b> (por dívida) admitida é a do <b>devedor de pensão alimentícia</b>; a do depositário infiel foi afastada (Súmula Vinculante 25)."])
H2("Prisão e presunção de inocência", "c5-pena-b", "alta")
B("Ninguém será considerado culpado até o <b>trânsito em julgado</b> de sentença penal condenatória (LVII).")
B("Ninguém será preso senão em <b>flagrante</b> ou por ordem escrita e fundamentada de <b>autoridade judiciária</b>, salvo transgressão "
  "militar ou crime propriamente militar (LXI).")
B("Não haverá <b>prisão civil por dívida</b>, salvo a do responsável pelo inadimplemento voluntário e inescusável de <b>pensão "
  "alimentícia</b> (LXVII). A do depositário infiel, também prevista no texto, é ilícita (SV 25).")
callout("stf", [
    "<b>ADCs 43, 44 e 54 (2019): a prisão após a 2ª instância.</b> Em 2016, o STF tinha passado a admitir a execução da pena depois da "
    "condenação em segunda instância, mesmo com recursos pendentes nos tribunais superiores.",
    "Em 2019, o STF voltou atrás e declarou constitucional o art. 283 do CPP: a pena só pode ser executada depois do <b>trânsito em "
    "julgado</b>. Antes disso, só cabe prisão <b>cautelar</b> (preventiva ou temporária), com fundamentação própria. A exceção, desde "
    "2024, é a condenação pelo <b>júri</b> (Tema 1.068)."])
callout("ex", ["O uso de <b>algemas</b> só é lícito em caso de resistência, de fundado receio de fuga ou de perigo à integridade física, "
               "justificado por escrito, sob pena de nulidade (SV 11)."])
conceito("A pena precisa de lei anterior e só retroage para beneficiar. Ninguém é culpado antes do <b>trânsito em julgado</b>, salvo a "
         "execução imediata no júri. A única prisão civil possível é a do <b>devedor de alimentos</b>.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Presunção de inocência</b>: ninguém é considerado culpado antes do <b>trânsito em julgado</b>. Por isso, a pena só começa a ser cumprida depois do último recurso (STF, ADCs 43, 44 e 54); antes disso, só cabe prisão cautelar, como a preventiva. Exceção: a condenação pelo <b>júri</b> pode ser executada de imediato (STF, Tema 1.068). Exemplo: condenado pelo juiz singular, o réu recorre em liberdade."])
H1("Extradição", "c5-ext", kicker="Capítulo V · Art. 5º, LI e LII")
H2("Quem pode ser extraditado", "c5-ext-a", "alta")
table([["Pessoa", "Pode ser extraditada?"],
       ["<b>Brasileiro nato</b>", "<b>Nunca</b>"],
       ["<b>Brasileiro naturalizado</b>", "Só em dois casos: crime <b>comum</b> praticado <b>antes</b> da naturalização, ou comprovado envolvimento "
        "em <b>tráfico</b> ilícito de entorpecentes, <b>antes ou depois</b> da naturalização"],
       ["<b>Estrangeiro</b>", "Sim, salvo por crime <b>político</b> ou de <b>opinião</b> (LII)"],
       ["<b>Português</b> equiparado (art. 12, § 1º)", "Só pode ser extraditado para <b>Portugal</b> (Estatuto da Igualdade)"]],
      [0.32, 0.68])
B("A extradição depende de autorização do <b>STF</b> (art. 102, I, \"g\"), mas a decisão final de entregar a pessoa é do "
  "<b>Presidente da República</b>.")
conceito("O brasileiro <b>nato nunca</b> é extraditado; o <b>naturalizado</b>, só por crime comum anterior à naturalização ou por "
         "tráfico de drogas a qualquer tempo; o <b>estrangeiro</b>, nunca por crime político ou de opinião.")

callout("pal", ["<b>Extradição</b> é entregar alguém a outro país que o processa ou condenou. O brasileiro <b>nato</b> nunca é extraditado. O <b>naturalizado</b>, só por crime comum cometido <b>antes</b> da naturalização ou por <b>tráfico de drogas</b> comprovado, a qualquer tempo. O <b>estrangeiro</b> não é extraditado por crime <b>político ou de opinião</b>. Exemplo: o italiano naturalizado brasileiro em 2020 pode ser extraditado por um roubo cometido na Itália em 2015."])
flashcards("fc5", [
    ("É preciso esgotar a via administrativa antes de ir ao Judiciário?",
     "Em regra, <b>não</b>. Exceções: Justiça Desportiva e <i>habeas data</i>."),
    ("Pode-se exigir depósito prévio para recurso administrativo?",
     "<b>Não</b> (SV 21)."),
    ("Qual o efeito da condenação pelo júri, segundo o STF?",
     "Permite a <b>execução imediata</b> da pena, qualquer que seja o total (Tema 1.068)."),
    ("Quais crimes são imprescritíveis?",
     "Só o <b>racismo</b> e a <b>ação de grupos armados</b> contra a ordem constitucional."),
    ("Quais crimes são insuscetíveis de graça e anistia?",
     "<b>Tortura, tráfico, terrorismo e hediondos</b> (art. 5º, XLIII)."),
    ("Existe pena de morte no Brasil?",
     "Só em caso de <b>guerra declarada</b> (art. 5º, XLVII, \"a\")."),
    ("A pena pode ser executada após a 2ª instância?",
     "<b>Não</b>: só após o trânsito em julgado (ADCs 43, 44 e 54), salvo o júri."),
    ("Quando o brasileiro naturalizado pode ser extraditado?",
     "Crime <b>comum anterior</b> à naturalização ou <b>tráfico</b> de drogas, antes ou depois (art. 5º, LI)."),
])
