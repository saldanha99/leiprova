# -*- coding: utf-8 -*-
# INTRODUÇÃO
opener("§", "Introdução", "Antes de abrir<br/>o dossiê",
       ["O Juizado Especial Criminal é a porta de entrada dos crimes pequenos: ameaça, lesão leve, dano, injúria, contravenções. "
        "Em vez de punir a qualquer custo, ele tenta primeiro <b>resolver por acordo</b>: indenizar a vítima, cumprir uma pena "
        "alternativa ou suspender o processo.",
        "Na prova, a FGV cobra três coisas: o <b>recurso</b> no Juizado (apelação em 10 dias, já com as razões), quando um caso "
        "<b>entra ou não</b> no Juizado (inclusive a Lei Maria da Penha) e os <b>acordos</b> da Lei 9.099."],
       [("Como usar este guia", "como-usar"), ("Pequeno dicionário do Juizado", "dic"), ("O peso do tema na prova", "peso"),
        ("O caminho de um caso no Juizado", "mapa")],
       "table", "Introdução", "intro")

H1("Como usar este guia", "como-usar", kicker="Introdução")
P("Este guia cobre o material que você enviou sobre os <b>Juizados Especiais Criminais</b>: princípios, competência, as medidas "
  "despenalizadoras (composição dos danos, transação penal e suspensão condicional do processo), o rito sumaríssimo e os recursos. "
  "A lei e a jurisprudência foram conferidas até a data do edital do 48º Exame.", "lead")
P("Cada tema segue a mesma ordem: a <b>regra</b> com o artigo, a tradução <b>em palavras simples</b>, a <b>comparação do cotidiano</b>, "
  "o <b>caso prático</b>, o <b>julgado</b> e, no fim, a caixa que resume tudo:")
callout("fim", ["É o <b>conceito para fechar</b>: uma ou duas frases que resumem o tema inteiro, para você ler de novo na véspera "
                "e levar para a prova."])
H3("As caixas do guia")
desc = {"pal": "os termos jurídicos traduzidos para o português do dia a dia, com exemplo.",
        "ana": "a comparação do cotidiano, com cada personagem entre aspas.",
        "caso": "um caso fictício, no formato das questões da FGV. O CASO-GUIA acompanha Lúcia e Rafael do começo ao fim.",
        "stf": "o julgado narrado: o conflito e o que o tribunal decidiu.",
        "fgv": "como o tema aparece na prova e a pegadinha mais comum.",
        "corr": "uma correção ou complemento ao material.",
        "cor": "quando há divergência que a prova explora.",
        "upd": "mudança recente na lei ou na jurisprudência.",
        "mem": "macetes, siglas e números para decorar.",
        "low": "conteúdo que a OAB quase não cobra, explicado de forma curta."}
for k in ["pal", "ana", "caso", "stf", "fgv", "corr", "cor", "upd", "mem", "low"]:
    edge, bg, label = KIND[k]
    B('<font name="UI-SB" size="7.6" color="%s">%s</font>  —  %s' % (edge, sp(label), desc[k]))
H3("A parte interativa")
B("O <b>sumário</b> e os itens de cada abertura de capítulo são clicáveis. O link <b>SUMÁRIO ↑</b> fica no alto de toda página.")
B("Cada capítulo termina com <b>flashcards</b> em forma de carta de baralho. Toque na carta para ver o verso, no fim do guia.")
callout("key", ["Aviso honesto: os casos práticos são fictícios, criados para ensinar. Os julgados são reais e estão contados de forma "
                "simplificada. Este guia é material de estudo e não substitui a leitura da Lei 9.099/1995 (arts. 60 a 92)."])

# ---------------------------------------------------------------------
H1("Pequeno dicionário do Juizado", "dic", kicker="Introdução · Para quem está vendo o processo penal pela primeira vez")
P("O Juizado tem vocabulário próprio. Leia esta página antes de começar e volte a ela sempre que um termo travar a leitura.", "lead")
table([["Termo", "O que quer dizer", "Exemplo"],
       ["<b>Infração de menor potencial ofensivo</b>", "Os crimes \"pequenos\": toda <b>contravenção</b> e todo crime com pena <b>máxima</b> de até <b>2 anos</b>", "Ameaça (até 6 meses); lesão corporal leve (até 1 ano)"],
       ["<b>Contravenção penal</b>", "Infração mais leve que o crime, prevista em lei própria (Decreto-lei 3.688/1941)", "Vias de fato: empurrão sem deixar lesão"],
       ["<b>Autor do fato</b>", "Como o Juizado chama o suspeito antes de haver processo. Só vira <b>acusado</b> depois da denúncia", "\"O autor do fato foi encaminhado ao Juizado\""],
       ["<b>Termo circunstanciado</b> (TC)", "Um registro <b>simples</b> do fato, feito pela polícia no lugar do inquérito", "Nomes, versão de cada um, testemunhas"],
       ["<b>Audiência preliminar</b>", "A primeira audiência, <b>antes</b> de existir processo, para tentar o acordo", "Juiz ou conciliador, MP, autor e vítima à mesa"],
       ["<b>Composição dos danos civis</b>", "Acordo de <b>indenização</b> entre o autor do fato e a vítima", "\"Pago R$ 1.500 pelo conserto\""],
       ["<b>Transação penal</b>", "Acordo entre o <b>MP</b> e o autor do fato: ele cumpre <b>já</b> uma pena alternativa e <b>não há processo</b>", "Pagar duas cestas básicas a uma entidade"],
       ["<b>Suspensão condicional do processo</b>", "O processo <b>começa</b>, mas fica <b>parado</b> de 2 a 4 anos; cumpridas as condições, acaba sem condenação", "Comparecer ao fórum todo mês por 2 anos"],
       ["<b>Medidas despenalizadoras</b>", "O nome técnico desses acordos: evitam que se chegue a uma pena de prisão", "Composição, transação e suspensão"],
       ["<b>Representação</b>", "A <b>autorização</b> da vítima para que o MP possa agir em certos crimes", "Na lesão leve, a vítima precisa representar"],
       ["<b>Ação privada</b> / <b>queixa</b>", "Crimes em que quem acusa é a própria <b>vítima</b>, por advogado; a peça de acusação se chama queixa", "Injúria, dano simples"],
       ["<b>Rito sumaríssimo</b>", "O procedimento do Juizado: tudo numa audiência só, de forma oral", "Denúncia oral, defesa, provas e sentença no mesmo dia"],
       ["<b>Turma Recursal</b>", "Quem julga os recursos do Juizado: <b>três juízes de 1º grau</b>, e não desembargadores", "A apelação do Juizado sobe à Turma Recursal"],
       ["<b>Homologar</b>", "O juiz <b>confere e aprova</b> o acordo, dando-lhe força de decisão", "\"Homologo a composição\""],
       ["<b>Extinção da punibilidade</b>", "O Estado <b>perde o direito de punir</b> aquele fato", "Feito o acordo na ação privada, o caso termina"]],
      [0.25, 0.47, 0.28])
callout("pal", ["Ao longo do guia, a caixa <b>EM PALAVRAS SIMPLES</b> repete essa tradução no ponto em que o termo aparece, sempre com um "
                "exemplo. Se a regra técnica parecer difícil, leia primeiro essa caixa e só depois volte à regra."])

# ---------------------------------------------------------------------
H1("O peso do tema na prova", "peso", kicker="Introdução · Levantamento das 10 últimas provas")
P("Para medir o peso de cada tema, foram lidas as questões de <b>Direito Penal</b> e de <b>Processo Penal</b> das <b>10 últimas provas</b> "
  "da 1ª fase, do <b>38º ao 47º Exame</b> (julho de 2023 a setembro de 2026). A prova é a mesma no Brasil inteiro: o Exame de Ordem é "
  "unificado. São 6 questões de cada matéria por prova, 120 questões no total.")
B("O Juizado foi o <b>ponto central de 8 dessas 120 questões</b> e apareceu em <b>6 das 10 provas</b> (38º, 40º, 41º, 43º, 44º e 46º).")
B("Em outras <b>6 questões</b>, a Lei 9.099 apareceu como <b>alternativa</b>, quase sempre a suspensão condicional do processo, e era "
  "preciso conhecer a regra para eliminá-la (38º, 39º, 40º e 47º).")
table([["Tema", "Questões", "Onde caiu", "Peso"],
       ["<b>Recurso no Juizado</b> (apelação em 10 dias)", "<b>4</b>", "40º, 41º, 44º, 46º", '<font color="#7A1E2A"><b>ALTÍSSIMA</b></font>'],
       ["<b>Lei Maria da Penha afasta a Lei 9.099</b>", "<b>2</b> (+2 limítrofes)", "43º, 44º; como alternativa no 38º e 40º", '<font color="#7A1E2A"><b>ALTA</b></font>'],
       ["<b>Suspensão condicional do processo</b>", "<b>0</b> (+4 limítrofes)", "alternativa a eliminar no 38º, 39º (2) e 47º", '<font color="#7A1E2A"><b>ALTA</b></font>'],
       ["<b>Menor potencial ofensivo</b> e competência", "<b>1</b>", "40º (lesão corporal culposa do médico)", '<font color="#7A1E2A"><b>ALTA</b></font>'],
       ["<b>Citação</b> e rito sumaríssimo", "<b>1</b>", "38º (citação do querelado)", '<font color="#A9874F"><b>MÉDIA</b></font>'],
       ["<b>Transação penal</b>", "<b>0</b>", "não foi o ponto central; é base dos outros temas", '<font color="#A9874F"><b>MÉDIA</b></font>'],
       ["<b>Composição dos danos</b> e representação", "<b>0</b>", "não foi o ponto central", '<font color="#A9874F"><b>MÉDIA</b></font>'],
       ["Termo circunstanciado, flagrante e princípios", "<b>0</b>", "não caíram", '<font color="#6B6F78"><b>BAIXA</b></font>']],
      [0.36, 0.17, 0.31, 0.16])
callout("fgv", [
    "<b>O padrão mais forte:</b> o <b>recurso no Juizado</b>. Nas 4 questões, a resposta foi a <b>apelação</b>, em <b>10 dias</b>, com as razões "
    "juntas, dirigida à <b>Turma Recursal</b> (Lei 9.099, art. 82). As alternativas erradas: RESE, recurso inominado, carta testemunhável e "
    "apelação em 5 + 8 dias.",
    "- Três dessas questões foram sobre a <b>rejeição da queixa ou da denúncia</b> (40º, 44º e 46º); uma, sobre a <b>sentença</b> (41º, desacato).",
    "- São as mesmas questões contadas no guia 08 (Recursos no Processo Penal), porque o tema é a fronteira entre os dois assuntos."])
callout("corr", [
    "<b>Como ler esta contagem.</b> \"Limítrofe\" é a questão em que a Lei 9.099 aparece, mas o ponto central é outro (dosimetria, prisão, "
    "ANPP). A classificação por tema é deste guia, e não da FGV. Os números vêm da leitura das questões (enunciado e alternativas) no "
    "acervo público das provas.",
    "- Transação e composição <b>não</b> foram o ponto central nas 10 provas, mas sustentam os temas que caíram: quem não entende a "
    "transação não entende por que a Lei Maria da Penha a proíbe. Por isso ficam como média, e não baixa."])
ill("Questões de Juizado nas 10 últimas provas (38º a 47º)", 165, bars_fn([
    ("Recurso no Juizado", 4 / 4, OX, "4 questões"),
    ("Lei Maria da Penha", 2 / 4, OX, "2 (+2 limítrofes)"),
    ("Menor potencial ofensivo", 1 / 4, OX, "1 questão"),
    ("Citação e rito", 1 / 4, GOLD_D, "1 questão"),
    ("Suspensão do processo", 0.05, OX, "4 vezes como alternativa"),
    ("Transação e composição", 0.03, GOLD_D, "nenhuma central")], total=1.0),
    caption="Contagem das questões cujo ponto central é o Juizado. Fonte: provas do 38º ao 47º Exame (Penal e Processo Penal).")

# ---------------------------------------------------------------------
H1("O caminho de um caso no Juizado", "mapa", kicker="Introdução · Do fato à Turma Recursal")
P("Antes dos detalhes, veja o caminho inteiro. O Juizado tem uma lógica de <b>escada de acordos</b>: a cada degrau, se houver acordo, o "
  "caso termina ali; se não houver, desce para o próximo.")
ill("Do fato ao recurso", 150, steps([
    ("Fato", "crime pequeno"),
    ("Termo circunstanciado", "a polícia registra"),
    ("Audiência preliminar", "composição e transação"),
    ("Denúncia oral", "se não houve acordo"),
    ("Audiência e sentença", "tudo no mesmo ato"),
    ("Apelação", "10 dias, Turma Recursal")], phases=[(0, 1, "fase policial"), (2, 2, "acordos"), (3, 4, "processo"), (5, 5, "recurso")]),
    caption="Em cada degrau há uma chance de o caso terminar sem condenação.")
table([["Degrau", "O acordo possível", "Quem faz", "Onde está"],
       ["Antes do processo", "<b>Composição dos danos civis</b>", "Autor do fato e vítima", "Lei 9.099, arts. 72 a 74"],
       ["Antes do processo", "<b>Transação penal</b>", "MP (ou querelante) e autor do fato", "Lei 9.099, art. 76"],
       ["Com a denúncia", "<b>Suspensão condicional do processo</b>", "MP e acusado", "Lei 9.099, art. 89"],
       ["Sem acordo", "Processo pelo <b>rito sumaríssimo</b> e sentença", "Juiz", "Lei 9.099, arts. 77 a 83"]],
      [0.2, 0.33, 0.27, 0.2])
callout("caso", ["Num sábado, no estacionamento de um supermercado, <b>Rafael</b> discute com <b>Lúcia</b> por causa de uma vaga. Ele a empurra, "
                 "causando um corte leve no braço (<b>lesão corporal leve</b>, art. 129 do CP: detenção de 3 meses a 1 ano), e chuta o "
                 "retrovisor do carro dela (<b>dano simples</b>, art. 163: detenção de 1 a 6 meses, ou multa). A Polícia Militar chega.",
                 "Os dois crimes têm pena máxima de até 2 anos: são de <b>menor potencial ofensivo</b> e vão para o Juizado. Nos próximos "
                 "capítulos, você vai acompanhar o que acontece com Rafael em cada degrau."], title="CASO-GUIA · LÚCIA × RAFAEL")
callout("mem", ["Regra de bolso: pena <b>máxima</b> até <b>2 anos</b> → Juizado e transação. Pena <b>mínima</b> até <b>1 ano</b> → suspensão "
                "do processo, dentro ou fora do Juizado. Violência doméstica contra a mulher → <b>nada</b> da Lei 9.099. Recurso do Juizado → "
                "<b>apelação em 10 dias</b>, com razões, à Turma Recursal."])
