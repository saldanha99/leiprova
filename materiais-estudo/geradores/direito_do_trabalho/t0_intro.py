# -*- coding: utf-8 -*-
# INTRODUÇÃO
opener("§", "Introdução", "Antes de abrir<br/>o dossiê",
       ["O Direito do Trabalho regula uma relação desigual: de um lado, quem tem a empresa e o dinheiro; do outro, quem só tem "
        "o próprio tempo para vender. Quase toda regra da CLT existe para equilibrar essa balança.",
        "Este guia vai direto aos temas que a FGV mais cobra, com a mesma explicação em camadas dos guias anteriores: "
        "a ideia simples, a comparação do dia a dia, a regra técnica, o caso e o julgado."],
       [("Como usar este guia", "como-usar"), ("Pequeno dicionário do trabalho", "dic"), ("O peso de cada tema na prova", "peso"),
        ("O que mudou em 2026 e não cai no 48º Exame", "mudou")],
       "doc", "Introdução", "intro")

H1("Como usar este guia", "como-usar", kicker="Introdução")
P("Este guia cobre os temas de <b>direito material do trabalho</b> que você listou, na ordem em que eles costumam aparecer "
  "na vida de um contrato: a jornada, o contrato e as suas modalidades, o salário, as pausas do contrato, as garantias de emprego, "
  "o fim do contrato, a prescrição, a responsabilidade das empresas e, por último, o direito coletivo. O processo do trabalho "
  "fica de fora: ele é outra disciplina, com as suas próprias 5 questões.", "lead")
P("O texto é <b>objetivo</b>: cada tema traz o conceito, a explicação e o que a FGV cobra. Mas objetivo não quer dizer seco. "
  "Os temas mais importantes continuam explicados em camadas, porque Direito do Trabalho é uma matéria de <b>números e exceções</b> "
  "(2 anos, 5 anos, 30 dias, 40%, 11 horas…), e número decorado sem sentido some da memória na hora da prova.")
H3("A ordem de leitura de cada tema")
N(["<b>O conceito, em palavras simples</b>: o que é e para que serve.",
   "<b>A comparação do cotidiano</b>, na caixa <font name=\"UI-SB\" size=\"7.6\" color=\"#8A6A2F\">%s</font>, "
   "com cada personagem entre aspas: \"o dono da padaria\" é o empregador, \"o padeiro\" é o empregado." % sp("PARA ENTENDER · QUEM É QUEM"),
   "<b>A explicação técnica</b>: o artigo da CLT, os prazos, os percentuais e as exceções.",
   "<b>O caso prático</b>, na caixa <font name=\"UI-SB\" size=\"7.6\" color=\"#24272E\">%s</font>, às vezes fictício (e avisado)." % sp("CASO PRÁTICO"),
   "<b>O julgado narrado</b>, na caixa <font name=\"UI-SB\" size=\"7.6\" color=\"#2F4858\">%s</font> (ou <b>O TST JÁ DECIDIU</b>): "
   "qual era o conflito e o que o tribunal decidiu." % sp("O STF JÁ DECIDIU"),
   "<b>As correntes</b>, na caixa <font name=\"UI-SB\" size=\"7.6\" color=\"#5E4B7A\">%s</font>, quando há divergência que a prova explora." % sp("CORRENTES DE ENTENDIMENTO")])
H3("As outras caixas")
desc = {"pal": "os termos jurídicos traduzidos para o português do dia a dia, com exemplo.",
        "key": "o ponto central do tema, a frase que você leva para a prova.",
        "ex": "uma situação rápida que mostra a regra funcionando.",
        "fgv": "como o tema aparece na prova e a pegadinha mais comum.",
        "corr": "uma correção do seu mapa de estudo ou de um engano comum.",
        "upd": "mudança de 2026 na lei ou na jurisprudência.",
        "mem": "macetes, siglas e números para decorar.",
        "low": "conteúdo que a OAB quase não cobra, explicado de forma curta."}
for k in ["pal", "key", "ex", "fgv", "corr", "upd", "mem", "low"]:
    edge, bg, label = KIND[k]
    B('<font name="UI-SB" size="7.6" color="%s">%s</font>  —  %s' % (edge, sp(label), desc[k]))
H3("A parte interativa")
B("O <b>sumário</b> e os itens de cada abertura de capítulo são clicáveis. O link <b>SUMÁRIO ↑</b> fica no alto de toda página.")
B("Cada capítulo termina com <b>flashcards</b> em forma de carta de baralho. Toque na carta para ver o verso, no fim do guia.")
callout("key", ["Aviso honesto: leis e julgados mudam. Os casos marcados como fictícios foram criados para ensinar; os julgados do STF "
                "e do TST são reais e estão contados de forma simplificada. Este guia é material de estudo e não substitui a leitura da CLT."])

# ---------------------------------------------------------------------
# ---------------------------------------------------------------------
H1("Pequeno dicionário do trabalho", "dic", kicker="Introdução · Para quem está vendo o Direito do Trabalho pela primeira vez")
P("O Direito do Trabalho tem vocabulário próprio, e muita questão derruba o candidato só porque ele não entendeu uma palavra. Leia esta "
  "página antes de começar e volte a ela sempre que um termo travar a leitura.", "lead")
table([["Termo", "O que quer dizer", "Exemplo"],
       ["<b>Empregado</b> / <b>empregador</b>", "Quem trabalha com carteira, sob ordens e com salário / a empresa ou pessoa que contrata e dirige", "A caixa do supermercado e o supermercado"],
       ["<b>Jornada</b>", "O tempo de trabalho por dia ou por semana", "8 horas por dia, 44 por semana"],
       ["<b>Hora extra</b>", "Hora trabalhada <b>além da jornada</b>, paga com pelo menos <b>50% a mais</b>", "Ficou 1 hora a mais para fechar o caixa"],
       ["<b>Banco de horas</b>", "Trocar a hora extra por <b>folga</b>, em vez de receber em dinheiro", "Trabalhou 2 horas a mais na segunda, sai 2 horas mais cedo na sexta"],
       ["<b>Intervalo intrajornada</b> / <b>interjornada</b>", "Pausa <b>dentro</b> do dia (almoço) / descanso <b>entre</b> um dia e outro (11 horas)", "1 hora de almoço; saiu às 22h, só volta às 9h"],
       ["<b>DSR</b>", "<b>Descanso semanal remunerado</b>: a folga de 24 horas na semana, de preferência no domingo", "Folga paga no domingo"],
       ["<b>Salário</b> / <b>remuneração</b>", "Salário: o que o <b>empregador</b> paga. Remuneração: salário <b>mais as gorjetas</b> de terceiros", "O garçom recebe salário e gorjetas"],
       ["<b>Verbas rescisórias</b>", "Os valores pagos quando o contrato <b>termina</b>", "Saldo de salário, férias, 13º, aviso prévio"],
       ["<b>Justa causa</b>", "Dispensa por <b>falta grave</b> do empregado, que perde a maior parte das verbas", "Empregado flagrado furtando o estoque"],
       ["<b>Rescisão indireta</b>", "A \"justa causa\" do <b>empregador</b>: o empregado sai e recebe tudo", "Salário atrasado por meses"],
       ["<b>Aviso prévio</b>", "A comunicação antecipada do fim do contrato: no mínimo <b>30 dias</b>", "\"Seu último dia será 30/06\""],
       ["<b>FGTS</b>", "Poupança obrigatória: o empregador deposita <b>8%</b> do salário todo mês numa conta do empregado", "Saque na dispensa sem justa causa, com multa de 40%"],
       ["<b>Garantia provisória</b> (estabilidade)", "Período em que o empregado <b>não pode ser dispensado</b> sem justa causa", "Gestante, até 5 meses após o parto"],
       ["<b>Prescrição</b>", "O prazo para cobrar direitos na Justiça: <b>2 anos</b> após sair, alcançando os <b>últimos 5 anos</b>", "Saiu em 2026, processa até 2028"],
       ["<b>Convenção</b> / <b>acordo coletivo</b>", "Norma negociada: sindicato com sindicato / sindicato com <b>uma empresa</b>", "Convenção dos comerciários de uma cidade"]],
      [0.24, 0.46, 0.30])
callout("pal", ["Ao longo do guia, a caixa <b>EM PALAVRAS SIMPLES</b> repete essa tradução no ponto em que o termo aparece, sempre com um "
                "exemplo. Se a regra técnica parecer difícil, leia primeiro essa caixa e só depois volte à regra."])
H1("O peso de cada tema na prova", "peso", kicker="Introdução · Levantamento das 10 últimas provas")
P("Para medir o peso de cada tema, foram lidas as <b>50 questões</b> de Direito do Trabalho das <b>10 últimas provas</b> da 1ª fase, "
  "do <b>38º ao 47º Exame</b> (julho de 2023 a setembro de 2026). A prova é a mesma no Brasil inteiro, e a matéria tem <b>5 questões</b> "
  "em toda prova. Com tão poucas questões, a FGV <b>gira</b> entre os assuntos.")
table([["Tema", "Questões", "Provas", "Peso"],
       ["Jornada e descanso (intervalos, férias, banco de horas, tempo à disposição)", "<b>9</b>", "6 de 10", '<font color="#7A1E2A"><b>ALTÍSSIMA</b></font>'],
       ["Proteção e estabilidade (gestante, acidentado, menor, discriminação)", "<b>8</b>", "6 de 10", '<font color="#7A1E2A"><b>ALTA</b></font>'],
       ["Rescisão, verbas, quitação e FGTS", "<b>7</b>", "5 de 10", '<font color="#7A1E2A"><b>ALTA</b></font>'],
       ["Contrato e modalidades (doméstico, rural, estágio, teletrabalho, temporário)", "<b>6</b>", "5 de 10", '<font color="#7A1E2A"><b>ALTA</b></font>'],
       ["Remuneração (equiparação, utilidades, substituição, descontos)", "<b>6</b>", "4 de 10", '<font color="#A9874F"><b>MÉDIA A ALTA</b></font>'],
       ["Suspensão, interrupção e licenças", "<b>6</b>", "4 de 10", '<font color="#A9874F"><b>MÉDIA A ALTA</b></font>'],
       ["Direito coletivo (negociado × legislado, vigência)", "<b>3</b>", "3 de 10", '<font color="#A9874F"><b>MÉDIA</b></font>'],
       ["Prescrição", "<b>3</b>", "3 de 10", '<font color="#A9874F"><b>MÉDIA</b></font>'],
       ["Responsabilidade (grupo econômico, sócio retirante)", "<b>2</b>", "2 de 10", '<font color="#8A8E96"><b>BAIXA A MÉDIA</b></font>']],
      [0.5, 0.13, 0.15, 0.22])
callout("fgv", [
    "<b>Os assuntos que mais se repetiram:</b>",
    "- <b>Gestante</b>: 3 vezes (estabilidade sem ciência do empregador, estagiária e aprendiz, afastamento da insalubridade).",
    "- <b>Teletrabalho</b>: 3 vezes (40º, 41º e 45º), duas delas com estagiário ou aprendiz.",
    "- <b>Equiparação salarial</b>: 2 vezes (46º e 47º), e mais uma no Processo do Trabalho (ônus da prova, 44º).",
    "- <b>Intervalos</b>: 3 vezes (bancário, jornada até 6 horas, redução por norma coletiva)."])
callout("corr", [
    "O levantamento confirma a jornada como campeã. Dois ajustes: <b>proteção e estabilidade</b> sobe para o segundo lugar, e "
    "<b>suspensão e interrupção</b> (afastamentos, faltas justificadas, serviço militar, processo criminal) apareceu 6 vezes e sobe para "
    "média a alta. Responsabilidade caiu para o fim da fila.",
    "Os números vêm da leitura de cada questão (enunciado e alternativas) no acervo público das provas. A classificação por tema é deste guia, e não da FGV: uma questão que mistura dois temas foi contada só no tema central."])
ill("Questões de Direito do Trabalho nas 10 últimas provas (38º a 47º)", 168, bars_fn([
    ("Jornada e descanso", 1.0, OX, "9 questões"),
    ("Proteção e estabilidade", 8 / 9, OX, "8 questões"),
    ("Rescisão e FGTS", 7 / 9, OX, "7 questões"),
    ("Contrato e modalidades", 6 / 9, OX, "6 questões"),
    ("Remuneração", 6 / 9, GOLD_D, "6 questões"),
    ("Suspensão e interrupção", 6 / 9, GOLD_D, "6 questões"),
    ("Coletivo e prescrição", 6 / 9, HX("#8B8F97"), "3 + 3 questões"),
    ("Responsabilidade", 2 / 9, HX("#8B8F97"), "2 questões")], total=1.0),
    caption="Contagem das 50 questões do 38º ao 47º Exame, pelo tema central de cada uma.")

# ---------------------------------------------------------------------
H1("O que mudou em 2026 e não cai no 48º Exame", "mudou", kicker="Introdução · Leia antes de tudo")
P("O ano de 2026 trouxe duas mudanças grandes no Direito do Trabalho. Elas são reais e você vai ouvir falar delas, mas há uma "
  "regra do edital que decide se elas caem ou não na sua prova.")
callout("key", [
    "O edital do 48º Exame foi publicado em <b>21/09/2026</b> e diz, no item 3.6.14.4, que a legislação com <b>entrada em vigor "
    "após a publicação do edital</b>, e as alterações posteriores a ele, <b>não serão objeto de avaliação</b>.",
    "Por isso, na prova de 10/01/2027, vale a regra antiga nos dois temas abaixo."])
H2("O fim da escala 6x1: Emenda Constitucional 141/2026", "mudou-ec")
P("Promulgada em <b>16/10/2026</b>, a EC 141 mudou o art. 7º da Constituição. A jornada máxima cai de 44 para "
  "<b>42 horas semanais</b> em 16/12/2026 e para <b>40 horas</b> em 16/12/2027. O repouso semanal remunerado passa a ser de "
  "<b>dois dias</b>, um deles preferencialmente aos domingos, também a partir de 16/12/2026. A redução não pode diminuir o salário.")
callout("upd", [
    "<b>Para o 48º Exame:</b> a emenda é posterior ao edital. Responda com a regra que estava em vigor: <b>8 horas por dia e 44 "
    "horas por semana</b> (art. 7º, XIII, da CF, na redação anterior) e <b>um dia de repouso semanal</b>, preferencialmente aos domingos.",
    "<b>Para os próximos exames:</b> a EC 141 deve entrar nos editais seguintes. Ela também prevê que lei regulamente regimes "
    "diferenciados; o projeto de lei que adapta a CLT (PL 1.838/2026) ainda tramitava quando este guia foi feito."])
H2("A nova licença-paternidade: Lei 15.371/2026", "mudou-lp")
P("Sancionada em 31/03/2026, a lei amplia a licença-paternidade de forma gradual: <b>10 dias a partir de 1º/01/2027</b>, 15 dias em "
  "2028 e 20 dias em 2029 (este último condicionado ao cumprimento da meta fiscal). Ela cria o <b>salário-paternidade</b>, pago pela "
  "Previdência, e uma <b>estabilidade</b> desde o início da licença até um mês depois do fim. O empregado deve avisar o empregador "
  "com 30 dias de antecedência.")
callout("upd", [
    "<b>Para o 48º Exame:</b> a lei foi publicada antes do edital, mas só <b>entra em vigor em 1º/01/2027</b>, depois dele. Pela regra "
    "do edital, a FGV deve cobrar a regra antiga: <b>5 dias de licença-paternidade</b> (art. 10, § 1º, do ADCT), ou 20 dias no "
    "Programa Empresa Cidadã (5 + 15).",
    "Se a questão perguntar sobre a <b>Lei 15.371</b> pelo nome, a resposta segue a lei nova. Fora disso, use os 5 dias."])
H2("O que está pendente no STF", "mudou-pend")
P("O <b>Tema 1.389</b> do STF discute a contratação de trabalhadores como pessoa jurídica (\"pejotização\") ou como autônomos, "
  "a competência da Justiça do Trabalho para esses casos e quem deve provar a fraude. Em abril de 2025 o relator, ministro "
  "Gilmar Mendes, suspendeu todos os processos do país sobre o tema. Até a conclusão deste guia, o mérito não tinha sido julgado. "
  "Para a prova, vale o que a CLT diz: presentes os requisitos do art. 3º, há vínculo de emprego, qualquer que seja o nome do contrato.")
