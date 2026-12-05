# -*- coding: utf-8 -*-
# CAPÍTULO III — VOTAÇÃO, SANÇÃO, VETO, PUBLICAÇÃO
opener("III", "Capítulo III", "Votação, sanção<br/>e veto",
       ["Proposto o projeto, começa o jogo político: as comissões opinam, os plenários votam, uma Casa revisa a outra e, no fim, "
        "o Presidente decide se assina ou se veta.",
        "Este capítulo traz os quóruns, o vaivém entre Câmara e Senado, os prazos do veto, a promulgação, a publicação e o regime de urgência."],
       [("Comissões e votação no Plenário", "c3-vot"), ("Sanção e veto", "c3-veto"),
        ("Promulgação e publicação", "c3-prom"), ("Regime de urgência do Presidente", "c3-urg"),
        ("Flashcards do capítulo", "fc3")],
       "seal", "Cap. III · Votação, sanção e veto", "cap3")

H1("Comissões e votação no Plenário", "c3-vot", kicker="Capítulo III · Material, itens 4.2 a 4.2.4")
P("Depois que o projeto entra no Congresso, começa a <b>fase constitutiva</b>, o coração do processo. É nela que a lei realmente se forma. "
  "Ela tem dois atores: o <b>Congresso</b>, que discute e vota nas duas Casas, e o <b>Chefe do Executivo</b>, que sanciona ou veta. "
  "Uma lei só nasce quando os dois concordam, ou quando o Congresso supera a discordância do Presidente.", "lead")
H2("Não existe aprovação por decurso de prazo", "c3-vot-a", "media")
P("No Brasil, o silêncio do Congresso <b>não aprova</b> nada. Um projeto pode ficar anos parado numa comissão e nem por isso vira lei. "
  "Isso já foi diferente: na ditadura militar, havia a aprovação por \"decurso de prazo\", em que o projeto do Presidente virava lei se o "
  "Congresso não o votasse a tempo. A Constituição de 1988 acabou com isso.")
P("O único silêncio que produz efeito é o do <b>Presidente</b>: se ele recebe o projeto aprovado e fica 15 dias úteis sem se manifestar, "
  "ocorre a <b>sanção tácita</b>. A diferença tem lógica: o Congresso é quem faz a lei, e não pode fazê-la por omissão; o Presidente só "
  "concorda ou discorda, e o silêncio dele é lido como concordância.")
callout("pal", ["<b>Decurso de prazo</b> seria o projeto virar lei só porque o tempo passou sem votação. A Constituição atual <b>não admite</b> isso: lei só nasce com voto. Exemplo: um projeto parado há 3 anos na Câmara não se torna lei; ele continua parado."])
H2("As comissões", "c3-vot-b", "media")
P("Antes de chegar ao Plenário, o projeto passa por <b>comissões</b>: grupos menores de parlamentares especializados em um tema. É ali que "
  "o texto é estudado com calma, recebe pareceres e sugestões. São dois tipos principais:")
B("A <b>comissão temática</b>, que analisa o mérito: se a ideia é boa ou não (por exemplo, a Comissão de Saúde). O parecer dela é <b>opinativo</b>.")
B("A <b>CCJ</b> (Comissão de Constituição e Justiça), que analisa se o projeto é constitucional. O parecer dela é <b>terminativo</b>: se "
  "considerar o projeto inconstitucional, ele é arquivado. Se a decisão não for unânime, <b>1/10 dos membros da Casa</b> pode recorrer ao Plenário.")
callout("ana", [
    "Numa <b>editora</b>, o livro de um autor passa pelo <b>editor de conteúdo</b>, que diz se a história é boa, e pelo <b>departamento "
    "jurídico</b>, que verifica se o texto não viola direitos de ninguém. Só depois vai para a reunião da diretoria que decide publicar.",
    "- <b>\"O editor de conteúdo\"</b> é a <b>comissão temática</b>: opina sobre o mérito.",
    "- <b>\"O jurídico\"</b> é a <b>CCJ</b>: se barrar, o livro nem chega à diretoria.",
    "- <b>\"A reunião da diretoria\"</b> é o <b>Plenário</b>."])
callout("low", ["A regra da CCJ está no regimento interno, não na Constituição. A FGV pouco cobra."])

H2("Quórum de votação", "c3-vot-c", "alta")
P("<b>Quórum</b> é o número de votos necessário. Há dois conceitos que você precisa distinguir com segurança, porque a FGV troca um pelo outro:")
B("<b>Maioria simples (ou relativa):</b> mais da metade dos <b>presentes</b> na sessão. Ela muda conforme a sessão: se estão 300 deputados, são 151 votos; se estão 400, são 201.")
B("<b>Maioria absoluta:</b> mais da metade do <b>total de membros</b> da Casa, estejam presentes ou não. Ela é fixa: <b>257 deputados</b> (de 513) e <b>41 senadores</b> (de 81).")
P("A <b>lei ordinária</b> é aprovada por maioria simples, mas a sessão só pode começar a votar se houver maioria absoluta presente (art. 47). "
  "A <b>lei complementar</b> exige maioria absoluta de votos favoráveis.")
ill("Quantos votos são necessários?", 222, hemi_fn,
    caption="Cada ponto é uma cadeira. Lei ordinária: maioria dos presentes. Lei complementar: 257 e 41, não importa quantos estejam presentes.")
callout("caso", [
    "<i>Caso fictício.</i> Numa quarta-feira, 300 deputados estão em Plenário. Entram em votação dois projetos.",
    "- O <b>projeto de lei ordinária</b> sobre rotulagem de alimentos recebe 160 votos a favor e 140 contra. Está <b>aprovado</b>: 160 é mais da metade dos 300 presentes.",
    "- O <b>projeto de lei complementar</b> sobre normas gerais de licitação recebe 250 votos a favor e 50 contra. Está <b>rejeitado</b>, apesar da vitória folgada: faltaram 7 votos para chegar a 257."])

H2("O vaivém entre as duas Casas", "c3-vot-d", "alta")
P("O Brasil adota o <b>bicameralismo</b>: as leis federais passam pela Câmara, que representa o povo, e pelo Senado, que representa os Estados. "
  "A Casa onde o projeto começa é a <b>iniciadora</b>; a outra é a <b>revisora</b>. E existe uma regra que surpreende: quando as duas "
  "discordam sobre emendas, <b>quem dá a palavra final é a iniciadora</b>.")
callout("ana", [
    "Pense num <b>trabalho em dupla</b> na faculdade. O primeiro aluno escreve o texto e manda para o colega revisar. O revisor pode aprovar "
    "como está, recusar o trabalho inteiro ou sugerir mudanças. Se sugerir mudanças, o texto volta ao autor, que decide se aceita ou não "
    "cada sugestão. O autor dá a última palavra.",
    "- <b>\"O autor\"</b> é a <b>Casa iniciadora</b>.",
    "- <b>\"O revisor\"</b> é a <b>Casa revisora</b>.",
    "- <b>\"As sugestões de mudança\"</b> são as <b>emendas</b>.",
    "Mas o autor só decide sobre as sugestões: não pode aproveitar a volta do texto para reescrever partes que o revisor não mexeu."])
ill("Casa iniciadora e Casa revisora", 150, bicameral_fn,
    caption="Rejeitado em qualquer das Casas, o projeto é arquivado.")
P("Tecnicamente, o art. 65 desenha quatro caminhos:")
N(["A Casa iniciadora aprova e envia para a revisora. Se rejeitar, o projeto é arquivado.",
   "Se a revisora aprova <b>sem mudanças</b>, o projeto vai para sanção ou veto.",
   "Se a revisora aprova <b>com emendas</b>, ele volta à iniciadora, que vota <b>só as emendas</b> e dá a palavra final.",
   "Se a revisora rejeita, o projeto é arquivado."])
P("Como a Câmara é a porta de entrada de todos os projetos que não vêm de senadores, ela acaba sendo a iniciadora da maioria das leis, e, "
  "portanto, quem dá a palavra final na maior parte das vezes.")
callout("upd", ["- Mudanças que <b>só corrigem a redação</b>, sem alterar o sentido, não precisam voltar à iniciadora (ADI 7.442, 2024).",
                "- Mudanças de <b>conteúdo</b> precisam voltar. Sem o retorno, o vício formal é insanável (<b>ADI 6.085, agosto/2025</b>)."])
callout("stf", [
    "<b>ADI 6.085 (2025): a mudança de conteúdo que não voltou.</b> Uma lei federal foi aprovada depois que a Casa revisora alterou o "
    "sentido de dispositivos do projeto e, em vez de devolvê-lo à Casa iniciadora, enviou o texto direto à sanção, tratando a mudança como "
    "simples ajuste de redação.",
    "O STF entendeu que a alteração era <b>de conteúdo</b> e que pular o retorno à Casa iniciadora viola o art. 65, parágrafo único: a "
    "iniciadora perdeu a chance de dar a palavra final. O vício é formal e insanável. Para não criar um vazio repentino, o Tribunal manteve "
    "a norma por <b>18 meses</b>, prazo para o Congresso refazer a votação corretamente."])
callout("key", ["<b>Princípio da irrepetibilidade (art. 67).</b> Projeto rejeitado só volta <b>na mesma sessão legislativa</b> (o mesmo ano legislativo) "
                "se houver proposta da <b>maioria absoluta</b> de qualquer das Casas. Por isso se chama irrepetibilidade <b>relativa</b>. "
                "A ideia é impedir que a mesma proposta seja reapresentada toda semana até \"vencer pelo cansaço\"."])
B("<b>Autógrafo</b> é o documento com o texto final aprovado, assinado pelos presidentes das Casas, que segue para o Presidente da República.")
callout("pal", ["<b>Irrepetibilidade</b>: o projeto <b>rejeitado</b> não pode ser apresentado de novo na mesma <b>sessão legislativa</b> (o ano de trabalho do Congresso), salvo se a maioria absoluta de uma das Casas pedir. Exemplo: o projeto foi rejeitado em maio de 2026; um deputado só pode reapresentá-lo em 2027, a não ser que 257 deputados assinem o pedido."])
H2("Deliberação conclusiva nas comissões (art. 58, § 2º, I)", "c3-vot-e", "baixa")
P("Para agilizar os trabalhos, o regimento pode permitir que a comissão aprove o projeto <b>sem passar pelo Plenário</b> da Casa. "
  "Se 1/10 dos membros da Casa recorrer, o projeto vai ao Plenário.")
callout("corr", ["O material diz que o projeto pode ser aprovado \"sem jamais haver sido apreciado pelo <b>Senado</b>\". É erro: o certo é <b>Plenário</b>. As duas Casas continuam votando."])

H1("Sanção e veto", "c3-veto", kicker="Capítulo III · Material, item 4.2.5")
H2("O que são e por que existem", "c3-veto-f", "alta")
P("Aprovado nas duas Casas, o projeto vai ao <b>Presidente da República</b>. Ele tem duas opções: concordar, que é a <b>sanção</b>, ou "
  "discordar, que é o <b>veto</b>. É o momento em que o Executivo participa da criação da lei, num exemplo clássico do sistema de "
  "<b>freios e contrapesos</b>: o Congresso faz a lei, mas o Presidente pode frear; o Presidente freia, mas o Congresso pode derrubar o freio.")
callout("ana", [
    "Num <b>condomínio</b>, a assembleia aprova uma reforma na piscina, mas o regulamento dá ao <b>síndico</b> o direito de recusar a obra, "
    "explicando por escrito por que discorda. Se recusar, a assembleia pode insistir, mas precisa de mais votos do que na primeira vez.",
    "- <b>\"A assembleia\"</b> é o <b>Congresso</b>.",
    "- <b>\"O síndico\"</b> é o <b>Presidente</b>.",
    "- <b>\"A recusa por escrito\"</b> é o <b>veto</b>, sempre expresso e motivado.",
    "- <b>\"A insistência com mais votos\"</b> é a <b>derrubada do veto</b>, pela maioria absoluta.",
    "E se o síndico simplesmente não responder no prazo? A obra está aprovada: é a <b>sanção tácita</b>."])
callout("pal", ["<b>Sanção</b> é o \"sim\" do Presidente ao projeto aprovado; <b>veto</b> é o \"não\". Exemplo: o Congresso aprova a lei do Dia do Ciclista e manda ao Presidente. Se ele assina, sancionou; se recusa o texto todo ou um artigo, vetou, e precisa explicar o motivo."])
H2("O relógio do veto", "c3-veto-a", "altissima")
ill("Do recebimento à derrubada do veto (art. 66)", 120, veto_fn,
    caption="Depois da sanção tácita ou da derrubada: 48 h para o Presidente promulgar; senão, 48 h para o Presidente do Senado; depois, o Vice do Senado.")
table([["Ato", "Prazo"],
       ["Presidente sanciona ou veta", "<b>15 dias úteis</b> do recebimento"],
       ["Comunicar os motivos do veto ao <b>Presidente do Senado</b>", "<b>48 horas</b>"],
       ["Congresso analisar o veto, em <b>sessão conjunta</b>", "<b>30 dias</b>"],
       ["Promulgar após sanção tácita ou veto derrubado", "48 h Presidente · 48 h Presidente do Senado · depois o Vice do Senado"]],
      [0.55, 0.45])
H2("Sanção", "c3-veto-b", "alta")
B("<b>Expressa:</b> o Presidente assina, concordando. <b>Tácita:</b> fica em silêncio por 15 dias úteis.")
B("<b>A sanção não é indispensável:</b> quando o veto é derrubado, a lei nasce sem sanção nenhuma, pela vontade do Congresso.")
H2("Veto: as características", "c3-veto-c", "altissima")
P("O veto tem regras rígidas, porque é um poder forte: um único homem pode barrar o que centenas de parlamentares aprovaram. "
  "Cada característica abaixo existe para impedir abusos.")
grid_cells = []
for t, s in [("Sempre expresso", "Não existe veto tácito. Silêncio é sanção."),
             ("Escrito e motivado", "As razões vão ao Presidente do Senado."),
             ("Irretratável", "Comunicado, não pode ser desfeito nem alterado."),
             ("Supressivo", "Só tira. O Presidente nunca acrescenta texto."),
             ("Só dispositivo inteiro", "Veto parcial: artigo, parágrafo, inciso ou alínea. Nunca uma palavra."),
             ("Político ou jurídico", "Interesse público ou inconstitucionalidade.")]:
    grid_cells.append([Label(t.upper(), 6.9, GOLD_L, space=1.2, after=0),
                       Spacer(1, 3),
                       Paragraph(s, ParagraphStyle("gy", fontName="G-I", fontSize=8.6, leading=11.6, textColor=SOFT))])
story.append(grid(grid_cells, 3, [("BACKGROUND", (0, 0), (-1, -1), CHAR), ("LINEAFTER", (0, 0), (-2, -1), 0.4, FAINT),
                                  ("LINEBELOW", (0, 0), (-1, -2), 0.4, FAINT)]))
story.append(Spacer(1, 8))
P("A regra que mais cai é a do <b>veto parcial</b>. O Presidente pode vetar só parte do projeto, mas tem de vetar um <b>dispositivo inteiro</b>: "
  "um artigo, um parágrafo, um inciso ou uma alínea. Nunca uma palavra ou expressão isolada. O motivo é simples: tirando palavras soltas, o "
  "Presidente conseguiria <b>inverter</b> o sentido do que o Congresso aprovou, legislando no lugar dele.")
callout("caso", [
    "<i>Caso fictício.</i> O Congresso aprova lei com o artigo: \"<i>Não</i> será cobrada taxa de inscrição dos candidatos de baixa renda em concursos federais\". "
    "O Presidente, preocupado com a arrecadação, veta apenas a palavra \"não\". Se o veto valesse, a lei passaria a dizer o contrário do que foi aprovado.",
    "Esse veto é <b>inconstitucional</b>. O Presidente tinha duas opções legítimas: sancionar o artigo inteiro ou vetá-lo inteiro."])
P("Outros pontos técnicos:")
B("O <b>veto jurídico</b> (por inconstitucionalidade) é uma forma de controle <b>preventivo</b> de constitucionalidade feito pelo Executivo. O <b>veto político</b> se baseia no interesse público.")
B("O Presidente <b>pode vetar até o texto que ele mesmo enviou</b>, mesmo sem mudanças no Congresso: pode ter mudado de opinião ou de cenário.")
B("O veto é um <b>ato composto</b>: a discordância do Presidente mais a comunicação fundamentada ao Presidente do Senado.")
B("O veto parcial não pode desfigurar o projeto nem tornar ilógico o que sobra.")
callout("pal", ["- <b>Veto total</b>: recusa o projeto inteiro. <b>Veto parcial</b>: recusa só artigo, parágrafo, inciso ou alínea inteiros, nunca uma palavra solta.",
    "- <b>Veto jurídico</b>: o Presidente acha o projeto <b>inconstitucional</b>. <b>Veto político</b>: acha o projeto <b>contrário ao interesse público</b>.",
    "- <b>Sanção tácita</b>: o Presidente fica calado por 15 dias úteis; o silêncio vale como \"sim\". Não existe veto tácito.",
    "Exemplo: o Presidente veta só a palavra \"não\" de um artigo, invertendo o sentido. Não pode: o veto parcial alcança o dispositivo inteiro."])
H2("Controle judicial do veto", "c3-veto-d", "media")
P("O Judiciário pode rever o veto? Em parte. Os <b>motivos</b> do veto, jurídicos ou políticos, não são controlados, porque é ato político "
  "e quem o controla é o próprio Congresso, ao decidir se derruba ou mantém. Mas as <b>regras formais</b>, como o prazo, podem ser controladas.")
B("Veto feito depois dos 15 dias úteis é inválido: a lei já estava sancionada tacitamente (ADPF 893, 2022).")
B("<b>Não existe \"novo veto\"</b> depois de sancionar e publicar (ADPF 714).")
callout("stf", [
    "<b>ADPFs 714, 715 e 718 (2020/2021): os vetos de depois.</b> Em plena pandemia, o Presidente sancionou, com alguns vetos, a lei que "
    "tornava obrigatório o uso de máscaras (Lei 14.019/2020). A lei foi publicada. Dias depois, o governo republicou o texto com <b>novos vetos</b>, "
    "retirando trechos que já tinham sido sancionados, como a obrigação de máscara em presídios.",
    "O STF declarou os novos vetos <b>inválidos</b>. Depois que o Presidente se manifesta e a lei é publicada, o poder de veto se <b>esgota</b>: "
    "o veto é irretratável e não pode ser complementado. Os trechos voltaram a valer como sancionados."])
H2("Derrubada do veto", "c3-veto-e", "altissima")
P("Vetado o projeto, a última palavra volta ao Congresso, que se reúne em <b>sessão conjunta</b> (deputados e senadores juntos, mas contando os votos de cada Casa separadamente).")
B("A derrubada exige <b>maioria absoluta dos deputados (257) E dos senadores (41)</b>.")
B("A votação é <b>aberta</b> desde a EC 76/2013. Antes era secreta, e a FGV gosta de explorar a mudança.")
B("O Congresso <b>pode derrubar só parte</b> do veto.")
B("Passados os 30 dias, o veto <b>tranca a pauta da sessão conjunta</b>, e não a da Câmara nem a do Senado.")
B("Veto mantido: a matéria é arquivada e vale a irrepetibilidade relativa do art. 67.")
B("No <b>veto parcial</b>, a parte sancionada pode ser promulgada e publicada logo, sem esperar a análise do veto (Tema 595).")
callout("caso", [
    "<i>Caso fictício.</i> O Presidente veta integralmente a lei que cria um piso salarial para agentes de trânsito. Em sessão conjunta, "
    "300 deputados e 39 senadores votam pela derrubada. O veto <b>é mantido</b>: na Câmara a maioria absoluta foi atingida (300 > 257), mas no "
    "Senado faltaram 2 votos para os 41. As duas Casas precisam alcançar a maioria absoluta."])
callout("fgv", ["\"O Presidente vetou a expressão 'exceto servidores' de um artigo.\" A resposta é: <b>inconstitucional</b>. Veto parcial não atinge palavra ou expressão isolada."])

H1("Promulgação e publicação", "c3-prom", kicker="Capítulo III · Material, item 4.3")
H2("Promulgação: a certidão de nascimento", "c3-prom-a", "media")
P("Depois da sanção (ou da derrubada do veto), a lei já <b>existe</b>. Mas ela ainda precisa de dois passos para funcionar. O primeiro é a "
  "<b>promulgação</b>: o ato que <b>atesta</b> oficialmente que a lei existe e manda cumpri-la. O segundo é a <b>publicação</b>: o aviso a todos.")
callout("ana", [
    "Quando um bebê nasce, ele já existe, mas precisa da <b>certidão de nascimento</b> para ter existência oficial, e a família costuma "
    "<b>anunciar</b> o nascimento aos amigos.",
    "- <b>\"O nascimento\"</b> é a <b>sanção</b> ou a derrubada do veto: a lei passa a existir.",
    "- <b>\"A certidão\"</b> é a <b>promulgação</b>: o atestado oficial.",
    "- <b>\"O anúncio aos amigos\"</b> é a <b>publicação</b> no Diário Oficial."])
B("Em regra, quem promulga é o <b>Presidente</b>. Na sanção expressa, sanção e promulgação acontecem no mesmo ato.")
B("Na sanção tácita e no veto derrubado, se o Presidente não promulgar em 48 h, promulga o Presidente do Senado; se este também não o fizer em 48 h, o Vice do Senado, obrigatoriamente.")
B("É do próprio Legislativo, originariamente: <b>emenda constitucional</b> (Mesas da Câmara <b>e</b> do Senado), <b>decreto legislativo</b> (Presidente do Senado) e <b>resolução</b> (Presidente da Casa).")
callout("mem", ["O Legislativo promulga em alguns casos, mas <b>nunca sanciona</b>."])
callout("pal", ["<b>Promulgar</b> é declarar oficialmente que a lei existe e está pronta. Quem promulga, em regra, é o Presidente; se ele não o faz em 48 horas, faz o Presidente do Senado e, depois, o Vice-Presidente do Senado. Exemplo: o veto foi derrubado e o Presidente se recusa a promulgar; o Presidente do Senado promulga no lugar dele."])
H2("Publicação: o aviso a todos", "c3-prom-b", "media")
B("É a <b>condição para a lei produzir efeitos</b>: ninguém pode ser obrigado a cumprir o que não foi tornado público. Hoje é feita no Diário Oficial.")
B("A Constituição <b>não fixa prazo</b> para publicar.")
B("Se a lei não disser nada, entra em vigor <b>45 dias</b> depois de publicada (art. 1º da LINDB). Esse período se chama <i>vacatio legis</i>.")
H2("Existência, validade, vigência, eficácia e efetividade", "c3-prom-c", "baixa")
table([["Conceito", "Em palavras simples"],
       ["Existência", "A lei existe a partir da sanção ou da derrubada do veto. Para alguns autores, só depois da promulgação."],
       ["Validade", "A lei está de acordo com a Constituição, na forma e no conteúdo."],
       ["Vigência", "A lei já pode ser aplicada. Começa na publicação ou no fim da <i>vacatio legis</i>."],
       ["Eficácia", "A lei produz efeitos na prática."],
       ["Efetividade", "A lei atinge o resultado que se esperava na sociedade."]],
      [0.24, 0.76], first_col_bold=True)
callout("cor", [
    "- <b>Corrente majoritária (José Afonso da Silva, Michel Temer):</b> a lei nasce com a <b>sanção</b> ou com a derrubada do veto; a promulgação apenas atesta algo que já existe.",
    "- <b>Corrente minoritária (Pontes de Miranda, entre outros):</b> a lei só passa a existir com a <b>promulgação</b>, que seria o ato que lhe dá vida jurídica. Na prova, prefira a primeira."])

callout("pal", ["<b>Vigência</b> é a lei estar valendo; <b>vacatio legis</b> é o tempo de espera entre a publicação e a vigência. Sem prazo na própria lei, ela entra em vigor em <b>45 dias</b> no Brasil. Exemplo: o Código de Processo Civil foi publicado em 2015 e só passou a valer 1 ano depois, para todos se prepararem."])
H1("Regime de urgência do Presidente", "c3-urg", kicker="Capítulo III · Material, item 5 · art. 64")
H2("O processo sumário", "c3-urg-a", "alta")
P("O processo legislativo comum não tem prazos: um projeto pode ficar anos no Congresso. Quando o Presidente precisa de uma resposta rápida, "
  "ele pode pedir <b>urgência constitucional</b> (art. 64, § 1º). Com isso, o projeto passa a ter prazo para ser votado, e, se o prazo "
  "estourar, a Casa fica com a pauta <b>trancada</b> até votá-lo. A única diferença para o processo ordinário são os prazos.")
P("Só o Presidente pode pedir, e <b>só para projetos dele</b>, sejam de iniciativa privativa ou comum. Os prazos não correm no recesso, "
  "e a urgência <b>não se aplica a projetos de Código</b>, que exigem debate longo.")
ill("Os prazos da urgência constitucional", 92, urg_fn)
callout("caso", [
    "<i>Caso fictício.</i> Diante de uma crise no abastecimento de energia, o Presidente envia ao Congresso projeto que cria um programa "
    "emergencial de economia de luz e pede urgência. A Câmara tem 45 dias. No 46º dia, sem votação, a pauta da Câmara fica trancada: "
    "nenhuma outra deliberação legislativa ordinária avança até que esse projeto seja votado. Aprovado, segue ao Senado, que também tem 45 dias. "
    "Se o Senado fizer emendas, a Câmara terá mais 10 dias para analisá-las."])
callout("fgv", ["Não confunda as pautas trancadas: a <b>urgência</b> tranca a pauta <b>da Casa</b>; o <b>veto</b> tranca a pauta <b>da sessão conjunta</b>.",
                "O Presidente pede urgência para um projeto de Código? <b>Não pode</b>: Código não admite urgência constitucional."])

flashcards("fc3", [
    ("Qual o prazo para sancionar ou vetar? A quem vão os motivos do veto?",
     "<b>15 dias úteis</b> do recebimento. Os motivos vão ao <b>Presidente do Senado</b>, em 48 horas."),
    ("Existe veto tácito?",
     "Não. O silêncio do Presidente por 15 dias úteis gera <b>sanção tácita</b>. O veto é sempre expresso, escrito e motivado."),
    ("O Presidente pode vetar só a palavra \"não\" de um artigo?",
     "Não. O veto parcial abrange <b>texto integral</b> de artigo, parágrafo, inciso ou alínea."),
    ("Qual o quórum para derrubar um veto?",
     "<b>Maioria absoluta</b> dos deputados (257) e dos senadores (41), em <b>sessão conjunta</b> e voto aberto (EC 76/2013)."),
    ("Passados 30 dias sem análise do veto, qual pauta tranca?",
     "A da <b>sessão conjunta</b> do Congresso. Não tranca a pauta da Câmara nem a do Senado."),
    ("O Senado mudou o conteúdo de um projeto da Câmara e o mandou direto à sanção. Há problema?",
     "Sim: <b>vício formal insanável</b>. Mudança de conteúdo volta à Casa iniciadora (ADI 6.085, 2025). Só ajuste de redação dispensa o retorno."),
    ("Regime de urgência: quais os prazos e qual pauta tranca?",
     "<b>45 dias</b> na Câmara e <b>45</b> no Senado, mais <b>10</b> para a Câmara votar emendas. Tranca a pauta da própria Casa. Não corre no recesso nem vale para Códigos."),
    ("O Presidente sancionou e publicou a lei. Dias depois, pode republicá-la com novos vetos?",
     "Não. O poder de veto se esgota com a manifestação. Os novos vetos são inválidos (ADPFs 714, 715 e 718)."),
])
