# -*- coding: utf-8 -*-
# CAPÍTULO IV — SUSPENSÃO, INTERRUPÇÃO, LICENÇAS E ACIDENTE
opener("IV", "Capítulo IV", "As pausas<br/>do contrato",
       ["Às vezes o contrato continua existindo, mas o empregado para de trabalhar: está doente, de licença, em greve, "
        "afastado por acidente. A pergunta é sempre a mesma: nesse tempo, ele recebe salário e o tempo conta?",
        "A resposta separa a interrupção da suspensão, e daí saem as consequências para férias, FGTS e estabilidade."],
       [("Interrupção x suspensão", "c4-conc"), ("As hipóteses", "c4-hip"),
        ("Licenças da maternidade e da paternidade", "c4-lic"), ("Acidente do trabalho", "c4-acid"),
        ("Dano extrapatrimonial", "c4-dano"), ("Flashcards do capítulo", "fc4")],
       "pause", "Cap. IV · Suspensão e interrupção", "cap4")

# ---------------------------------------------------------------------
H1("Interrupção x suspensão", "c4-conc", kicker="Capítulo IV · Conceitos")
H2("A diferença em uma frase", "c4-conc-a", "media")
P("Nos dois casos, o empregado <b>não trabalha</b> e o contrato <b>continua</b>: ele não pode ser dispensado por estar afastado e "
  "volta ao mesmo cargo depois. A diferença está no que acontece com o salário e com a contagem do tempo.")
table([["", "Interrupção", "Suspensão"],
       ["Trabalha?", "Não", "Não"],
       ["Recebe salário do empregador?", "<b>Sim</b>", "<b>Não</b>"],
       ["O tempo conta como de serviço?", "<b>Sim</b>", "<b>Não</b>, em regra"]], [0.36, 0.32, 0.32])
callout("ana", [
    "Pense numa <b>assinatura de academia</b>.",
    "- <b>\"Faltar uma semana por gripe e continuar pagando\"</b>: a matrícula segue, e você paga (para o empregado: <b>recebe</b>). "
    "É a <b>interrupção</b>.",
    "- <b>\"Trancar a matrícula por 3 meses\"</b>: ninguém paga nada, mas a vaga continua sua. É a <b>suspensão</b>.",
    "Nos dois casos, você não perde a vaga."])
callout("mem", ["<b>Interrupção = \"I\" de \"Inclui o salário\"</b>. <b>Suspensão = \"S\" de \"Sem salário\"</b>."])

# ---------------------------------------------------------------------
callout("pal", ["Na <b>interrupção</b>, o empregado <b>não trabalha</b> mas <b>recebe</b> e o tempo conta (férias, faltas justificadas). Na <b>suspensão</b>, <b>não trabalha e não recebe</b> do patrão (afastamento pelo INSS depois do 15º dia, suspensão disciplinar). Exemplo: os 15 primeiros dias de doença são interrupção (paga a empresa); dali em diante, suspensão (paga o INSS)."])
H1("As hipóteses", "c4-hip", kicker="Capítulo IV · Interrupção e suspensão")
H2("Interrupção: faltas que não descontam (art. 473)", "c4-hip-a", "alta")
table([["Motivo", "Dias"],
       ["Falecimento de cônjuge, ascendente, descendente, irmão ou dependente", "até <b>2</b> consecutivos"],
       ["Casamento", "até <b>3</b> consecutivos"],
       ["Nascimento de filho (licença-paternidade, ADCT art. 10, § 1º)", "<b>5</b> dias (10 a partir de 1º/01/2027, Lei 15.371)"],
       ["Doação voluntária de sangue", "<b>1</b> a cada 12 meses"],
       ["Alistamento eleitoral", "até <b>2</b>"],
       ["Exigências do serviço militar", "o tempo necessário"],
       ["Provas de vestibular para ingresso no ensino superior", "os dias das provas"],
       ["Comparecer a juízo", "o tempo necessário"],
       ["Acompanhar esposa ou companheira em consultas e exames na gravidez", "até <b>6</b> consultas"],
       ["Acompanhar filho de até 6 anos em consulta médica", "<b>1</b> por ano"],
       ["Exames preventivos de câncer", "até <b>3</b> a cada 12 meses"]],
      [0.72, 0.28])
P("Também são <b>interrupção</b>: os <b>15 primeiros dias</b> de afastamento por doença ou acidente (pagos pela empresa), as "
  "<b>férias</b>, o <b>repouso semanal e os feriados</b>, e o afastamento para depor como testemunha.")
H2("Suspensão", "c4-hip-b", "alta")
B("Afastamento por doença a partir do <b>16º dia</b>, quando o INSS paga o auxílio por incapacidade temporária.")
B("<b>Suspensão disciplinar</b>, de no máximo <b>30 dias</b>; mais que isso equivale a dispensa injusta (art. 474).")
B("<b>Greve</b>, em regra, salvo acordo para pagar os dias (Lei 7.783/1989, art. 7º).")
B("<b>Aposentadoria por invalidez</b>: o contrato fica suspenso, sem prazo (art. 475; Súmula 160).")
B("Empregado eleito <b>diretor</b> da empresa, salvo se mantida a subordinação (Súmula 269).")
B("<b>Qualificação profissional</b> (<i>lay-off</i>): de 2 a 5 meses, previsto em norma coletiva e com concordância escrita do empregado (art. 476-A).")
callout("corr", [
    "<b>Os casos \"híbridos\".</b> No afastamento por <b>acidente do trabalho</b> e no <b>serviço militar obrigatório</b>, o empregado não recebe "
    "salário do empregador (é suspensão), mas o tempo <b>conta</b> como de serviço e o <b>FGTS continua sendo depositado</b> "
    "(art. 4º, § 1º, da CLT; Lei 8.036, art. 15, § 5º). A FGV cobra exatamente esse detalhe."])
callout("cor", [
    "<b>A licença-maternidade é interrupção ou suspensão?</b>",
    "- <b>Corrente majoritária</b>: é <b>interrupção</b>. O tempo conta, o FGTS é depositado e a empresa paga o salário-maternidade, "
    "compensando depois com a Previdência. Do ponto de vista da empregada, nada muda.",
    "- <b>Corrente minoritária</b>: é <b>suspensão</b>, porque quem arca de fato com o valor é a Previdência, não o empregador.",
    "Para a prova, guarde a consequência, que não tem divergência: a licença <b>não prejudica</b> férias, 13º, FGTS nem tempo de serviço."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Faltas justificadas</b> do art. 473 são dias em que o empregado falta sem desconto. Exemplos: <b>2 dias</b> pelo falecimento do cônjuge, dos pais ou dos filhos; <b>3 dias</b> pelo casamento; <b>1 dia</b> a cada 12 meses para doar sangue; os dias de prova do vestibular."])
H1("Licenças da maternidade e da paternidade", "c4-lic", kicker="Capítulo IV · Proteção à família")
H2("Licença-maternidade", "c4-lic-a", "alta")
B("<b>120 dias</b>, sem prejuízo do emprego e do salário (art. 7º, XVIII, da CF; art. 392). Na empresa do Programa Empresa Cidadã, "
  "mais <b>60 dias</b> (Lei 11.770/2008).")
B("Pode começar entre o <b>28º dia antes do parto</b> e a ocorrência deste (art. 392, § 1º).")
B("Vale também para <b>adoção ou guarda judicial</b> para adoção, de criança ou adolescente, em qualquer idade (art. 392-A), "
  "e só para um dos adotantes.")
B("Em caso de <b>morte da mãe</b>, o cônjuge ou companheiro empregado goza da licença pelo tempo restante (art. 392-B).")
B("A gestante tem direito a dispensa do horário para, no mínimo, <b>6 consultas</b> e exames (art. 392, § 4º, II) e a mudar de "
  "função se a saúde exigir.")
callout("stf", [
    "<b>ADI 6.327 (2022): o termo inicial da licença em internação longa.</b> Mães de bebês prematuros que passavam semanas internados "
    "na UTI viam a licença acabar quase toda dentro do hospital, sem tempo de convivência em casa.",
    "O STF decidiu que, em caso de <b>internação</b> da mãe ou do recém-nascido por mais de 2 semanas, a licença e o salário-maternidade "
    "começam a contar da <b>alta hospitalar</b> do que sair por último."])
callout("pal", ["<b>Licença-maternidade</b> são <b>120 dias</b> afastada com salário, pago pelo INSS (<b>salário-maternidade</b>), ou 180 dias nas empresas do programa Empresa Cidadã. Se a mãe ou o bebê ficam internados após o parto, a licença conta a partir da <b>alta</b> (STF, ADI 6.327). Exemplo: o bebê prematuro ficou 40 dias na UTI; os 120 dias começam quando ele vai para casa."])
H2("Licença-paternidade", "c4-lic-b", "alta")
P("Para o 48º Exame: <b>5 dias</b> (art. 10, § 1º, do ADCT), ou <b>20 dias</b> (5 + 15) na empresa do Programa Empresa Cidadã. "
  "Lembre que a Lei 15.371/2026, que entra em vigor em 1º/01/2027, amplia para 10 dias e cria o salário-paternidade e uma "
  "estabilidade provisória (veja a Introdução).")

# ---------------------------------------------------------------------
H1("Acidente do trabalho", "c4-acid", kicker="Capítulo IV · Consequências")
H2("Conceito e equiparações", "c4-acid-a", "media")
P("Acidente do trabalho é o que ocorre <b>pelo exercício do trabalho</b>, provocando lesão corporal ou perturbação funcional que "
  "cause morte ou perda ou redução da capacidade para o trabalho (Lei 8.213/1991, art. 19). Equiparam-se a ele a <b>doença "
  "profissional</b> e a <b>doença do trabalho</b> (art. 20) e alguns eventos, como a agressão sofrida no local de trabalho (art. 21).")
callout("corr", ["O <b>acidente de trajeto</b> (no caminho de casa para o trabalho) é equiparado a acidente do trabalho para fins "
                 "<b>previdenciários</b> (art. 21, IV, d, da Lei 8.213). Não confunda com as horas <i>in itinere</i>, que acabaram para fins de jornada."])
callout("pal", ["<b>Acidente do trabalho</b> é o que acontece <b>trabalhando</b> (o típico), a <b>doença causada pelo trabalho</b> (a ocupacional) e casos equiparados, como o acidente no <b>trajeto</b> casa-trabalho. Exemplo: a digitadora que desenvolve tendinite por anos de digitação sofreu acidente do trabalho, para efeitos legais."])
H2("Os efeitos no contrato", "c4-acid-b", "alta")
B("<b>15 primeiros dias</b>: a empresa paga o salário (interrupção).")
B("A partir do <b>16º dia</b>: o INSS paga o <b>auxílio por incapacidade temporária acidentário</b> (espécie B91), e o contrato fica suspenso.")
B("Durante o afastamento: o <b>FGTS continua sendo depositado</b> e o tempo <b>conta</b> como de serviço (art. 4º, § 1º).")
B("Afastamento por mais de 6 meses no período aquisitivo faz <b>perder as férias</b> daquele período (art. 133, IV).")
B("Na volta: <b>estabilidade de 12 meses</b> após a cessação do auxílio-doença acidentário (Lei 8.213, art. 118). Detalhes no Capítulo V.")
B("O empregador deve manter o <b>plano de saúde</b> durante o afastamento (Tema 220 do TST, vinculante; Súmula 440).")
H2("A responsabilidade civil do empregador", "c4-acid-c", "media")
P("A Constituição garante o seguro contra acidentes (pago pelo INSS) <b>sem excluir</b> a indenização devida pelo empregador "
  "quando ele agir com <b>dolo ou culpa</b> (art. 7º, XXVIII). A regra, portanto, é a responsabilidade <b>subjetiva</b>.")
callout("stf", [
    "<b>RE 828.040, Tema 932 (2020): a responsabilidade objetiva.</b> Um vigilante de carro-forte foi baleado num assalto. A empresa "
    "dizia que só responderia se tivesse culpa, porque o art. 7º, XXVIII, fala em \"dolo ou culpa\".",
    "O STF decidiu que é <b>constitucional</b> aplicar a responsabilidade <b>objetiva</b> do art. 927, parágrafo único, do Código "
    "Civil quando a atividade, por natureza, expõe o trabalhador a <b>risco especial</b>, maior que o da média das pessoas. Nesses "
    "casos, o empregador responde mesmo sem culpa."])
callout("cor", [
    "<b>Responsabilidade subjetiva ou objetiva no acidente?</b>",
    "- <b>Regra (corrente majoritária e texto constitucional)</b>: subjetiva, com prova de dolo ou culpa do empregador.",
    "- <b>Exceção (Tema 932)</b>: objetiva, nas <b>atividades de risco</b> (vigilante, motorista de carga, eletricitário).",
    "- <b>Posição minoritária</b> na doutrina defendia a objetiva em todos os acidentes. Não foi acolhida."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Responsabilidade subjetiva</b> exige provar a <b>culpa</b> do empregador. <b>Objetiva</b> dispensa a culpa e vale nas <b>atividades de risco</b> (STF, Tema 932). Exemplo: o vigilante de carro-forte baleado num assalto recebe indenização da empresa sem precisar provar que ela errou."])
H1("Dano extrapatrimonial", "c4-dano", kicker="Capítulo IV · Tema que faltou no seu mapa")
H2("O tabelamento do art. 223-G", "c4-dano-a", "media")
P("A Reforma de 2017 criou um capítulo para o dano extrapatrimonial (arts. 223-A a 223-G). O art. 223-G classifica a ofensa como "
  "<b>leve, média, grave ou gravíssima</b> e liga a cada grau uma indenização de até 3, 5, 20 ou 50 vezes o último salário "
  "contratual do ofendido.")
callout("stf", [
    "<b>ADIs 6.050, 6.069 e 6.082 (2023): os limites do art. 223-G.</b> O tabelamento foi atacado porque ligava o valor da dor ao "
    "salário da vítima: a mesma ofensa \"valeria\" menos para quem ganha menos.",
    "O STF manteve o artigo, mas deu a ele <b>interpretação conforme</b>: os valores são <b>critérios orientadores</b>, não um teto. "
    "O juiz <b>pode</b> fixar indenização acima deles, se fundamentar, conforme as circunstâncias do caso."])

callout("pal", ["<b>Dano extrapatrimonial</b> é o dano que não é de dinheiro: honra, imagem, saúde. A CLT criou uma tabela pelo último salário: ofensa <b>leve</b> até 3 salários, <b>média</b> até 5, <b>grave</b> até 20 e <b>gravíssima</b> até 50. Para o STF (2023), a tabela é <b>parâmetro</b>, e o juiz pode ir além dela. Exemplo: a humilhação pública reiterada de um empregado pode gerar indenização acima de 50 salários."])
flashcards("fc4", [
    ("Qual a diferença entre interrupção e suspensão?",
     "Na <b>interrupção</b>, o empregado recebe salário e o tempo conta. Na <b>suspensão</b>, não recebe nem conta, em regra."),
    ("Quantos dias de falta o empregado tem pelo casamento?",
     "Até <b>3</b> dias consecutivos (art. 473, II). Pelo falecimento de familiar próximo, até <b>2</b>."),
    ("No afastamento por acidente do trabalho, o FGTS continua sendo depositado?",
     "<b>Sim</b> (Lei 8.036, art. 15, § 5º), e o tempo conta como de serviço (art. 4º, § 1º)."),
    ("Qual o prazo máximo da suspensão disciplinar?",
     "<b>30 dias</b>. Acima disso, equivale a rescisão injusta (art. 474)."),
    ("Qual a licença-paternidade cobrada no 48º Exame?",
     "<b>5 dias</b> (ADCT, art. 10, § 1º), ou 20 no Empresa Cidadã. A Lei 15.371/2026 só vigora a partir de 1º/01/2027."),
    ("O empregador responde sem culpa por acidente do trabalho?",
     "Em regra, não (art. 7º, XXVIII). Mas sim nas <b>atividades de risco</b> (Tema 932 do STF)."),
    ("Os valores do art. 223-G são teto da indenização por dano moral?",
     "<b>Não.</b> O STF decidiu que são <b>critérios orientadores</b>; o juiz pode ultrapassá-los fundamentadamente."),
])
