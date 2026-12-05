# -*- coding: utf-8 -*-
# CAPÍTULO I — FUNDAMENTOS
opener("I", "Capítulo I", "Os fundamentos",
       ["Antes de seguir a lei pela fábrica, é preciso saber onde ela mora: em que andar fica na pirâmide das normas, "
        "quem está acima dela e quem está ao lado.",
        "Este capítulo traz a hierarquia das leis, o conceito de processo legislativo e as classificações que a doutrina usa."],
       [("Hierarquia das leis", "c1-hier"), ("Conceito de processo legislativo", "c1-conc"),
        ("Classificações", "c1-class"), ("Flashcards do capítulo", "fc1")],
       "pyramid", "Cap. I · Fundamentos", "cap1")

H1("Hierarquia das leis", "c1-hier", kicker="Capítulo I · Material, item 1")
H2("Quem está acima de quem", "c1-hier-a", "media")
P("Num país, existem milhares de normas ao mesmo tempo: a Constituição, leis, decretos, portarias. Para que elas não briguem entre si, "
  "o Direito as organiza em <b>andares</b>. A norma de cima dá validade à de baixo, e a de baixo não pode contrariar a de cima. "
  "Essa organização se chama <b>hierarquia das normas</b>.")
P("No topo fica sozinha a <b>Constituição</b>, junto com as emendas que a alteram. Logo abaixo, no mesmo andar, ficam quase todas as "
  "espécies do art. 59: lei complementar, lei ordinária, lei delegada, medida provisória, decreto legislativo e resolução. Elas se "
  "chamam <b>atos normativos primários</b>, porque tiram a sua força diretamente da Constituição. Mais abaixo vêm os <b>atos secundários</b>, "
  "como o decreto que regulamenta uma lei, que só existem para executar o que a lei disse.")
callout("ana", [
    "Pense numa <b>empresa</b>. O <b>estatuto social</b> é o documento máximo: ninguém lá dentro pode contrariá-lo. Abaixo dele vêm as "
    "decisões da diretoria, e abaixo destas, os comunicados internos de cada setor.",
    "- <b>\"O estatuto da empresa\"</b> é a <b>Constituição</b>.",
    "- <b>\"As decisões da diretoria\"</b> são as <b>leis</b> e as demais espécies do art. 59, todas no mesmo andar.",
    "- <b>\"O comunicado interno do setor\"</b> é o <b>decreto regulamentar</b>, que só detalha o que a diretoria decidiu.",
    "Se o comunicado do setor contrariar a decisão da diretoria, ele é ilegal. Se a decisão da diretoria contrariar o estatuto, ela é "
    "inconstitucional. Cada andar deve obediência ao de cima."])
ill("A pirâmide das normas", 170, pyramid_fn,
    caption="Leis de entes diferentes (União, Estado, Município) não ficam em andares diferentes: cada uma vale no seu campo de competência.")

H2("Lei complementar x lei ordinária", "c1-hier-b", "alta")
P("Este é um dos pontos mais cobrados do capítulo, e a confusão vem do nome. \"Complementar\" soa como algo superior, que completa "
  "a Constituição. Muita gente conclui, por isso, que a lei complementar está acima da lei ordinária. <b>Não está.</b> As duas ficam "
  "no mesmo andar. O que muda entre elas é o <b>assunto</b> de que cada uma pode tratar e o <b>número de votos</b> necessário para aprová-las.")
callout("ana", [
    "Num <b>condomínio</b>, a maioria das decisões é tomada pela maioria dos moradores presentes na assembleia: trocar a cor do portão, "
    "mudar o horário da piscina. Mas a convenção diz que alguns temas, como fazer uma obra que muda a fachada, exigem a "
    "maioria de <b>todos</b> os condôminos, presentes ou não.",
    "- <b>\"A decisão comum da assembleia\"</b> é a <b>lei ordinária</b>: maioria dos presentes.",
    "- <b>\"A decisão sobre a fachada\"</b> é a <b>lei complementar</b>: maioria absoluta, e só para os temas que a convenção (a Constituição) indicou.",
    "A decisão sobre a fachada não \"manda\" na decisão sobre a piscina. São só assuntos diferentes, com exigências diferentes. "
    "Mas se a assembleia tentar mudar a fachada com o quórum da piscina, a decisão é inválida."])
P("Tecnicamente, são dois os critérios de diferença:")
B("<b>Critério material:</b> a lei complementar só existe para os temas que a Constituição <b>expressamente</b> reservou a ela "
  "(\"lei complementar disporá sobre…\"). Tudo o que a Constituição não reservou cabe à lei ordinária, que é a regra.")
B("<b>Critério formal:</b> a lei complementar exige <b>maioria absoluta</b> (art. 69), ou seja, a maioria do total de membros da Casa. "
  "A lei ordinária exige <b>maioria simples</b>, a maioria dos presentes.")
P("Dessa diferença nascem duas consequências que a FGV adora. Se uma <b>lei ordinária</b> trata de assunto reservado à lei complementar, "
  "ela é <b>formalmente inconstitucional</b>: usou a ferramenta errada. Mas se uma <b>lei complementar</b> trata de assunto que não era "
  "reservado a ela, a lei é válida, só que é <b>complementar só no nome</b>: o STF a chama de lei <b>formalmente complementar e "
  "materialmente ordinária</b>. Por isso, ela pode ser alterada ou revogada depois por uma simples lei ordinária.")
callout("caso", [
    "<i>Caso fictício.</i> Em 2019, o Congresso aprovou, por maioria absoluta, a \"Lei Complementar X\", que tratava do horário de "
    "funcionamento dos cartórios eleitorais em fins de semana. A Constituição não exige lei complementar para esse tema. "
    "Em 2026, uma lei ordinária, aprovada por maioria simples, mudou esses horários.",
    "Um cartório questiona: \"uma lei ordinária não pode mexer numa lei complementar\". A resposta é que <b>pode</b>, nesse caso. "
    "A LC X era complementar só no nome; o conteúdo era de lei ordinária. A lei de 2026 é válida."])
callout("stf", [
    "<b>RE 377.457 (2008): a isenção da COFINS das sociedades de profissionais.</b> A Lei Complementar 70/1991 tinha dado isenção da "
    "COFINS às sociedades civis de profissão regulamentada, como escritórios de advocacia e de contabilidade. Em 1996, a <b>Lei "
    "ordinária 9.430</b> revogou essa isenção. Os escritórios foram à Justiça dizendo que uma lei ordinária não poderia revogar uma lei complementar.",
    "O STF decidiu contra eles. A Constituição não exigia lei complementar para tratar da COFINS; a LC 70 era <b>materialmente ordinária</b>, "
    "e o trecho podia ser revogado por lei ordinária. O Tribunal deixou claro que <b>não existe hierarquia</b> entre as duas espécies: "
    "o conflito se resolve pela <b>matéria</b> reservada pela Constituição."])
callout("cor", [
    "- <b>Corrente majoritária, adotada pelo STF:</b> não há hierarquia entre lei complementar e lei ordinária. Cada uma tem o seu "
    "campo, definido pela Constituição. É a posição que você leva para a prova.",
    "- <b>Corrente minoritária, mais antiga:</b> autores como Manoel Gonçalves Ferreira Filho sustentavam que a lei complementar seria "
    "superior, por exigir quórum maior e por \"complementar\" a Constituição. Essa ideia perdeu força e não é aceita pela FGV."])
callout("fgv", ["\"Lei ordinária revogou dispositivo de lei complementar que tratava de matéria não reservada à LC.\" A resposta é: <b>válida</b>. "
                "Se a matéria <b>fosse</b> reservada à LC, a lei ordinária seria formalmente inconstitucional."])

callout("pal", ["<b>Maioria absoluta</b> conta <b>todos os membros</b> da Casa, presentes ou não: na Câmara, 257 dos 513 deputados; no Senado, 41 dos 81. <b>Maioria simples</b> conta só <b>os presentes</b>: com 300 deputados no plenário, bastam 151 votos. Exemplo: a lei complementar precisa de 257 votos \"sim\" na Câmara mesmo que só 260 deputados apareçam."])
H2("Leis de entes diferentes", "c1-hier-c", "media")
P("Outro engano comum é achar que a lei federal vale mais do que a estadual, e esta mais do que a municipal, como se a União fosse "
  "\"chefe\" dos Estados e dos Municípios. Não é assim. No Brasil, a Federação divide <b>competências</b>: a Constituição diz que assunto "
  "pertence a cada ente. Dentro do seu campo, cada um é soberano.")
callout("ana", [
    "Num <b>shopping</b>, a administração cuida dos corredores, do estacionamento e da segurança; cada loja cuida da sua vitrine, dos "
    "seus preços e do seu horário de atendimento dentro do horário do shopping.",
    "- <b>\"A administração do shopping\"</b> é a <b>União</b>, com as matérias de interesse nacional.",
    "- <b>\"Cada loja\"</b> é um <b>Município</b>, com as matérias de interesse local.",
    "A administração não decide o preço do sapato numa loja, e a loja não decide o tamanho do estacionamento. Ninguém está acima de "
    "ninguém: cada um manda no que é seu."])
P("Por isso, quando uma lei municipal e uma lei federal parecem se chocar, a pergunta certa não é \"qual é a mais importante?\", e "
  "sim \"<b>de quem é a competência</b> para tratar desse assunto?\". Se o tema é de interesse local, vale a lei municipal, mesmo que exista lei "
  "federal sobre ele. Se o tema é da União, a lei municipal é inconstitucional, por invadir a competência alheia.")
callout("caso", [
    "<i>Caso fictício.</i> O Município de Serra Azul aprova lei fixando o horário de funcionamento das farmácias da cidade. Uma rede de "
    "farmácias alega que uma lei federal trata de normas sanitárias e que, por isso, a lei municipal seria \"inferior\". "
    "A tese não prospera: horário de funcionamento de comércio é <b>interesse local</b> (o STF tem súmula vinculante sobre isso, a SV 38). "
    "A lei municipal vale, e não por ser \"mais forte\", mas por ser a competente."])

H2("Tratados internacionais", "c1-hier-d", "alta")
P("Quando o Brasil assina um tratado com outros países e o Congresso o aprova, ele passa a valer aqui dentro. A dúvida é: em que "
  "andar da pirâmide ele entra? A resposta depende do <b>assunto</b> do tratado e do <b>rito</b> pelo qual foi aprovado.")
table([["Tipo de tratado", "Status"],
       ["Tratado comum (comércio, cooperação técnica etc.)", "Lei ordinária"],
       ["Direitos humanos, sem o rito de emenda", "<b>Supralegal</b>: acima das leis e abaixo da Constituição. Por isso caiu a prisão do depositário infiel."],
       ["Direitos humanos, aprovado com 3/5 em dois turnos em cada Casa", "<b>Emenda constitucional</b> (art. 5º, § 3º)"]],
      [0.42, 0.58])
callout("stf", [
    "<b>RE 466.343 (2008): o fim da prisão do depositário infiel.</b> A Constituição, no art. 5º, LXVII, permite a prisão civil do "
    "depositário infiel, e o Código Civil a regulava. Mas o Brasil é parte do <b>Pacto de São José da Costa Rica</b>, que só admite prisão "
    "civil por dívida de pensão alimentícia. Um banco pedia a prisão de um devedor em alienação fiduciária.",
    "O STF decidiu que o Pacto, por ser tratado de direitos humanos aprovado antes da EC 45/2004 e sem o rito especial, tem <b>status "
    "supralegal</b>. Ele não revoga a Constituição, mas \"paralisa\" toda a legislação que regulava aquela prisão. Resultado: a prisão do "
    "depositário infiel deixou de ser possível. O entendimento virou a <b>Súmula Vinculante 25</b>."])
callout("cor", [
    "- <b>Tese da supralegalidade (vencedora, voto do Min. Gilmar Mendes):</b> tratados de direitos humanos sem o rito do § 3º ficam "
    "acima das leis e abaixo da Constituição. É a posição do STF e a que cai na prova.",
    "- <b>Tese da constitucionalidade (vencida, Min. Celso de Mello e parte da doutrina, como Flávia Piovesan):</b> todos os tratados de "
    "direitos humanos teriam força de norma constitucional, pelo art. 5º, § 2º.",
    "- <b>Tese da legalidade (antiga, superada):</b> todo tratado teria força de lei ordinária, inclusive os de direitos humanos."])

callout("pal", ["<b>Ratificar</b> um tratado é o Brasil dizer \"aceito\" de forma definitiva, depois que o Congresso aprova. <b>Supralegal</b> quer dizer acima das leis comuns, mas abaixo da Constituição. Exemplo: o Pacto de San José proíbe a prisão do depositário infiel; como está acima da lei, a prisão deixou de poder ser aplicada (Súmula Vinculante 25)."])
H2("Outros pontos do item", "c1-hier-e", "baixa")
B("<b>Normas constitucionais originárias</b>, escritas em 1988, não têm hierarquia entre si, nem em relação ao ADCT. Não existe \"norma "
  "constitucional originária inconstitucional\": o STF rejeita a tese (ADI 815), porque todas nasceram do mesmo poder constituinte.")
B("<b>Constituições Estaduais</b> ficam abaixo da Federal; <b>Leis Orgânicas municipais</b>, abaixo da Estadual e da Federal.")
B("<b>Decreto regulamentar</b> fica abaixo da lei: ele só explica como a lei será cumprida, sem criar direitos ou deveres novos.")
callout("low", ["A discussão sobre tratados de direito tributário (art. 98 do CTN: supralegais ou com força de lei ordinária) e sobre a "
                "natureza dos regimentos internos dos tribunais quase não cai. Basta saber que o Regimento Interno do STF anterior a 1988 "
                "foi recepcionado com força de lei, o que justifica regras processuais como a do art. 331 do RISTF."])

H1("Conceito de processo legislativo", "c1-conc", kicker="Capítulo I · Material, item 2")
H2("O que é e por que importa", "c1-conc-a", "media")
P("Processo legislativo é o <b>conjunto de regras que dizem como uma norma deve ser feita</b>: quem pode propor, quantos votos são "
  "necessários, quem dá a palavra final, em que prazo. Essas regras estão principalmente na Constituição, mas também nos regimentos "
  "internos da Câmara, do Senado e do Congresso.")
P("O processo serve para produzir os <b>atos normativos primários</b>, aqueles que nascem diretamente da Constituição. E as regras "
  "constitucionais do processo não valem só para a União: pelo <b>princípio da simetria</b>, os Estados, o DF e os Municípios devem "
  "segui-las nos pontos essenciais.")
callout("ana", [
    "Pense numa <b>receita de bolo de casamento</b> encomendada na confeitaria. Não basta o bolo ficar gostoso: ele precisa ter sido feito "
    "com os ingredientes e as etapas combinados com os noivos. Se a confeiteira trocou o recheio sem avisar, o bolo pode estar "
    "ótimo e mesmo assim estar \"errado\".",
    "- <b>\"O sabor do bolo\"</b> é o <b>conteúdo</b> da lei.",
    "- <b>\"As etapas da receita combinada\"</b> são o <b>processo legislativo</b>.",
    "Uma lei com bom conteúdo, mas feita sem seguir as etapas, tem defeito de <b>forma</b>. É a inconstitucionalidade formal."])
callout("key", ["Se a regra do processo não for seguida, a norma tem <b>inconstitucionalidade formal</b>: o problema está no "
                "<b>como</b> ela foi feita, não no conteúdo. Quando o problema é o conteúdo (por exemplo, uma lei que permite a tortura), "
                "a inconstitucionalidade é <b>material</b>."])
P("Daí vêm alguns desdobramentos importantes:")
B("O parlamentar tem o <b>direito de participar de um processo regular</b>. Por isso pode impetrar <b>mandado de segurança</b> "
  "para corrigir um vício durante a tramitação, antes de a lei existir (Capítulo V).")
B("As espécies do art. 59 são sete: emenda constitucional, lei complementar, lei ordinária, lei delegada, medida provisória, "
  "decreto legislativo e resolução.")
B("Decreto legislativo e resolução não têm o rito detalhado na Constituição; ele fica nos regimentos.")
B("Um ato pode ser <b>formalmente</b> primário (vem direto da Constituição) ou <b>materialmente</b> primário (o conteúdo se apoia "
  "direto na Constituição, mesmo tendo forma de decreto, como o decreto autônomo). Essa ideia serve para saber o que pode ser objeto de ADI.")
B("As regras do processo das leis <b>não são cláusula pétrea</b> e podem mudar por emenda. O <b>processo de emenda</b>, sim, tem proteção implícita (Capítulo V).")
callout("caso", [
    "<i>Caso fictício.</i> Uma lei federal que cria um programa de merenda escolar excelente foi aprovada na Câmara, mas o Senado "
    "votou o projeto sem que a sessão tivesse o número mínimo de senadores presentes. Ninguém discute o mérito do programa. "
    "Ainda assim, a lei é <b>formalmente inconstitucional</b>, e o STF pode declará-la inválida numa ADI. O conteúdo bom não salva a forma errada."])

callout("pal", ["Imagine que um vereador apresente projeto que cria 30 cargos na Prefeitura. Mesmo que o conteúdo seja ótimo, a lei nasce com <b>inconstitucionalidade formal</b>: quem podia propor era o Prefeito. Agora imagine uma lei, proposta pela pessoa certa, que proíbe uma religião: o caminho foi correto, mas o <b>conteúdo</b> ofende a Constituição. É a <b>inconstitucionalidade material</b>."])
H1("Classificações", "c1-class", kicker="Capítulo I · Material, item 3")
H2("Quanto à participação do povo e quanto ao rito", "c1-class-a", "baixa")
P("A doutrina classifica o processo legislativo de duas maneiras. A primeira olha para <b>quem faz a lei</b>: o governante sozinho, o "
  "povo diretamente ou representantes eleitos. A segunda olha para <b>o caminho</b> que a lei percorre: o comum, o acelerado ou um especial.")
table([["Critério", "Tipo", "Em palavras simples"],
       ["Participação do povo", "Autocrático", "O governante faz a lei sozinho, como num regime absolutista."],
       ["", "Direto", "O próprio povo vota a lei em assembleia, como na Grécia antiga."],
       ["", "Representativo", "O povo elege representantes que fazem a lei."],
       ["", "Semidireto", "Representantes, com consulta ao povo por plebiscito, referendo e iniciativa popular. <b>É o modelo do Brasil.</b>"],
       ["Rito", "Ordinário", "Sem prazos rígidos. É o da lei ordinária."],
       ["", "Sumário", "Igual ao ordinário, mas com prazos: é a urgência pedida pelo Presidente (art. 64)."],
       ["", "Especial", "Todas as espécies que não são lei ordinária: PEC, MP, lei delegada etc."]],
      [0.24, 0.2, 0.56])
callout("low", ["Basta reconhecer os termos. Alguns autores (André Ramos Tavares, Pedro Lenza) dividem o processo em cinco fases em vez de três; o conteúdo é o mesmo."])

flashcards("fc1", [
    ("Lei ordinária pode revogar um dispositivo de lei complementar?",
     "Pode, se o dispositivo tratar de matéria <b>não reservada</b> à LC: ela era complementar só no nome (RE 377.457). Se a matéria for reservada à LC, não pode, e haveria inconstitucionalidade formal."),
    ("Uma lei federal vale mais do que uma lei municipal?",
     "Não. Não há hierarquia entre leis de entes diferentes. O conflito se resolve pela <b>competência</b> de cada ente."),
    ("Qual o status de um tratado de direitos humanos aprovado sem o rito de emenda?",
     "<b>Supralegal</b>: acima das leis, abaixo da Constituição (RE 466.343). Se aprovado com 3/5 em dois turnos em cada Casa, equivale a emenda constitucional (art. 5º, § 3º)."),
    ("Desrespeitar uma regra do processo legislativo gera que tipo de vício?",
     "<b>Inconstitucionalidade formal</b>: o defeito está na forma de produção da norma, não no seu conteúdo."),
])
