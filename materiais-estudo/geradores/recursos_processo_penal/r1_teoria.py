# -*- coding: utf-8 -*-
# CAPÍTULO I — TEORIA GERAL DOS RECURSOS
opener("I", "Capítulo I", "Teoria geral<br/>dos recursos",
       ["Antes de cada recurso em espécie, há regras comuns a todos: os princípios, os requisitos para o recurso ser conhecido, os "
        "prazos e os efeitos que ele produz.",
        "A FGV cobra a fungibilidade, a proibição da reforma para pior (inclusive a indireta), o efeito extensivo ao corréu, quem pode "
        "recorrer e como se contam os prazos."],
       [("Conceito e características", "c1-conc"), ("Os princípios", "c1-princ"), ("Non reformatio in pejus", "c1-ref"),
        ("Os pressupostos recursais", "c1-press"), ("Prazos e intimações", "c1-prazo"), ("Os efeitos dos recursos", "c1-efe"),
        ("Flashcards do capítulo", "fc1")],
       "steps", "Cap. I · Teoria geral", "cap1")

# ---------------------------------------------------------------------
H1("Conceito e características", "c1-conc", kicker="Capítulo I · CPP, arts. 574 a 580")
H2("O que é recurso", "c1-conc-a", "media")
P("Recurso é o meio <b>voluntário</b> de impugnação de uma decisão, utilizado <b>antes da preclusão</b> e <b>dentro da mesma relação "
  "processual</b>, para obter a sua reforma, invalidação, esclarecimento ou integração.")
callout("pal", [
    "Recurso é o <b>pedido para que a decisão seja revista</b>, feito no <b>mesmo processo</b> e <b>antes</b> de ele terminar de vez.",
    "- <b>Reforma</b>: trocar a decisão por outra (de condenado para absolvido). <b>Invalidação</b>: anular a decisão por um defeito no "
    "processo, para que outra seja proferida. <b>Esclarecimento</b> e <b>integração</b>: explicar o que ficou confuso ou completar o que "
    "faltou (é o papel dos embargos de declaração).",
    "- <b>Antes da preclusão</b>: dentro do prazo. Passado o prazo sem recurso, a decisão transita em julgado e o recurso já não cabe."])
callout("ana", [
    "Pense numa <b>prova corrigida na escola</b>.",
    "- <b>\"Pedir revisão da nota antes de fechar o boletim\"</b> é o <b>recurso</b>: acontece dentro do mesmo bimestre (mesmo processo), no prazo.",
    "- <b>\"Pedir para reabrir um boletim já fechado\"</b> é a <b>revisão criminal</b>: o boletim fechou (trânsito em julgado), e é outra ação.",
    "- <b>\"Chamar o diretor porque o aluno foi trancado na sala\"</b> é o <b>habeas corpus</b>: protege a liberdade, a qualquer momento."])
table([["Característica", "O que significa"],
       ["<b>Voluntariedade</b>", "Depende da vontade da parte (art. 574). A exceção é o <b>recurso de ofício</b>, que o próprio juiz interpõe"],
       ["<b>Anterior à preclusão</b>", "Interposto antes do trânsito em julgado; depois dele, só ações autônomas (revisão criminal, HC)"],
       ["<b>Mesma relação processual</b>", "Prolonga o processo; não cria um processo novo"],
       ["<b>Previsão legal</b>", "Só existe recurso previsto em lei (taxatividade)"]],
      [0.3, 0.7])
conceito("Recurso é o meio <b>voluntário</b>, previsto em lei, de impugnar uma decisão <b>dentro do mesmo processo</b> e antes do trânsito "
         "em julgado. Revisão criminal e habeas corpus são <b>ações autônomas</b>, não recursos.")

# ---------------------------------------------------------------------
H1("Os princípios", "c1-princ", kicker="Capítulo I · Duplo grau, taxatividade, unirrecorribilidade, fungibilidade")
H2("Duplo grau de jurisdição", "c1-princ-a", "media")
B("É o direito de ver a decisão reexaminada por outro órgão. Não está escrito expressamente na Constituição, mas decorre da ampla defesa e "
  "está na <b>Convenção Americana de Direitos Humanos</b> (art. 8.2, \"h\"): direito de recorrer da sentença para juiz ou tribunal superior.")
B("O conhecimento da apelação do réu <b>não depende de ele se recolher à prisão</b> (Súmula 347 do STJ). A antiga exigência do art. 594 do "
  "CPP foi revogada (Lei 11.719/2008), e a fuga do réu também deixou de causar deserção (art. 595, revogado em 2011).")
callout("low", ["Nas ações penais <b>originárias</b> (autoridade com foro no tribunal), não há duplo grau pleno: quem é julgado pelo STF não "
                "tem a quem apelar. O STF entende que isso é compatível com a Constituição."])
H2("Taxatividade e unirrecorribilidade", "c1-princ-b", "media")
B("<b>Taxatividade</b>: só cabe recurso previsto em lei. Não se inventa recurso.")
B("<b>Unirrecorribilidade</b> (singularidade): para cada decisão, em regra, cabe <b>um único</b> recurso. Exceções: a decisão que tem parte "
  "constitucional e parte infraconstitucional (RE e REsp ao mesmo tempo) e os embargos de declaração, que convivem com outros recursos.")
B("Quando a apelação cabe contra a sentença, não se usa o RESE, ainda que só se recorra de parte dela (art. 593, § 4º).")
callout("pal", [
    "- <b>Taxatividade</b>: a lista de recursos é <b>fechada</b>. O advogado não pode criar um \"recurso de reconsideração\" que a lei não prevê.",
    "- <b>Unirrecorribilidade</b>: para cada decisão, <b>um</b> recurso. Não se apela e se interpõe RESE contra a mesma decisão ao mesmo tempo."])
H2("Fungibilidade", "c1-princ-c", "altissima")
P("A parte não será prejudicada pela interposição de um recurso por outro, <b>salvo a hipótese de má-fé</b> (art. 579). Se o juiz "
  "perceber o erro, manda processar o recurso pelo rito do correto (parágrafo único).")
B("Requisitos práticos: <b>ausência de má-fé</b>, <b>ausência de erro grosseiro</b> (dúvida razoável sobre o recurso cabível) e "
  "<b>tempestividade</b> pelo prazo do recurso correto.")
callout("pal", [
    "<b>Fungível</b> quer dizer <b>trocável</b>. Se o advogado bateu na \"porta errada\" por uma dúvida honesta, o tribunal aproveita o recurso "
    "como se fosse o certo.",
    "- <b>Erro grosseiro</b> é o erro sem desculpa: a lei é clara e não há dúvida entre os tribunais.",
    "- <b>No prazo do correto</b>: se o recurso certo tinha 5 dias, o errado também precisa ter sido interposto em até 5 dias."])
callout("stf", [
    "<b>STJ, Tema 1.219 (2024): apelação no lugar do RESE, e vice-versa.</b> Discutia-se se a troca entre apelação e RESE poderia ser "
    "aproveitada.",
    "A 3ª Seção fixou que é adequada a <b>fungibilidade</b> quando, embora cabível o RESE, a parte interpõe apelação, ou o contrário, "
    "desde que observados a <b>tempestividade</b> e os demais pressupostos do recurso cabível (art. 579)."], title="O STJ JÁ DECIDIU")
callout("fgv", ["Atenção ao erro grosseiro: o STJ já decidiu que apelar, em vez de interpor RESE, contra a decisão que <b>desclassifica</b> o crime "
                "e manda o processo ao Juizado é erro grosseiro, sem fungibilidade. E o prazo de 5 dias da apelação e do RESE é o mesmo, "
                "o que facilita o aproveitamento."])
H2("Voluntariedade e recurso de ofício", "c1-princ-d", "alta")
P("Os recursos são voluntários, mas o juiz deve recorrer <b>de ofício</b> (reexame necessário) em algumas decisões (art. 574 e leis especiais).")
callout("pal", [
    "<b>Voluntário</b> quer dizer que só existe recurso se alguém <b>quiser</b> recorrer. Se ninguém recorre no prazo, a decisão fica valendo.",
    "<b>Recurso de ofício</b> é a exceção: a própria <b>lei obriga</b> o juiz a <b>enviar a decisão ao tribunal</b> para ser conferida, mesmo que "
    "nenhuma das partes tenha pedido. O juiz não escreve argumentos contra a própria decisão: ele só declara que ela está sujeita ao "
    "reexame, e o processo sobe.",
    "<b>Por que existe?</b> São decisões que <b>favorecem</b> o réu ou o interessado em temas sensíveis, como soltar uma pessoa. A lei quer um "
    "<b>segundo olhar</b> antes de a decisão se tornar definitiva. Por isso também se fala em <b>reexame necessário</b> ou <b>recurso necessário</b>."])
callout("caso", ["<b>Caso fictício.</b> A advogada de Ana impetra habeas corpus ao juiz, porque o delegado a mantém presa sem flagrante e "
                 "sem ordem judicial. O juiz <b>concede</b> o HC e manda soltá-la. O MP não recorre. Mesmo assim, o juiz <b>envia a decisão ao "
                 "Tribunal de Justiça</b>, porque o art. 574, I, manda: é o <b>recurso de ofício</b>. Ana continua solta enquanto o tribunal "
                 "confere. Se o tribunal confirmar, a decisão se torna definitiva."])
P("Os casos de recurso de ofício são poucos e estão na lei:")
N(["Da sentença que <b>concede habeas corpus</b> (art. 574, I).",
   "Da decisão que <b>concede a reabilitação</b> criminal (art. 746).",
   "Da sentença que <b>absolve</b> ou arquiva inquérito nos crimes contra a <b>economia popular</b> e a saúde pública (Lei 1.521/1951, art. 7º).",
   "Da decisão que concede <b>mandado de segurança</b> (Lei 12.016/2009, art. 14, § 1º)."])
B("<b>E se o juiz esquecer de enviar?</b> A decisão <b>não transita em julgado</b>: o recurso de ofício considera-se interposto pela própria "
  "lei (Súmula 423 do STF). Ela só fica definitiva depois que o tribunal a reexaminar.")
callout("fgv", ["Recurso de ofício <b>não</b> tem prazo nem razões, e não depende de nenhuma parte: quem \"recorre\" é a lei. E ele <b>não "
                "impede</b> o recurso voluntário: concedido o HC, o MP também pode interpor <b>RESE</b> (art. 581, X)."])
callout("cor", [
    "<b>A absolvição sumária no júri ainda tem recurso de ofício?</b> Absolvição sumária é quando o juiz absolve o réu do júri "
    "<b>antes</b> do plenário, sem mandar o caso aos jurados, porque a inocência ficou clara. O art. 574, II, previa recurso de ofício da absolvição sumária do "
    "antigo art. 411. A Lei 11.689/2008 reescreveu o júri e o novo art. 415 não fala em recurso de ofício.",
    "- <b>Corrente majoritária (e STJ)</b>: o recurso de ofício da absolvição sumária <b>deixou de existir</b>; cabe apelação voluntária (art. 416).",
    "- <b>Corrente minoritária</b>: o art. 574, II, continua em vigor e se aplica ao art. 415.",
    "Na prova, prefira a majoritária."])
B("O <b>Ministério Público não pode desistir</b> do recurso que haja interposto (art. 576). A defesa pode.")
conceito("Só cabe recurso <b>previsto em lei</b>, um por decisão. Pela <b>fungibilidade</b>, o recurso errado é aproveitado se não houver má-fé "
         "nem erro grosseiro e se respeitar o prazo do certo. O MP não desiste do recurso; o juiz recorre de ofício da sentença que concede HC.")

# ---------------------------------------------------------------------
H1("Non reformatio in pejus", "c1-ref", kicker="Capítulo I · CPP, art. 617")
H2("A proibição da reforma para pior", "c1-ref-a", "altissima")
P("No julgamento de recurso <b>exclusivo da defesa</b>, o tribunal <b>não pode agravar</b> a situação do réu (art. 617). Se só a defesa "
  "recorreu, o pior que pode acontecer é a decisão ficar como está.")
callout("pal", ["<b>Reformatio in pejus</b> é latim para <b>reforma para pior</b>. <b>Non reformatio in pejus</b>: é proibido reformar para pior. "
                "O oposto, <b>reformatio in mellius</b>, é a reforma para melhor."])
callout("ana", [
    "Pense em quem reclama do <b>troco errado</b> no caixa.",
    "- <b>\"O cliente pede para conferir\"</b>: é o recurso da defesa.",
    "- <b>\"O caixa não pode, ao conferir, cobrar mais do que cobrou\"</b>: é a proibição da reforma para pior. Quem reclamou não pode "
    "sair pior do que entrou."])
callout("stf", [
    "<b>RHC 194.952 (2021): a multa também não sobe.</b> Em recurso só da defesa, o tribunal reduziu a pena de prisão, mas aumentou a "
    "pena de multa.",
    "A 2ª Turma do STF viu violação da non reformatio in pejus: em recurso exclusivo da defesa, o tribunal <b>não pode inovar a "
    "fundamentação da dosimetria contra o réu</b>, nem mesmo se a pena final não aumentar."])
H2("A reforma para pior indireta", "c1-ref-b", "altissima")
P("Se o tribunal <b>anula</b> a sentença a pedido <b>exclusivo da defesa</b>, a nova sentença <b>não pode</b> impor pena maior que a anulada. "
  "Senão, o réu seria punido por ter recorrido.")
callout("pal", ["- <b>Reforma para pior direta</b>: o próprio tribunal, ao julgar o recurso da defesa, aumenta a pena.",
                "- <b>Reforma para pior indireta</b>: o tribunal <b>anula</b> a sentença, o processo volta, e a piora viria na <b>nova</b> "
                "sentença. As duas são proibidas quando só a defesa recorreu."])
callout("caso", ["<b>Caso fictício.</b> Bruno é condenado a 6 anos. Só a defesa apela e consegue anular a sentença por cerceamento de defesa. "
                 "No novo julgamento, o juiz não pode passar de <b>6 anos</b>, mesmo que entenda que a pena correta seria 8."])
B("<b>Incompetência absoluta</b> (o processo correu no juízo errado, por exemplo na Justiça Estadual quando era caso da Federal): o STJ "
  "aplica a vedação da reforma indireta mesmo quando a anulação decorre de incompetência absoluta; o tema tem divergência no STF.")
H2("A reforma para pior indireta no júri", "c1-ref-d", "alta")
P("No júri, duas garantias se encontram: a <b>soberania dos veredictos</b> (os jurados decidem os fatos, e ninguém troca a resposta "
  "deles) e a <b>proibição da reforma para pior</b> (quem recorreu sozinho não pode sair pior). A solução depende de uma pergunta: o novo "
  "júri reconheceu os <b>mesmos fatos</b> que o primeiro?")
callout("pal", [
    "<b>Quem faz o quê no júri.</b> Os <b>jurados</b> são sete pessoas comuns que respondem, com sim ou não, às perguntas sobre os "
    "<b>fatos</b>: houve o crime? Foi o réu? Havia qualificadora? O <b>juiz-presidente</b> é o juiz de carreira que conduz a sessão: ele "
    "não decide os fatos, mas pega as respostas dos jurados e <b>calcula a pena</b>.",
    "<b>Qualificadora</b> é uma circunstância que torna o crime mais grave e <b>muda a faixa de pena</b>. No homicídio, o motivo fútil é "
    "uma delas: o homicídio simples tem pena de 6 a 20 anos; o qualificado, de 12 a 30.",
    "Por isso o limite recai sobre o <b>juiz-presidente</b>, que faz a conta, e não sobre os <b>jurados</b>, que continuam livres para "
    "responder o que entenderem."])
table([["O que acontece no novo júri", "Consequência para a pena"],
       ["Os jurados reconhecem <b>os mesmos fatos</b> do primeiro júri", "O juiz-presidente fica <b>limitado</b> à pena do primeiro júri: "
        "pode dar igual ou menos, <b>nunca mais</b>"],
       ["Os jurados reconhecem um fato <b>novo</b> contra o réu, como uma qualificadora que o primeiro júri afastou", "Há <b>divergência</b>; "
        "veja as correntes logo abaixo"]],
      [0.5, 0.5])
callout("caso", ["<b>Caso fictício (mesmos fatos).</b> Marcos é julgado pelo júri por homicídio simples e condenado a <b>6 anos</b>. Só a "
                 "defesa apela, e o tribunal anula o júri por uma nulidade ocorrida no plenário. No novo júri, os jurados reconhecem "
                 "<b>exatamente os mesmos fatos</b>: homicídio simples, sem qualificadora. Ainda que o novo juiz-presidente ache que a pena "
                 "justa seria de 9 anos, ele fica preso ao teto de <b>6 anos</b>. Se pudesse dar 9, Marcos estaria sendo castigado por ter "
                 "recorrido."])
callout("cor", [
    "<b>E se o novo júri reconhecer uma qualificadora?</b> Imagine que, no segundo júri, os jurados digam que Marcos matou por "
    "<b>motivo fútil</b>, qualificadora que o primeiro júri tinha afastado. A pena mínima passa a 12 anos, acima dos 6 da primeira condenação.",
    "- <b>Corrente tradicional (doutrina majoritária e julgados do STJ)</b>: a pena <b>pode</b> passar de 6 anos. Os jurados são soberanos; "
    "reconhecido um fato novo, a pena maior é consequência do veredicto. O limite vale quando os fatos são os mesmos.",
    "- <b>STF, HC 89.544 (2ª Turma, 2009)</b>: a pena <b>não pode</b> passar da anterior. A soberania dos veredictos não enfraquece a "
    "proibição da reforma para pior indireta, nem quando o novo júri reconhece a qualificadora.",
    "Na prova, o ponto seguro é o primeiro: <b>mesmos fatos → teto da pena anterior</b>. Se a questão trouxer qualificadora nova, veja "
    "qual das duas posições o enunciado adota."])
callout("mem", ["Jurados <b>livres</b> para decidir os fatos. Juiz-presidente <b>preso</b> ao teto da pena anterior quando os fatos são os mesmos."])
H2("O benefício ao réu no recurso da acusação", "c1-ref-c", "alta")
B("A <b>reformatio in mellius</b> é admitida: no recurso <b>só da acusação</b>, o tribunal pode <b>melhorar</b> a situação do réu, até absolvê-lo, "
  "inclusive concedendo habeas corpus de ofício.")
B("No recurso da acusação, o tribunal não pode reconhecer contra o réu nulidade que não foi alegada, ressalvados os casos de recurso de "
  "ofício (Súmula 160 do STF).")
callout("caso", ["<b>Caso fictício.</b> Rui é absolvido, e o MP apela dizendo apenas que as provas bastavam para condenar. Ao ler o processo, "
                 "o tribunal percebe que o juiz negou, sem motivo, uma perícia pedida pela acusação. Anular a sentença por isso prejudicaria "
                 "Rui, e o MP não alegou essa nulidade: o tribunal <b>não pode</b> reconhecê-la sozinho (Súmula 160)."])
conceito("Em recurso <b>só da defesa</b>, o réu não pode sair pior, nem direta nem <b>indiretamente</b> (no novo julgamento após anulação). "
         "No novo júri com os mesmos fatos, o juiz-presidente fica preso à pena anterior. "
         "No recurso da acusação, o tribunal pode beneficiar o réu, mas não reconhecer nulidade contra ele que não foi alegada.")

# ---------------------------------------------------------------------
H1("Os pressupostos recursais", "c1-press", kicker="Capítulo I · Conhecimento × provimento")
H2("Conhecer e prover", "c1-press-a", "alta")
table([["Juízo", "Pergunta", "Resultado"],
       ["<b>Admissibilidade</b>", "O recurso preenche os requisitos para ser analisado?", "<b>Conhecido</b> ou <b>não conhecido</b>"],
       ["<b>Mérito</b>", "O recorrente tem razão?", "<b>Provido</b> ou <b>não provido</b> (desprovido)"]],
      [0.25, 0.45, 0.3])
B("O juízo de admissibilidade é feito, em regra, duas vezes: pelo juízo de origem (<b>a quo</b>) e pelo tribunal (<b>ad quem</b>), que não "
  "fica vinculado ao primeiro.")
callout("pal", [
    "Pense na troca de um produto na loja. Primeiro o atendente confere se você tem a <b>nota fiscal</b> e se está <b>dentro do prazo</b> "
    "de troca: isso é <b>conhecer</b> o recurso. Só depois ele examina se o produto tem mesmo <b>defeito</b>: isso é <b>prover</b>.",
    "- Recurso <b>não conhecido</b>: nem chegou a ser analisado (fora do prazo, recurso errado, quem recorreu não podia).",
    "- Recurso conhecido e <b>não provido</b>: foi analisado, mas quem recorreu não tinha razão."])
H2("Os pressupostos em espécie", "c1-press-b", "alta")
table([["Tipo", "Pressuposto", "O que exige"],
       ["Objetivo", "<b>Cabimento e adequação</b>", "Que a lei preveja recurso e que seja o recurso certo"],
       ["Objetivo", "<b>Tempestividade</b>", "Interposição dentro do prazo legal"],
       ["Objetivo", "<b>Regularidade formal</b>", "Petição ou termo nos autos (art. 578), com as razões no prazo"],
       ["Objetivo", "<b>Inexistência de fato impeditivo ou extintivo</b>", "Sem desistência, renúncia ou deserção"],
       ["Subjetivo", "<b>Legitimidade</b>", "MP, querelante, réu, procurador ou defensor (art. 577); assistente, de forma supletiva"],
       ["Subjetivo", "<b>Interesse</b>", "Sucumbência: só recorre quem foi prejudicado pela decisão (art. 577, par. único)"]],
      [0.15, 0.37, 0.48])
callout("pal", ["<b>Tempestivo</b> = no prazo. <b>Regularidade formal</b> = feito do jeito que a lei manda. <b>Fato impeditivo ou extintivo</b> = "
                "algo que derruba o recurso, como a parte desistir dele. <b>Legitimidade</b> = quem pode recorrer. <b>Interesse</b> = ter "
                "<b>perdido</b> alguma coisa na decisão: quem ganhou tudo não tem por que recorrer."])
H2("Legitimidade e interesse: o que cai", "c1-press-c", "altissima")
B("O <b>réu pode recorrer pessoalmente</b>, por termo nos autos, sem advogado; o defensor depois apresenta as razões.")
B("Havendo divergência entre o réu e o defensor, prevalece a vontade de <b>recorrer</b>: a renúncia do réu ao recurso, sem assistência do "
  "defensor, não impede o conhecimento da apelação interposta pelo defensor (Súmula 705 do STF).")
callout("caso", ["<b>Caso fictício.</b> Caio é condenado e, no cartório, sem falar com o advogado, assina que não quer recorrer. O advogado "
                 "discorda e apela dentro do prazo. A apelação é <b>conhecida</b>: na dúvida entre o réu e o defensor, vale a vontade de "
                 "recorrer, que protege melhor a defesa (Súmula 705)."])
B("O <b>réu absolvido</b> pode ter interesse em recorrer para mudar o <b>fundamento</b> da absolvição: de falta de provas (art. 386, VII) para "
  "inexistência do fato (art. 386, I), que impede a ação civil de indenização.")
B("O <b>MP pode recorrer em favor do réu</b>, como fiscal da ordem jurídica.")
B("O <b>assistente de acusação</b> pode recorrer da impronúncia, da extinção da punibilidade e da sentença absolutória, quando o MP não "
  "recorre (arts. 584, § 1º, e 598). O STF admite também o recurso do assistente para <b>aumentar a pena</b>.")
H2("Desistência e deserção", "c1-press-d", "media")
B("O MP <b>não pode desistir</b> do recurso (art. 576). A defesa pode, mas a desistência do réu e a do defensor seguem a lógica da Súmula 705.")
B("<b>Preparo</b> é o pagamento das custas do recurso; <b>deserção</b> é o recurso considerado abandonado. <b>Deserção</b>: hoje só ocorre por <b>falta de preparo</b> nas ações de iniciativa <b>privada</b> (art. 806, § 2º). A fuga do réu não gera "
  "mais deserção, e na ação pública não há preparo para o réu.")
conceito("O recurso é <b>conhecido</b> se cabível, tempestivo, regular e sem fato impeditivo, interposto por quem tem <b>legitimidade</b> e "
         "<b>interesse</b>; depois, <b>provido</b> se houver razão. O réu recorre sozinho e prevalece a vontade de recorrer (Súmula 705).")

# ---------------------------------------------------------------------
H1("Prazos e intimações", "c1-prazo", kicker="Capítulo I · CPP, art. 798; Súmulas 310 e 710 do STF")
H2("Como se contam os prazos", "c1-prazo-a", "altissima")
B("Os prazos processuais penais são <b>contínuos e peremptórios</b>: correm em dias <b>corridos</b>, incluindo sábados, domingos e feriados "
  "(art. 798). O CPC, com dias úteis, <b>não se aplica</b>.")
B("Exclui-se o dia do começo e inclui-se o do vencimento (art. 798, § 1º). Se o prazo terminar em domingo ou feriado, prorroga-se até o "
  "primeiro dia útil (§ 3º).")
B("Os prazos contam da <b>data da intimação</b>, e não da juntada aos autos do mandado ou da carta (Súmula 710 do STF).")
B("Intimação na <b>sexta-feira</b>: o prazo começa na segunda-feira, ou no primeiro dia útil seguinte (Súmula 310 do STF).")
callout("pal", [
    "<b>Contínuos e peremptórios</b>: o prazo corre <b>sem parar</b>, inclusive no fim de semana, e <b>não se estica</b> por vontade das partes.",
    "<b>Contando na prática.</b> Intimação numa <b>terça-feira</b>, prazo de 5 dias. O dia da intimação não conta: quarta (1), quinta (2), "
    "sexta (3), sábado (4), domingo (5). Como o último dia caiu no domingo, o prazo vai até <b>segunda-feira</b>."])
callout("upd", ["<b>Recesso de fim de ano.</b> A Lei 14.365/2022 incluiu o art. 798-A no CPP: os prazos processuais penais ficam "
                "<b>suspensos de 20 de dezembro a 20 de janeiro</b>, salvo, entre outros, nos processos com <b>réu preso</b>, nos "
                "procedimentos com medidas protetivas da Lei Maria da Penha e nas medidas consideradas urgentes."])
H2("Intimações", "c1-prazo-b", "alta")
B("O réu <b>e</b> o defensor devem ser intimados da sentença condenatória; o prazo corre da <b>última</b> intimação.")
B("O <b>defensor público</b> e o <b>defensor dativo</b> são intimados <b>pessoalmente</b> (art. 370, § 4º; LC 80/1994). A Defensoria Pública tem "
  "<b>prazo em dobro</b>. O MP, no processo penal, não tem prazo em dobro.")
B("O advogado constituído é intimado pela imprensa oficial (art. 370, § 1º).")
callout("caso", ["<b>Caso fictício.</b> O defensor público é intimado pessoalmente, numa sexta-feira, da sentença que condenou Carla. O prazo "
                 "começa na segunda e, por ser Defensoria, é de <b>10 dias</b> para apelar, em dobro dos 5 dias normais."])
conceito("No processo penal, os prazos correm em dias <b>corridos</b>, a partir da <b>intimação</b> (não da juntada); intimado na sexta, conta-se "
         "da segunda. Defensoria tem prazo em dobro e intimação pessoal; o MP, não.")

# ---------------------------------------------------------------------
H1("Os efeitos dos recursos", "c1-efe", kicker="Capítulo I · Devolutivo, suspensivo, regressivo, extensivo")
H2("Os efeitos que caem", "c1-efe-a", "altissima")
table([["Efeito", "O que significa", "Exemplo"],
       ["<b>Devolutivo</b>", "Transfere ao tribunal o conhecimento da matéria impugnada (\"tantum devolutum quantum appellatum\")", "Todo recurso"],
       ["<b>Suspensivo</b>", "Impede que a decisão produza efeitos enquanto o recurso não é julgado", "Apelação contra a condenação"],
       ["<b>Regressivo</b> (iterativo)", "Permite ao próprio juiz que decidiu <b>se retratar</b>", "RESE (art. 589) e agravo em execução"],
       ["<b>Extensivo</b>", "A decisão do recurso de um réu <b>aproveita os corréus</b>, se não for de caráter pessoal (art. 580)", "Atipicidade do fato reconhecida para um, vale para todos"],
       ["<b>Translativo</b>", "O tribunal conhece de matérias de ordem pública, mesmo sem alegação", "Nulidade absoluta a favor do réu"],
       ["<b>Obstativo</b>", "Impede a preclusão e o trânsito em julgado", "Todo recurso tempestivo"]],
      [0.2, 0.5, 0.3])
callout("pal", [
    "Os efeitos numa só história. Davi é condenado e apela.",
    "- <b>Devolutivo</b>: o caso \"volta a ser julgado\", agora pelo tribunal, no que Davi contestou.",
    "- <b>Suspensivo</b>: enquanto a apelação não é julgada, Davi não começa a cumprir a pena.",
    "- <b>Obstativo</b>: enquanto o recurso está pendente, a condenação não fica definitiva.",
    "- <b>Regressivo</b>: não existe na apelação. No RESE, o próprio juiz pode <b>voltar atrás</b> antes de o recurso subir.",
    "- <b>Extensivo</b>: se Davi ganha por um motivo ligado ao <b>fato</b>, o comparsa que não recorreu ganha junto.",
    "- <b>Translativo</b>: o tribunal pode reconhecer sozinho uma nulidade grave a favor de Davi, mesmo que ele não a tenha alegado."])
H2("O efeito extensivo", "c1-efe-b", "altissima")
P("No concurso de agentes, a decisão do recurso interposto por um dos réus, se fundada em motivos que <b>não sejam de caráter exclusivamente "
  "pessoal</b>, aproveitará aos outros (art. 580).")
callout("caso", ["<b>Caso fictício.</b> Davi e Elias são condenados por furto. Só Davi apela, e o tribunal reconhece que o fato é <b>atípico</b> "
                 "(princípio da insignificância). Elias, que não recorreu, também é beneficiado. Mas se o tribunal reconhecesse a "
                 "<b>menoridade relativa</b> de Davi (atenuante pessoal), Elias não seria beneficiado."])
callout("mem", ["Efeito extensivo: o que é do <b>fato</b> (atipicidade, inexistência do crime, prescrição pela pena em abstrato) se estende; "
                "o que é da <b>pessoa</b> (idade, reincidência, confissão) não se estende."])
conceito("Todo recurso devolve a matéria impugnada ao tribunal; o RESE e o agravo permitem a <b>retratação</b> do juiz; e a decisão favorável "
         "a um réu, fundada no <b>fato</b> e não na pessoa, se <b>estende</b> aos corréus (art. 580).")

flashcards("fc1", [
    ("Revisão criminal e habeas corpus são recursos?",
     "<b>Não</b>. São <b>ações autônomas de impugnação</b>."),
    ("O que diz o princípio da fungibilidade?",
     "O recurso errado é aproveitado, <b>salvo má-fé</b> (art. 579), sem erro grosseiro e no prazo do correto."),
    ("O que é recurso de ofício? Dê um exemplo.",
     "O envio <b>obrigatório</b> da decisão ao tribunal, por força da lei, sem pedido das partes. Ex.: o juiz <b>concede HC</b> (art. 574, I)."),
    ("O juiz esqueceu o recurso de ofício. A decisão transita em julgado?",
     "<b>Não</b>. Considera-se interposto pela lei (Súmula 423 do STF)."),
    ("O MP pode desistir do recurso que interpôs?",
     "<b>Não</b> (art. 576)."),
    ("Em recurso só da defesa, o tribunal pode aumentar a multa e reduzir a prisão?",
     "<b>Não</b>. É reformatio in pejus (STF, RHC 194.952)."),
    ("O que é a reformatio in pejus indireta?",
     "Anulada a sentença a pedido <b>só da defesa</b>, a nova não pode impor pena maior que a anulada."),
    ("Só a defesa recorreu e o júri foi anulado. O novo júri reconhece os mesmos fatos. A pena pode subir?",
     "<b>Não</b>. O juiz-presidente fica limitado à pena do primeiro júri."),
    ("Se o réu renuncia ao recurso e o defensor apela, a apelação é conhecida?",
     "<b>Sim</b> (Súmula 705 do STF)."),
    ("O prazo recursal conta da intimação ou da juntada do mandado?",
     "Da <b>intimação</b> (Súmula 710 do STF)."),
    ("Os prazos penais correm em dias úteis?",
     "<b>Não</b>. São dias <b>corridos</b> (art. 798)."),
    ("Quando a decisão do recurso de um réu aproveita ao corréu?",
     "Quando <b>não</b> se funda em motivo de caráter <b>exclusivamente pessoal</b> (art. 580)."),
])
