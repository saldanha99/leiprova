# -*- coding: utf-8 -*-
# CAPÍTULO II — APELAÇÃO
opener("II", "Capítulo II", "Apelação",
       ["A apelação é o recurso contra a <b>sentença</b>: a decisão em que o juiz julga o mérito, condenando ou absolvendo. É o "
        "recurso mais amplo, que leva ao tribunal toda a matéria impugnada, de fato e de direito.",
        "Na prova, a FGV pergunta quando cabe apelação e quando cabe RESE, os prazos de 5 e 8 dias, as quatro hipóteses do júri "
        "e quem pode apelar quando o Ministério Público fica parado."],
       [("Cabimento", "c2-cab"), ("Apelação no júri", "c2-juri"), ("Prazos e procedimento", "c2-prazo"),
        ("Quem pode apelar", "c2-legit"), ("Efeitos e julgamento", "c2-efe"), ("Flashcards do capítulo", "fc2")],
       "scales", "Cap. II · Apelação", "cap2")

# ---------------------------------------------------------------------
H1("Cabimento", "c2-cab", kicker="Capítulo II · CPP, art. 593")
H2("As três hipóteses do art. 593", "c2-cab-a", "altissima")
table([["Inciso", "Cabe apelação contra", "Exemplo"],
       ["<b>I</b>", "Sentenças <b>definitivas de condenação ou absolvição</b> proferidas por juiz singular", "Condenação por roubo; absolvição por falta de provas"],
       ["<b>II</b>", "Decisões <b>definitivas, ou com força de definitivas</b>, do juiz singular, nos casos em que <b>não cabe RESE</b>", "Decisão que julga o pedido de restituição de coisa apreendida ou de levantamento do sequestro"],
       ["<b>III</b>", "Decisões do <b>Tribunal do Júri</b>, nas hipóteses das alíneas \"a\" a \"d\"", "Condenação pelo júri com pena errada"]],
      [0.12, 0.5, 0.38])
callout("pal", [
    "- <b>Juiz singular</b>: um juiz só, decidindo sozinho (e não o júri nem um tribunal).",
    "- <b>Sentença definitiva</b>: a que <b>resolve o caso</b>, condenando ou absolvendo.",
    "- <b>Decisão com força de definitiva</b>: não diz se o réu é culpado, mas <b>encerra de vez</b> uma questão. Exemplo: o juiz nega "
    "devolver ao dono o carro apreendido. Não está na lista do RESE, então o recurso é a apelação."])
callout("ana", [
    "Pense na apelação como a <b>porta principal</b> do tribunal e no RESE como uma <b>porta lateral com lista de convidados</b>.",
    "- <b>\"A lista na porta lateral\"</b> é o <b>art. 581</b>: só entra por ali quem está nominalmente listado.",
    "- <b>\"Quem não está na lista e tem decisão definitiva\"</b> entra pela porta principal: é a apelação <b>residual</b> do inciso II.",
    "- <b>\"Quem teve o mérito julgado\"</b> (condenado ou absolvido) sempre usa a porta principal: inciso I."])
H2("Apelação × RESE: as trocas que a FGV adora", "c2-cab-b", "altissima")
B("Se cabe apelação contra a sentença, <b>não se usa o RESE</b>, ainda que se recorra só de parte da decisão (art. 593, § 4º). Exemplo: o réu "
  "condenado quer discutir só o <b>sursis</b> negado na sentença. O recurso é a <b>apelação</b>, e não o RESE do art. 581, XI.")
table([["Decisão", "Recurso", "Por quê"],
       ["Rejeição da denúncia (rito comum)", "<b>RESE</b>", "Art. 581, I"],
       ["Rejeição da denúncia no <b>Juizado</b> (JECrim)", "<b>Apelação</b>", "Lei 9.099/1995, art. 82"],
       ["<b>Pronúncia</b>", "<b>RESE</b>", "Art. 581, IV"],
       ["<b>Impronúncia</b> e <b>absolvição sumária</b> no júri", "<b>Apelação</b>", "Art. 416"],
       ["Absolvição sumária no rito comum (art. 397)", "<b>Apelação</b>", "Sentença definitiva (art. 593, I)"],
       ["Extinção da punibilidade (prescrição)", "<b>RESE</b>", "Art. 581, VIII"],
       ["Sentença que condena e nega o sursis", "<b>Apelação</b>", "Art. 593, § 4º"]],
      [0.5, 0.2, 0.3])
callout("fgv", ["<b>O tema que mais caiu:</b> a rejeição da denúncia ou da queixa no <b>Juizado</b> apareceu em <b>3 das 10 últimas provas</b> "
                "(40º, 44º e 46º). A resposta foi sempre a <b>apelação</b>, em <b>10 dias</b>, com as razões (Lei 9.099, art. 82). As alternativas "
                "erradas: RESE, recurso inominado e carta testemunhável."])
callout("mem", ["No júri: <b>pronúncia</b> → <b>RESE</b>. Tudo que <b>encerra</b> o caso na 1ª fase (<b>impronúncia</b> e <b>absolvição sumária</b>) → "
                "<b>apelação</b>. Macete: \"pronúncia é a única que segue para o plenário, e é a única de RESE\"."])
ill("Qual recurso? Comece pela pergunta certa", 128, steps([
    ("Decisão", "o juiz decidiu algo"),
    ("Está no 581?", "se sim: RESE"),
    ("Julgou o mérito?", "se sim: apelação"),
    ("Definitiva?", "fora do 581: apelação"),
    ("Execução?", "agravo (LEP)")]),
    caption="A ordem de checagem evita o erro mais comum: tratar toda decisão como apelação.")
callout("caso", ["<b>Caso fictício.</b> O juiz absolve sumariamente Fábio, no rito comum, por atipicidade do fato (art. 397, III). O MP quer recorrer. "
                 "O recurso é a <b>apelação</b> (art. 593, I), em 5 dias. Se o mesmo juiz tivesse declarado extinta a punibilidade pela "
                 "prescrição (art. 397, IV), o recurso seria o <b>RESE</b> (art. 581, VIII)."])
conceito("A apelação cabe contra a <b>sentença</b> que condena ou absolve, contra decisões definitivas <b>fora do rol do RESE</b> e contra "
         "decisões do júri. Se cabe apelação, não se usa o RESE, nem para parte da sentença (art. 593, § 4º).")

# ---------------------------------------------------------------------
H1("Apelação no júri", "c2-juri", kicker="Capítulo II · CPP, art. 593, III; soberania dos veredictos")
H2("As quatro alíneas", "c2-juri-a", "altissima")
P("Como os jurados são <b>soberanos</b> (CF, art. 5º, XXXVIII, \"c\"), a apelação contra o júri é <b>vinculada</b>: só cabe nas quatro "
  "hipóteses do art. 593, III, e o tribunal fica preso aos fundamentos da interposição (Súmula 713 do STF).")
table([["Alínea", "Hipótese", "O que o tribunal faz"],
       ["<b>a</b>", "Nulidade <b>posterior à pronúncia</b>", "Anula e manda fazer novo júri"],
       ["<b>b</b>", "Sentença do <b>juiz-presidente</b> contrária à lei expressa ou à decisão dos jurados", "<b>Corrige</b> a sentença ele mesmo (§ 1º)"],
       ["<b>c</b>", "<b>Erro ou injustiça</b> na aplicação da pena ou da medida de segurança", "<b>Retifica</b> a pena ele mesmo (§ 2º)"],
       ["<b>d</b>", "Decisão dos jurados <b>manifestamente contrária à prova dos autos</b>", "Manda a <b>novo júri</b>; não pode julgar no lugar dos jurados (§ 3º)"]],
      [0.1, 0.45, 0.45])
callout("pal", [
    "<b>Soberania dos veredictos</b>: o que os jurados decidiram sobre os fatos (o <b>veredicto</b>) não pode ser trocado pelo tribunal. O "
    "tribunal pode, no máximo, mandar fazer <b>outro júri</b>.",
    "<b>Apelação vinculada</b>: só cabe nas quatro situações da lei, e o tribunal só examina os motivos que o recorrente indicou ao recorrer.",
    "As quatro alíneas, uma por exemplo:",
    "- <b>a)</b> O réu ficou sem defensor durante parte do plenário: houve <b>nulidade</b>, e o tribunal manda fazer <b>novo júri</b>.",
    "- <b>b)</b> Os jurados absolveram, mas o juiz-presidente escreveu uma sentença condenando: o tribunal <b>corrige</b> a sentença.",
    "- <b>c)</b> O juiz-presidente errou a conta da pena: o tribunal <b>refaz a conta</b>.",
    "- <b>d)</b> Os jurados condenaram sem <b>nenhuma</b> prova que apoiasse a condenação: o tribunal manda a <b>novo júri</b>."])
B("Pela alínea \"d\", só se admite <b>uma</b> apelação: não cabe segunda apelação <b>pelo mesmo motivo</b> (art. 593, § 3º), seja qual for a "
  "parte que recorreu na primeira vez.")
B("Nas alíneas \"b\" e \"c\", o problema é do <b>juiz</b>, não dos jurados; por isso o tribunal corrige diretamente. Nas alíneas \"a\" e \"d\", "
  "o tribunal não pode substituir o veredicto: manda a novo julgamento.")
callout("fgv", ["Pegadinha clássica: \"o tribunal, ao dar provimento à apelação por decisão manifestamente contrária à prova, absolve o réu\". "
                "<b>Errado</b>: ele só pode mandar o réu a <b>novo júri</b>. E \"decisão manifestamente contrária\" é a que não encontra "
                "<b>nenhum</b> apoio nas provas; se os jurados escolheram uma das versões possíveis, a decisão é mantida."])
H2("O quesito genérico e a clemência", "c2-juri-b", "alta")
callout("pal", ["<b>Quesitos</b> são as perguntas que os jurados respondem com sim ou não. O <b>quesito genérico</b> é a pergunta \"O jurado absolve "
                "o acusado?\", feita mesmo depois de reconhecidos o crime e a autoria. <b>Clemência</b> é o perdão por compaixão: o jurado "
                "reconhece o crime, mas absolve porque acha justo perdoar."])
callout("stf", [
    "<b>STF, Tema 1.087 (2024): a acusação pode apelar da absolvição pelo quesito genérico?</b> Desde 2008, os jurados respondem se "
    "\"absolvem o acusado\" sem dizer por quê, e podem absolver até por clemência. A defesa sustentava que essa absolvição não "
    "poderia ser anulada.",
    "O STF decidiu que <b>cabe apelação</b> da acusação (art. 593, III, \"d\") contra a absolvição pelo quesito genérico considerada "
    "manifestamente contrária à prova. Mas o tribunal <b>não manda a novo júri</b> se a defesa apresentou, constando em ata, "
    "<b>tese de clemência</b> acolhida pelos jurados, desde que compatível com a Constituição, os precedentes vinculantes e os fatos dos autos."])
H2("Execução imediata da condenação pelo júri", "c2-juri-c", "alta")
callout("stf", [
    "<b>STF, Tema 1.068 (2024): o condenado pelo júri pode ser preso antes de julgada a apelação?</b> O art. 492, I, \"e\", do CPP, com "
    "a redação do Pacote Anticrime, autorizava a execução imediata só para penas de <b>15 anos ou mais</b>. <b>Execução imediata</b> é começar a "
    "cumprir a pena logo, sem esperar o fim dos recursos.",
    "O STF fixou que a <b>soberania dos veredictos</b> autoriza a <b>imediata execução</b> da condenação imposta pelos jurados, "
    "<b>independentemente do total da pena</b>. Na prática, a apelação contra a condenação do júri não impede o início do cumprimento "
    "da pena."])
callout("corr", ["Não generalize: fora do júri, continua valendo a regra das ADCs 43, 44 e 54 (2019): não há execução provisória da pena "
                 "antes do trânsito em julgado. A prisão antes disso só como <b>preventiva</b>, fundamentada."])
conceito("No júri, a apelação é <b>vinculada</b> às quatro alíneas do art. 593, III. Erro do juiz (pena, sentença) o tribunal corrige; "
         "decisão dos jurados contrária à prova só gera <b>novo júri</b>, uma única vez. A condenação do júri pode ser executada de imediato (Tema 1.068).")

# ---------------------------------------------------------------------
H1("Prazos e procedimento", "c2-prazo", kicker="Capítulo II · CPP, arts. 593, 598 e 600")
H2("Os prazos da apelação", "c2-prazo-a", "altissima")
table([["Ato", "Prazo", "Base"],
       ["Interposição", "<b>5 dias</b>", "Art. 593"],
       ["Razões e contrarrazões", "<b>8 dias</b>", "Art. 600"],
       ["Razões em <b>contravenção</b>", "<b>3 dias</b>", "Art. 600"],
       ["Razões do <b>assistente</b> de acusação (após o MP)", "<b>3 dias</b>", "Art. 600, § 1º"],
       ["Apelação do <b>ofendido não habilitado</b> como assistente", "<b>15 dias</b>, do fim do prazo do MP", "Art. 598, par. único; Súmula 448 do STF"],
       ["Apelação no <b>JECrim</b>", "<b>10 dias</b>, já com as razões", "Lei 9.099/1995, art. 82, § 1º"]],
      [0.5, 0.28, 0.22])
ill("A linha do tempo da apelação", 120, steps([
    ("Intimação", "da sentença"),
    ("5 dias", "interposição"),
    ("8 dias", "razões"),
    ("8 dias", "contrarrazões"),
    ("Tribunal", "julgamento")]),
    caption="No Juizado, a interposição e as razões vão juntas, em 10 dias.")
H2("Como se interpõe", "c2-prazo-b", "alta")
B("A apelação se interpõe por <b>petição</b> ou por <b>termo nos autos</b> (art. 578), e o réu pode fazê-lo pessoalmente. As razões vêm depois.")
B("O apelante pode declarar que prefere apresentar as razões <b>no tribunal</b> (art. 600, § 4º).")
B("A apelação sobe com ou sem razões (art. 601). Mas, se a <b>defesa</b> não apresenta razões, o réu deve ser intimado para constituir outro "
  "defensor, sob pena de nulidade, pois ninguém pode ficar sem defesa técnica.")
callout("caso", ["<b>Caso fictício.</b> Gustavo é condenado. Ele mesmo assina, no cartório, o termo de apelação, no 3º dia após a intimação. "
                 "Seu advogado é intimado para as razões e apresenta no prazo de <b>8 dias</b>. A apelação é tempestiva e regular."])
callout("fgv", ["Não confunda <b>5 + 8</b> (apelação) com <b>5 + 2</b> (RESE). No Juizado, é tudo em <b>10 dias</b>, numa única peça. E "
                "contravenção penal tem razões em <b>3 dias</b>."])
conceito("Apelação: <b>5 dias</b> para interpor e <b>8</b> para arrazoar (3 em contravenção); no Juizado, <b>10 dias</b> com razões. O ofendido "
         "não habilitado tem <b>15 dias</b>, contados do fim do prazo do MP.")

# ---------------------------------------------------------------------
H1("Quem pode apelar", "c2-legit", kicker="Capítulo II · CPP, arts. 577 e 598")
H2("As partes e o ofendido", "c2-legit-a", "alta")
B("<b>MP, querelante, réu e defensor</b> (art. 577).")
B("<b>Ofendido</b>, cônjuge, ascendente, descendente ou irmão, ainda que não habilitado como assistente, nos crimes de competência do júri "
  "ou do juiz singular, se o MP <b>não</b> apelar no prazo: é a apelação <b>supletiva</b> (subsidiária) do art. 598.")
B("Não existe <b>apelação adesiva</b> no processo penal: cada parte recorre no seu prazo.")
callout("pal", ["<b>Supletiva</b> (ou subsidiária) quer dizer <b>substituta</b>: a vítima entra no lugar do MP que ficou parado. <b>Assistente de "
                "acusação</b> é a vítima que, com advogado, pediu para atuar no processo ao lado do MP. <b>Não habilitado</b> é quem não fez "
                "esse pedido: por isso ganha mais tempo, 15 dias, para descobrir que o MP não apelou."])
callout("caso", ["<b>Caso fictício.</b> Henrique é absolvido da acusação de lesão corporal grave. O MP não apela. A vítima, que nunca se "
                 "habilitou como assistente, pode apelar em <b>15 dias</b>, contados do dia em que terminou o prazo do MP (Súmula 448 do STF). "
                 "Se ela já fosse assistente habilitada, o prazo seria de <b>5 dias</b>."])
H2("O interesse em recorrer", "c2-legit-b", "media")
B("O <b>réu absolvido</b> pode apelar para mudar o <b>fundamento</b> da absolvição, por exemplo de \"falta de provas\" para \"estar provada "
  "a inexistência do fato\", que impede a ação de indenização no cível (arts. 386, I, e 66).")
B("O <b>MP</b> pode apelar em favor do réu, por exemplo para pedir a absolvição que ele próprio requereu em alegações finais.")
conceito("Apelam o MP, o querelante, o réu e o defensor. Se o MP fica inerte, a <b>vítima</b> (ou o CADI) pode apelar de forma supletiva. O réu "
         "absolvido pode apelar para melhorar o <b>fundamento</b> da absolvição.")

# ---------------------------------------------------------------------
H1("Efeitos e julgamento", "c2-efe", kicker="Capítulo II · CPP, arts. 596, 597 e 617")
H2("Os efeitos da apelação", "c2-efe-a", "alta")
B("<b>Sentença absolutória</b>: a apelação <b>não impede</b> que o réu seja posto imediatamente em liberdade (art. 596).")
B("<b>Sentença condenatória</b>: a apelação tem efeito <b>suspensivo</b> (art. 597): a pena não é executada antes do trânsito em julgado. "
  "Mas o juiz pode manter ou decretar a prisão <b>preventiva</b>, fundamentadamente (art. 387, § 1º). A exceção é o júri (Tema 1.068).")
B("O efeito devolutivo é amplo na apelação comum (o tribunal revê fatos e direito do que foi impugnado), e restrito no júri (Súmula 713).")
H2("O julgamento no tribunal", "c2-efe-b", "media")
B("O tribunal pode dar ao fato definição jurídica diversa (<b>emendatio libelli</b>), respeitada a proibição da reforma para pior. Mas "
  "<b>não pode</b> aplicar a <b>mutatio libelli</b> (art. 384) em segunda instância (Súmula 453 do STF): fato novo exige nova instrução.")
callout("pal", [
    "- <b>Emendatio libelli</b> (emendar a acusação): os <b>fatos</b> narrados na denúncia continuam os mesmos; só se corrige o <b>nome do "
    "crime</b>. Exemplo: a denúncia narra que o réu enganou a vítima para receber dinheiro, mas chama isso de furto; o certo é estelionato. "
    "O tribunal pode corrigir, desde que, em recurso só da defesa, a pena não piore.",
    "- <b>Mutatio libelli</b> (mudar a acusação): durante o processo aparece um <b>fato novo</b>, que a denúncia não narrava. Exige que o "
    "MP adite a denúncia e que a defesa possa produzir provas, o que só se faz no 1º grau."])
B("Em caso de <b>empate</b> no julgamento colegiado, prevalece a decisão <b>mais favorável ao réu</b> (art. 615, § 1º, com a Lei 14.836/2024).")
callout("stf", [
    "<b>STJ: preliminar e mérito são votados separadamente.</b> Num julgamento de apelação, um desembargador vencido na preliminar de "
    "nulidade deixou de votar o mérito, e o placar do mérito ficou incompleto.",
    "O STJ entendeu que, vencido na preliminar, o julgador <b>deve votar o mérito</b>, para que o resultado reflita a posição de "
    "todo o colegiado."], title="O STJ JÁ DECIDIU")
callout("low", ["Súmula 708 do STF: é nulo o julgamento da apelação se, após a renúncia do único defensor, o réu não foi previamente intimado "
                "para constituir outro. É a mesma ideia de que ninguém pode ficar sem defesa técnica."])
conceito("Absolvido, o réu é solto mesmo com apelação do MP. Condenado, a apelação suspende a execução da pena, salvo no júri; a prisão antes "
         "do trânsito só como preventiva. O tribunal pode fazer <b>emendatio</b>, mas não <b>mutatio libelli</b>; no empate, vence o réu.")

flashcards("fc2", [
    ("Qual é o prazo para interpor a apelação e para as razões?",
     "<b>5 dias</b> para interpor e <b>8 dias</b> para as razões (arts. 593 e 600)."),
    ("Qual recurso contra a impronúncia e a absolvição sumária no júri?",
     "<b>Apelação</b> (art. 416)."),
    ("A sentença condena e nega o sursis. Qual recurso para discutir só o sursis?",
     "<b>Apelação</b>: cabendo apelação, não se usa RESE (art. 593, § 4º)."),
    ("Qual o prazo da apelação no Juizado Especial Criminal?",
     "<b>10 dias</b>, já com as razões (Lei 9.099, art. 82)."),
    ("O tribunal pode absolver o réu ao reconhecer veredicto contrário à prova?",
     "<b>Não</b>. Só manda a <b>novo júri</b>, uma única vez (art. 593, § 3º)."),
    ("A vítima não habilitada pode apelar se o MP não apelar? Em que prazo?",
     "<b>Sim</b>, em <b>15 dias</b>, do fim do prazo do MP (art. 598; Súmula 448)."),
    ("O tribunal pode aplicar a mutatio libelli na apelação?",
     "<b>Não</b> (Súmula 453 do STF)."),
    ("A condenação pelo júri pode ser executada antes do trânsito?",
     "<b>Sim</b>, qualquer que seja a pena (STF, Tema 1.068)."),
])
