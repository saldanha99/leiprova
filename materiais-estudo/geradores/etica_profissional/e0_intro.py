# -*- coding: utf-8 -*-
# INTRODUÇÃO
opener("§", "Introdução", "Antes de abrir<br/>o dossiê",
       ["Ética Profissional é a matéria que mais vale na 1ª fase: são <b>8 questões</b> das 80, sempre as primeiras da prova. "
        "Quem acerta 7 ou 8 delas começa a prova com 10% do caminho feito.",
        "E é a matéria mais \"decorável\": quase tudo está em três textos curtos, o Estatuto da Advocacia, o Código de Ética "
        "e o Regulamento Geral. A FGV pergunta a letra da norma dentro de uma historinha com um advogado em apuros."],
       [("Como usar este guia", "como-usar"), ("Pequeno dicionário da ética", "dic"), ("O peso de cada tema na prova", "peso"),
        ("As normas da matéria", "mapa")],
       "doc", "Introdução", "intro")

H1("Como usar este guia", "como-usar", kicker="Introdução")
P("Este guia cobre todos os temas que você listou: <b>atividade e mandato</b>, <b>deveres éticos e publicidade</b>, "
  "<b>prerrogativas</b>, <b>inscrição, incompatibilidade e impedimento</b>, <b>sociedade de advogados e advogado empregado</b>, "
  "<b>honorários</b>, <b>infrações, sanções e processo disciplinar</b> e a <b>organização da OAB</b>, com eleições e o quinto "
  "constitucional.", "lead")
P("Cada tema segue a mesma ordem: a <b>ideia simples</b>, a <b>comparação do cotidiano</b>, a <b>regra técnica</b> com o artigo, "
  "o <b>caso prático</b>, o <b>julgado</b> quando existe e, no fim, a caixa que resume tudo:")
callout("fim", ["É o <b>conceito para fechar</b>: uma ou duas frases que resumem o tema inteiro, para você ler de novo na véspera "
                "e levar para a prova."])
H3("A ordem de leitura de cada tema")
N(["<b>O conceito, em palavras simples</b>: o que é e para que serve.",
   "<b>A comparação do cotidiano</b>, na caixa <font name=\"UI-SB\" size=\"7.6\" color=\"#8A6A2F\">%s</font>." % sp("PARA ENTENDER · QUEM É QUEM"),
   "<b>A explicação técnica</b>: o artigo do Estatuto (EAOAB), do Código de Ética (CED) ou do Regulamento Geral (RG).",
   "<b>O caso prático</b>, na caixa <font name=\"UI-SB\" size=\"7.6\" color=\"#24272E\">%s</font>, sempre fictício." % sp("CASO PRÁTICO"),
   "<b>O julgado narrado</b>, na caixa <font name=\"UI-SB\" size=\"7.6\" color=\"#2F4858\">%s</font>." % sp("O STF JÁ DECIDIU"),
   "<b>O conceito para fechar</b>, na caixa <font name=\"UI-SB\" size=\"7.6\" color=\"#7A1E2A\">%s</font>." % sp("CONCEITO PARA FECHAR")])
H3("As outras caixas")
desc = {"pal": "os termos jurídicos traduzidos para o português do dia a dia, com exemplo.",
        "ex": "uma situação rápida que mostra a regra funcionando.",
        "fgv": "como o tema aparece na prova e a pegadinha mais comum.",
        "corr": "uma correção do seu mapa de estudo ou de um engano comum.",
        "cor": "quando há divergência que a prova explora.",
        "upd": "mudança recente no Estatuto, no Código ou na jurisprudência.",
        "mem": "macetes, siglas e números para decorar.",
        "low": "conteúdo que a OAB quase não cobra, explicado de forma curta."}
for k in ["pal", "ex", "fgv", "corr", "cor", "upd", "mem", "low"]:
    edge, bg, label = KIND[k]
    B('<font name="UI-SB" size="7.6" color="%s">%s</font>  —  %s' % (edge, sp(label), desc[k]))
H3("A parte interativa")
B("O <b>sumário</b> e os itens de cada abertura de capítulo são clicáveis. O link <b>SUMÁRIO ↑</b> fica no alto de toda página.")
B("Cada capítulo termina com <b>flashcards</b> em forma de carta de baralho. Toque na carta para ver o verso, no fim do guia.")
callout("key", ["Aviso honesto: os casos práticos e os nomes dos advogados são fictícios, criados para ensinar. Os julgados do STF "
                "são reais e estão contados de forma simplificada. Este guia é material de estudo e não substitui a leitura do "
                "Estatuto e do Código de Ética."])

# ---------------------------------------------------------------------
# ---------------------------------------------------------------------
H1("Pequeno dicionário da ética", "dic", kicker="Introdução · Para quem está vendo a Ética Profissional pela primeira vez")
P("A Ética Profissional tem vocabulário próprio, e muita questão derruba o candidato só porque ele não entendeu uma palavra. Leia esta "
  "página antes de começar e volte a ela sempre que um termo travar a leitura.", "lead")
table([["Termo", "O que quer dizer", "Exemplo"],
       ["<b>EAOAB</b> / <b>CED</b> / <b>RG</b>", "Estatuto da Advocacia (Lei 8.906/1994) / Código de Ética e Disciplina / Regulamento Geral", "A renúncia está no EAOAB e no CED"],
       ["<b>Seccional</b> / <b>Subseção</b>", "A OAB de cada Estado / a unidade da OAB numa cidade ou região", "OAB-SP; Subseção de Campinas"],
       ["<b>Procuração</b> (mandato)", "O documento em que o cliente <b>dá poderes</b> ao advogado para agir em seu nome", "\"Outorgo ao Dr. Paulo poderes para o foro em geral\""],
       ["<b>Substabelecer</b>", "O advogado <b>passa os poderes</b> da procuração a outro advogado", "Paulo substabelece a Lúcia para uma audiência"],
       ["<b>Renúncia</b> / <b>revogação</b>", "Renúncia: o <b>advogado</b> deixa o caso. Revogação: o <b>cliente</b> dispensa o advogado", "O cliente troca de advogado"],
       ["<b>Sigilo profissional</b>", "O dever de <b>guardar segredo</b> sobre o que soube do cliente", "O advogado não conta à polícia o que o cliente confessou"],
       ["<b>Captação de clientela</b>", "<b>Atrair clientes</b> de forma proibida, mercantilizando a advocacia", "Pagar comissão ao enfermeiro que indica acidentados"],
       ["<b>Prerrogativa</b>", "Direito do advogado que existe para <b>proteger o cliente</b> e a defesa", "Falar reservadamente com o preso"],
       ["<b>Desagravo</b>", "Ato público em que a OAB <b>defende</b> o advogado ofendido no exercício da profissão", "Juiz humilha advogado em audiência"],
       ["<b>Incompatibilidade</b> / <b>impedimento</b>", "Proibição <b>total</b> de advogar / proibição <b>parcial</b>", "Juiz é incompatível; servidor é impedido contra quem o paga"],
       ["<b>Honorários de sucumbência</b>", "Pagos por <b>quem perde</b> o processo ao <b>advogado</b> de quem ganha", "O réu perde e paga 10% ao advogado do autor"],
       ["<b>Quota litis</b>", "Honorário cobrado como <b>percentual</b> do que o cliente ganhar", "\"30% do que você receber na ação\""],
       ["<b>TED</b>", "<b>Tribunal de Ética e Disciplina</b>: o órgão da OAB que julga as infrações", "TED da OAB-RJ julga a falta do advogado"],
       ["<b>Censura</b> / <b>suspensão</b> / <b>exclusão</b>", "As sanções, da mais leve à mais grave", "Exclusão: o advogado perde a inscrição"],
       ["<b>Quinto constitucional</b>", "As vagas dos tribunais reservadas a <b>advogados</b> e membros do MP", "Um advogado vira desembargador"]],
      [0.24, 0.46, 0.30])
callout("pal", ["Ao longo do guia, a caixa <b>EM PALAVRAS SIMPLES</b> repete essa tradução no ponto em que o termo aparece, sempre com um "
                "exemplo. Se a regra técnica parecer difícil, leia primeiro essa caixa e só depois volte à regra."])
H1("O peso de cada tema na prova", "peso", kicker="Introdução · Levantamento das 10 últimas provas")
P("Para medir o peso de cada tema, foram lidas as <b>80 questões</b> de Ética das <b>10 últimas provas</b> da 1ª fase, do <b>38º ao "
  "47º Exame</b> (julho de 2023 a setembro de 2026). A prova é a mesma no Brasil inteiro, e são <b>8 questões</b> de Ética em toda prova "
  "(as de número 1 a 8).")
table([["Tema", "Questões", "Provas", "Peso"],
       ["Inscrição, incompatibilidade e impedimento", "<b>16</b>", "10 de 10", '<font color="#7A1E2A"><b>ALTÍSSIMA</b></font>'],
       ["Publicidade, sigilo e deveres éticos", "<b>15</b>", "9 de 10", '<font color="#7A1E2A"><b>ALTÍSSIMA</b></font>'],
       ["Prerrogativas (direitos do advogado)", "<b>12</b>", "9 de 10", '<font color="#7A1E2A"><b>ALTÍSSIMA</b></font>'],
       ["Sociedade de advogados e advogado empregado", "<b>10</b>", "8 de 10", '<font color="#7A1E2A"><b>ALTA</b></font>'],
       ["Atividade e mandato (atos privativos, procuração, urgência)", "<b>7</b>", "6 de 10", '<font color="#A9874F"><b>MÉDIA</b></font>'],
       ["Honorários", "<b>6</b>", "6 de 10", '<font color="#A9874F"><b>MÉDIA</b></font>'],
       ["Infrações e sanções (inclui reabilitação)", "<b>6</b>", "6 de 10", '<font color="#A9874F"><b>MÉDIA</b></font>'],
       ["Processo disciplinar (inclui suspensão preventiva)", "<b>6</b>", "5 de 10", '<font color="#A9874F"><b>MÉDIA</b></font>'],
       ["Organização da OAB, eleições e quinto", "<b>2</b>", "2 de 10", '<font color="#8A8E96"><b>BAIXA</b></font>']],
      [0.5, 0.13, 0.15, 0.22])
callout("fgv", [
    "<b>Os assuntos que mais se repetiram:</b>",
    "- <b>Incompatibilidade e impedimento de quem assume cargo</b> (deputado, prefeito, procurador-geral, tabelião, policial, diretor de "
    "estatal): 8 vezes. É o tema número um da matéria.",
    "- <b>Advogada gestante, lactante ou que deu à luz</b>: 4 vezes (38º, 40º, 45º e 46º).",
    "- <b>Colaboração premiada contra o próprio cliente</b> e <b>dever de depor como testemunha</b>: 5 vezes, somando as duas.",
    "- <b>Publicidade conjunta com outra profissão</b> (médico, contador, consultor, construtor): 4 vezes.",
    "- <b>Suspensão preventiva</b> no processo disciplinar: 2 vezes (38º e 44º)."])
callout("corr", [
    "Aqui o levantamento <b>muda a ordem</b> da estimativa anterior:",
    "- <b>Honorários</b> não é o campeão: caiu em 6 das 10 provas, uma vez em cada. Passa de altíssima para <b>média</b>.",
    "- Os campeões são <b>inscrição, incompatibilidade e impedimento</b> (16) e <b>publicidade, sigilo e deveres</b> (15), seguidos das "
    "<b>prerrogativas</b> (12).",
    "- Somadas, as questões de <b>disciplina</b> (infrações, sanções e processo disciplinar) chegam a 12. Estude os dois capítulos juntos.",
    "Os números vêm da leitura de cada questão (enunciado e alternativas) no acervo público das provas. A classificação por tema é deste guia, e não da FGV: uma questão que mistura dois temas foi contada só no tema central."])
ill("Questões de Ética nas 10 últimas provas (38º a 47º)", 168, bars_fn([
    ("Inscrição e incompatibilidade", 1.0, OX, "16 questões"),
    ("Publicidade, sigilo e deveres", 15 / 16, OX, "15 questões"),
    ("Prerrogativas", 12 / 16, OX, "12 questões"),
    ("Sociedade e advogado empregado", 10 / 16, OX, "10 questões"),
    ("Atividade e mandato", 7 / 16, GOLD_D, "7 questões"),
    ("Honorários", 6 / 16, GOLD_D, "6 questões"),
    ("Infrações e processo disciplinar", 12 / 16, GOLD_D, "6 + 6 questões"),
    ("Organização da OAB", 2 / 16, HX("#8B8F97"), "2 questões")], total=1.0),
    caption="Contagem das 80 questões do 38º ao 47º Exame, pelo tema central de cada uma.")

# ---------------------------------------------------------------------
H1("As normas da matéria", "mapa", kicker="Introdução · Onde está cada regra")
table([["Norma", "Sigla neste guia", "O que contém"],
       ["Lei 8.906/1994, o Estatuto da Advocacia e da OAB", "<b>EAOAB</b>", "Atividade, direitos, inscrição, sociedade, honorários, infrações, sanções, órgãos e eleições"],
       ["Código de Ética e Disciplina, de 2015", "<b>CED</b>", "Relação com o cliente, sigilo, publicidade, honorários, pro bono e o processo disciplinar em detalhe"],
       ["Regulamento Geral do Estatuto", "<b>RG</b>", "Detalhes: desagravo, estagiário, efetivo exercício, eleições"],
       ["Provimento 205/2021 do Conselho Federal", "<b>Prov. 205</b>", "Publicidade e marketing jurídico, inclusive nas redes sociais"],
       ["Constituição, art. 133 e art. 94", "<b>CF</b>", "Advogado indispensável à justiça; quinto constitucional"]],
      [0.4, 0.17, 0.43])
callout("upd", [
    "<b>O que mudou recentemente</b>, e entra na prova:",
    "- <b>Lei 14.365/2022</b>: a maior reforma do Estatuto. Jornada do advogado empregado, busca no escritório, bloqueio de bens e "
    "honorários, sociedade de advogados, crime de violação de prerrogativas com pena de 2 a 4 anos.",
    "- <b>Lei 14.612/2023</b>: o assédio moral, o assédio sexual e a discriminação viraram infração disciplinar (art. 34, XXX).",
    "- <b>Lei 15.472/2026</b> (julho de 2026): todos os honorários, inclusive os contratuais, têm <b>natureza alimentar</b>. "
    "É anterior ao edital (21/09/2026), por isso pode ser cobrada.",
    "- <b>Lei 15.511/2026</b> (21/09/2026, mesmo dia do edital): mexe na diretoria do Conselho Federal. Tema de baixa chance; "
    "veja o Capítulo VIII."])
callout("mem", ["Para a prova, a regra de ouro: quando a pergunta trouxer um número (10 dias, 15 dias, 2/3, 5 causas, 3 anos), "
                "ele quase sempre está no Estatuto. A FGV troca o número para pegar você. O Capítulo IX traz todos juntos."])
