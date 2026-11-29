# -*- coding: utf-8 -*-
# INTRODUÇÃO
opener("§", "Introdução", "Antes de abrir<br/>o dossiê",
       ["Ética Profissional é a matéria que mais vale na 1ª fase: são <b>8 questões</b> das 80, sempre as primeiras da prova. "
        "Quem acerta 7 ou 8 delas começa a prova com 10% do caminho feito.",
        "E é a matéria mais \"decorável\": quase tudo está em três textos curtos, o Estatuto da Advocacia, o Código de Ética "
        "e o Regulamento Geral. A FGV pergunta a letra da norma dentro de uma historinha com um advogado em apuros."],
       [("Como usar este guia", "como-usar"), ("O peso de cada tema na prova", "peso"),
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
desc = {"ex": "uma situação rápida que mostra a regra funcionando.",
        "fgv": "como o tema aparece na prova e a pegadinha mais comum.",
        "corr": "uma correção do seu mapa de estudo ou de um engano comum.",
        "cor": "quando há divergência que a prova explora.",
        "upd": "mudança recente no Estatuto, no Código ou na jurisprudência.",
        "mem": "macetes, siglas e números para decorar.",
        "low": "conteúdo que a OAB quase não cobra, explicado de forma curta."}
for k in ["ex", "fgv", "corr", "cor", "upd", "mem", "low"]:
    edge, bg, label = KIND[k]
    B('<font name="UI-SB" size="7.6" color="%s">%s</font>  —  %s' % (edge, sp(label), desc[k]))
H3("A parte interativa")
B("O <b>sumário</b> e os itens de cada abertura de capítulo são clicáveis. O link <b>SUMÁRIO ↑</b> fica no alto de toda página.")
B("Cada capítulo termina com <b>flashcards</b> em forma de carta de baralho. Toque na carta para ver o verso, no fim do guia.")
callout("key", ["Aviso honesto: os casos práticos e os nomes dos advogados são fictícios, criados para ensinar. Os julgados do STF "
                "são reais e estão contados de forma simplificada. Este guia é material de estudo e não substitui a leitura do "
                "Estatuto e do Código de Ética."])

# ---------------------------------------------------------------------
H1("O peso de cada tema na prova", "peso", kicker="Introdução · Conferência do seu mapa")
P("São <b>8 questões</b> de Ética em toda prova, e a distribuição se repete bastante. O quadro confere os temas que você listou e "
  "mostra onde estão os pontos.")
table([["Tema", "Peso real", "Comentário"],
       ["Honorários", '<font color="#7A1E2A"><b>ALTÍSSIMA</b></font>', "Quase toda prova. Contrato, sucumbência, acordo sem o advogado, quota litis, prescrição."],
       ["Prerrogativas (direitos do advogado)", '<font color="#7A1E2A"><b>ALTÍSSIMA</b></font>', "Busca no escritório, acesso aos autos e ao preso, prisão em flagrante, advogada gestante."],
       ["Infrações e sanções disciplinares", '<font color="#7A1E2A"><b>ALTA</b></font>', "Qual sanção cabe: censura, suspensão ou exclusão. Prescrição e reabilitação."],
       ["Inscrição, incompatibilidade e impedimento", '<font color="#7A1E2A"><b>ALTA</b></font>', "Quem pode advogar, contra quem, e quando a inscrição é cancelada ou licenciada."],
       ["Sociedade de advogados e advogado empregado", '<font color="#7A1E2A"><b>ALTA</b></font>', "Unipessoal, sócios, responsabilidade, conflito de interesses, jornada."],
       ["Publicidade, sigilo e deveres éticos", '<font color="#7A1E2A"><b>ALTA</b></font>', "Provimento 205/2021, captação de clientela, sigilo, pro bono."],
       ["Atividade e mandato", '<font color="#A9874F"><b>MÉDIA</b></font>', "Atos privativos, procuração, renúncia (10 dias), urgência (15 dias)."],
       ["Processo disciplinar", '<font color="#A9874F"><b>MÉDIA</b></font>', "Competência, sigilo, suspensão preventiva, recursos e prazos de 15 dias."],
       ["Organização da OAB e eleições", '<font color="#A9874F"><b>MÉDIA</b></font>', "Órgãos, natureza jurídica (ADI 3026), eleições, quinto constitucional."]],
      [0.37, 0.17, 0.46])
callout("corr", [
    "Seu mapa está completo. Três observações:",
    "- O item <b>\"exigibilidade\"</b> da organização da OAB é, na prova, a <b>elegibilidade</b>: os requisitos para ser candidato nas "
    "eleições da Ordem (art. 63, § 2º). Está no Capítulo VIII.",
    "- <b>\"Lista constitucional\"</b> é a <b>lista sêxtupla do quinto constitucional</b> (art. 94 da Constituição), que a OAB elabora. "
    "Também no Capítulo VIII.",
    "- O <b>advogado empregado</b> mudou bastante com a Lei 14.365/2022 (jornada de 8 horas). Muitos materiais ainda trazem a regra "
    "antiga de 4 horas; aqui está a regra atual.",
    "O peso vem da análise de provas recentes feita por cursos preparatórios, não de estatística oficial da FGV."])
ill("Onde estão as 8 questões de Ética", 168, bars_fn([
    ("Honorários", 1.0, OX, "quase toda prova"),
    ("Prerrogativas", 0.95, OX, "quase toda prova"),
    ("Infrações e sanções", 0.8, OX, "frequente"),
    ("Inscrição e incompatibilidade", 0.75, OX, "frequente"),
    ("Sociedade e advogado empregado", 0.7, OX, "frequente"),
    ("Publicidade, sigilo e deveres", 0.7, OX, "frequente"),
    ("Mandato e processo disciplinar", 0.5, GOLD_D, "reveza"),
    ("Organização da OAB", 0.45, GOLD_D, "reveza")], total=1.0),
    caption="Estimativa a partir das provas recentes. Os dois últimos grupos disputam as vagas que sobram.")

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
