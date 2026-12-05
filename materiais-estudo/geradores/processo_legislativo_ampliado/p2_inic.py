# -*- coding: utf-8 -*-
# CAPÍTULO II — INICIATIVA
opener("II", "Capítulo II", "A iniciativa",
       ["Toda lei começa com uma pergunta: <b>quem pode propor?</b> A Constituição dá a palavra a várias pessoas e órgãos, "
        "mas reserva alguns assuntos a donos certos.",
        "É o tema que mais cai deste material. Quando um projeto nasce da mão errada, nem a sanção do Presidente salva a lei."],
       [("Quem pode apresentar projeto", "c2-quem"), ("Espécies de iniciativa e a Casa de entrada", "c2-esp"),
        ("Iniciativa popular", "c2-pop"), ("Iniciativa privativa do Presidente", "c2-priv"),
        ("Tribunais, tributos e Ministério Público", "c2-trib"), ("Prazos e emendas parlamentares", "c2-emen"),
        ("Flashcards do capítulo", "fc2")],
       "doc", "Cap. II · A iniciativa", "cap2")

H1("Quem pode apresentar projeto", "c2-quem", kicker="Capítulo II · Material, item 4.1")
H2("Os legitimados do art. 61", "c2-quem-a", "alta")
P("<b>Iniciativa</b> é o poder de dar o pontapé inicial: apresentar um projeto e obrigar o Congresso a analisá-lo. Não é o poder de "
  "aprovar, que é do Parlamento, nem o de dar a palavra final, que é do Presidente. É só o direito de colocar o assunto na mesa. "
  "Mas é um direito poderoso, porque quem controla a porta de entrada controla o que será discutido.")
P("A Constituição não deu esse poder a qualquer um. O art. 61 lista quem pode apresentar projeto de lei ordinária ou complementar, "
  "e a lista mistura parlamentares, outros Poderes, órgãos de controle e até o cidadão comum:")
grid_cells = []
for t in ["Qualquer deputado ou senador", "Comissões da Câmara, do Senado ou do Congresso", "Presidente da República",
          "STF", "Tribunais Superiores", "Procurador-Geral da República", "Cidadãos (iniciativa popular)", "TCU, só sobre a própria organização"]:
    grid_cells.append(Paragraph('<font name="SYM" color="#A9874F">♦</font>  ' + t, ss["cell"]))
story.append(grid(grid_cells, 2, [("BACKGROUND", (0, 0), (-1, -1), CARD), ("LINEBELOW", (0, 0), (-1, -1), 0.4, RULE)]))
story.append(Spacer(1, 8))
callout("ana", [
    "Pense na <b>caixa de sugestões</b> de uma grande empresa. Qualquer funcionário pode colocar ali uma ideia sobre a empresa em geral. "
    "Mas alguns assuntos só podem ser levados por quem cuida deles: a proposta de reorganizar o setor jurídico tem que vir do próprio "
    "jurídico, e a de mudar a escala dos vigias, da chefia da segurança.",
    "- <b>\"Qualquer funcionário\"</b> são os <b>deputados, senadores, comissões e cidadãos</b>: podem sugerir sobre quase tudo.",
    "- <b>\"O chefe de cada setor\"</b> são o <b>Presidente, os tribunais, o PGR e o TCU</b>: cada um tem assuntos que só ele pode propor.",
    "- <b>\"A diretoria que decide\"</b> é o <b>Congresso</b>, que recebe a sugestão e vota.",
    "Se um funcionário do almoxarifado propõe reorganizar o jurídico, a diretoria nem deveria analisar: a proposta veio da pessoa errada."])
P("Alguns detalhes desta lista caem com frequência:")
B("<b>O TCU não está no art. 61</b>, mas tem iniciativa para leis sobre <b>a sua organização</b>, pela combinação dos arts. 73 e 96. "
  "Isso inclui o Ministério Público que atua junto a ele. Pela simetria, o mesmo vale para os Tribunais de Contas dos Estados.")
B("<b>Câmara e Senado</b> têm iniciativa da lei que fixa a remuneração dos seus próprios cargos (arts. 51, IV, e 52, XIII).")
B("<b>Retirada do projeto</b>: quem apresentou pode pedir para retirá-lo, mas a Casa precisa <b>deferir</b>. Não é ato unilateral, "
  "porque depois de apresentado o projeto passa a \"pertencer\" ao processo legislativo.")
callout("caso", [
    "<i>Caso fictício.</i> A deputada estadual Helena, preocupada com a demora no julgamento das contas dos prefeitos, apresenta projeto "
    "que cria duas novas diretorias técnicas no Tribunal de Contas do Estado e muda as atribuições dos seus auditores. A Assembleia aprova "
    "e o Governador sanciona.",
    "Meses depois, o Procurador-Geral da República propõe ADI. A lei é <b>inconstitucional</b>: a organização do Tribunal de Contas é "
    "assunto de iniciativa do <b>próprio tribunal</b>. A intenção da deputada pode ter sido boa; a porta de entrada é que estava errada."])
callout("stf", [
    "<b>Leis de iniciativa parlamentar sobre os Tribunais de Contas.</b> O STF já analisou várias leis estaduais, propostas por deputados, "
    "que mexiam na estrutura, nos cargos ou no funcionamento de Tribunais de Contas estaduais (por exemplo, a ADI 3.223). Em todas, o "
    "raciocínio foi o mesmo: a Constituição dá a esses tribunais as mesmas garantias de autogoverno dos tribunais do Judiciário (arts. 73 e 96), "
    "e isso inclui o poder exclusivo de propor as leis sobre a sua organização. As leis foram declaradas <b>formalmente inconstitucionais</b>."])

H1("Espécies de iniciativa e a Casa de entrada", "c2-esp", kicker="Capítulo II · Material, itens 4.1.1 e 4.1.2")
callout("pal", ["<b>Legitimado</b> é quem tem permissão para apresentar o projeto. Exemplo: um deputado, uma comissão do Senado, o Presidente da República, o STF, o Procurador-Geral da República e os cidadãos (iniciativa popular) podem iniciar leis, cada um no seu campo."])
H2("As três duplas de classificação", "c2-esp-a", "media")
P("A doutrina organiza a iniciativa em três pares. Não é preciso decorar nomes difíceis: basta perceber que cada par responde a uma pergunta "
  "diferente. <b>De onde vem a proposta?</b> De dentro ou de fora do Parlamento. <b>Sobre o que se pode propor?</b> Sobre quase tudo "
  "ou só sobre um tema reservado. <b>Quantos podem propor e se há obrigação?</b> Vários ao mesmo tempo, ou um que é obrigado a propor.")
table([["Dupla", "Primeira", "Segunda"],
       ["Parlamentar x extraparlamentar", "Dos membros do Congresso. É a regra.", "De quem está fora: Presidente, tribunais, PGR, cidadãos."],
       ["Geral x reservada", "Pode propor sobre quase tudo: parlamentares, Presidente e cidadãos. Ninguém tem iniciativa ilimitada.",
        "Só aquele órgão pode propor sobre o tema (privativa)."],
       ["Concorrente x vinculada", "Mais de um legitimado pode propor. Ex.: organização do MPU, pelo Presidente ou pelo PGR.",
        "O legitimado é <b>obrigado</b> a propor. Ex.: leis orçamentárias."]],
      [0.26, 0.37, 0.37])
H2("A sanção não conserta o vício de iniciativa", "c2-esp-c", "alta")
P("Agora vem a regra mais importante do capítulo. Imagine que um deputado apresenta um projeto sobre um assunto que só o Presidente poderia "
  "propor. O projeto passa nas duas Casas e chega ao Presidente, que gosta da ideia e o sanciona. A pergunta é: a concordância do Presidente, "
  "no final, \"salva\" a lei? Afinal, quem tinha o poder de propor acabou concordando.")
P("A resposta é <b>não</b>. A Constituição não protege só a vontade do Presidente no fim do caminho; ela protege o <b>momento</b> em que ele "
  "decide se e quando um assunto será discutido. Ao receber o projeto já votado, o Presidente não escolheu o tema, não escolheu o texto e "
  "está sob pressão política para não vetar. O vício nasceu no início e contamina todo o resto.")
callout("ana", [
    "Numa <b>padaria</b>, só o padeiro-chefe pode mudar a receita do pão francês. Um dia, o caixa altera a receita por conta própria, "
    "os confeiteiros produzem mil pães e o padeiro-chefe, ao ver o resultado pronto, diz: \"tudo bem, pode vender\".",
    "- <b>\"O padeiro-chefe\"</b> é o <b>Presidente</b>, dono da iniciativa reservada.",
    "- <b>\"O caixa\"</b> é o <b>deputado</b> que apresentou o projeto sem ter esse poder.",
    "- <b>\"O 'pode vender' no final\"</b> é a <b>sanção</b>.",
    "O \"pode vender\" não apaga o fato de que a receita foi mudada por quem não podia. O padeiro-chefe perdeu a chance de decidir "
    "<b>antes</b> se queria mudar a receita e como. Por isso o vício continua."])
callout("key", ["<b>Regra de ouro: o vício de iniciativa não se conserta com a sanção.</b> A matéria reservada proposta pela pessoa errada é nula, mesmo sancionada. "
                "Esse tipo de defeito se chama <b>inconstitucionalidade formal subjetiva</b>: o \"sujeito\" errado propôs."])
callout("cor", [
    "- <b>Posição antiga, superada:</b> a <b>Súmula 5 do STF</b>, de 1963, dizia que \"a sanção do projeto supre a falta de iniciativa do Poder Executivo\". "
    "A ideia era que a concordância final bastava.",
    "- <b>Posição atual, pacífica no STF:</b> depois de 1988, o Tribunal abandonou a súmula. Em vários julgados (por exemplo, a ADI 2.867), firmou que a "
    "sanção <b>não convalida</b> o vício de iniciativa. A súmula continua formalmente na lista, mas não é aplicada. Na prova, a Súmula 5 é sempre a alternativa errada."])
callout("caso", [
    "<i>Caso fictício.</i> O vereador Paulo apresenta projeto que cria a \"Secretaria Municipal do Bem-Estar Animal\", com 12 cargos em comissão. "
    "A Câmara aprova por unanimidade e a Prefeita, que tinha feito campanha com a causa animal, sanciona com festa. Um ano depois, o "
    "Procurador-Geral de Justiça propõe ação no Tribunal de Justiça. A lei é <b>inconstitucional</b>: criar órgão e cargos no Executivo é iniciativa "
    "da Prefeita. Se ela queria a secretaria, deveria ter enviado o próprio projeto."])
P("As regras de iniciativa da Constituição Federal valem também para as Constituições Estaduais e as Leis Orgânicas, pelo princípio da simetria. "
  "Assim, o que é reservado ao Presidente na esfera federal é reservado ao Governador no Estado e ao Prefeito no Município.")

callout("pal", ["<b>Vício de iniciativa</b> é o defeito de ter o projeto apresentado por quem não podia. <b>Convalidar</b> seria \"consertar\" o defeito depois. Exemplo: um deputado propõe lei que aumenta o salário de servidores do Executivo; o Presidente gosta e sanciona. A lei continua inconstitucional: a sanção <b>não conserta</b> o defeito de origem."])
H2("Por qual Casa o projeto começa", "c2-esp-b", "alta")
P("O Congresso tem duas Casas, e o projeto precisa começar por uma delas. A regra é intuitiva: o deputado apresenta na Câmara, onde trabalha; "
  "o senador apresenta no Senado. A dúvida surge para quem <b>não é parlamentar</b>. Para esses, a Constituição escolheu uma porta única: "
  "<b>a Câmara dos Deputados</b>, que é a Casa que representa o povo.")
table([["Quem propõe", "Onde começa"],
       ["Deputado ou comissão da Câmara", "Câmara"],
       ["Senador ou comissão do Senado", "Senado"],
       ["Presidente, STF, Tribunais Superiores, PGR e cidadãos", "<b>Sempre na Câmara</b> (arts. 61, § 2º, e 64)"],
       ["Comissão mista do Congresso", "Alternadamente em uma Casa e na outra"]],
      [0.6, 0.4])
callout("mem", ["A <b>Câmara é a porta de entrada</b> de quem não é parlamentar. Isso importa porque a Casa onde o projeto começa (a <b>iniciadora</b>) "
                "dá a palavra final se a outra Casa fizer emendas (Capítulo III)."])

H1("Iniciativa popular", "c2-pop", kicker="Capítulo II · Material, item 4.1.3")
H2("Os três números", "c2-pop-a", "alta")
P("O Brasil adota a democracia <b>semidireta</b>: o povo escolhe representantes, mas também pode agir diretamente em alguns casos. Um deles é a "
  "<b>iniciativa popular</b>: os próprios cidadãos podem apresentar um projeto de lei, sem depender de um parlamentar que o \"adote\".")
P("Para evitar que um grupo pequeno ou concentrado numa só região use esse instrumento, a Constituição exige apoio amplo e espalhado pelo país. "
  "Quem assina é o <b>cidadão</b>, no sentido técnico: a pessoa com título de eleitor. O projeto é apresentado à <b>Câmara</b>.")
callout("ana", [
    "É como um <b>abaixo-assinado no condomínio</b> que obriga o síndico a colocar um tema na pauta da assembleia. O regulamento exige que a "
    "lista tenha assinaturas de uma porcentagem mínima dos moradores, e que elas venham de vários blocos, não só de um.",
    "- <b>\"Os moradores que assinam\"</b> são os <b>eleitores</b>.",
    "- <b>\"Os vários blocos\"</b> são os <b>Estados</b>: pelo menos cinco.",
    "- <b>\"A assembleia\"</b> é o <b>Congresso</b>, que discute e pode aprovar, mudar ou rejeitar a proposta."])
ill("Iniciativa popular (art. 61, § 2º)", 96, popular_fn,
    caption="1% do eleitorado nacional, espalhado por pelo menos 5 Estados, com no mínimo 0,3% dos eleitores de cada um.")
callout("pal", ["<b>Eleitorado nacional</b> é o total de pessoas aptas a votar. A iniciativa popular exige assinaturas de <b>1%</b> desse total, espalhadas por <b>pelo menos 5 Estados</b>, com <b>0,3%</b> dos eleitores de cada um. Exemplo: a Lei da Ficha Limpa nasceu de um projeto com assinaturas colhidas pelo país inteiro."])
H2("Regras do projeto popular", "c2-pop-b", "alta")
B("Trata de <b>um só assunto</b>, para que o eleitor saiba exatamente o que está assinando.")
B("<b>Não pode ser rejeitado por vício de forma</b>: se a redação tiver defeitos técnicos, a Câmara os corrige (Lei 9.709/98).")
B("<b>Não pode tratar de matéria de iniciativa reservada</b> (cargos do Executivo, por exemplo) nem propor emenda à Constituição Federal.")
B("Depois de apresentado, segue o rito comum: <b>pode ser emendado e rejeitado</b> no mérito, como qualquer projeto.")
callout("caso", [
    "<b>Um caso real: a Lei da Ficha Limpa.</b> Em 2009, movimentos da sociedade civil reuniram cerca de 1,6 milhão de assinaturas para um "
    "projeto que tornava inelegíveis os políticos condenados por órgão colegiado. O projeto foi apresentado à Câmara, recebeu emendas, foi aprovado "
    "nas duas Casas e virou a <b>Lei Complementar 135/2010</b>. Repare: a iniciativa foi popular, mas o Congresso alterou o texto livremente, como "
    "pode fazer com qualquer projeto."])
callout("stf", [
    "<b>ADI 825 (2018): iniciativa popular para emendar a Constituição do Amapá.</b> A Constituição do Amapá permitia que os cidadãos propusessem "
    "emendas à própria Constituição Estadual, algo que a Constituição Federal não prevê no plano federal. Questionou-se se o Estado poderia ir além do modelo federal.",
    "O STF decidiu que <b>pode</b>. A simetria obriga os Estados a seguir as regras <b>essenciais</b> do processo federal, mas não os impede de "
    "<b>ampliar</b> a participação popular, que é um valor da própria Constituição (art. 1º, parágrafo único, e art. 14). A norma do Amapá foi mantida."])
callout("cor", [
    "- <b>Posição majoritária, a que vale na prova:</b> não cabe iniciativa popular de PEC <b>federal</b>, porque o art. 60 traz uma lista fechada de legitimados, e o cidadão não está nela.",
    "- <b>Posição minoritária (José Afonso da Silva):</b> caberia, por uma leitura conjunta dos arts. 1º, parágrafo único, 14, III, e 61, § 2º. É uma posição respeitada, mas isolada."])

H1("Iniciativa privativa do Presidente", "c2-priv", kicker="Capítulo II · Material, item 4.1.4")
H2("A lista do art. 61, § 1º", "c2-priv-a", "altissima")
P("Este é o ponto que mais cai de todo o material. A Constituição separou alguns temas que só o <b>Presidente da República</b> pode levar ao "
  "Congresso. A lógica é a da separação dos Poderes: quem administra a máquina pública é o Executivo. Se qualquer parlamentar pudesse criar "
  "cargos, ministérios ou mudar o salário dos servidores, o Presidente perderia o controle da própria administração e do próprio orçamento.")
callout("ana", [
    "Numa <b>rede de supermercados</b>, o conselho de acionistas aprova as grandes decisões. Mas quem propõe contratar funcionários, criar uma "
    "nova filial ou dar aumento ao pessoal é o <b>diretor-geral</b>, porque é ele quem conhece a operação e responde pelo caixa.",
    "- <b>\"O diretor-geral\"</b> é o <b>Presidente</b> (e, pela simetria, o Governador e o Prefeito).",
    "- <b>\"O conselho de acionistas\"</b> é o <b>Congresso</b>: aprova, muda ou rejeita a proposta, mas não pode inventá-la nesses temas.",
    "- <b>\"Contratar, abrir filial, dar aumento\"</b> são os temas do <b>art. 61, § 1º</b>: cargos, órgãos, remuneração e servidores.",
    "O conselho pode recusar a nova filial; o que não pode é decidir, por conta própria, abrir uma."])
P("A lista completa é esta:")
table([["Tema", "O que entra"],
       ["Forças Armadas", "Fixar ou modificar os efetivos; militares, seu regime, promoções, remuneração e reserva."],
       ["Cargos públicos", "Criação de cargos, funções ou empregos na administração direta e autárquica, ou <b>aumento da remuneração</b>."],
       ["Territórios", "Organização administrativa e judiciária, matéria tributária e orçamentária, serviços públicos e pessoal."],
       ["Servidores da União", "Regime jurídico, provimento de cargos, estabilidade e aposentadoria."],
       ["MPU e DPU", "Organização do MPU e da DPU e <b>normas gerais</b> para os MPs e Defensorias dos Estados e do DF."],
       ["Estrutura do governo", "Criação e extinção de Ministérios e órgãos da administração."]],
      [0.26, 0.74], first_col_bold=True)
callout("key", ["<b>Princípio da simetria:</b> a mesma lista vale para o <b>Governador</b> e o <b>Prefeito</b> nas leis estaduais e municipais. "
                "A maioria das questões da FGV sobre o tema traz uma lei <b>municipal</b> ou <b>estadual</b>, não federal."])
P("Dois complementos técnicos. Primeiro, em projeto de iniciativa exclusiva do Presidente, o Congresso <b>não pode aumentar a despesa</b> "
  "prevista (art. 63, I); a exceção são as emendas ao orçamento que seguem o art. 166, §§ 3º e 4º. Segundo, a <b>Constituição Estadual</b> "
  "não pode tratar diretamente de assunto de iniciativa do Governador: seria um drible, porque a Assembleia aprovaria pela via da emenda à "
  "Constituição o que não poderia propor por lei.")

callout("pal", ["<b>Simetria</b> quer dizer espelho: Estados e Municípios repetem a regra federal. Se só o Presidente propõe lei sobre servidores federais, só o Governador propõe sobre servidores estaduais e só o Prefeito sobre os municipais. Exemplo: lei de iniciativa de vereador que fixa o horário de trabalho dos servidores da Prefeitura é inconstitucional."])
H2("Criar despesa não é o mesmo que invadir a iniciativa", "c2-priv-c", "altissima")
P("Aqui mora a pegadinha mais moderna. Quase toda lei gera algum gasto: uma lei que obriga a colocar placas de sinalização, que cria uma campanha "
  "de vacinação, que exige um intérprete de Libras em eventos públicos. Se toda lei que gera despesa fosse de iniciativa do Executivo, os "
  "parlamentares praticamente não poderiam legislar. Por isso o STF fixou um critério mais preciso.")
callout("upd", ["<b>Tema 917 do STF</b> (falta no material e cai muito). Lei de iniciativa parlamentar que <b>cria despesa</b> para a Administração "
                "<b>não é inconstitucional só por isso</b>. Ela só invade a iniciativa do Executivo se mexer na <b>estrutura</b> ou nas "
                "<b>atribuições dos órgãos</b>, ou no <b>regime jurídico dos servidores</b>.",
                "No mesmo sentido, o Tema 1.326 (2024): as hipóteses de iniciativa reservada <b>não se interpretam de forma ampliada</b>."],
        title="ATUALIZAÇÃO · TEMA 917")
callout("stf", [
    "<b>ARE 878.911 (Tema 917, 2016): as câmeras nas escolas do Rio de Janeiro.</b> Um vereador do Rio propôs, e a Câmara aprovou, lei que "
    "obrigava a Prefeitura a instalar câmeras de monitoramento nas escolas municipais e nos seus arredores. O Prefeito alegou que a lei "
    "invadia a sua iniciativa, porque gerava gasto e interferia na administração das escolas. O Tribunal de Justiça concordou e derrubou a lei.",
    "O STF reformou a decisão. A lei <b>não criava órgão</b>, <b>não mudava atribuições</b> de nenhuma secretaria e <b>não tratava de servidores</b>; "
    "apenas gerava uma despesa. E gerar despesa, sozinho, não atrai a reserva do art. 61, § 1º. A lei foi considerada <b>constitucional</b>, "
    "e a tese passou a valer para todos os casos semelhantes."])
callout("caso", [
    "<i>Dois casos fictícios para comparar.</i> No Município de Lagoa Clara, a vereadora Ana aprova duas leis no mesmo mês.",
    "- A <b>primeira</b> obriga as unidades de saúde a disponibilizar absorventes gratuitos às estudantes da rede pública. Gera gasto, mas não "
    "cria órgão nem cargo: é <b>constitucional</b> (Tema 917).",
    "- A <b>segunda</b> cria, dentro da Secretaria de Saúde, uma \"Coordenadoria de Saúde Menstrual\", com coordenador e três assessores. "
    "Agora a lei mexe na <b>estrutura</b> do Executivo e cria <b>cargos</b>: é <b>inconstitucional</b>, por vício de iniciativa.",
    "A mesma intenção, dois resultados diferentes. O que decide não é o gasto, é <b>onde</b> a lei mexe."])
H2("Outros julgados que caem", "c2-priv-b", "alta")
table([["Caso", "Resultado"],
       ["Lei parlamentar que <b>cria órgão público</b> (ADI 4.726)", "Inconstitucional"],
       ["Lei parlamentar que cria <b>conselho da sociedade civil</b> no Legislativo para fiscalizar o Executivo (Tema 1.040)", "Constitucional: não cria cargo no Executivo"],
       ["Lei parlamentar que cria <b>conselhos de fiscalização profissional</b> (ADI 3.428)", "Inconstitucional"],
       ["Emenda à Constituição do RJ com <b>revisão automática</b> dos salários dos servidores (ADI 3.848)", "Inconstitucional"]],
      [0.68, 0.32])
callout("stf", [
    "<b>ADI 3.848: o drible pela Constituição Estadual.</b> A Assembleia do Rio de Janeiro, por emenda à Constituição do Estado, criou um "
    "mecanismo de revisão automática da remuneração dos servidores. Como era emenda constitucional, ela não passou pela iniciativa do Governador. "
    "O STF entendeu que a Assembleia usou a emenda justamente para contornar a reserva de iniciativa do Chefe do Executivo e declarou a norma "
    "<b>inconstitucional</b>."])
callout("corr", ["O material (p. 13) diz que normas <b>originárias</b> das Constituições Estaduais podem tratar de temas de iniciativa reservada. "
                 "A afirmação é controvertida. Na OAB, siga a regra geral: a simetria vale e a CE não pode tirar a iniciativa do Governador."])
callout("cor", [
    "- <b>Posição predominante:</b> a Constituição Estadual, mesmo no texto original, deve respeitar as reservas de iniciativa do modelo federal. "
    "É a linha da maior parte dos julgados e a mais segura para a prova.",
    "- <b>Posição minoritária, citada no material:</b> o constituinte estadual originário, por não depender de projeto do Governador, poderia tratar desses temas. "
    "Há julgados antigos nesse sentido, mas eles não refletem a tendência atual."])

H1("Tribunais, tributos e Ministério Público", "c2-trib", kicker="Capítulo II · Material, itens 4.1.5 a 4.1.7")
H2("Iniciativa dos tribunais", "c2-trib-a", "media")
P("O que vale para o Presidente vale, com a mesma lógica, para o Judiciário: quem administra o tribunal é quem propõe as leis sobre a sua "
  "estrutura. É uma garantia de <b>autogoverno</b> da Justiça, que impede o Legislativo de reorganizar os tribunais à revelia deles.")
B("<b>Estatuto da Magistratura</b>: lei complementar de iniciativa do <b>STF</b> (art. 93).")
B("STF, Tribunais Superiores e TJs propõem leis sobre número de membros dos tribunais, cargos e remuneração dos serviços auxiliares, "
  "subsídios dos juízes, criação e extinção de tribunais inferiores e organização judiciária (art. 96, II).")
B("A organização judiciária do Estado é de iniciativa do <b>TJ</b> (art. 125, § 1º).")
B("A <b>conta única de depósitos judiciais</b> é de iniciativa do Judiciário, não do Executivo.")
B("Lei de iniciativa parlamentar sobre <b>isenção de custas judiciais</b> é inconstitucional (ADI 3.629): custas são receita do Judiciário.")
H2("Matéria tributária: a pegadinha clássica", "c2-trib-b", "alta")
P("Lendo depressa o art. 61, § 1º, II, \"b\", parece que \"matéria tributária\" é iniciativa do Presidente. Mas a frase completa fala em "
  "\"organização administrativa e judiciária, matéria tributária e orçamentária, serviços públicos e pessoal da administração <b>dos Territórios</b>\". "
  "A reserva vale <b>só para os Territórios</b>, que hoje nem existem.")
callout("ana", [
    "É como a placa \"<b>proibido estacionar, exceto moradores</b>\" que só vale para uma rua específica. Quem lê só o começo da placa acha que "
    "não pode estacionar em lugar nenhum do bairro. Quem lê a placa inteira percebe que a proibição tem endereço certo.",
    "- <b>\"A placa\"</b> é o art. 61, § 1º, II, \"b\".",
    "- <b>\"A rua específica\"</b> são os <b>Territórios</b>.",
    "- <b>\"O resto do bairro\"</b> são União, Estados, DF e Municípios, onde a iniciativa tributária é <b>comum</b>."])
callout("stf", [
    "<b>ARE 743.480 (Tema 682): lei de vereador que mexe em tributo.</b> Um Município teve lei tributária de iniciativa parlamentar questionada "
    "sob o argumento de que só o Prefeito poderia propor leis sobre tributos. O STF fixou a tese: <b>inexiste reserva de iniciativa</b> do Executivo "
    "em matéria tributária. Leis que criam, aumentam, reduzem ou concedem benefício tributário podem ser propostas por parlamentares."])
callout("caso", [
    "<i>Caso fictício.</i> O vereador Jorge propõe lei que concede isenção de IPTU a aposentados com renda de até dois salários mínimos. "
    "O Prefeito veta, alegando vício de iniciativa. A Câmara derruba o veto. Numa ação no TJ, o argumento do vício de iniciativa "
    "<b>não prospera</b>: matéria tributária tem iniciativa comum. A lei pode ter outro problema (como a falta de estimativa de impacto "
    "orçamentário, exigida pelo art. 113 do ADCT), mas não esse."])
H2("Organização do Ministério Público", "c2-trib-c", "media")
P("O Ministério Público tem autonomia, mas não é um Poder. Por isso a iniciativa das leis sobre ele é dividida: em alguns pontos o Chefe do "
  "Executivo e o chefe do MP podem propor (iniciativa <b>concorrente</b>); em outros, só um deles.")
table([["Matéria", "Quem propõe a lei"],
       ["Organização do <b>MPU</b>, incluindo o <b>MPDFT</b>", "Concorrente: Presidente <b>ou</b> PGR, no Congresso."],
       ["Organização do <b>MP Estadual</b>", "Concorrente: Governador <b>ou</b> PGJ. Dar iniciativa <b>privativa</b> ao Governador é inconstitucional (ADI 400)."],
       ["<b>Normas gerais</b> para os MPs dos Estados", "<b>Privativa do Presidente</b>"],
       ["Cargos, serviços auxiliares e remuneração do próprio MP", "<b>Privativa do próprio MP</b>"],
       ["<b>MP junto ao Tribunal de Contas</b>", "Lei ordinária de iniciativa do <b>Tribunal de Contas</b>"]],
      [0.45, 0.55])

H1("Prazos e emendas parlamentares", "c2-emen", kicker="Capítulo II · Material, itens 4.1.8 e 4.1.9")
H2("Ninguém fixa prazo para quem tem iniciativa reservada", "c2-emen-a", "media")
P("Ter a iniciativa reservada significa também escolher <b>quando</b> propor. Por isso, nem o Legislativo nem o Judiciário podem fixar um "
  "prazo para o Presidente ou o Governador enviar um projeto. A decisão de propor é política e pertence a quem tem a iniciativa.")
B("Uma lei que diz \"o Poder Executivo enviará, em 90 dias, projeto de lei sobre…\" é inconstitucional (ADI 4.052).")
B("O Judiciário pode apenas <b>declarar a mora</b>, por ADO ou mandado de injunção, sem obrigar o envio do projeto.")
B("A exceção são os prazos que a própria Constituição fixa, como os das leis orçamentárias (iniciativa vinculada).")
callout("pal", ["<b>Emenda parlamentar</b> é a mudança que deputados e senadores fazem no texto de um projeto. <b>Pertinência temática</b> é a emenda tratar do <b>mesmo assunto</b> do projeto. Exemplo: no projeto do Presidente sobre carreira da Polícia Federal, um deputado inclui um artigo sobre o horário dos bancos: é emenda sem pertinência, o chamado \"jabuti\"."])
H2("Emenda parlamentar em projeto de iniciativa reservada", "c2-emen-b", "altissima")
P("Se o Presidente tem a iniciativa reservada, o Congresso fica de mãos atadas? Não. O Parlamento continua sendo o lugar onde a lei é "
  "discutida e, por isso, <b>pode emendar e pode rejeitar</b> o projeto do Presidente. O que ele não pode é usar a emenda para fazer o que "
  "não poderia fazer pela iniciativa. Daí as duas condições:")
N(["<b>não aumentar a despesa</b> prevista no projeto original (art. 63, I);",
   "<b>ter pertinência temática</b>, ou seja, tratar do mesmo assunto do projeto."])
callout("ana", [
    "O gerente de um restaurante encomenda à cozinha um <b>cardápio de almoço executivo</b> com orçamento de R$ 2 mil por dia. A equipe pode "
    "trocar o arroz por purê, ajustar o tempero, sugerir outra sobremesa. Mas não pode aproveitar a encomenda para incluir um rodízio de "
    "sushi no jantar, nem dobrar o orçamento.",
    "- <b>\"O gerente\"</b> é o <b>Presidente</b>, que enviou o projeto.",
    "- <b>\"A cozinha\"</b> é o <b>Congresso</b>, que pode emendar.",
    "- <b>\"O rodízio de sushi no jantar\"</b> é o <b>jabuti</b>: um tema estranho ao projeto.",
    "- <b>\"Dobrar o orçamento\"</b> é o <b>aumento de despesa</b>, que também é proibido."])
callout("key", ["Emenda fora do assunto é o <b>\"contrabando legislativo\"</b>, também chamado de <b>\"jabuti\"</b>. O nome vem de um ditado: "
                "jabuti não sobe em árvore; se está lá em cima, alguém o colocou. Assim é o tema estranho no meio de uma lei."])
callout("caso", [
    "<i>Caso fictício.</i> O Governador envia à Assembleia projeto reestruturando a carreira dos professores estaduais. Durante a votação, "
    "um deputado apresenta emenda que dá reajuste de 15% aos policiais civis. A emenda é aprovada e o Governador, sem tempo político para vetar, sanciona.",
    "A emenda é <b>duplamente inconstitucional</b>: não tem pertinência temática (professores x policiais) e aumenta a despesa de um projeto "
    "de iniciativa reservada. A sanção não salva nada (ADI 2.944; ADI 7.230, de 2024; ADI 7.145, de 2025)."])
callout("stf", [
    "<b>ADI 5.127 (2015): o jabuti dos contadores.</b> Uma medida provisória sobre temas econômicos foi convertida em lei (Lei 12.249/2010). "
    "Durante a tramitação, o Congresso incluiu nela um artigo que mudava as regras da profissão de técnico em contabilidade, assunto sem "
    "nenhuma relação com a MP original.",
    "O STF declarou que é <b>inconstitucional</b> incluir, em projeto de conversão de MP, emenda sem pertinência temática: a MP tem rito "
    "rápido e restrito, e o jabuti aproveita esse atalho para aprovar um tema que não passou pelo debate normal. Por segurança jurídica, "
    "o Tribunal aplicou o entendimento só <b>daqui para frente</b> e preservou a lei questionada. Depois, na ADI 6.928, confirmou que "
    "a emenda <b>com relação</b> ao tema da MP é válida."])
P("Outros pontos que completam o tema:")
B("<b>A sanção não conserta emenda viciada</b>, reforçado pela ADI 7.145, de outubro de 2025.")
B("<b>Exceção ao aumento de despesa:</b> as emendas ao orçamento (art. 166, §§ 3º e 4º), desde que indiquem de onde sai o dinheiro, por anulação de outra despesa.")
B("Também cabem emendas, com pertinência e sem aumento de despesa, em projetos sobre a organização dos serviços da Câmara, do Senado, dos tribunais e do MP.")
callout("fgv", ["Enunciado típico: \"projeto do Prefeito sobre transporte escolar recebeu emenda parlamentar que concede gratificação aos motoristas da Secretaria\". "
                "Resposta: emenda <b>inconstitucional</b>, por aumento de despesa em projeto de iniciativa reservada."])

flashcards("fc2", [
    ("O Presidente sancionou lei de iniciativa parlamentar que criou cargos no Executivo. A sanção salvou a lei?",
     "Não. O <b>vício de iniciativa não é convalidado pela sanção</b>. A Súmula 5 do STF está superada."),
    ("Um vereador pode propor lei que concede isenção de IPTU?",
     "Pode. Matéria tributária tem iniciativa <b>comum</b>. A reserva do art. 61, § 1º, II, \"b\" vale só para os Territórios (Tema 682)."),
    ("Lei de vereador obriga câmeras nas escolas e gera gasto. É inconstitucional?",
     "Não (<b>Tema 917</b>, ARE 878.911). Criar despesa não basta. Seria inconstitucional se mexesse na estrutura ou nas atribuições dos órgãos, ou no regime dos servidores."),
    ("Quais são os números da iniciativa popular?",
     "<b>1%</b> do eleitorado nacional, distribuído por pelo menos <b>5 estados</b>, com no mínimo <b>0,3%</b> dos eleitores de cada um. É apresentada à Câmara."),
    ("Um projeto do STF começa em qual Casa?",
     "Na <b>Câmara</b>, a porta de entrada de quem não é parlamentar: Presidente, STF, Tribunais Superiores, PGR e cidadãos."),
    ("Quais os dois requisitos para emenda parlamentar a projeto de iniciativa reservada?",
     "<b>Pertinência temática</b> e <b>não aumentar a despesa</b> prevista. Exceção: emendas ao orçamento do art. 166, §§ 3º e 4º."),
    ("A Assembleia pode fixar prazo para o Governador enviar projeto de sua iniciativa?",
     "Não: fere a separação dos Poderes (ADI 4.052). O Judiciário só pode reconhecer a mora, por ADO ou mandado de injunção."),
    ("Quem propõe a lei de organização do MP Estadual?",
     "É <b>concorrente</b>: Governador ou Procurador-Geral de Justiça. Dar iniciativa privativa ao Governador é inconstitucional (ADI 400)."),
])
