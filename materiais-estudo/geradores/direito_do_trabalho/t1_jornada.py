# -*- coding: utf-8 -*-
# CAPÍTULO I — JORNADA E DESCANSO
opener("I", "Capítulo I", "Jornada<br/>e descanso",
       ["O empregado vende ao empregador o seu tempo, não a sua vida inteira. Por isso a lei põe limites: quantas horas "
        "por dia, quanto descanso entre um dia e outro, quantas pausas, quantos dias de férias.",
        "É o tema que mais cai em Direito do Trabalho. Se tiver pouco tempo, comece por aqui."],
       [("Limites da jornada e horas extras", "c1-lim"), ("Compensação e banco de horas", "c1-banco"),
        ("Intervalos", "c1-int"), ("Repouso semanal e feriados", "c1-dsr"), ("Férias", "c1-fer"),
        ("Flashcards do capítulo", "fc1")],
       "clock", "Cap. I · Jornada e descanso", "cap1")

# ---------------------------------------------------------------------
H1("Limites da jornada e horas extras", "c1-lim", kicker="Capítulo I · Tempo de trabalho")
H2("A jornada normal", "c1-lim-a", "altissima")
P("<b>Jornada</b> é o tempo em que o empregado fica à disposição do empregador, trabalhando ou aguardando ordens. A Constituição "
  "fixa o teto: <b>8 horas por dia e 44 horas por semana</b> (art. 7º, XIII, na redação vigente no edital). O que passar disso é "
  "<b>hora extra</b>, paga com adicional de no mínimo <b>50%</b> (art. 7º, XVI).")
callout("ana", [
    "Pense numa <b>padaria</b>. \"O dono da padaria\" contrata \"o padeiro\" para trabalhar das 6h às 15h, com uma hora de almoço.",
    "- <b>\"As 8 horas no forno\"</b> são a <b>jornada normal</b>: o que o salário já paga.",
    "- <b>\"Ficar até as 17h porque chegou uma encomenda\"</b> é a <b>hora extra</b>: tempo a mais, que custa mais caro (no mínimo +50%).",
    "- <b>\"A hora do almoço\"</b> é o <b>intervalo</b>: o padeiro não está à disposição, por isso não conta na jornada.",
    "A lei não proíbe a padaria de pedir hora extra. Ela limita quanto (2 horas por dia) e encarece, para que a exceção não vire rotina."])
P("Os pontos técnicos que a FGV cobra:")
B("<b>Limite das horas extras:</b> no máximo <b>2 por dia</b>, por acordo individual, convenção ou acordo coletivo (art. 59). "
  "Em caso de <b>necessidade imperiosa</b> (força maior ou serviço inadiável), o limite pode ser ultrapassado (art. 61).")
B("<b>Minutos residuais:</b> variações de até <b>5 minutos</b> na marcação do ponto, com o máximo de <b>10 minutos por dia</b>, "
  "não contam como hora extra. Se passar de 10, conta-se o tempo <b>todo</b>, não só o excedente (art. 58, § 1º; Súmula 366).")
B("<b>Tempo à disposição</b> (art. 4º, § 2º): <b>não</b> conta como jornada o tempo que o empregado fica na empresa por "
  "escolha própria, para práticas religiosas, descanso, lazer, estudo, alimentação, higiene pessoal ou <b>troca de uniforme</b> "
  "quando a troca na empresa não for obrigatória.")
B("<b>Horas <i>in itinere</i>:</b> o tempo de deslocamento de casa até o posto de trabalho, mesmo em condução da empresa, "
  "<b>não</b> é mais tempo à disposição (art. 58, § 2º, após a Reforma de 2017).")
callout("fgv", ["A FGV gosta de montar o caso do empregado que chega 20 minutos antes \"para tomar café e conversar\". A resposta é: "
                "não é hora extra, porque ficou por escolha própria (art. 4º, § 2º). Mas se ele chega antes <b>por ordem</b> do chefe, é."])

callout("pal", ["<b>Jornada normal</b> é de até <b>8 horas por dia</b> e <b>44 por semana</b>. O que passa disso é <b>hora extra</b>, paga com pelo menos <b>50% a mais</b>, e o limite é de <b>2 extras por dia</b>. Exemplo: Ana ganha R$ 20 por hora e fica 1 hora a mais; recebe ao menos R$ 30 por essa hora."])
H2("Quem fica fora do controle de jornada (art. 62)", "c1-lim-b", "alta")
P("Alguns empregados não têm jornada controlada e, por isso, <b>não recebem hora extra</b>. Não é um castigo: é que, nesses casos, "
  "o controle do horário é impossível ou incompatível com a função.")
B("<b>Externos</b> com atividade incompatível com a fixação de horário, anotado na CTPS (inciso I). Se a empresa <b>consegue</b> "
  "controlar (por GPS, rota, ligações), o empregado volta a ter direito às horas extras.")
B("<b>Gerentes</b> com poder de gestão, incluídos diretores e chefes de departamento, desde que recebam <b>gratificação de função "
  "de pelo menos 40%</b> do salário efetivo (inciso II e parágrafo único).")
B("<b>Teletrabalho por produção ou tarefa</b> (inciso III, com a Lei 14.442/2022). O teletrabalhador <b>por jornada</b> tem controle e recebe hora extra.")
callout("caso", [
    "<i>Caso fictício.</i> Renata é \"gerente\" de uma loja, mas não contrata, não demite e não assina nada; recebe 20% a mais "
    "que os vendedores e bate ponto. Trabalha das 9h às 20h.",
    "Ela <b>tem direito</b> a horas extras. O nome do cargo não importa: faltam o poder de gestão e a gratificação mínima de 40%. "
    "O art. 62, II, não se aplica."])

H2("Trabalho noturno", "c1-lim-c", "alta")
table([["", "Urbano (art. 73)", "Rural (Lei 5.889/73)"],
       ["Horário", "22h às 5h", "Lavoura: 21h às 5h · Pecuária: 20h às 4h"],
       ["Hora noturna", "Reduzida: <b>52min30s</b>", "Normal: 60 minutos"],
       ["Adicional", "<b>20%</b>", "<b>25%</b>"]], [0.2, 0.4, 0.4])
B("Cumprida toda a jornada à noite e <b>prorrogada</b> pela manhã, o adicional noturno também incide sobre as horas prorrogadas (Súmula 60, II).")
B("O <b>menor de 18 anos</b> não pode trabalhar à noite (art. 7º, XXXIII, da CF).")
B("O adicional noturno pago com habitualidade <b>integra o salário</b> para todos os efeitos (Súmula 60, I).")
callout("mem", ["Urbano: <b>22 às 5, 52 e meio, 20%</b>. Rural: <b>lavoura 21 às 5, pecuária 20 às 4, hora cheia, 25%</b>."])

callout("pal", ["<b>Trabalho noturno</b> urbano é o feito entre <b>22h e 5h</b>. A hora noturna é \"mais curta\" (<b>52 minutos e 30 segundos</b>) e vale <b>20% a mais</b>. Exemplo: o vigia que trabalha das 22h às 5h cumpre 7 horas no relógio, mas recebe por 8 horas noturnas, com adicional."])
H2("Jornadas especiais", "c1-lim-d", "alta")
B("<b>Turnos ininterruptos de revezamento</b>: jornada de <b>6 horas</b> (art. 7º, XIV, da CF). Por negociação coletiva, pode "
  "chegar a <b>8 horas</b>, e as 7ª e 8ª horas não são pagas como extras (Súmula 423).")
B("<b>Tempo parcial</b> (art. 58-A): até <b>30 horas semanais sem</b> hora extra, ou até <b>26 horas com até 6</b> horas extras por semana. "
  "As férias seguem a regra geral de 30 dias.")
B("<b>Escala 12x36</b> (art. 59-A): 12 horas de trabalho por 36 de descanso, por <b>acordo individual escrito</b>, convenção ou "
  "acordo coletivo. O valor já inclui o DSR e os feriados, e as prorrogações do trabalho noturno já estão compensadas.")
callout("stf", [
    "<b>ADI 5.994 (2023): a escala 12x36 por acordo individual.</b> Entidades de trabalhadores alegaram que a Reforma de 2017 não "
    "poderia permitir a 12x36 por simples acordo entre empregado e empregador, sem o sindicato, porque a Constituição só admite "
    "compensação de jornada por acordo ou convenção coletiva.",
    "O STF julgou a regra <b>constitucional</b>. Entendeu que a 12x36 é uma forma de compensação que, na média, respeita o limite "
    "semanal e que a lei pode autorizar o acordo individual escrito. Para a prova: <b>12x36 por acordo individual escrito é válida</b>."])

ill("Um dia de trabalho, em horas", 128, day_fn)

# ---------------------------------------------------------------------
H1("Compensação e banco de horas", "c1-banco", kicker="Capítulo I · Tempo de trabalho")
H2("A ideia: trocar horas, em vez de pagar", "c1-banco-a", "altissima")
P("Na <b>compensação</b>, o empregado trabalha mais num dia e menos em outro, e o excesso <b>não é pago como hora extra</b>, porque "
  "foi devolvido em folga. O <b>banco de horas</b> é a mesma ideia com prazo mais longo: as horas a mais viram crédito, que o "
  "empregado gasta depois em folgas.")
callout("ana", [
    "Pense numa <b>conta-corrente de horas</b>. \"O padeiro\" trabalha 2 horas a mais na semana do Natal: o banco \"credita\" 2 horas. "
    "Em janeiro, com o movimento fraco, ele sai mais cedo: o banco \"debita\".",
    "- <b>\"O prazo para zerar a conta\"</b> é o que define o tipo de banco e o documento exigido.",
    "- <b>\"Sair da padaria com saldo positivo\"</b> (rescisão antes de compensar) obriga \"o dono\" a pagar essas horas como extras.",
    "Quanto mais longo o prazo, mais o empregado fica exposto, por isso a lei exige mais formalidade."])
table([["Modalidade", "Prazo", "Como pode ser feita"],
       ["Banco de horas anual (art. 59, § 2º)", "até <b>1 ano</b>", "Só por <b>convenção ou acordo coletivo</b>"],
       ["Banco de horas semestral (art. 59, § 5º)", "até <b>6 meses</b>", "Por <b>acordo individual escrito</b>"],
       ["Compensação no mesmo mês (art. 59, § 6º)", "no <b>mesmo mês</b>", "Por acordo individual, <b>tácito ou escrito</b>"],
       ["Escala 12x36 (art. 59-A)", "a escala se compensa sozinha", "Acordo individual escrito ou negociação coletiva"]],
      [0.4, 0.22, 0.38])
callout("mem", ["<b>Ano = sindicato. Semestre = papel. Mês = basta combinar.</b>"])
B("<b>Rescisão com saldo positivo</b>: as horas não compensadas são pagas como extras, pelo valor da remuneração na data da rescisão (art. 59, § 3º).")
B("<b>Compensação irregular</b> (sem a forma exigida): se a jornada semanal máxima foi respeitada, o empregador paga só o "
  "<b>adicional</b> das horas, não a hora inteira de novo (art. 59-B).")
B("<b>Horas extras habituais</b> não descaracterizam, sozinhas, o acordo de compensação nem o banco de horas (art. 59-B, parágrafo único). "
  "Isso superou parte da antiga Súmula 85 do TST.")
B("<b>Atividade insalubre</b>: prorrogar a jornada exige licença prévia da autoridade de saúde (art. 60), salvo na 12x36 "
  "(art. 60, parágrafo único) ou se a norma coletiva autorizar (art. 611-A, XIII).")
callout("caso", [
    "<i>Caso fictício.</i> Uma loja combina com Paulo, por escrito, um banco de horas de 10 meses. Ele acumula 40 horas e é dispensado "
    "no 8º mês sem ter folgado.",
    "O banco é <b>irregular</b>: com acordo individual escrito, o prazo máximo é de 6 meses; mais que isso exige negociação coletiva. "
    "E, em qualquer caso, as 40 horas não compensadas até a rescisão são pagas como <b>horas extras</b>."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Compensar</b> é trocar a hora a mais por uma folga. Se a troca é <b>no mesmo mês</b>, basta um acordo, até verbal. O <b>banco de horas</b> por acordo <b>individual escrito</b> compensa em até <b>6 meses</b>; por <b>norma coletiva</b>, em até <b>1 ano</b>. Exemplo: Ana trabalhou 10 horas extras em março e tirou um dia e um quarto de folga em julho."])
H1("Intervalos", "c1-int", kicker="Capítulo I · Descanso")
H2("Intrajornada: a pausa dentro do dia", "c1-int-a", "altissima")
P("O intervalo <b>intrajornada</b> é a pausa no meio do expediente, para comer e descansar. Ele <b>não conta</b> na jornada: "
  "quem trabalha das 8h às 17h com 1 hora de almoço trabalhou 8 horas, não 9.")
table([["Jornada contínua", "Intervalo", "Base"],
       ["Até 4 horas", "Nenhum", "art. 71, § 1º (a contrario)"],
       ["Mais de 4 até 6 horas", "<b>15 minutos</b>", "art. 71, § 1º"],
       ["Mais de 6 horas", "<b>1 a 2 horas</b>", "art. 71, caput"]], [0.34, 0.26, 0.4])
B("<b>Mais de 2 horas</b> de intervalo só por acordo escrito ou norma coletiva (art. 71, caput).")
B("<b>Redução</b> do intervalo de 1 hora: por <b>convenção ou acordo coletivo</b>, até o mínimo de <b>30 minutos</b> para jornadas "
  "acima de 6 horas (art. 611-A, III), ou por ato do Ministério do Trabalho (art. 71, § 3º).")
B("<b>Intervalo não concedido ou concedido em parte</b>: o empregador paga <b>só o tempo suprimido</b>, com adicional de 50%, e "
  "essa verba tem <b>natureza indenizatória</b> (art. 71, § 4º). Não reflete em férias, 13º e FGTS.")
callout("corr", [
    "<b>Cuidado com a Súmula 437 do TST.</b> Antes da Reforma de 2017, a supressão parcial dava direito à <b>hora inteira</b>, com "
    "natureza <b>salarial</b>. Isso mudou: hoje paga-se só o período suprimido, como indenização. A Súmula 437 vale apenas para "
    "contratos e fatos anteriores a 11/11/2017. A FGV cobra a regra nova."])
callout("caso", [
    "<i>Caso fictício.</i> Joana trabalha das 8h às 17h e tem só 40 minutos de almoço, sem norma coletiva que autorize a redução.",
    "Ela recebe <b>20 minutos</b> por dia (o que faltou para 1 hora), com adicional de 50%, como <b>indenização</b>. Não recebe 1 hora "
    "inteira, e o valor não entra no cálculo das férias nem do 13º."])

callout("pal", ["<b>Intrajornada</b> é a pausa no meio do dia: acima de <b>6 horas</b> de trabalho, de <b>1 a 2 horas</b>; de <b>4 a 6 horas</b>, <b>15 minutos</b>. Se o patrão cortar a pausa, paga <b>só o tempo cortado</b>, com 50%, como indenização. Exemplo: o almoço de 1 hora virou 40 minutos; a empresa paga 20 minutos com 50% a mais."])
H2("Interjornada e intervalos especiais", "c1-int-b", "alta")
B("<b>Interjornada</b>: entre o fim de uma jornada e o início da seguinte, no mínimo <b>11 horas</b> consecutivas (art. 66). "
  "Somado ao repouso semanal de 24 horas, o empregado tem <b>35 horas</b> seguidas de descanso na semana (Súmula 110).")
B("Desrespeitado o interjornada, as horas subtraídas são pagas como <b>extras</b>, com o adicional (OJ 355 da SDI-1).")
B("<b>Digitação e mecanografia</b>: 10 minutos a cada 90 trabalhados, computados na jornada (art. 72).")
B("<b>Câmaras frias e frigoríficos</b>: 20 minutos a cada 1h40 de trabalho, computados na jornada (art. 253).")
B("<b>Amamentação</b>: dois descansos de <b>30 minutos</b> cada até o filho completar <b>6 meses</b>, prazo que pode ser dilatado "
  "por recomendação médica (art. 396). Os horários são definidos em acordo individual.")
callout("corr", ["O antigo intervalo de 15 minutos da mulher antes da hora extra (art. 384) foi <b>revogado</b> pela Reforma de 2017. "
                 "Se a alternativa disser que ele existe, está errada."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Interjornada</b> é o descanso <b>entre dois dias</b> de trabalho: no mínimo <b>11 horas seguidas</b>. Exemplo: o empregado saiu à meia-noite; não pode voltar antes das 11h do dia seguinte. Se voltar às 8h, as 3 horas que faltaram são pagas como extras."])
H1("Repouso semanal e feriados", "c1-dsr", kicker="Capítulo I · Descanso")
H2("O descanso semanal remunerado (DSR)", "c1-dsr-a", "media")
P("Toda semana o empregado tem direito a <b>24 horas consecutivas</b> de descanso, <b>preferencialmente aos domingos</b>, e esse "
  "dia é <b>pago</b> (art. 7º, XV, da CF; Lei 605/1949; art. 67 da CLT). O mesmo vale para os <b>feriados</b>.")
B("O DSR só é pago se o empregado cumpriu a semana sem faltas injustificadas (Lei 605/1949, art. 6º).")
B("Trabalho em domingo ou feriado <b>sem folga compensatória</b>: pagamento <b>em dobro</b>, sem prejuízo do dia de repouso (Súmula 146).")
B("As <b>horas extras habituais</b> integram o cálculo do DSR (Súmula 172).")
callout("stf", [
    "<b>O TST e a OJ 394 (IRR, 2023).</b> Discutia-se se o DSR \"engordado\" pelas horas extras habituais deveria, por sua vez, "
    "aumentar também as férias, o 13º, o aviso prévio e o FGTS, o que geraria um efeito em cascata. A OJ 394 dizia que não.",
    "Em julgamento de recursos repetitivos, o Pleno do TST mudou o entendimento: o DSR majorado pelas horas extras <b>repercute</b> "
    "nas demais parcelas, mas só para as horas extras prestadas <b>a partir de 20/03/2023</b>. Antes disso, vale a regra antiga."],
    title="O TST JÁ DECIDIU")

# ---------------------------------------------------------------------
H1("Férias", "c1-fer", kicker="Capítulo I · Descanso")
H2("Aquisição e concessão", "c1-fer-a", "altissima")
P("Depois de cada <b>12 meses</b> de contrato (o <b>período aquisitivo</b>), o empregado adquire o direito a 30 dias de férias. "
  "O empregador tem os <b>12 meses seguintes</b> (o <b>período concessivo</b>) para concedê-las, na época que melhor atender aos "
  "seus interesses (arts. 130, 134 e 136). As férias são pagas com <b>1/3 a mais</b> (art. 7º, XVII, da CF).")
callout("ana", [
    "Pense num <b>cartão de fidelidade</b>. \"O cliente\" (o empregado) junta 12 carimbos, um por mês, e ganha o prêmio. \"A loja\" "
    "(o empregador) escolhe quando entregar o prêmio, mas tem um prazo de 12 meses para isso.",
    "- <b>\"Juntar os carimbos\"</b> é o <b>período aquisitivo</b>.",
    "- <b>\"O prazo da loja para entregar\"</b> é o <b>período concessivo</b>.",
    "- <b>\"Entregar o prêmio depois do prazo\"</b> custa caro: a loja paga o prêmio <b>em dobro</b> (art. 137)."])
ill("O caminho das férias", 120, ferias_fn)
H3("Faltas injustificadas no período aquisitivo (art. 130)")
table([["Faltas injustificadas", "Dias de férias"],
       ["Até 5", "30 dias"], ["De 6 a 14", "24 dias"], ["De 15 a 23", "18 dias"], ["De 24 a 32", "12 dias"], ["Mais de 32", "Perde as férias"]],
      [0.5, 0.5])
callout("mem", ["Até <b>5</b> faltas, nada muda. Depois, a cada faixa de <b>9</b> faltas, perde <b>6</b> dias: 24, 18, 12. Mais de 32, perde tudo."])
B("É proibido <b>descontar</b> as faltas do período de férias (art. 130, § 1º).")
B("<b>Perde</b> o direito às férias quem, no período aquisitivo: deixa o emprego e não é readmitido em 60 dias; fica em "
  "<b>licença remunerada por mais de 30 dias</b>; deixa de trabalhar, com salário, por mais de 30 dias por paralisação da empresa; "
  "ou recebe benefício previdenciário de acidente ou doença por <b>mais de 6 meses</b>, ainda que descontínuos (art. 133).")

callout("pal", ["<b>Período aquisitivo</b> são os 12 meses trabalhados que dão direito às férias. <b>Período concessivo</b> são os 12 meses seguintes, em que o patrão precisa dá-las. Fora desse prazo, as férias são pagas <b>em dobro</b>. Exemplo: admitido em março de 2025, Ana ganha o direito em março de 2026 e precisa sair de férias até março de 2027."])
H2("Fracionamento, aviso, pagamento e abono", "c1-fer-b", "altissima")
B("<b>Fracionamento</b>: com a <b>concordância do empregado</b>, até <b>3 períodos</b>; um deles com no mínimo <b>14 dias</b> e os "
  "outros com no mínimo <b>5 dias</b> cada (art. 134, § 1º).")
B("As férias não podem começar nos <b>2 dias que antecedem</b> feriado ou dia de repouso semanal (art. 134, § 3º).")
B("<b>Aviso</b> ao empregado com pelo menos <b>30 dias</b> de antecedência, por escrito (art. 135).")
B("<b>Pagamento</b> até <b>2 dias antes</b> do início, com o terço constitucional (art. 145).")
B("<b>Abono pecuniário</b>: o empregado pode \"vender\" <b>1/3</b> das férias (10 dias), se pedir até <b>15 dias antes do fim do "
  "período aquisitivo</b> (art. 143). É direito do empregado, e o empregador não pode impor.")
B("<b>Férias coletivas</b>: em até 2 períodos anuais, nenhum menor que 10 dias, com comunicação ao órgão do Ministério do Trabalho "
  "e ao sindicato com 15 dias de antecedência (art. 139).")
B("O <b>estudante menor de 18 anos</b> tem direito de fazer coincidir as férias do trabalho com as escolares (art. 136, § 2º).")
callout("stf", [
    "<b>ADPF 501 (2022): o atraso no pagamento das férias.</b> A Súmula 450 do TST dizia que, se o empregador concedesse as férias "
    "na época certa, mas <b>pagasse atrasado</b> (depois do prazo de 2 dias do art. 145), deveria pagá-las <b>em dobro</b>, aplicando "
    "por analogia a multa do art. 137. O Governador de Santa Catarina questionou a súmula no STF.",
    "O Supremo declarou a Súmula 450 <b>inconstitucional</b>. O TST criou uma penalidade que a lei não previu: a dobra do art. 137 é "
    "para férias <b>concedidas fora do prazo</b>, não para pagamento atrasado. Hoje, pagamento atrasado gera só correção e eventual "
    "multa administrativa, <b>não dobra</b>."])
callout("caso", [
    "<i>Caso fictício.</i> Marcos completou o período aquisitivo em março de 2024. A empresa só lhe deu as férias em maio de 2025, "
    "e pagou no próprio dia do início.",
    "As férias foram concedidas <b>depois do período concessivo</b> (que acabou em março de 2025): Marcos recebe <b>em dobro</b> "
    "(art. 137). O atraso no pagamento, sozinho, não geraria a dobra (ADPF 501), mas aqui o problema é a concessão fora do prazo."])

callout("pal", ["- <b>Fracionar</b>: dividir as férias em até <b>3 períodos</b>, um com pelo menos <b>14 dias</b> e os outros com pelo menos <b>5</b>, se o empregado concordar.",
    "- <b>Abono pecuniário</b>: \"vender\" <b>1/3</b> das férias (10 de 30 dias), pedido pelo empregado.",
    "- <b>Terço constitucional</b>: as férias são pagas com <b>1/3 a mais</b> do salário.",
    "Exemplo: Ana tira 20 dias, vende 10 e recebe o salário das férias, mais 1/3, mais os 10 dias trabalhados."])
H2("Férias na rescisão", "c1-fer-c", "alta")
B("<b>Férias vencidas</b> (período aquisitivo completo e não gozado) são sempre devidas, <b>mesmo na justa causa</b>, com 1/3.")
B("<b>Férias proporcionais</b> são devidas em <b>todas</b> as formas de rescisão, <b>menos na dispensa por justa causa</b>, inclusive "
  "a quem pede demissão com menos de 1 ano de casa (Súmulas 171 e 261; Tema 236 do TST, vinculante). Na culpa recíproca, pela metade (Súmula 14).")
B("O <b>terço constitucional</b> incide também sobre as férias indenizadas na rescisão (Súmula 328).")
callout("fgv", ["Pergunta clássica: \"empregado com 7 meses de casa pede demissão; tem direito a férias proporcionais?\" <b>Sim</b>, 7/12 + 1/3. "
                "A única rescisão que tira as proporcionais é a <b>justa causa</b>."])

flashcards("fc1", [
    ("Qual o limite diário de horas extras e o adicional mínimo?",
     "<b>2 horas por dia</b> (art. 59), com adicional de no mínimo <b>50%</b> (art. 7º, XVI, da CF). Na necessidade imperiosa, o limite pode ser excedido (art. 61)."),
    ("Gerente sem gratificação de 40% e sem poder de gestão recebe hora extra?",
     "<b>Sim.</b> Para ficar fora do controle de jornada (art. 62, II), precisa ter poder de gestão e gratificação de pelo menos 40%."),
    ("Banco de horas de 6 meses exige negociação coletiva?",
     "<b>Não.</b> Até 6 meses basta acordo individual <b>escrito</b> (art. 59, § 5º). Banco anual exige convenção ou acordo coletivo."),
    ("Intervalo intrajornada concedido em parte: quanto se paga?",
     "Só o <b>tempo suprimido</b>, com adicional de 50%, com natureza <b>indenizatória</b> (art. 71, § 4º)."),
    ("Qual o intervalo mínimo entre duas jornadas?",
     "<b>11 horas</b> consecutivas (art. 66). Com o DSR, 35 horas na semana (Súmula 110)."),
    ("Em quantos períodos as férias podem ser fracionadas?",
     "Até <b>3</b>, com concordância do empregado: um de pelo menos <b>14 dias</b> e os outros de pelo menos <b>5</b> (art. 134, § 1º)."),
    ("Férias pagas com atraso, mas gozadas no prazo, geram dobra?",
     "<b>Não.</b> A Súmula 450 do TST foi declarada inconstitucional na <b>ADPF 501</b>. A dobra é só para férias concedidas fora do concessivo (art. 137)."),
    ("Empregado demitido por justa causa recebe férias?",
     "Recebe as <b>vencidas</b>, com 1/3. Perde as <b>proporcionais</b>."),
])
