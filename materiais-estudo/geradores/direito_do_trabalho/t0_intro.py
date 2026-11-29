# -*- coding: utf-8 -*-
# INTRODUÇÃO
opener("§", "Introdução", "Antes de abrir<br/>o dossiê",
       ["O Direito do Trabalho regula uma relação desigual: de um lado, quem tem a empresa e o dinheiro; do outro, quem só tem "
        "o próprio tempo para vender. Quase toda regra da CLT existe para equilibrar essa balança.",
        "Este guia vai direto aos temas que a FGV mais cobra, com a mesma explicação em camadas dos guias anteriores: "
        "a ideia simples, a comparação do dia a dia, a regra técnica, o caso e o julgado."],
       [("Como usar este guia", "como-usar"), ("O peso de cada tema na prova", "peso"),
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
desc = {"key": "o ponto central do tema, a frase que você leva para a prova.",
        "ex": "uma situação rápida que mostra a regra funcionando.",
        "fgv": "como o tema aparece na prova e a pegadinha mais comum.",
        "corr": "uma correção do seu mapa de estudo ou de um engano comum.",
        "upd": "mudança de 2026 na lei ou na jurisprudência.",
        "mem": "macetes, siglas e números para decorar.",
        "low": "conteúdo que a OAB quase não cobra, explicado de forma curta."}
for k in ["key", "ex", "fgv", "corr", "upd", "mem", "low"]:
    edge, bg, label = KIND[k]
    B('<font name="UI-SB" size="7.6" color="%s">%s</font>  —  %s' % (edge, sp(label), desc[k]))
H3("A parte interativa")
B("O <b>sumário</b> e os itens de cada abertura de capítulo são clicáveis. O link <b>SUMÁRIO ↑</b> fica no alto de toda página.")
B("Cada capítulo termina com <b>flashcards</b> em forma de carta de baralho. Toque na carta para ver o verso, no fim do guia.")
callout("key", ["Aviso honesto: leis e julgados mudam. Os casos marcados como fictícios foram criados para ensinar; os julgados do STF "
                "e do TST são reais e estão contados de forma simplificada. Este guia é material de estudo e não substitui a leitura da CLT."])

# ---------------------------------------------------------------------
H1("O peso de cada tema na prova", "peso", kicker="Introdução · Conferência do seu mapa")
P("Você acertou o ponto de partida: na 1ª fase, <b>Direito do Trabalho tem 5 questões</b> das 80 (e Processo do Trabalho tem "
  "outras 5, que são uma disciplina separada). Com tão poucas questões, a FGV não consegue cobrar tudo em toda prova. Ela "
  "<b>gira</b> entre os assuntos, mas alguns aparecem quase sempre. O quadro abaixo confere o peso que você deu a cada tema.")
table([["Tema do seu mapa", "Peso real", "Comentário"],
       ["Jornada e descanso (banco de horas, intervalos, férias, limites)", '<font color="#7A1E2A"><b>ALTÍSSIMA</b></font>', "O campeão da matéria. Quase toda prova tem ao menos uma questão de tempo de trabalho."],
       ["Rescisão, aviso prévio, justa causa, verbas, quitação e FGTS", '<font color="#7A1E2A"><b>ALTA</b></font>', "Cai muito em forma de caso: \"quais verbas são devidas?\"."],
       ["Contrato e modalidades (doméstico, temporário, teletrabalho, aprendiz, estagiário)", '<font color="#7A1E2A"><b>ALTA</b></font>', "Inclua aqui o <b>art. 3º</b> (quem é empregado), o <b>intermitente</b> e a <b>terceirização</b>, que faltaram no seu mapa."],
       ["Proteção e estabilidade (gestante, menor, discriminação, garantias)", '<font color="#7A1E2A"><b>ALTA</b></font>', "Gestante e acidentado são os mais cobrados."],
       ["Remuneração (equiparação, utilidade, substituição, descontos)", '<font color="#A9874F"><b>MÉDIA A ALTA</b></font>', "Equiparação e parcelas que não são salário caem com frequência."],
       ["Responsabilidade (grupo econômico, sócio retirante)", '<font color="#A9874F"><b>MÉDIA</b></font>', "Junte aqui a terceirização e a sucessão de empregadores."],
       ["Direito coletivo (negociação, normas coletivas, vigência)", '<font color="#A9874F"><b>MÉDIA</b></font>', "Negociado sobre o legislado (arts. 611-A e 611-B) é o ponto preferido."],
       ["Suspensão, interrupção, licenças e acidente", '<font color="#A9874F"><b>MÉDIA</b></font>', "Costuma vir dentro de outra questão (férias, estabilidade, FGTS)."],
       ["Prescrição (bienal, quinquenal, hipóteses particulares)", '<font color="#A9874F"><b>MÉDIA</b></font>', "Alterna com o Processo do Trabalho; a prescrição intercorrente é mais processual."]],
      [0.40, 0.19, 0.41])
callout("corr", [
    "Seu mapa está bom, com três ajustes:",
    "- <b>Faltou a terceirização</b>, que a FGV cobra com frequência. Ela entra aqui em dois lugares: no capítulo do contrato (o que "
    "é lícito) e no da responsabilidade (quem paga a conta).",
    "- <b>Faltaram três temas que aparecem de vez em quando</b>: a alteração do contrato e a transferência do empregado, os adicionais "
    "de insalubridade e periculosidade e o dano extrapatrimonial. Eles estão neste guia de forma curta.",
    "- <b>\"Rescisão do FGTS\"</b> são, na verdade, dois assuntos ligados: a <b>rescisão do contrato</b> e o <b>FGTS</b> (multa de 40% e saque). "
    "Os dois ficam juntos no Capítulo VI.",
    "Um aviso sobre o peso: nenhum curso tem a estatística oficial da FGV. O peso acima vem da análise das provas recentes feita "
    "por cursos preparatórios. Use-o para decidir a ordem de estudo, não para pular temas."])
ill("Onde estão as 5 questões, em média", 150, bars_fn([
    ("Jornada e descanso", 1.0, OX, "≈ 1 por prova"),
    ("Contrato e modalidades", 0.8, OX, "quase sempre"),
    ("Rescisão e FGTS", 0.8, OX, "quase sempre"),
    ("Estabilidade e proteção", 0.7, GOLD_D, "frequente"),
    ("Remuneração", 0.6, GOLD_D, "frequente"),
    ("Coletivo · prescrição · responsabilidade", 0.6, HX("#8B8F97"), "revezam entre si")], total=1.0),
    caption="Estimativa a partir das provas recentes. Os três últimos grupos costumam disputar a mesma vaga.")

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
