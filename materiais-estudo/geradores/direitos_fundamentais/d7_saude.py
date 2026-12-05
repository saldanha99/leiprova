# -*- coding: utf-8 -*-
# CAPÍTULO VII — SAÚDE E DIREITOS SOCIAIS
opener("VII", "Capítulo VII", "Saúde e<br/>direitos sociais",
       ["Os direitos sociais exigem que o Estado aja: construa hospitais, forneça remédios, ofereça vagas em creches. Como o dinheiro "
        "é limitado, surge a pergunta que o STF responde há décadas: o juiz pode mandar o Estado gastar?",
        "A FGV cobra a lista do art. 6º, a responsabilidade dos entes pela saúde e as teses do STF sobre medicamentos."],
       [("Os direitos sociais e os seus limites", "c7-soc"), ("O direito à saúde e o SUS", "c7-sus"),
        ("Medicamentos na Justiça", "c7-med"), ("Educação e outras prestações", "c7-edu"), ("Flashcards do capítulo", "fc7")],
       "cross", "Cap. VII · Saúde e direitos sociais", "cap7")

# ---------------------------------------------------------------------
H1("Os direitos sociais e os seus limites", "c7-soc", kicker="Capítulo VII · Art. 6º")
H2("A lista do art. 6º", "c7-soc-a", "media")
P("São direitos sociais a <b>educação</b>, a <b>saúde</b>, a <b>alimentação</b>, o <b>trabalho</b>, a <b>moradia</b>, o <b>transporte</b>, "
  "o <b>lazer</b>, a <b>segurança</b>, a <b>previdência social</b>, a <b>proteção à maternidade e à infância</b> e a <b>assistência aos "
  "desamparados</b> (art. 6º).")
callout("mem", [
    "A lista cresceu por emendas: <b>moradia</b> (EC 26/2000), <b>alimentação</b> (EC 64/2010) e <b>transporte</b> (EC 90/2015).",
    "Desde a EC 114/2021, o parágrafo único do art. 6º garante a todo brasileiro em situação de vulnerabilidade social o direito a uma "
    "<b>renda básica familiar</b>, garantida pelo poder público em programa permanente de transferência de renda."])
callout("pal", ["<b>Direitos sociais</b> (art. 6º) são os que exigem uma <b>prestação</b> do Estado: educação, saúde, alimentação, trabalho, moradia, transporte, lazer, segurança, previdência, proteção à maternidade e à infância, assistência aos desamparados. Exemplo: o direito à saúde se concretiza quando o SUS fornece o tratamento."])
H2("Reserva do possível, mínimo existencial e vedação do retrocesso", "c7-soc-b", "alta")
table([["Conceito", "O que significa", "Quem costuma invocar"],
       ["<b>Reserva do possível</b>", "O Estado só pode cumprir os direitos sociais dentro dos <b>recursos disponíveis</b>; os recursos são finitos e "
        "o orçamento exige escolhas", "O <b>Estado</b>, para se defender"],
       ["<b>Mínimo existencial</b>", "Há um núcleo básico de condições para uma vida digna que o Estado <b>não pode negar</b>, mesmo alegando falta de dinheiro",
        "O <b>cidadão</b>, para exigir"],
       ["<b>Vedação do retrocesso social</b>", "Direitos sociais já conquistados e regulamentados não podem ser simplesmente suprimidos, sem medida compensatória",
        "O <b>cidadão</b>, contra a lei nova"]],
      [0.24, 0.5, 0.26])
callout("ana", [
    "Pense no <b>orçamento de uma família</b>.",
    "- <b>\"Não dá para comprar tudo\"</b>: é a <b>reserva do possível</b>. A família escolhe as prioridades.",
    "- <b>\"Mas a comida das crianças não pode faltar\"</b>: é o <b>mínimo existencial</b>. Nenhuma desculpa de falta de dinheiro "
    "justifica deixar de cumpri-lo.",
    "Para o STF, a reserva do possível não pode ser usada para fugir do mínimo existencial, salvo prova concreta de impossibilidade."])
callout("stf", [
    "<b>RE 684.612, Tema 698 (2023): o juiz e as políticas públicas.</b> Um hospital municipal do Rio de Janeiro tinha falta grave de "
    "médicos e funcionários. O Ministério Público pediu ao juiz que mandasse o Município fazer concurso e contratar pessoal.",
    "O STF decidiu que a intervenção do Judiciário em políticas públicas, diante da <b>ausência ou deficiência grave</b> do serviço, "
    "<b>não viola</b> a separação de Poderes. Mas o juiz deve, em regra, apontar as <b>finalidades</b> a alcançar e determinar que a "
    "Administração apresente um <b>plano</b> e os meios para atingi-las, em vez de escolher ele mesmo as medidas."])
conceito("Os direitos sociais exigem prestações do Estado, limitadas pela <b>reserva do possível</b>, que não pode ser usada contra o "
         "<b>mínimo existencial</b>. O Judiciário pode intervir em políticas públicas em caso de omissão grave, fixando metas e exigindo um plano.")

# ---------------------------------------------------------------------
callout("pal", ["- <b>Reserva do possível</b>: o Estado só pode fazer o que o orçamento permite.",
    "- <b>Mínimo existencial</b>: mesmo sem dinheiro, o Estado não pode negar o <b>básico</b> para uma vida digna.",
    "- <b>Vedação do retrocesso</b>: o direito social já conquistado não pode ser simplesmente suprimido.",
    "Exemplo: o Município alega falta de verba para a creche; o STF entende que a vaga em creche integra o mínimo existencial."])
H1("O direito à saúde e o SUS", "c7-sus", kicker="Capítulo VII · Arts. 196 a 200")
H2("Direito de todos, dever do Estado", "c7-sus-a", "alta")
P("A saúde é <b>direito de todos e dever do Estado</b>, garantido mediante políticas sociais e econômicas que visem à redução do risco "
  "de doença e ao <b>acesso universal e igualitário</b> às ações e serviços (art. 196).")
table([["Princípio do SUS", "O que significa"],
       ["<b>Universalidade</b>", "Todos têm acesso, brasileiros ou estrangeiros, com ou sem plano de saúde, sem pagar"],
       ["<b>Integralidade</b>", "Atendimento integral, com prioridade para as atividades preventivas, sem prejuízo das assistenciais (art. 198, II)"],
       ["<b>Descentralização</b>", "Direção única em cada esfera de governo (art. 198, I)"],
       ["<b>Participação da comunidade</b>", "Conselhos e conferências de saúde (art. 198, III)"]],
      [0.32, 0.68])
B("A assistência à saúde é <b>livre à iniciativa privada</b>, que pode participar do SUS de forma <b>complementar</b>, com preferência "
  "às entidades filantrópicas e sem fins lucrativos (art. 199, caput e § 1º). É <b>vedada</b> a destinação de recursos públicos para "
  "auxílios ou subvenções a instituições privadas com fins lucrativos (§ 2º).")
B("É vedada a <b>comercialização</b> de órgãos, tecidos, sangue e seus derivados (art. 199, § 4º).")
H2("Quem responde: a solidariedade dos entes", "c7-sus-b", "altissima")
callout("stf", [
    "<b>RE 855.178, Tema 793 (2019): União, Estado ou Município?</b> Pessoas que precisavam de tratamento processavam o ente que "
    "preferissem, e os entes se defendiam dizendo que a responsabilidade era de outro, conforme as regras internas do SUS.",
    "O STF fixou que os entes da Federação são <b>solidariamente responsáveis</b> nas demandas de saúde: o cidadão pode processar "
    "<b>qualquer um</b> deles, ou todos. Mas o juiz deve <b>direcionar o cumprimento</b> conforme as regras de repartição de competências "
    "do SUS e determinar o <b>ressarcimento</b> a quem suportou o ônus financeiro."])
conceito("A saúde é direito de todos e dever do Estado, com acesso <b>universal e igualitário</b>. União, Estados e Municípios respondem "
         "<b>solidariamente</b>: o cidadão escolhe quem processar, e os entes acertam as contas entre si.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Responsabilidade solidária</b> dos entes: União, Estados e Municípios respondem <b>juntos</b> pela saúde; o cidadão pode processar qualquer um deles, e o juiz direciona o cumprimento conforme as regras de repartição do SUS (STF, Tema 793). Exemplo: imagine que um advogado processe o Estado e o Município pedindo uma cirurgia urgente."])
H1("Medicamentos na Justiça", "c7-med", kicker="Capítulo VII · Temas 6, 500 e 1.234 e Súmulas Vinculantes 60 e 61")
H2("Três situações, três regras", "c7-med-a", "alta")
P("A pergunta é sempre a mesma: o juiz pode obrigar o SUS a fornecer um remédio? A resposta depende da situação do medicamento:")
ill("O caminho de um pedido de remédio", 152, flow_fn([
    ("Registrado e no SUS", "está nas listas do SUS: deve ser fornecido; recusa é ilegal", False),
    ("Registrado, fora do SUS", "regra: não. Exceção: requisitos cumulativos do Tema 6 (SV 61)", False),
    ("Sem registro na Anvisa", "regra: não. Exceção: mora da Anvisa e registro no exterior (Tema 500)", True)]))
callout("pal", ["<b>Registro na Anvisa</b> é a autorização para o remédio ser vendido no Brasil. <b>Incorporação ao SUS</b> é a decisão de oferecê-lo de graça na rede pública. São três situações: <b>incorporado</b> (o SUS fornece), <b>registrado mas não incorporado</b> (só em casos excepcionais) e <b>sem registro</b> (em regra, não)."])
H2("Registrado na Anvisa, mas não incorporado ao SUS", "c7-med-b", "alta")
callout("stf", [
    "<b>RE 566.471, Tema 6 (2024), e Súmula Vinculante 61: o remédio fora das listas.</b> Uma paciente pedia ao Estado do Rio Grande do "
    "Norte um medicamento de alto custo, registrado na Anvisa, mas não incluído nas listas do SUS. O processo levou anos e resultou em "
    "uma das teses mais importantes sobre o tema.",
    "O STF decidiu que, <b>em regra</b>, o Estado <b>não</b> é obrigado a fornecer medicamento registrado mas <b>não incorporado</b> ao SUS. "
    "<b>Excepcionalmente</b>, o juiz pode determinar o fornecimento se o autor provar, de forma <b>cumulativa</b>: a negativa do pedido "
    "administrativo; a ilegalidade do ato de não incorporação ou a demora excessiva em analisá-la; a impossibilidade de substituição "
    "por outro remédio das listas do SUS; a eficácia e segurança comprovadas por evidências científicas de alto nível; a "
    "imprescindibilidade clínica do tratamento; e a incapacidade financeira de custeá-lo."])
H2("Sem registro na Anvisa", "c7-med-c", "media")
callout("stf", [
    "<b>RE 657.718, Tema 500 (2019): o remédio sem registro.</b> Pacientes pediam medicamentos ainda não registrados no Brasil, alguns "
    "experimentais.",
    "O STF fixou que o Estado <b>não pode ser obrigado</b> a fornecer medicamentos <b>experimentais</b>. A ausência de registro na Anvisa "
    "impede, como regra, o fornecimento por decisão judicial. A exceção exige três requisitos: <b>mora irrazoável</b> da Anvisa em "
    "apreciar o pedido de registro; existência de registro em <b>renomadas agências estrangeiras</b>; e inexistência de <b>substituto "
    "terapêutico</b> registrado no Brasil. Nesses casos, a ação deve ser proposta contra a <b>União</b>."])
H2("Quem julga", "c7-med-d", "media")
B("Pelo <b>Tema 1.234</b> (RE 1.366.243, 2024) e pela <b>Súmula Vinculante 60</b>, nas ações sobre medicamentos <b>não incorporados</b> "
  "ao SUS, se o custo anual do tratamento for igual ou superior a <b>210 salários mínimos</b>, a ação corre na <b>Justiça Federal</b> "
  "contra a <b>União</b>; abaixo disso, na <b>Justiça Estadual</b>. Os pedidos devem observar os acordos firmados entre os entes e "
  "homologados pelo STF.")
callout("fgv", ["Pegadinha: \"o juiz deve obrigar o Estado a fornecer qualquer medicamento prescrito pelo médico do paciente\". "
                "<b>Errado</b>: o medicamento fora das listas do SUS só é fornecido em caráter <b>excepcional</b>, com requisitos "
                "<b>cumulativos</b> (Tema 6; SV 61), e o medicamento <b>experimental</b> nunca é fornecido (Tema 500)."])
conceito("Medicamento nas listas do SUS deve ser fornecido. Fora das listas, só <b>excepcionalmente</b>, com requisitos cumulativos "
         "(Tema 6). Sem registro na Anvisa, a regra é a negativa, e o <b>experimental</b> nunca é fornecido (Tema 500).")

# ---------------------------------------------------------------------
callout("pal", ["Pelos Temas 6, 500 e 1.234 do STF, quem pede remédio fora da lista do SUS precisa provar, entre outros pontos, que <b>não pode pagar</b>, que o remédio é <b>imprescindível</b> e que <b>não há substituto</b> no SUS. Os pedidos de remédio sem registro na Anvisa vão contra a <b>União</b>, na Justiça Federal. Exemplo: o paciente com doença rara apresenta laudo médico mostrando que nenhum remédio do SUS funciona para ele."])
H1("Educação e outras prestações", "c7-edu", kicker="Capítulo VII · Arts. 205 a 208")
H2("Creche e pré-escola", "c7-edu-a", "media")
callout("stf", [
    "<b>RE 1.008.166, Tema 548 (2022): a vaga na creche.</b> Uma mãe pediu à Justiça uma vaga em creche pública para o "
    "filho. O Município alegou que não havia vagas e que o juiz não podia interferir no orçamento.",
    "O STF decidiu que a educação básica em todas as fases, inclusive <b>creche</b> e <b>pré-escola</b> (crianças de até 5 anos), é "
    "<b>direito fundamental</b> e <b>dever do Estado</b>, que pode ser exigido <b>individualmente</b> na Justiça. O poder público tem o "
    "dever jurídico de dar efetividade a esse direito."])
B("A educação básica é <b>obrigatória e gratuita</b> dos <b>4 aos 17 anos</b> (art. 208, I). O acesso ao ensino obrigatório e gratuito "
  "é <b>direito público subjetivo</b>, e o seu não oferecimento importa responsabilidade da autoridade competente (art. 208, §§ 1º e 2º).")
B("É inconstitucional a cobrança de <b>taxa de matrícula</b> nas universidades públicas (SV 12). Mas a universidade pública pode "
  "cobrar por cursos de <b>especialização</b> (RE 597.854, Tema 535).")
conceito("A educação básica, da creche ao ensino médio, é <b>direito público subjetivo</b>: a criança pode exigir a vaga na Justiça, e "
         "o Estado não pode alegar falta de recursos para negá-la.")

callout("pal", ["A educação infantil em <b>creche e pré-escola</b> (crianças até 5 anos) é dever do Estado, e o Judiciário pode <b>obrigar</b> o Município a oferecer a vaga (STF, Tema 548). Exemplo: a mãe que trabalha não encontra vaga na creche municipal; o advogado entra com ação e o juiz manda matricular a criança."])
flashcards("fc7", [
    ("Quais direitos sociais foram incluídos no art. 6º por emenda?",
     "<b>Moradia</b> (EC 26/2000), <b>alimentação</b> (EC 64/2010) e <b>transporte</b> (EC 90/2015)."),
    ("O que é o mínimo existencial?",
     "O núcleo básico de condições para uma vida digna que o Estado <b>não pode negar</b>, mesmo alegando falta de recursos."),
    ("O Judiciário pode intervir em políticas públicas?",
     "<b>Sim</b>, em caso de omissão grave, fixando metas e exigindo um <b>plano</b> da Administração (Tema 698)."),
    ("Na ação de saúde, qual ente responde?",
     "<b>Todos, solidariamente</b>; o juiz direciona o cumprimento conforme as regras do SUS (Tema 793)."),
    ("O Estado deve fornecer remédio registrado, mas fora das listas do SUS?",
     "Em regra, <b>não</b>; excepcionalmente, com requisitos <b>cumulativos</b> (Tema 6; SV 61)."),
    ("O Estado pode ser obrigado a fornecer remédio experimental?",
     "<b>Não</b> (Tema 500)."),
    ("Quando a ação de medicamento não incorporado vai à Justiça Federal?",
     "Quando o custo anual é de <b>210 salários mínimos</b> ou mais (Tema 1.234; SV 60)."),
    ("A vaga em creche pode ser exigida judicialmente?",
     "<b>Sim</b>: é direito fundamental exigível individualmente (Tema 548)."),
])
