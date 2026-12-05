# -*- coding: utf-8 -*-
# CAPÍTULO II — ATOS, PRAZOS E DESPESAS
opener("II", "Capítulo II", "Atos, prazos<br/>e despesas",
       ["Todo processo tem regras sobre o tempo (os prazos) e sobre o dinheiro (as custas, os honorários e as multas).",
        "A Reforma de 2017 mudou muito esta parte, e o STF corrigiu parte da mudança na ADI 5.766. É daqui que vêm as questões sobre "
        "gratuidade, honorários de sucumbência e litigância de má-fé."],
       [("Prazos e atos processuais", "c2-prazo"), ("Jus postulandi e representação", "c2-jus"),
        ("Custas processuais", "c2-custas"), ("Justiça gratuita", "c2-grat"),
        ("Honorários advocatícios e periciais", "c2-hon"), ("Litigância de má-fé", "c2-mf"),
        ("Compensação, dedução e retenção", "c2-comp"), ("Flashcards do capítulo", "fc2")],
       "coins", "Cap. II · Atos, prazos e despesas", "cap2")

# ---------------------------------------------------------------------
H1("Prazos e atos processuais", "c2-prazo", kicker="Capítulo II · Arts. 770 a 775-A e 841 da CLT")
H2("Como os prazos são contados", "c2-prazo-a", "alta")
B("Os prazos são contados em <b>dias úteis</b>, excluído o dia do começo e incluído o do vencimento (art. 775, caput). A regra veio "
  "com a Reforma de 2017; antes, a contagem era em dias corridos.")
B("O juiz pode <b>prorrogar</b> os prazos quando necessário, e alterar a <b>ordem de produção das provas</b> conforme a necessidade "
  "do conflito (art. 775, §§ 1º e 2º).")
B("Os prazos ficam <b>suspensos de 20 de dezembro a 20 de janeiro</b>, inclusive (art. 775-A). Nesse período não se realizam "
  "audiências nem sessões de julgamento, mas os juízes e servidores continuam trabalhando.")
B("Intimação feita no <b>sábado</b>: considera-se feita no primeiro dia útil seguinte, e o prazo começa no dia útil subsequente (Súmula 262, I).")
B("Os atos processuais são <b>públicos</b> e realizados em dias úteis, das <b>6 às 20 horas</b> (art. 770). A penhora pode ser feita "
  "em domingo ou feriado, com autorização expressa do juiz (parágrafo único).")
callout("pal", ["Os prazos são contados em <b>dias úteis</b>, excluindo o dia do começo e incluindo o do fim. Entre <b>20 de dezembro e 20 de janeiro</b>, os prazos ficam <b>suspensos</b>. Exemplo: intimada numa sexta-feira, a empresa começa a contar o prazo na segunda-feira."])
H2("A notificação do reclamado", "c2-prazo-b", "alta")
P("No processo do trabalho, a citação se chama <b>notificação</b> e é feita, em regra, pelo <b>correio</b>, sem necessidade de ser "
  "pessoal (art. 841, § 1º). O servidor a envia em <b>48 horas</b> depois de recebida a petição inicial, e a audiência deve ocorrer "
  "depois de pelo menos <b>5 dias</b> do recebimento da notificação (art. 841, caput).")
B("Presume-se recebida a notificação <b>48 horas</b> depois de postada. Se o destinatário alegar que não recebeu ou que recebeu "
  "atrasado, ele tem de provar (Súmula 16).")
B("Contra a <b>Fazenda Pública</b>, o prazo mínimo entre a notificação e a audiência é contado em <b>quádruplo</b>: 20 dias "
  "(Decreto-Lei 779/1969, art. 1º, II). O prazo de recurso da Fazenda é em <b>dobro</b>: 16 dias (art. 1º, III).")
B("Depois de oferecida a contestação, ainda que eletronicamente, o reclamante <b>não pode desistir</b> da ação sem o consentimento "
  "do reclamado (art. 841, § 3º).")
callout("mem", ["Notificação: <b>48 horas</b> para enviar, <b>48 horas</b> para presumir recebida, <b>5 dias</b> até a audiência "
                "(Fazenda: <b>20 dias</b>). Prazos em <b>dias úteis</b>, suspensos de <b>20/12 a 20/01</b>."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Notificação</b> é o aviso ao reclamado de que foi processado. Vai pelo <b>correio</b> e se presume recebida <b>48 horas</b> depois de postada (Súmula 16 do TST). Entre o recebimento e a audiência, precisa haver pelo menos <b>5 dias</b>. Exemplo: notificada 3 dias antes da audiência, a empresa pode pedir o adiamento."])
H1("Jus postulandi e representação", "c2-jus", kicker="Capítulo II · Art. 791 da CLT e Súmula 425 do TST")
H2("A parte pode litigar sem advogado", "c2-jus-a", "alta")
P("Na Justiça do Trabalho, empregados e empregadores podem reclamar <b>pessoalmente</b> e acompanhar as suas reclamações até o "
  "final (art. 791). É o <b>jus postulandi</b>: o direito de postular sem advogado. Mas ele tem limites, fixados pela Súmula 425 do TST.")
table([["Onde o jus postulandi vale", "Onde não vale (precisa de advogado)"],
       ["Varas do Trabalho e Tribunais Regionais do Trabalho", "<b>Recursos de competência do TST</b> (recurso de revista, embargos, agravo de instrumento no TST)"],
       ["Reclamação, contestação, audiência e recurso ordinário", "<b>Ação rescisória</b>"],
       ["Execução nas Varas", "<b>Ação cautelar</b> e <b>mandado de segurança</b>"],
       ["", "<b>Acordo extrajudicial</b> (art. 855-B: advogados obrigatórios e distintos)"]],
      [0.5, 0.5])
callout("fgv", ["A FGV pergunta: \"o empregado pode, sem advogado, interpor recurso de revista?\". <b>Não</b>: o jus postulandi não "
                "alcança os recursos de competência do TST (Súmula 425). E no acordo extrajudicial cada parte precisa do <b>seu</b> advogado."])
callout("pal", ["<b>Jus postulandi</b> é poder atuar <b>sem advogado</b>, mas só na <b>Vara e no TRT</b>. Não vale no <b>TST</b>, na ação rescisória, na ação cautelar e no mandado de segurança (Súmula 425). Exemplo: Ana fez a reclamação sozinha e venceu no TRT; para responder a um recurso de revista no TST, precisa de advogado."])
H2("Mandato tácito e preposto", "c2-jus-b", "media")
B("A procuração pode ser outorgada <b>na própria audiência</b>, registrada em ata, a pedido verbal da parte (mandato <i>apud acta</i>, "
  "art. 791, § 3º). O advogado que comparece com a parte e atua sem procuração tem <b>mandato tácito</b>, mas não pode "
  "substabelecer (OJ 200 da SDI-1).")
B("O empregador pode ser representado na audiência por <b>preposto</b> que tenha conhecimento dos fatos. Desde a Reforma, o "
  "preposto <b>não precisa ser empregado</b> da empresa (art. 843, §§ 1º e 3º).")

# ---------------------------------------------------------------------
callout("pal", ["<b>Preposto</b> é quem representa a empresa na audiência e precisa <b>conhecer os fatos</b>; desde 2017, <b>não precisa ser empregado</b>. <b>Mandato tácito</b> é quando o advogado atua sem procuração escrita, mas consta na ata da audiência como advogado da parte. Exemplo: o contador da empresa pode ser preposto."])
H1("Custas processuais", "c2-custas", kicker="Capítulo II · Arts. 789 a 790-A da CLT")
H2("Quanto e quem paga", "c2-custas-a", "alta")
P("As custas são a taxa paga ao Estado pelo serviço da Justiça. No processo de conhecimento, elas são de <b>2%</b>, com mínimo de "
  "<b>R$ 10,64</b> e máximo de <b>4 vezes o teto dos benefícios do Regime Geral de Previdência Social</b> (art. 789).")
table([["Situação", "Base das custas (2%)"],
       ["Acordo ou condenação", "Valor do <b>acordo</b> ou da <b>condenação</b>"],
       ["Extinção sem resolução do mérito ou improcedência", "Valor da <b>causa</b>"],
       ["Ação declaratória ou constitutiva", "Valor da <b>causa</b>"],
       ["Valor indeterminado", "O valor que o juiz <b>fixar</b>"]],
      [0.48, 0.52])
B("As custas são pagas pelo <b>vencido</b>, depois do trânsito em julgado. Se houver <b>recurso</b>, devem ser pagas e comprovadas "
  "<b>dentro do prazo recursal</b> (art. 789, § 1º).")
B("No <b>acordo</b>, se as partes não combinarem outra coisa, as custas são divididas em <b>partes iguais</b> (art. 789, § 3º).")
B("Na <b>execução</b>, as custas são sempre do <b>executado</b> e pagas <b>ao final</b> (art. 789-A). Por isso o agravo de petição não "
  "exige o pagamento prévio de custas.")
B("São <b>isentos</b> de custas: a União, os Estados, o Distrito Federal, os Municípios e as suas autarquias e fundações públicas que "
  "não explorem atividade econômica, o Ministério Público do Trabalho e os beneficiários da justiça gratuita (art. 790-A).")
callout("caso", [
    "<i>Caso fictício.</i> Bruna pede R$ 80.000,00 e o juiz condena a empresa a pagar R$ 30.000,00. Quem paga as custas e quanto?",
    "A <b>empresa</b>, vencida, paga 2% sobre o valor da <b>condenação</b>: R$ 600,00. No processo do trabalho, a sucumbência parcial "
    "não divide as custas: quem perde em parte paga as custas sobre o valor da condenação. Já os honorários, como se verá, são recíprocos."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Custas</b> são a taxa paga ao Estado pelo processo: <b>2%</b> do valor da condenação ou do acordo, pagas por <b>quem perde</b> e, em regra, no fim. Para <b>recorrer</b>, porém, quem recorre paga e comprova as custas no prazo do recurso. Exemplo: condenada em R$ 50.000, a loja paga R$ 1.000 de custas para apresentar o recurso."])
H1("Justiça gratuita", "c2-grat", kicker="Capítulo II · Art. 790, §§ 3º e 4º, e ADI 5.766")
H2("Quem tem direito", "c2-grat-a", "alta")
P("O juiz pode conceder a justiça gratuita, a requerimento ou <b>de ofício</b>, em qualquer instância (art. 790, §§ 3º e 4º):")
B("a quem recebe salário <b>igual ou inferior a 40% do teto</b> dos benefícios do Regime Geral de Previdência Social; ou")
B("a quem <b>comprovar insuficiência de recursos</b> para pagar as custas do processo, ainda que ganhe acima desse limite.")
callout("stf", [
    "<b>Tema 21 dos recursos repetitivos (2024): basta a declaração?</b> Depois da Reforma, os juízes divergiam "
    "sobre como o trabalhador que ganha acima de 40% do teto \"comprova\" a insuficiência de recursos: com documentos, ou com a "
    "simples declaração de pobreza assinada?",
    "O Pleno do TST fixou que a <b>declaração de hipossuficiência</b>, feita sob as penas da lei, é <b>suficiente</b> para comprovar a "
    "insuficiência de recursos. A parte contrária pode <b>impugnar</b> o pedido com provas, e o juiz decide. Para quem ganha até 40% "
    "do teto, o juiz deve conceder o benefício mesmo sem pedido."], title="O TST JÁ DECIDIU")
B("<b>Pessoa jurídica</b> também pode receber a gratuidade, mas precisa demonstrar de forma <b>cabal</b> que não pode pagar as despesas; "
  "a mera declaração não basta (Súmula 463, II).")
callout("pal", ["<b>Justiça gratuita</b> é a dispensa das despesas do processo. Tem direito quem ganha até <b>40% do teto do INSS</b> ou quem <b>prova</b> que não pode pagar. Exemplo: Ana ganhava 1 salário mínimo; o juiz concede a gratuidade, inclusive de ofício."])
H2("O que o beneficiário paga, depois da ADI 5.766", "c2-grat-b", "altissima")
callout("stf", [
    "<b>ADI 5.766 (2021): o acesso à Justiça do trabalhador pobre.</b> A Reforma de 2017 mandou que o trabalhador beneficiário da "
    "justiça gratuita pagasse os honorários do perito e do advogado da empresa quando perdesse, usando inclusive os créditos que "
    "ganhasse no próprio processo ou em outro. A Procuradoria-Geral da República questionou a regra.",
    "O STF declarou inconstitucionais essas partes: o beneficiário <b>não paga os honorários periciais</b> (a União arca), e os "
    "<b>honorários de sucumbência</b> não podem ser descontados dos créditos que ele obtiver em juízo. A dívida de honorários fica "
    "<b>suspensa por 2 anos</b>, e só pode ser cobrada se o credor provar que a pobreza acabou. Mas o STF manteve a regra que "
    "manda o reclamante <b>ausente à audiência</b> pagar as custas, salvo motivo justificado."])
ill("O beneficiário da gratuidade paga?", 178, grid_fn(
    ["PAGA?", "REGRA"],
    [("Custas do processo", [False, "isento (art. 790-A)"]),
     ("Honorários do perito", [False, "a União paga (ADI 5.766)"]),
     ("Honorários de sucumbência", ["suspenso", "2 anos; só se a pobreza acabar"]),
     ("Custas por faltar à audiência", [True, "salvo motivo justificado em 15 dias"]),
     ("Multa por má-fé", [True, "a gratuidade não afasta multas"]),
     ("Depósito recursal", [False, "isento (art. 899, § 10)"])], head_h=26),
    caption="Art. 790-B, art. 791-A, § 4º, e art. 844, § 2º, da CLT, como interpretados pelo STF na ADI 5.766.")
callout("upd", ["Tese vinculante recente do TST: a condenação por <b>litigância de má-fé</b> não impede a concessão da justiça gratuita. "
                "A gratuidade, porém, não afasta o dever de pagar a <b>multa</b> imposta (art. 98, § 4º, do CPC)."])

# ---------------------------------------------------------------------
callout("pal", ["Depois do STF (ADI 5.766), o beneficiário da justiça gratuita que perde um pedido <b>não paga honorários periciais</b> (paga a União) e os <b>honorários do advogado</b> da outra parte ficam <b>suspensos</b>: só podem ser cobrados em <b>2 anos</b> se a situação dele melhorar; depois, se extinguem. Exemplo: Ana perde o pedido de dano moral; os honorários do advogado da loja ficam em suspenso."])
H1("Honorários advocatícios e periciais", "c2-hon", kicker="Capítulo II · Arts. 790-B e 791-A da CLT")
H2("Honorários de sucumbência", "c2-hon-a", "altissima")
P("Desde a Reforma de 2017, o processo do trabalho tem honorários de sucumbência, como o processo civil. Antes, eles só eram "
  "devidos em casos especiais (assistência pelo sindicato, Súmula 219).")
B("Percentual de <b>5% a 15%</b> sobre o valor da liquidação, sobre o proveito econômico ou, se não for possível medi-lo, sobre o "
  "valor atualizado da causa (art. 791-A, caput).")
B("São devidos também nas ações <b>contra a Fazenda Pública</b> e nas ações em que a parte estiver assistida ou substituída pelo "
  "<b>sindicato</b> (§ 1º). Cabem também na <b>reconvenção</b> (§ 5º).")
B("Na <b>procedência parcial</b>, há <b>sucumbência recíproca</b>, e é <b>vedada a compensação</b> entre os honorários (§ 3º): cada "
  "parte paga os honorários do advogado da outra sobre a parte em que perdeu.")
B("Para fixar o percentual, o juiz considera o grau de zelo do profissional, o lugar da prestação do serviço, a natureza e a "
  "importância da causa e o trabalho e o tempo exigidos (§ 2º).")
callout("caso", [
    "<i>Caso fictício.</i> Diego pede R$ 100.000,00: R$ 60.000,00 de horas extras e R$ 40.000,00 de dano moral. Ganha só as horas "
    "extras. O juiz fixa honorários de 10%.",
    "A empresa paga ao advogado de Diego 10% sobre R$ 60.000,00 (R$ 6.000,00). Diego paga ao advogado da empresa 10% sobre os "
    "R$ 40.000,00 do pedido rejeitado (R$ 4.000,00), <b>sem compensação</b>. Se Diego for beneficiário da justiça gratuita, a dívida "
    "dele fica suspensa por 2 anos e não pode ser descontada dos R$ 60.000,00 que ganhou."])
callout("pal", ["<b>Honorários de sucumbência</b> são pagos por <b>quem perde</b> ao <b>advogado</b> de quem ganha: de <b>5% a 15%</b> do valor. Se cada lado perde uma parte (sucumbência recíproca), cada um paga ao advogado do outro, <b>sem compensar</b>. Exemplo: Ana ganha as horas extras e perde o dano moral; a loja paga honorários sobre as horas extras e Ana, sobre o dano moral."])
H2("Honorários periciais", "c2-hon-b", "alta")
B("São pagos pela parte <b>sucumbente na pretensão objeto da perícia</b> (art. 790-B, caput). Se a perícia concluiu que não havia "
  "insalubridade, paga quem pediu o adicional.")
B("O juiz <b>não pode exigir adiantamento</b> dos honorários periciais (art. 790-B, § 3º). Pode deferir o <b>parcelamento</b> (§ 2º).")
B("Se o sucumbente for <b>beneficiário da justiça gratuita</b>, a <b>União</b> paga (ADI 5.766; Resolução 247/2019 do CSJT).")
B("Os honorários do <b>assistente técnico</b> são sempre da parte que o indicou, ainda que vença na perícia (Súmula 341).")

# ---------------------------------------------------------------------
callout("pal", ["<b>Perito</b> é o especialista que o juiz nomeia para examinar algo técnico, como o ambiente insalubre. Os <b>honorários periciais</b> são pagos por quem <b>perdeu no assunto da perícia</b>. Exemplo: a perícia diz que não havia insalubridade; quem paga o perito é o empregado, salvo se tiver justiça gratuita."])
H1("Litigância de má-fé", "c2-mf", kicker="Capítulo II · Arts. 793-A a 793-D da CLT")
H2("Quem responde e quanto", "c2-mf-a", "media")
P("Responde por perdas e danos quem litigar de má-fé como <b>reclamante</b>, <b>reclamado</b> ou <b>interveniente</b> (art. 793-A). "
  "As condutas são as do art. 793-B: deduzir pretensão contra texto de lei ou fato incontroverso, alterar a verdade dos fatos, usar "
  "o processo para objetivo ilegal, resistir injustificadamente ao andamento do processo, proceder de modo temerário, provocar "
  "incidente infundado e interpor recurso manifestamente protelatório.")
B("A multa é <b>superior a 1% e inferior a 10%</b> do valor corrigido da causa, mais a indenização dos prejuízos da outra parte e "
  "os honorários e despesas (art. 793-C, caput).")
B("Se o valor da causa for irrisório ou inestimável, a multa pode chegar a <b>2 vezes o teto</b> dos benefícios do RGPS (§ 2º).")
B("A <b>testemunha</b> que altera a verdade dos fatos ou omite fatos essenciais também paga a multa (art. 793-D), aplicada nos próprios autos.")
callout("mem", ["Má-fé: multa <b>entre 1% e 10%</b> do valor da causa (exclusivos). Honorários: <b>5% a 15%</b>. Custas: <b>2%</b>."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Litigância de má-fé</b> é usar o processo de forma desonesta: mentir sobre fatos, recorrer só para atrasar, pedir o que sabe que não tem. A multa vai de <b>mais de 1% a menos de 10%</b> do valor da causa, e também pode atingir a <b>testemunha</b> que mente. Exemplo: o empregado inventa horas extras e a prova mostra o contrário."])
H1("Compensação, dedução e retenção", "c2-comp", kicker="Capítulo II · Art. 767 da CLT e Súmulas 18 e 48")
H2("A diferença entre compensar e deduzir", "c2-comp-a", "alta")
table([["", "Compensação", "Dedução"],
       ["O que é", "Abater uma <b>dívida diferente</b> que o empregado tem com o empregador (um empréstimo, por exemplo)",
        "Abater o que já foi pago <b>sob o mesmo título</b> (as horas extras já pagas, do total de horas extras devidas)"],
       ["Quando alegar", "Só como <b>matéria de defesa</b>, na <b>contestação</b> (art. 767; Súmula 48)", "Pode ser determinada <b>de ofício</b> pelo juiz (OJ 415 da SDI-1)"],
       ["Limite", "Só dívidas de natureza <b>trabalhista</b> (Súmula 18)", "Evita o enriquecimento sem causa"]],
      [0.18, 0.41, 0.41])
B("A <b>retenção</b> (o empregador segura um bem ou valor do empregado até que este cumpra uma obrigação) também é matéria de "
  "defesa, alegada na contestação (art. 767).")
B("Na <b>rescisão</b>, a compensação não pode passar do valor de <b>1 mês de remuneração</b> do empregado (art. 477, § 5º).")
callout("fgv", ["Pegadinha: \"a empresa pode alegar a compensação em razões finais ou no recurso\". <b>Errado</b>: a compensação "
                "precisa ser alegada na <b>contestação</b>, sob pena de preclusão (Súmula 48). E só de dívida trabalhista (Súmula 18): "
                "uma dívida de aluguel do empregado com a empresa não pode ser compensada."])

callout("pal", ["<b>Compensar</b> é abater uma dívida <b>diferente</b> que o empregado tem com a empresa; só vale para dívida <b>trabalhista</b> e precisa ser pedido na <b>contestação</b> (Súmulas 18 e 48). <b>Deduzir</b> é abater o que já foi pago <b>pelo mesmo título</b>; o juiz faz até de ofício. Exemplo: a empresa pagou R$ 500 de horas extras; o juiz deduz esse valor da condenação em horas extras."])
flashcards("fc2", [
    ("Como se contam os prazos no processo do trabalho?",
     "Em <b>dias úteis</b>, excluído o dia do começo e incluído o do vencimento (art. 775). Suspensos de <b>20/12 a 20/01</b>."),
    ("Em quanto tempo se presume recebida a notificação postal?",
     "<b>48 horas</b> depois da postagem; o ônus de provar o contrário é do destinatário (Súmula 16)."),
    ("Onde o jus postulandi não vale?",
     "Nos <b>recursos de competência do TST</b>, na <b>ação rescisória</b>, na <b>cautelar</b> e no <b>mandado de segurança</b> (Súmula 425)."),
    ("Quais os limites das custas no processo de conhecimento?",
     "<b>2%</b>, com mínimo de R$ 10,64 e máximo de <b>4 vezes o teto</b> do RGPS (art. 789)."),
    ("Quem tem direito à justiça gratuita?",
     "Quem ganha até <b>40% do teto</b> do RGPS ou quem comprova insuficiência; a <b>declaração</b> basta (TST, Tema 21)."),
    ("O beneficiário da gratuidade paga os honorários do perito?",
     "<b>Não.</b> A <b>União</b> paga (ADI 5.766)."),
    ("Na procedência parcial, os honorários se compensam?",
     "<b>Não.</b> Há sucumbência recíproca e é <b>vedada a compensação</b> (art. 791-A, § 3º)."),
    ("Até quando a empresa pode alegar compensação?",
     "Só na <b>contestação</b> (Súmula 48), e só de dívidas <b>trabalhistas</b> (Súmula 18)."),
])
