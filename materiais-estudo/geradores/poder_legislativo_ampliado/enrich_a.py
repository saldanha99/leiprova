# -*- coding: utf-8 -*-
# Inserções: Introdução, Capítulos I a III. Cada item: (âncora, "before"/"after", código)
INS = []

INS.append(('O processo legislativo (arts. 59 a 69) está no guia nº 02.", "lead")', "after", r'''
P("Esta é a <b>edição ampliada</b>. Os temas importantes vêm explicados em camadas: primeiro o sentido da regra, em palavras simples; "
  "depois uma comparação com o dia a dia; então a regra técnica; e, por fim, um caso prático e os julgados do STF contados como histórias. "
  "O texto ficou mais longo porque foi escrito para ser lido com calma, como uma aula, e não só revisado.")
'''))

INS.append(('H3("A parte interativa")', "before", r'''
H3("As caixas da explicação em camadas")
desc2 = {"ana": "a comparação com o dia a dia, com o papel de cada personagem entre aspas.",
         "caso": "uma história jurídica, às vezes fictícia, contada como se tivesse acontecido.",
         "stf": "o julgado narrado: qual era o caso, o que aconteceu e o que o Supremo decidiu.",
         "cor": "as posições majoritária e minoritária, e qual delas levar para a prova."}
for k in ["ana", "caso", "stf", "cor"]:
    edge, bg, label = KIND[k]
    B('<font name="UI-SB" size="7.6" color="%s">%s</font>  —  %s' % (edge, sp(label), desc2[k]))
'''))

INS.append(('ill("Os três chapéus do Legislativo"', "before", r'''
callout("ana", [
    "Pense no <b>conselho de um condomínio</b>. Ele aprova as regras da convivência, confere as contas do síndico e, se for o caso, "
    "decide se o síndico deve ser destituído. São três atividades diferentes feitas pelo mesmo grupo de pessoas.",
    "- <b>\"Aprovar as regras\"</b> é <b>legislar</b>: fazer leis e emendar a Constituição.",
    "- <b>\"Conferir as contas do síndico\"</b> é <b>fiscalizar</b>: CPIs, pedidos de informação e o controle feito com o Tribunal de Contas.",
    "- <b>\"Decidir sobre a destituição\"</b> é <b>julgar</b>: o impeachment do Presidente.",
    "E o conselho ainda cuida da própria sala de reuniões e dos funcionários dela: é a função de <b>administrar</b>."])
'''))

# ---------------- CAPÍTULO I
INS.append(('H2("Independência, harmonia, típicas e atípicas"', "after", r'''
P("Separar os Poderes não significa colocá-los em salas fechadas, sem contato. Significa dar a cada um uma <b>vocação principal</b> e "
  "garantir que nenhum deles mande nos outros. Ao mesmo tempo, a Constituição permite que cada Poder faça, em pequena escala, tarefas que "
  "seriam do outro, quando isso é necessário para ele funcionar com autonomia.")
callout("ana", [
    "Num <b>restaurante</b>, a cozinha prepara os pratos, o salão atende os clientes e o caixa cuida do dinheiro. Cada setor tem a sua "
    "tarefa principal. Mas o salão também monta uma salada simples na hora, e a cozinha também organiza o próprio estoque.",
    "- <b>\"Preparar os pratos\"</b>, para a cozinha, é a <b>função típica</b>: a vocação do setor.",
    "- <b>\"A salada montada no salão\"</b> é a <b>função atípica</b>: uma tarefa de outro setor, feita em escala menor e porque a regra permite.",
    "- <b>\"Nenhum setor manda no outro\"</b> é a <b>independência</b>; <b>\"todos trabalham para o mesmo cliente\"</b> é a <b>harmonia</b>."])
'''))

INS.append(('H2("Freios e contrapesos"', "after", r'''
callout("ana", [
    "O <b>cofre de um banco</b> só abre com <b>duas chaves</b>, guardadas por pessoas diferentes. Nenhuma das duas, sozinha, consegue "
    "abri-lo. Não é falta de confiança em uma delas: é um sistema pensado para que ninguém tenha poder total.",
    "- <b>\"As chaves\"</b> são os <b>Poderes</b>.",
    "- <b>\"Precisar das duas\"</b> são os <b>freios e contrapesos</b>: o Presidente indica, mas o Senado aprova; o Congresso aprova a lei, mas o STF pode anulá-la."])
'''))

INS.append(('H2("Poder uno e Poderes constituídos"', "before", r'''
callout("caso", [
    "<i>Caso fictício.</i> A Assembleia Legislativa de um Estado aprova lei determinando que o Governador só poderá nomear secretários depois "
    "de aprovação prévia dos deputados. A lei é <b>inconstitucional</b>: o modelo federal não prevê aprovação legislativa para a nomeação de "
    "Ministros, e criar esse controle extra quebra a independência do Executivo. Os freios e contrapesos são os que a Constituição criou, e não "
    "outros inventados pelo legislador estadual."])
'''))

INS.append(('H2("Bicameralismo federativo"', "after", r'''
P("O Brasil é uma <b>federação</b>: uma união de Estados autônomos. Por isso o Congresso tem duas Casas com papéis distintos. Uma delas "
  "representa as <b>pessoas</b>, e cresce conforme a população de cada Estado. A outra representa os <b>Estados</b> em si, todos com o mesmo "
  "peso, para que os mais populosos não decidam tudo sozinhos.")
callout("ana", [
    "Imagine um <b>condomínio com vários prédios</b> de tamanhos diferentes. Para que as decisões sejam justas, ele tem dois conselhos. "
    "No primeiro, cada prédio tem representantes em número proporcional aos apartamentos. No segundo, cada prédio tem <b>três</b> "
    "representantes, seja grande ou pequeno.",
    "- <b>\"O primeiro conselho\"</b> é a <b>Câmara</b>: representação proporcional ao povo.",
    "- <b>\"O segundo conselho\"</b> é o <b>Senado</b>: 3 senadores por Estado e pelo DF.",
    "- <b>\"Os prédios\"</b> são os <b>Estados</b>. As lojas do térreo, que não têm voto em nenhum conselho, seriam os <b>Municípios</b>."])
'''))

INS.append(('H2("Julgamento de crimes de responsabilidade"', "before", r'''
callout("stf", [
    "<b>ADI 4.700 (2021): o pedido de informação \"de qualquer deputado\".</b> A Constituição do Rio de Janeiro permitia que <b>qualquer deputado</b> "
    "estadual requisitasse informações a secretários de Estado, sob pena de crime de responsabilidade. O Governador questionou a regra.",
    "O STF a declarou inconstitucional. Pelo modelo federal (art. 50, § 2º), o pedido é um ato <b>da Mesa</b>, órgão colegiado, e não de cada "
    "parlamentar. Dar esse poder a cada deputado individualmente multiplicaria os pedidos sob ameaça de crime e desequilibraria a relação entre "
    "os Poderes. Pela simetria, os Estados devem seguir o modelo."])
'''))

INS.append(('H2("As duas Casas lado a lado"', "after", r'''
P("As duas Casas são diferentes em quase tudo: quem representam, como são eleitos os seus membros, quanto tempo dura o mandato e como se "
  "renovam. A <b>Câmara</b> é eleita pelo sistema <b>proporcional</b> (as cadeiras se dividem conforme os votos de cada partido) e se renova "
  "inteira a cada 4 anos. O <b>Senado</b> é eleito pelo sistema <b>majoritário</b> (vence quem tem mais votos) e se renova em partes, "
  "1/3 e 2/3, alternadamente, porque o mandato de 8 anos atravessa duas eleições.")
'''))

# ---------------- CAPÍTULO II
INS.append(('H2("Mesa Diretora", "c2-org-a"', "after", r'''
callout("ana", [
    "Num <b>grêmio estudantil</b>, todos os alunos votam nas assembleias, mas há uma <b>diretoria</b> que organiza as reuniões, decide a pauta, "
    "abre e fecha a sessão e cuida dos papéis. A diretoria não decide pelos alunos: ela conduz o trabalho.",
    "- <b>\"A diretoria do grêmio\"</b> é a <b>Mesa</b>.",
    "- <b>\"A assembleia dos alunos\"</b> é o <b>Plenário</b>.",
    "- <b>\"O mandato da diretoria\"</b> é de <b>2 anos</b>, e a mesma pessoa não pode repetir o cargo seguidamente dentro da mesma legislatura."])
'''))

INS.append(('H2("Mesa das Assembleias: eleições na época certa"', "before", r'''
callout("stf", [
    "<b>ADI 6.524 (dezembro/2020): a reeleição de Maia e Alcolumbre.</b> No fim de 2020, discutia-se se os então presidentes da Câmara e do "
    "Senado poderiam ser reeleitos para mais dois anos dentro da mesma legislatura. Um partido pediu ao STF que dissesse qual era a leitura "
    "correta do art. 57, § 4º, e houve votos defendendo que a regra poderia ser flexibilizada.",
    "A maioria do Tribunal decidiu que <b>não</b>: dentro da mesma legislatura, é vedada a recondução para o mesmo cargo da Mesa. A regra só "
    "\"zera\" quando começa uma nova legislatura. Os dois não puderam concorrer, e novas eleições escolheram outros presidentes em 2021."])
'''))

INS.append(('H1("Reuniões e sessões extraordinárias"', "before", r'''
callout("caso", [
    "<i>Caso fictício.</i> No Senado (81 membros), estão presentes 45 senadores e se vota um projeto de lei ordinária. O resultado é 20 votos a "
    "favor, 15 contra e 10 abstenções. O projeto está <b>aprovado</b>: havia maioria absoluta presente (mais de 41) e a proposta recebeu "
    "mais votos favoráveis do que contrários. Se o projeto fosse de <b>lei complementar</b>, estaria rejeitado: precisaria de 41 votos \"sim\"."])
'''))

INS.append(('H2("O calendário do Congresso"', "after", r'''
P("O Congresso trabalha num calendário anual, como uma escola: tem dois \"semestres\" e duas pausas. Os períodos de trabalho formam a "
  "<b>sessão legislativa ordinária</b>; as pausas são os <b>recessos</b>. Nas pausas, o Congresso só se reúne se for convocado, e aí o "
  "trabalho se chama <b>sessão legislativa extraordinária</b>.")
'''))

INS.append(('flashcards("fc2"', "before", r'''
callout("caso", [
    "<i>Caso fictício.</i> Em 10 de janeiro, durante o recesso, o Presidente da República convoca o Congresso para votar um projeto urgente sobre "
    "socorro a cidades atingidas por enchentes. A convocação só vale se for <b>aprovada pela maioria absoluta</b> de cada Casa. Aprovada, o "
    "Congresso vota o projeto e as MPs em vigor. Um deputado aproveita para pôr em votação um projeto sobre o horário de verão: <b>não pode</b>, "
    "porque está fora da convocação. E nenhum parlamentar recebe pagamento extra pela convocação."])
'''))

# ---------------- CAPÍTULO III — CPI
INS.append(('H2("Os três requisitos", "c3-cri-a"', "after", r'''
P("A <b>Comissão Parlamentar de Inquérito</b> é a forma mais forte de fiscalização do Legislativo. Quando surge a suspeita de um problema "
  "grave na administração pública, um grupo de parlamentares pode criar uma comissão com poderes de investigação parecidos com os de um juiz: "
  "ouvir testemunhas, requisitar documentos, quebrar sigilos. Mas a CPI <b>não julga nem pune</b>: ela investiga e, se encontrar indícios "
  "de crime, envia as conclusões ao Ministério Público.")
callout("ana", [
    "Pense num <b>condomínio</b> que desconfia de desvio no dinheiro da reforma. Um grupo de moradores contrata um <b>detetive</b>, que pode "
    "examinar notas fiscais, conversar com funcionários e pedir extratos. No fim, ele entrega um relatório. Quem decide se alguém será "
    "processado não é o detetive: é a assembleia, e quem condena é o juiz.",
    "- <b>\"O detetive\"</b> é a <b>CPI</b>: investiga com poderes amplos.",
    "- <b>\"O grupo de moradores que contrata\"</b> é a <b>minoria parlamentar</b>: basta 1/3 da Casa.",
    "- <b>\"Quem recebe o relatório e decide processar\"</b> é o <b>Ministério Público</b>.",
    "- <b>\"Quem condena\"</b> é o <b>Judiciário</b>. A CPI nunca condena ninguém."])
'''))

INS.append(('H2("Fato determinado"', "before", r'''
callout("stf", [
    "<b>MS 24.831 (2005): a CPI dos Bingos.</b> Senadores reuniram 1/3 das assinaturas para criar uma CPI sobre casas de bingo, mas os líderes "
    "partidários da maioria simplesmente <b>não indicaram</b> os membros da comissão, e ela nunca começava. O STF decidiu que a CPI é um "
    "<b>direito da minoria</b>: se os líderes se omitem, o Presidente da Casa deve indicar os membros. Travar a CPI pela inércia é fraudar a Constituição.",
    "<b>MS 37.760 (2021): a CPI da Covid.</b> Com as assinaturas reunidas, o Presidente do Senado adiava a instalação, alegando que não era o "
    "momento, por causa da pandemia. Dois senadores impetraram mandado de segurança. O STF mandou instalar: cumpridos os três requisitos, a "
    "instalação é <b>obrigatória</b>, e o Presidente da Casa não faz juízo de conveniência."])
'''))

INS.append(('H2("CPIs de Estados e Municípios"', "before", r'''
callout("stf", [
    "<b>MS 23.452 (1999): o limite da fundamentação.</b> Uma CPI do Senado quebrou os sigilos bancário, fiscal e telefônico de um investigado "
    "sem explicar por quê. No julgamento, o STF traçou o mapa que vale até hoje: a CPI <b>pode</b> quebrar esses sigilos por autoridade própria, "
    "sem ordem judicial, mas a decisão precisa ser <b>fundamentada</b>, apontando fatos concretos que justifiquem a medida, como faria um juiz. "
    "Sem fundamentação, a quebra é nula. E a CPI não pode praticar os atos sob reserva de jurisdição."])
callout("caso", [
    "<i>Caso fictício.</i> A CPI da Merenda, numa Assembleia Legislativa, aprova em uma única votação a quebra do sigilo bancário de 40 "
    "pessoas, com a justificativa genérica \"para apurar os fatos\". Um dos atingidos é um cozinheiro de escola sem relação com contratos. "
    "Ele pode ir ao Tribunal de Justiça: a quebra é nula para ele, porque não houve <b>fundamentação individual</b>. Para o empresário cuja "
    "empresa recebeu os pagamentos suspeitos, com indícios descritos na decisão, a quebra seria válida."])
'''))

INS.append(('H2("Testemunha x investigado"', "before", r'''
callout("cor", [
    "- <b>Posição mais aceita:</b> a CPI estadual tem os mesmos poderes da federal, incluindo a quebra de sigilo bancário (ACO 730).",
    "- <b>Sobre a CPI municipal, há duas leituras.</b> Uma parte entende que ela também pode quebrar sigilos, pela simetria. Outra, "
    "com votos de ministros do STF, nega, porque o Município não tem Poder Judiciário e a CPI tem \"poderes de autoridade judicial\". "
    "Não há decisão do Plenário fechando a questão; a FGV costuma evitar o tema ou cobrar a posição de que é controvertido."])
'''))

INS.append(('H1("O que a CPI não pode e o controle judicial"', "before", r'''
callout("cor", [
    "- <b>Posição da 2ª Turma (HC 171.438, 2019):</b> o <b>investigado</b> não é obrigado a comparecer, porque o direito de não se incriminar "
    "inclui o de não participar do ato. Por isso não pode ser conduzido à força.",
    "- <b>Posição de outros ministros, frequente na CPI da Covid:</b> a pessoa convocada deve comparecer, mas pode ficar calada sobre o que a "
    "incrimine. Vários habeas corpus de 2021 garantiram o silêncio, e não a ausência.",
    "- <b>Para a prova:</b> o que é pacífico é o <b>direito ao silêncio</b> e a assistência de advogado. Se a questão perguntar da condução "
    "coercitiva do investigado, a resposta esperada é que ela não cabe."])
'''))
