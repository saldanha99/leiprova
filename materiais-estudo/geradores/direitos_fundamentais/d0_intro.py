# -*- coding: utf-8 -*-
# INTRODUÇÃO
opener("§", "Introdução", "Antes de abrir<br/>o dossiê",
       ["Direitos fundamentais são os direitos que a Constituição coloca acima de tudo: nem a lei, nem o governo, nem a maioria "
        "podem simplesmente apagá-los. Eles estão concentrados no Título II, do art. 5º ao art. 17.",
        "É o tema mais cobrado de Direito Constitucional na OAB. A FGV gosta de casos do cotidiano: a polícia que entra numa casa "
        "de madrugada, o cidadão que quer saber o que o governo guarda sobre ele, a pessoa que precisa de um remédio caro."],
       [("Como usar este guia", "como-usar"), ("Pequeno dicionário dos direitos", "dic"), ("O peso de cada tema na prova", "peso"),
        ("O mapa do Título II", "mapa")],
       "doc", "Introdução", "intro")

H1("Como usar este guia", "como-usar", kicker="Introdução")
P("Este guia cobre os temas de <b>direitos fundamentais</b> que você listou (remédios constitucionais, saúde, igualdade, "
  "nacionalidade, domicílio e liberdade profissional) e os que costumam aparecer junto com eles nas provas: a teoria geral, "
  "as liberdades, a privacidade e as garantias penais e processuais.", "lead")
P("Cada tema segue a mesma ordem: a <b>ideia simples</b>, a <b>comparação do cotidiano</b>, a <b>regra técnica</b> com o artigo "
  "da Constituição, o <b>caso prático</b>, o <b>julgado</b> do STF e, no fim, uma caixa nova:")
callout("fim", ["É o <b>conceito para fechar</b>: uma ou duas frases que resumem o tema inteiro, para você ler de novo na véspera "
                "e levar para a prova."])
H3("A ordem de leitura de cada tema")
N(["<b>O conceito, em palavras simples</b>: o que é e para que serve.",
   "<b>A comparação do cotidiano</b>, na caixa <font name=\"UI-SB\" size=\"7.6\" color=\"#8A6A2F\">%s</font>, "
   "com cada personagem entre aspas." % sp("PARA ENTENDER · QUEM É QUEM"),
   "<b>A explicação técnica</b>: o inciso, a súmula, a tese e as exceções.",
   "<b>O caso prático</b>, na caixa <font name=\"UI-SB\" size=\"7.6\" color=\"#24272E\">%s</font>, em geral fictício (e avisado)." % sp("CASO PRÁTICO"),
   "<b>O julgado narrado</b>, na caixa <font name=\"UI-SB\" size=\"7.6\" color=\"#2F4858\">%s</font>: qual era o conflito e o que o STF decidiu." % sp("O STF JÁ DECIDIU"),
   "<b>O conceito para fechar</b>, na caixa <font name=\"UI-SB\" size=\"7.6\" color=\"#7A1E2A\">%s</font>." % sp("CONCEITO PARA FECHAR")])
H3("As outras caixas")
desc = {"pal": "os termos jurídicos traduzidos para o português do dia a dia, com exemplo.",
        "ex": "uma situação rápida que mostra a regra funcionando.",
        "fgv": "como o tema aparece na prova e a pegadinha mais comum.",
        "corr": "uma correção do seu mapa de estudo ou de um engano comum.",
        "cor": "quando há divergência que a prova explora.",
        "upd": "mudança recente na Constituição, na lei ou na jurisprudência.",
        "mem": "macetes, siglas e números para decorar.",
        "low": "conteúdo que a OAB quase não cobra, explicado de forma curta."}
for k in ["pal", "ex", "fgv", "corr", "cor", "upd", "mem", "low"]:
    edge, bg, label = KIND[k]
    B('<font name="UI-SB" size="7.6" color="%s">%s</font>  —  %s' % (edge, sp(label), desc[k]))
H3("A parte interativa")
B("O <b>sumário</b> e os itens de cada abertura de capítulo são clicáveis. O link <b>SUMÁRIO ↑</b> fica no alto de toda página.")
B("Cada capítulo termina com <b>flashcards</b> em forma de carta de baralho. Toque na carta para ver o verso, no fim do guia.")
callout("key", ["Aviso honesto: os casos marcados como fictícios foram criados para ensinar; os julgados do STF são reais e estão "
                "contados de forma simplificada. Este guia é material de estudo e não substitui a leitura do art. 5º."])

# ---------------------------------------------------------------------
# ---------------------------------------------------------------------
H1("Pequeno dicionário dos direitos", "dic", kicker="Introdução · Para quem está vendo os direitos fundamentais pela primeira vez")
P("Os direitos fundamentais têm vocabulário próprio, e muita questão derruba o candidato só porque ele não entendeu uma palavra. Leia "
  "esta página antes de começar e volte a ela sempre que um termo travar a leitura.", "lead")
table([["Termo", "O que quer dizer", "Exemplo"],
       ["<b>Direito</b> / <b>garantia</b>", "Direito: o <b>bem protegido</b>. Garantia: o <b>instrumento</b> que o protege", "Liberdade (direito) e habeas corpus (garantia)"],
       ["<b>Titular</b>", "Quem <b>tem</b> o direito", "Brasileiros, estrangeiros e até empresas"],
       ["<b>Eficácia horizontal</b>", "Direitos fundamentais valendo também <b>entre particulares</b>, não só contra o Estado", "O clube não expulsa sócio sem deixá-lo se defender"],
       ["<b>Ponderação</b>", "Pesar dois direitos em choque e ver qual cede, <b>no caso concreto</b>", "Liberdade de imprensa x privacidade"],
       ["<b>Ação afirmativa</b>", "Medida que trata <b>desigualmente os desiguais</b> para reduzir a desigualdade", "Cotas raciais na universidade"],
       ["<b>Recepção</b>", "Uma lei antiga <b>continua valendo</b> porque combina com a Constituição nova", "Código Penal de 1940"],
       ["<b>Flagrante delito</b>", "Pegar alguém <b>cometendo</b> o crime ou logo depois", "Polícia vê o tráfico pela janela"],
       ["<b>Interceptação telefônica</b>", "<b>Ouvir</b> a conversa de alguém, sem que ele saiba; só com ordem judicial", "Grampo autorizado numa investigação de homicídio"],
       ["<b>Remédio constitucional</b>", "Ação prevista na Constituição para <b>proteger</b> um direito", "HC, MS, MI, HD e ação popular"],
       ["<b>Impetrar</b> / <b>paciente</b> / <b>impetrado</b>", "Impetrar é <b>propor</b> o remédio; paciente é quem sofre a ameaça; impetrado é a autoridade", "Advogado impetra HC em favor do preso"],
       ["<b>Direito líquido e certo</b>", "Direito provado <b>só com documentos</b>, sem precisar de testemunha ou perícia", "Diploma e edital mostram que o candidato cumpre o requisito"],
       ["<b>Norma regulamentadora</b>", "A lei que a Constituição <b>mandou fazer</b> para um direito funcionar", "A lei de greve dos servidores, que nunca veio"],
       ["<b>Reserva do possível</b> / <b>mínimo existencial</b>", "O Estado tem <b>limites de orçamento</b>, mas não pode negar o <b>mínimo</b> para uma vida digna", "Vaga em creche"],
       ["<b>Nato</b> / <b>naturalizado</b>", "Nato: brasileiro <b>de nascimento</b>. Naturalizado: estrangeiro que <b>se tornou</b> brasileiro", "Só o nato pode ser Presidente"]],
      [0.24, 0.46, 0.30])
callout("pal", ["Ao longo do guia, a caixa <b>EM PALAVRAS SIMPLES</b> repete essa tradução no ponto em que o termo aparece, sempre com um "
                "exemplo. Se a regra técnica parecer difícil, leia primeiro essa caixa e só depois volte à regra."])
H1("O peso de cada tema na prova", "peso", kicker="Introdução · Levantamento das 10 últimas provas")
P("Para medir o peso de cada tema, foram lidas as <b>60 questões</b> de Direito Constitucional das <b>10 últimas provas</b> da 1ª fase, "
  "do <b>38º ao 47º Exame</b> (julho de 2023 a setembro de 2026). A prova é a mesma no Brasil inteiro, e Constitucional tem <b>6 questões</b> "
  "em toda prova.")
B("<b>Direitos fundamentais</b> foram o tema central de <b>16 das 60</b> questões e apareceram nas <b>10 provas</b>: conte com 1 ou 2 por prova. "
  "É o maior bloco de Constitucional, à frente de controle de constitucionalidade (10) e organização do Estado (9).")
table([["Tema", "Questões", "Onde caiu", "Peso"],
       ["Remédios constitucionais", "<b>3</b>", "39º (MI), 43º (ação popular), 46º (habeas data)", '<font color="#7A1E2A"><b>ALTA</b></font>'],
       ["Saúde e direitos sociais", "<b>3</b>", "38º (educação), 40º (SUS), 44º (saúde)", '<font color="#7A1E2A"><b>ALTA</b></font>'],
       ["Nacionalidade", "<b>2</b>", "45º (perda), 47º (extradição de naturalizado)", '<font color="#A9874F"><b>MÉDIA A ALTA</b></font>'],
       ["Propriedade (requisição e desapropriação)", "<b>2</b>", "44º e 47º", '<font color="#A9874F"><b>MÉDIA</b></font>'],
       ["Garantias (comunicação da prisão, direito adquirido)", "<b>2</b>", "38º e 41º", '<font color="#A9874F"><b>MÉDIA</b></font>'],
       ["Domicílio e sigilos", "<b>1</b>", "43º (bombeiros sem consentimento)", '<font color="#A9874F"><b>MÉDIA</b></font>'],
       ["Igualdade", "<b>1</b>", "45º (cotas na pós-graduação)", '<font color="#A9874F"><b>MÉDIA</b></font>'],
       ["Liberdades (petição)", "<b>1</b>", "41º (taxa para o direito de petição)", '<font color="#A9874F"><b>MÉDIA</b></font>'],
       ["Liberdade profissional", "<b>1</b>", "42º (músico e conselho)", '<font color="#A9874F"><b>MÉDIA</b></font>']],
      [0.33, 0.12, 0.37, 0.18])
callout("corr", [
    "O levantamento confirma os <b>remédios</b> no topo, mas muda o resto:",
    "- <b>Saúde e direitos sociais</b> empatou com os remédios e sobe para <b>alta</b>.",
    "- <b>Domicílio, igualdade e liberdades</b> caíram uma vez cada nas 10 provas e descem para <b>média</b>. Continuam no guia, porque "
    "a FGV gira entre eles.",
    "- <b>Propriedade</b> (requisição administrativa e desapropriação, art. 5º, XXIV e XXV) caiu 2 vezes e <b>não tem capítulo</b> neste guia. "
    "Leia os dois incisos na Constituição.",
    "Os números vêm da leitura de cada questão (enunciado e alternativas) no acervo público das provas. A classificação por tema é deste guia, e não da FGV: uma questão que mistura dois temas foi contada só no tema central."])
ill("Questões de direitos fundamentais nas 10 últimas provas (38º a 47º)", 168, bars_fn([
    ("Remédios constitucionais", 1.0, OX, "3 questões"),
    ("Saúde e direitos sociais", 1.0, OX, "3 questões"),
    ("Nacionalidade", 2 / 3, GOLD_D, "2 questões"),
    ("Propriedade", 2 / 3, GOLD_D, "2 questões"),
    ("Garantias", 2 / 3, GOLD_D, "2 questões"),
    ("Domicílio, igualdade, liberdades", 1 / 3, HX("#8B8F97"), "1 questão cada"),
    ("Liberdade profissional", 1 / 3, HX("#8B8F97"), "1 questão")], total=1.0),
    caption="Contagem das 60 questões de Constitucional do 38º ao 47º Exame; 16 foram de direitos fundamentais.")

# ---------------------------------------------------------------------
H1("O mapa do Título II", "mapa", kicker="Introdução · Onde está cada direito")
table([["Capítulo do Título II", "Artigos", "O que contém", "Neste guia"],
       ["I · Direitos e deveres individuais e coletivos", "Art. 5º", "Vida, igualdade, liberdades, privacidade, propriedade, garantias e remédios", "Caps. I a VI"],
       ["II · Direitos sociais", "Arts. 6º a 11", "Saúde, educação, trabalho, moradia, previdência", "Cap. VII"],
       ["III · Nacionalidade", "Arts. 12 e 13", "Natos, naturalizados, perda", "Cap. VIII"],
       ["IV · Direitos políticos", "Arts. 14 a 16", "Voto, elegibilidade, inelegibilidade", "Fora deste guia"],
       ["V · Partidos políticos", "Art. 17", "Criação e autonomia dos partidos", "Fora deste guia"]],
      [0.32, 0.13, 0.37, 0.18])
callout("mem", ["O art. 5º tem <b>79 incisos</b>. Ninguém precisa decorar todos: este guia seleciona os que a FGV cobra. Uma dica "
                "de leitura: os incisos andam em blocos (liberdades, privacidade, propriedade, garantias penais, garantias processuais, "
                "remédios). Saber o <b>bloco</b> ajuda a encontrar a resposta."])
