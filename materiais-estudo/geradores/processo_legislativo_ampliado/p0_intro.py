# -*- coding: utf-8 -*-
# INTRODUÇÃO
opener("§", "Introdução", "Antes de abrir<br/>o dossiê",
       ["Toda lei do país passa pelo mesmo caminho: alguém propõe, o Congresso discute e vota, o Presidente concorda ou "
        "discorda e, por fim, a lei é anunciada a todos. Conhecer esse caminho é saber onde ele pode dar errado.",
        "Esta edição foi ampliada: cada tema agora vem explicado em camadas, da ideia mais simples ao caso julgado pelo STF, "
        "para você ler, entender e só depois decorar."],
       [("Como usar este guia", "como-usar"), ("Pequeno dicionário da lei", "dic"), ("O mapa: a lei como uma fábrica", "mapa"),
        ("O que mudou e o que corrigir no material", "mudou")],
       "doc", "Introdução", "intro")

H1("Como usar este guia", "como-usar", kicker="Introdução")
P("Este guia explica <b>todo</b> o conteúdo do material <i>Poder Legislativo — Processo Legislativo</i> "
  "(RSC Online, atualizado em 16/12/2024), na mesma ordem dele. Nada foi cortado. A diferença desta edição é o jeito de explicar: "
  "em vez de ir direto à regra, cada tema começa pelo sentido dela, passa por uma comparação com o dia a dia e só então chega "
  "à linguagem da lei e dos tribunais.", "lead")
P("A ideia é simples. Quem decora uma regra sem entender o porquê dela esquece na primeira pegadinha. Quem entende o porquê "
  "consegue <b>deduzir</b> a resposta mesmo quando a FGV troca as palavras da Constituição. Por isso o texto é mais longo do que "
  "um resumo: ele foi escrito para ser lido com calma, como uma aula.")
H3("A ordem de leitura de cada tema")
P("Os temas mais importantes seguem sempre a mesma sequência. Você pode reconhecer cada camada pela cor da caixa:")
N(["<b>O conceito, em palavras simples.</b> Um ou dois parágrafos corridos dizendo o que é aquilo e para que serve.",
   "<b>A comparação do cotidiano</b>, na caixa <font name=\"UI-SB\" size=\"7.6\" color=\"#8A6A2F\">%s</font>. "
   "A regra vira uma padaria, uma empresa, um condomínio, e cada personagem tem o seu papel entre aspas: "
   "\"o gerente\" é o Presidente, \"o conselho\" é o Congresso e assim por diante." % sp("PARA ENTENDER · QUEM É QUEM"),
   "<b>A ilustração</b>, quando ela ajuda de verdade, marcada <b>FIXE NA MEMÓRIA</b>.",
   "<b>A explicação técnica</b>: o texto da Constituição, os prazos, os quóruns e as exceções.",
   "<b>O caso prático</b>, na caixa <font name=\"UI-SB\" size=\"7.6\" color=\"#24272E\">%s</font>: uma história jurídica, às vezes fictícia, "
   "contada como se tivesse acontecido, para você ver a regra funcionando." % sp("CASO PRÁTICO"),
   "<b>O julgado narrado</b>, na caixa <font name=\"UI-SB\" size=\"7.6\" color=\"#2F4858\">%s</font>: qual era a lei, o que aconteceu "
   "e o que o Supremo decidiu." % sp("O STF JÁ DECIDIU"),
   "<b>As correntes</b>, na caixa <font name=\"UI-SB\" size=\"7.6\" color=\"#5E4B7A\">%s</font>, quando o tema tem discussão: "
   "qual é a posição majoritária, qual é a minoritária e qual delas levar para a prova." % sp("CORRENTES DE ENTENDIMENTO")])
H3("O peso de cada tema")
table([["Etiqueta", "O que significa", "Como estudar"],
       ['<font color="#7A1E2A"><b>INCIDÊNCIA ALTA</b></font>', "Cai com frequência na 1ª fase.", "Leia todas as camadas, refaça os casos e os flashcards."],
       ['<font color="#A9874F"><b>INCIDÊNCIA MÉDIA</b></font>', "Cai de vez em quando.", "Entenda a ideia e a regra principal."],
       ['<font color="#8A8E96"><b>INCIDÊNCIA BAIXA</b></font>', "Quase não cai na 1ª fase.", "Leia uma vez e siga em frente."]],
      [0.26, 0.34, 0.40])
callout("fgv", [
    "<b>O que caiu nas 10 últimas provas (38º a 47º Exame).</b> A prova é a mesma no Brasil inteiro e tem 6 questões de Constitucional. "
    "Das 60 questões dessas provas, <b>8</b> foram de processo legislativo, em <b>6 das 10</b> provas:",
    "- <b>Iniciativa reservada</b>: 3 vezes (44º, 46º e 47º). Emenda que aumenta despesa em projeto do Presidente, projeto do Prefeito, "
    "criação de varas pelo Tribunal.",
    "- <b>PEC e controle preventivo</b>: 2 vezes (40º e 41º). Só o parlamentar impetra mandado de segurança contra PEC que fere cláusula pétrea.",
    "- <b>Veto</b> (não há veto em PEC), <b>medida provisória</b> em matéria vedada e <b>urgência ou lei delegada</b>: 1 vez cada (42º, 47º e 40º).",
    "Os números vêm da leitura das 60 questões de Constitucional do 38º ao 47º Exame no acervo público das provas. A classificação "
    "por tema é deste guia, e não da FGV."])
H3("As outras caixas")
desc = {"pal": "os termos jurídicos traduzidos para o português do dia a dia, com exemplo.",
        "key": "o ponto central do tema, a frase que você precisa levar para a prova.",
        "ex": "uma situação rápida que mostra a regra funcionando.",
        "fgv": "como o tema aparece na prova e a pegadinha mais comum.",
        "corr": "um ponto do material original que está errado ou impreciso.",
        "upd": "decisão do STF posterior ao material.",
        "mem": "macetes, siglas e números para decorar.",
        "low": "conteúdo que a OAB quase não cobra, explicado de forma curta."}
for k in ["pal", "key", "ex", "fgv", "corr", "upd", "mem", "low"]:
    edge, bg, label = KIND[k]
    B('<font name="UI-SB" size="7.6" color="%s">%s</font>  —  %s' % (edge, sp(label), desc[k]))
H3("A parte interativa")
B("O <b>sumário</b> e os itens de cada abertura de capítulo são clicáveis.")
B("Cada capítulo termina com <b>flashcards</b> no formato de cartas de baralho. Toque na carta para ir ao verso, com a resposta, e use o link do verso para voltar.")
callout("key", ["Aviso honesto: leis e julgados mudam. Antes da prova, confira a lei seca no site do Planalto. "
                "Os casos práticos marcados como fictícios foram criados para ensinar; os julgados do STF são reais e estão "
                "contados de forma simplificada. Este guia é material de estudo e não substitui a leitura da Constituição."])

# ---------------------------------------------------------------------
H1("Pequeno dicionário da lei", "dic", kicker="Introdução · Para quem está vendo o processo legislativo pela primeira vez")
P("O processo legislativo tem vocabulário próprio, e muita questão derruba o candidato só porque ele não entendeu uma palavra. Leia "
  "esta página antes de começar e volte a ela sempre que um termo travar a leitura.", "lead")
table([["Termo", "O que quer dizer", "Exemplo"],
       ["<b>Projeto de lei</b>", "O <b>texto proposto</b> que ainda não virou lei; só vira depois de aprovado, sancionado e promulgado", "\"PL 1.234/2026, que cria o Dia do Ciclista\""],
       ["<b>Iniciativa</b>", "O poder de <b>dar o pontapé inicial</b>, apresentando o projeto", "Um deputado apresenta um projeto"],
       ["<b>Iniciativa reservada</b> (privativa)", "Assunto em que <b>só uma autoridade</b> pode apresentar o projeto", "Só o Presidente propõe lei que cria cargo no Executivo"],
       ["<b>Casa iniciadora</b> / <b>revisora</b>", "A Casa do Congresso <b>onde o projeto começa</b> / a que <b>confere</b> depois", "Projeto do Presidente começa na Câmara e vai ao Senado"],
       ["<b>Quórum</b>", "O <b>número mínimo de votos</b> (ou de presentes) exigido", "Lei complementar exige maioria absoluta"],
       ["<b>Maioria simples</b> / <b>absoluta</b>", "Simples: mais da metade <b>dos presentes</b>. Absoluta: mais da metade <b>de todos os membros</b>", "Câmara: absoluta = 257 dos 513, estejam ou não presentes"],
       ["<b>Sanção</b> / <b>veto</b>", "O Presidente <b>concorda</b> com o projeto (sanção) ou <b>discorda</b> dele (veto)", "\"Veto o art. 3º por contrariar o interesse público\""],
       ["<b>Promulgação</b> / <b>publicação</b>", "Promulgar é <b>atestar</b> que a lei existe; publicar é <b>avisar a todos</b> no Diário Oficial", "\"Faço saber que o Congresso decreta e eu sanciono...\""],
       ["<b>PEC</b>", "<b>Proposta de Emenda à Constituição</b>: muda o texto da própria Constituição", "PEC que altera a idade para aposentadoria"],
       ["<b>Medida provisória</b>", "Ato do Presidente <b>com força de lei</b>, para casos urgentes, que o Congresso precisa confirmar", "MP que libera um auxílio emergencial"],
       ["<b>Cláusula pétrea</b>", "Parte da Constituição que <b>nem emenda pode abolir</b> (art. 60, § 4º)", "PEC que acaba com o voto secreto é barrada"],
       ["<b>Inconstitucionalidade formal</b> / <b>material</b>", "Formal: erro <b>no caminho</b> (quem propôs, quórum). Material: erro <b>no conteúdo</b>", "Lei de vereador que cria cargo na Prefeitura: vício formal"],
       ["<b>Simetria</b>", "Estados e Municípios <b>copiam</b> as regras federais de processo legislativo", "O que é privativo do Presidente é privativo do Governador"],
       ["<b>Sessão legislativa</b> / <b>legislatura</b>", "Sessão: o <b>ano de trabalho</b> do Congresso (2/2 a 17/7 e 1º/8 a 22/12). Legislatura: <b>4 anos</b>", "MP rejeitada não volta na mesma sessão legislativa"]],
      [0.24, 0.46, 0.30])
callout("pal", ["Ao longo do guia, a caixa <b>EM PALAVRAS SIMPLES</b> repete essa tradução no ponto em que o termo aparece, sempre com um "
                "exemplo. Se a regra técnica parecer difícil, leia primeiro essa caixa e só depois volte à regra."])
H1("O mapa: a lei como uma fábrica", "mapa", kicker="Introdução")
P("Antes de entrar nos detalhes, vale enxergar o caminho inteiro de uma vez. Uma lei não aparece pronta: ela é <b>fabricada</b>. "
  "Alguém tem a ideia e a coloca no papel, um grupo de pessoas discute se ela é boa, outra pessoa dá a palavra final e, no fim, "
  "a novidade é anunciada a todo mundo. Cada uma dessas etapas tem dono, prazo e regras próprias.", "lead")
P("O nome técnico desse caminho é <b>processo legislativo</b>. A Constituição o descreve nos arts. 59 a 69, e quase toda questão "
  "da FGV sobre o tema conta uma história em que alguém pulou uma etapa, invadiu a etapa de outro ou perdeu o prazo. "
  "Se você souber de cor a ordem das estações e quem trabalha em cada uma, metade das questões já se resolve.")
callout("ana", [
    "Imagine uma <b>padaria de bairro</b> que decide lançar um pão novo. Alguém sugere a receita, a equipe testa e ajusta, "
    "o dono aprova ou recusa e, se aprovar, a novidade vai para a vitrine com uma plaquinha anunciando o lançamento. "
    "O processo legislativo é essa mesma sequência, só que com a lei no lugar do pão.",
    "- <b>\"Quem sugere a receita\"</b> é quem tem <b>iniciativa</b>: um deputado, um senador, o Presidente, um tribunal, os cidadãos.",
    "- <b>\"A equipe que testa e ajusta\"</b> é o <b>Congresso Nacional</b>, com suas duas Casas: a Câmara e o Senado.",
    "- <b>\"O dono que aprova ou recusa\"</b> é o <b>Presidente da República</b>, que sanciona ou veta.",
    "- <b>\"A plaquinha na vitrine\"</b> é a <b>promulgação e a publicação</b>: o anúncio oficial de que a lei existe e vale.",
    "Repare que o dono da padaria não pode criar a receita sozinho e colocá-la à venda sem passar pela equipe, e a equipe não pode "
    "vender o pão sem o dono olhar. Cada um depende do outro. É essa divisão de papéis que a Constituição protege."])
ill("A linha de produção de uma lei", 128, steps([
    ("Iniciativa", "alguém apresenta o projeto"),
    ("Discussão e votação", "Câmara e Senado analisam"),
    ("Sanção ou veto", "o Presidente concorda ou não"),
    ("Promulgação", "a certidão de nascimento da lei"),
    ("Publicação", "o aviso a todos, no Diário Oficial")],
    phases=[(0, 0, "Introdutória"), (1, 2, "Constitutiva"), (3, 4, "Complementar")]),
    caption="As três fases clássicas (introdutória, constitutiva e complementar) cobrem as mesmas cinco estações.")
P("Na linguagem dos livros, essas cinco estações se agrupam em <b>três fases</b>. A <b>fase introdutória</b> é a iniciativa: o "
  "momento em que o projeto entra no Congresso. A <b>fase constitutiva</b> é onde a lei realmente se forma: a discussão, a votação "
  "nas duas Casas e a manifestação do Presidente (sanção ou veto). A <b>fase complementar</b> é a promulgação e a publicação, que "
  "não mudam o conteúdo da lei, mas atestam que ela existe e a tornam conhecida.")
callout("caso", [
    "<i>Caso fictício.</i> O deputado federal Marcos apresenta na Câmara um projeto que proíbe a venda de energéticos a menores de 18 anos. "
    "A Comissão de Saúde dá parecer favorável, a CCJ entende que o projeto é constitucional e o Plenário da Câmara aprova. "
    "O texto vai ao Senado, que aprova sem mudanças. O Presidente recebe o projeto, concorda e o sanciona no 10º dia útil. "
    "No mesmo ato, promulga a lei, que é publicada no Diário Oficial no dia seguinte e entra em vigor 45 dias depois.",
    "Nesse caso, tudo correu bem: cada estação foi cumprida por quem devia e no prazo certo. Ao longo do guia, você vai ver o que "
    "acontece quando uma dessas peças falha: o projeto proposto pela pessoa errada, o Senado que muda o texto e não o devolve, "
    "o Presidente que veta fora do prazo."])
callout("fgv", ["As questões costumam começar assim: \"um deputado apresentou…\", \"o Presidente vetou depois do prazo…\", "
                "\"o Senado alterou o texto e não o devolveu à Câmara…\". A pergunta é sempre a mesma: <b>em qual estação está o erro?</b>"])

H1("O que mudou e o que corrigir no material", "mudou", kicker="Introdução")
P("O material foi atualizado em 16/12/2024. Conferi o que mudou desde então e o que está impreciso nele. "
  "Os pontos abaixo voltam a aparecer, no lugar certo e com mais explicação, ao longo do guia.", "lead")
H3("Legislação")
P("Nenhuma emenda constitucional alterou os arts. 59 a 69 depois do material. A regra de MP e impostos (art. 62, § 2º) "
  "também não foi alterada pela Reforma Tributária (EC 132/2023).")
H3("Decisões novas do STF (2025)")
callout("upd", [
    "- <b>ADI 6.085 (agosto/2025):</b> se a Casa revisora muda o <b>conteúdo</b> do projeto, ele <b>tem que voltar</b> à Casa "
    "iniciadora (art. 65, parágrafo único). Sem o retorno, o vício é formal e insanável. O STF manteve a norma por 18 meses para o Congresso refazer a votação.",
    "- <b>ADI 7.145 (outubro/2025):</b> é inconstitucional a lei nascida de emenda parlamentar sobre matéria reservada ao Chefe do "
    "Executivo. Também é inconstitucional a que aumenta despesa <b>sem estimativa de impacto orçamentário</b> (art. 113 do ADCT)."])
H3("Erros e imprecisões do material")
table([["Página", "O material diz", "O correto"],
       ["p. 20", "Um projeto pode ser aprovado \"sem jamais haver sido apreciado pelo <b>Senado</b>\".",
        "Erro de digitação. É \"sem passar pelo <b>Plenário</b>\": a comissão decide no lugar do Plenário, mas as duas Casas votam."],
       ["p. 36", "A comissão mista da MP é \"meramente opinativa\".",
        "O parecer não obriga o Plenário, mas é <b>obrigatório existir</b>. O relator não pode pular a comissão (ADI 4.029, 2012)."],
       ["p. 43", "A conversão da MP em lei \"supera\" a falta de urgência e faz a ADI perder o objeto.",
        "Posição mais segura hoje: a <b>lei de conversão não conserta os vícios da MP</b>. A ação segue e deve ser <b>aditada</b>."],
       ["p. 43", "Uma liminar em ADI suspende o prazo da MP.", "Sem base sólida. Não leve para a prova."],
       ["p. 33, nota 16", "\"já se admitiu <b>emenda</b>\" em direito penal favorável ao réu.",
        "É <b>medida provisória</b>: o STF admitiu MP penal que beneficia o réu (RE 254.818)."],
       ["p. 48", "O decreto autônomo é delegável \"aos ministros de estado\".",
        "Incompleto. Também ao <b>PGR</b> e ao <b>AGU</b> (art. 84, parágrafo único)."],
       ["p. 13", "Normas originárias da Constituição Estadual podem tratar de temas de iniciativa reservada.",
        "Controvertido. Na OAB, siga a regra: <b>a simetria vale</b> e a CE não tira a iniciativa do Governador."],
       ["p. 58", "PEC rejeitada pode voltar em sessão <b>extraordinária</b> do mesmo ano.",
        "Posição só doutrinária. A FGV cobra a letra: <b>não pode na mesma sessão legislativa</b>."]],
      [0.13, 0.40, 0.47])
H3("O que falta no material e foi acrescentado")
B("<b>Tema 917 do STF</b>: lei de iniciativa parlamentar que cria despesa não é inconstitucional só por isso.")
B("<b>Súmula 5 do STF superada</b>: a sanção não conserta o vício de iniciativa.")
B("<b>ADI 5.127</b>: os \"jabutis\" nas leis de conversão de MP.")
B("<b>RE 377.457</b>: lei ordinária revogando isenção prevista em lei complementar \"só no nome\".")
B("<b>Voto obrigatório não é cláusula pétrea.</b>")
B("<b>Mutação constitucional do art. 52, X</b> e da união homoafetiva.")
