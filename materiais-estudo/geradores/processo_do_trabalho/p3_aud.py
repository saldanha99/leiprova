# -*- coding: utf-8 -*-
# CAPÍTULO III — AUDIÊNCIA E PROVA
opener("III", "Capítulo III", "Audiência<br/>e prova",
       ["A audiência é o coração do processo do trabalho: nela se tenta o acordo, se apresenta a defesa, se ouvem as partes e as "
        "testemunhas e, muitas vezes, se profere a sentença.",
        "A FGV cobra o que acontece quando alguém falta, quem tem o ônus de provar cada fato e as regras de testemunhas e perícia."],
       [("O roteiro da audiência", "c3-rot"), ("Quem falta: arquivamento e revelia", "c3-aus"),
        ("Confissão real e confissão ficta", "c3-conf"), ("Ônus da prova", "c3-onus"),
        ("Testemunhas", "c3-test"), ("Perícia e prova documental", "c3-per"), ("Flashcards do capítulo", "fc3")],
       "scales", "Cap. III · Audiência e prova", "cap3")

# ---------------------------------------------------------------------
H1("O roteiro da audiência", "c3-rot", kicker="Capítulo III · Arts. 843 a 852 da CLT")
H2("A audiência una, passo a passo", "c3-rot-a", "alta")
P("A CLT prevê uma audiência <b>única</b> (art. 849), embora, na prática, muitos juízes a dividam em inicial, instrução e julgamento. "
  "O roteiro é sempre o mesmo:")
ill("Os seis momentos da audiência", 128, steps([
    ("Pregão e presença", "partes presentes, com ou sem advogado (art. 843)"),
    ("1ª proposta de acordo", "obrigatória, na abertura (art. 846)"),
    ("Defesa", "20 minutos orais ou escrita no PJe (art. 847)"),
    ("Instrução", "depoimentos, testemunhas, perícia (art. 848)"),
    ("Razões finais", "10 minutos para cada parte (art. 850)"),
    ("2ª proposta e sentença", "nova tentativa de acordo; depois, a decisão (art. 850)")]))
B("As partes devem estar <b>presentes pessoalmente</b>, independentemente do comparecimento dos advogados. Nas reclamações "
  "<b>plúrimas</b> (vários empregados) e nas <b>ações de cumprimento</b>, os empregados podem ser representados pelo <b>sindicato</b> (art. 843, caput).")
B("O empregado <b>doente</b> ou com outro motivo poderoso pode ser representado por outro empregado da mesma profissão ou pelo "
  "sindicato, mas só para <b>evitar o arquivamento</b>; o juiz adia a audiência para outra data (art. 843, § 2º).")
B("A <b>contestação</b> é oral, em até 20 minutos, ou escrita, enviada pelo PJe <b>até a audiência</b> (art. 847 e parágrafo único).")
B("As duas tentativas de <b>conciliação</b> são obrigatórias: na abertura (art. 846) e depois das razões finais (art. 850). "
  "O acordo pode ser feito em qualquer fase do processo, mesmo depois de encerrado o juízo conciliatório (art. 764, § 3º).")
callout("mem", ["Audiência: <b>20 minutos</b> de defesa, <b>10 minutos</b> de razões finais, <b>2 propostas</b> de acordo (abertura e "
                "antes da sentença)."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Audiência una</b> é tudo num dia só: tentativa de acordo, defesa (oral, em até <b>20 minutos</b>, ou escrita), depoimentos, testemunhas, razões finais (<b>10 minutos</b>), nova tentativa de acordo e sentença. Exemplo: na mesma manhã, Ana depõe, as testemunhas falam e o juiz decide."])
H1("Quem falta: arquivamento e revelia", "c3-aus", kicker="Capítulo III · Art. 844 da CLT")
H2("As consequências da ausência", "c3-aus-a", "altissima")
P("É a regra mais cobrada do capítulo. A consequência depende de <b>quem falta</b> e de <b>em qual audiência</b>:")
table([["Quem falta", "Na audiência inicial (ou una)", "Na audiência de prosseguimento"],
       ["<b>Reclamante</b>", "<b>Arquivamento</b> da reclamação (art. 844, caput), com pagamento de custas (§ 2º)",
        "<b>Não</b> há arquivamento (Súmula 9). Se intimado para depor, sofre <b>confissão ficta</b> (Súmula 74, I)"],
       ["<b>Reclamado</b>", "<b>Revelia</b> e <b>confissão</b> quanto à matéria de fato (art. 844, caput)",
        "Se intimado para depor, sofre <b>confissão ficta</b> (Súmula 74, I)"],
       ["<b>Os dois</b>", "<b>Arquivamento</b>", "O juiz julga com as provas dos autos"]],
      [0.16, 0.42, 0.42])
callout("ana", [
    "Pense numa <b>partida de futebol</b> marcada.",
    "- <b>\"O time que pediu o jogo não aparece\"</b> (o reclamante): o jogo é cancelado. É o <b>arquivamento</b>; ele pode marcar outro "
    "jogo depois, mas paga a taxa do campo (as custas).",
    "- <b>\"O time desafiado não aparece\"</b> (o reclamado): perde por W.O. É a <b>revelia</b>: os fatos alegados pelo reclamante são "
    "presumidos verdadeiros."])
callout("pal", ["Se o <b>reclamante falta</b>, o processo é <b>arquivado</b> (encerrado sem julgamento). Se o <b>reclamado falta</b>, há <b>revelia</b>: os fatos alegados pelo empregado passam a ser presumidos verdadeiros. Exemplo: a loja não aparece na audiência e o juiz presume que Ana fazia as horas extras que alegou."])
H2("As regras da Reforma sobre a ausência do reclamante", "c3-aus-b", "alta")
B("O reclamante ausente paga as <b>custas</b>, <b>ainda que beneficiário da justiça gratuita</b>, salvo se comprovar, em <b>15 dias</b>, "
  "que a ausência ocorreu por <b>motivo legalmente justificável</b> (art. 844, § 2º). O STF considerou a regra constitucional (ADI 5.766).")
B("O pagamento dessas custas é <b>condição</b> para propor nova ação (art. 844, § 3º).")
B("Se der causa a <b>dois arquivamentos seguidos</b>, o reclamante perde, por <b>6 meses</b>, o direito de reclamar na Justiça do "
  "Trabalho. É a <b>perempção</b> trabalhista (arts. 731 e 732). Ela é temporária, ao contrário da perempção do CPC.")
callout("pal", ["Desde 2017, o reclamante que falta sem motivo paga as <b>custas</b>, mesmo com justiça gratuita, salvo se provar em <b>15 dias</b> um motivo legalmente justificável; e só pode entrar com nova ação depois de pagar. Dois arquivamentos seguidos geram a <b>perempção</b>: <b>6 meses</b> sem poder processar pelo mesmo motivo. Exemplo: Ana esqueceu a audiência; paga as custas para processar de novo."])
H2("Quando a revelia não produz efeitos", "c3-aus-c", "alta")
P("A revelia não gera a confissão dos fatos nos casos do art. 844, § 4º:")
N(["havendo <b>pluralidade de reclamados</b>, algum deles <b>contestar</b> a ação;",
   "o litígio versar sobre <b>direitos indisponíveis</b>;",
   "a petição inicial não estiver acompanhada de <b>instrumento</b> que a lei considere indispensável à prova do ato;",
   "as alegações de fato do reclamante forem <b>inverossímeis</b> ou estiverem em contradição com a prova dos autos."])
B("Se o reclamado faltar mas o seu <b>advogado</b> estiver presente, serão aceitos a <b>contestação</b> e os <b>documentos</b> "
  "apresentados (art. 844, § 5º). O reclamado continua revel quanto ao depoimento pessoal, mas a defesa é considerada.")
B("A revelia só é afastada por atestado médico que declare <b>expressamente a impossibilidade de locomoção</b> do empregador ou do "
  "preposto no dia da audiência (Súmula 122).")
B("A <b>pessoa jurídica de direito público</b> também se sujeita à revelia (OJ 152 da SDI-1).")
callout("caso", [
    "<i>Caso fictício.</i> Na audiência una, a empresa Alfa não comparece, mas a sua advogada está lá com a contestação e os cartões "
    "de ponto. O reclamante pede a aplicação da revelia e o julgamento imediato.",
    "Alfa é <b>revel</b>, mas a contestação e os documentos são <b>aceitos</b> (art. 844, § 5º). O juiz deve considerá-los ao julgar: "
    "os cartões de ponto podem afastar o pedido de horas extras. Antes da Reforma, a Súmula 122 levava à revelia completa, mesmo com o "
    "advogado presente."])
callout("fgv", ["Pegadinha clássica: \"o reclamante faltou à audiência em prosseguimento, depois de apresentada a defesa; o juiz "
                "deve arquivar a reclamação\". <b>Errado</b>: depois da contestação, a ausência do reclamante <b>não</b> gera arquivamento "
                "(Súmula 9). Se ele estava intimado para depor com a advertência da pena, sofre <b>confissão ficta</b> (Súmula 74)."])

# ---------------------------------------------------------------------
callout("pal", ["A revelia <b>não</b> torna os fatos verdadeiros quando: outro réu contesta; o direito é <b>indisponível</b>; falta um <b>documento indispensável</b>; ou as alegações são <b>inverossímeis</b>. E se o <b>advogado</b> da empresa comparece sem o preposto, a <b>contestação e os documentos</b> são aceitos. Exemplo: o empregado alega 20 horas extras por dia; o juiz não presume isso."])
H1("Confissão real e confissão ficta", "c3-conf", kicker="Capítulo III · Súmula 74 do TST")
H2("A diferença", "c3-conf-a", "alta")
B("<b>Confissão real</b>: a parte admite, no depoimento, um fato contrário ao seu interesse. Vale como prova plena daquele fato.")
B("<b>Confissão ficta</b>: a lei <b>presume</b> verdadeiros os fatos alegados pela outra parte, porque a parte faltou ao depoimento ou "
  "se recusou a depor. É uma presunção <b>relativa</b>: pode ser afastada por prova que já esteja nos autos.")
P("A Súmula 74 do TST fixa três regras:")
N(["Aplica-se a confissão à parte <b>expressamente intimada</b> com essa advertência que não comparecer à audiência em "
   "prosseguimento na qual deveria depor (item I).",
   "A <b>prova pré-constituída</b> nos autos (documentos, perícia já feita) pode ser levada em conta para confrontar a confissão "
   "ficta, e o indeferimento de provas <b>posteriores</b> não é cerceamento de defesa (item II).",
   "A vedação de produzir prova posterior só atinge a <b>parte confessa</b>; o juiz mantém o poder de conduzir o processo e pode "
   "determinar provas de ofício (item III)."])
callout("ex", ["O empregado falta ao depoimento e é declarado confesso sobre a jornada. Mas nos autos já há uma perícia contábil feita "
               "sobre os cartões de ponto. O juiz pode usar a perícia para afastar a confissão ficta, porque a prova é <b>pré-constituída</b>."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Confissão real</b> é a parte <b>admitir</b> o fato no depoimento. <b>Confissão ficta</b> é a <b>presunção</b> de verdade quando a parte, intimada para depor com o aviso das consequências, <b>não comparece</b> (Súmula 74). A ficta pode ser derrubada por prova que já está nos autos. Exemplo: o preposto falta à audiência de instrução e a jornada alegada por Ana é presumida verdadeira."])
H1("Ônus da prova", "c3-onus", kicker="Capítulo III · Art. 818 da CLT")
H2("A regra e a distribuição dinâmica", "c3-onus-a", "altissima")
P("A Reforma de 2017 reescreveu o art. 818, aproximando-o do CPC:")
B("O <b>reclamante</b> prova o fato <b>constitutivo</b> do seu direito (art. 818, I). Ex.: que trabalhou além da jornada.")
B("O <b>reclamado</b> prova o fato <b>impeditivo, modificativo ou extintivo</b> do direito do reclamante (art. 818, II). Ex.: que já "
  "pagou as horas extras.")
B("O juiz pode <b>distribuir o ônus de forma diversa</b>, por decisão <b>fundamentada</b>, quando for impossível ou muito difícil para "
  "uma parte provar, ou quando a outra tiver mais facilidade (art. 818, § 1º). É a <b>distribuição dinâmica</b>.")
B("Essa decisão deve ser tomada <b>antes da abertura da instrução</b> e, a requerimento da parte, implica o <b>adiamento</b> da "
  "audiência (§ 2º). Não pode gerar situação em que a prova seja impossível ou excessivamente difícil (§ 3º).")
callout("pal", ["A regra: o <b>autor</b> prova o fato que gera o direito (<b>constitutivo</b>); o <b>réu</b> prova o fato que o impede, modifica ou extingue. O juiz pode <b>redistribuir</b> o ônus quando a prova for mais fácil para a outra parte (distribuição dinâmica). Exemplo: Ana prova que trabalhou depois do horário; a loja prova que pagou."])
H2("As presunções que a FGV cobra", "c3-onus-b", "alta")
table([["Tema", "Quem prova", "Base"],
       ["<b>Jornada</b> em empresa com mais de 20 empregados", "O empregador deve juntar os <b>controles de ponto</b>. Se não juntar sem justificativa, "
        "presume-se verdadeira a jornada da inicial (presunção relativa)", "Art. 74, § 2º; Súmula 338, I"],
       ["Cartões de ponto com horários <b>britânicos</b> (sempre iguais)", "Inválidos como prova; o ônus volta ao <b>empregador</b>", "Súmula 338, III"],
       ["<b>Término do contrato</b> (dispensa ou pedido de demissão)", "<b>Empregador</b>, porque a continuidade da relação é presumida", "Súmula 212"],
       ["<b>Equiparação salarial</b>", "Empregado: a identidade de funções. Empregador: os fatos impeditivos (diferença de produtividade, tempo)", "Súmula 6, VIII"],
       ["<b>Vale-transporte</b>", "<b>Empregador</b>: que o empregado não preenchia os requisitos ou não quis o benefício", "Súmula 460"],
       ["Regularidade dos <b>depósitos do FGTS</b>", "<b>Empregador</b>, por ser fato extintivo", "Súmula 461"]],
      [0.3, 0.48, 0.22])
callout("corr", ["A Súmula 338 do TST ainda fala em empresa com \"mais de 10 empregados\". O número mudou com a Lei 13.874/2019 (Lei da "
                 "Liberdade Econômica), que alterou o art. 74, § 2º, da CLT: o registro de jornada é obrigatório para empresa com "
                 "<b>mais de 20 empregados</b>. Na prova, use <b>20</b>."])

# ---------------------------------------------------------------------
callout("pal", ["A empresa com <b>mais de 20 empregados</b> é obrigada a controlar o ponto. Se não apresentar os cartões, presume-se verdadeira a jornada alegada (Súmula 338). Cartões com horários <b>sempre iguais</b> (\"britânicos\") não valem como prova. Exemplo: todos os cartões de Ana marcam 8h00 e 17h00 em ponto, todos os dias; o juiz os desconsidera."])
H1("Testemunhas", "c3-test", kicker="Capítulo III · Arts. 819 a 829 da CLT")
H2("Quantas e como", "c3-test-a", "alta")
table([["Procedimento", "Número de testemunhas por parte"],
       ["Ordinário (e sumário)", "<b>3</b> (art. 821)"],
       ["Sumaríssimo", "<b>2</b> (art. 852-H, § 2º)"],
       ["Inquérito para apuração de falta grave", "<b>6</b> (art. 821)"]],
      [0.5, 0.5])
B("As testemunhas comparecem <b>independentemente de intimação</b>. As que não comparecerem serão intimadas, de ofício ou a "
  "requerimento, e, se faltarem sem motivo, serão conduzidas coercitivamente e multadas (art. 825).")
B("Não prestam compromisso o <b>parente até o terceiro grau</b> civil, o <b>amigo íntimo</b>, o <b>inimigo</b> de qualquer das partes e "
  "quem tiver interesse na causa. O depoimento deles vale como <b>simples informação</b> (art. 829).")
B("A testemunha não pode sofrer desconto no salário pela falta ao trabalho para depor (art. 822).")
callout("pal", ["Cada parte leva até <b>3 testemunhas</b> no rito ordinário, <b>2</b> no sumaríssimo e <b>6</b> no inquérito para apuração de falta grave. Elas vão à audiência <b>independentemente de intimação</b>, levadas pela parte. Exemplo: a testemunha de Ana não apareceu; no sumaríssimo, só é intimada se Ana provar que a convidou."])
H2("A testemunha que também processa a empresa", "c3-test-b", "alta")
callout("stf", [
    "<b>Súmula 357: a testemunha que litiga contra o mesmo empregador.</b> Era comum a empresa contraditar a testemunha do "
    "reclamante dizendo que ela era suspeita, porque também tinha uma ação contra a empresa e teria interesse em ajudar o colega.",
    "O TST firmou que <b>não torna suspeita</b> a testemunha o simples fato de estar litigando ou de ter litigado contra o mesmo "
    "empregador. A suspeição só existe se houver prova concreta de interesse, como a \"troca de favores\" (um depõe na ação do outro)."],
    title="O TST JÁ DECIDIU")
callout("fgv", ["A FGV pergunta: \"a testemunha que move ação contra a mesma empresa deve ser ouvida como informante\". <b>Errado</b>: "
                "ela presta compromisso normalmente (Súmula 357). Já o <b>primo</b> do reclamante (parente de 4º grau) presta compromisso; "
                "o <b>irmão</b> (2º grau) e o <b>sobrinho</b> (3º grau) são ouvidos só como informantes (art. 829)."])

# ---------------------------------------------------------------------
callout("pal", ["Ser <b>suspeita</b> é ter motivo para não ser imparcial (amizade íntima, inimizade). A testemunha <b>não fica suspeita</b> só porque também processa a mesma empresa (Súmula 357). Exemplo: o colega de Ana que tem sua própria ação contra a loja pode depor no processo dela."])
H1("Perícia e prova documental", "c3-per", kicker="Capítulo III · Arts. 195, 827 e 830 da CLT")
H2("Quando a perícia é obrigatória", "c3-per-a", "alta")
B("A caracterização da <b>insalubridade</b> e da <b>periculosidade</b> depende de <b>perícia</b> feita por médico ou engenheiro do "
  "trabalho (art. 195, § 2º). O juiz não pode dispensá-la e decidir só pelas testemunhas.")
B("Se o local de trabalho foi <b>desativado</b> e a perícia ficou impossível, o juiz pode usar <b>outros meios de prova</b> (OJ 278 da SDI-1).")
B("O <b>pagamento espontâneo</b> do adicional de periculosidade torna o fato incontroverso e <b>dispensa</b> a perícia (Súmula 453).")
B("O juiz <b>não fica vinculado</b> ao laudo: pode decidir de outra forma, com base nas demais provas, desde que fundamente (art. 479 do CPC).")
B("No sumaríssimo, a perícia só é feita quando a prova do fato a exigir ou for legalmente imposta (art. 852-H, § 4º).")
H2("Documentos", "c3-per-b", "media")
B("O documento em cópia pode ser declarado <b>autêntico</b> pelo próprio <b>advogado</b>, sob sua responsabilidade pessoal (art. 830).")
B("Em regra, os documentos acompanham a <b>petição inicial</b> e a <b>contestação</b>. Na fase de recurso, só se admite documento novo "
  "se provado o justo impedimento ou se referente a fato posterior à sentença (Súmula 8).")
callout("mem", ["Testemunhas: <b>3</b> no ordinário, <b>2</b> no sumaríssimo, <b>6</b> no inquérito. Insalubridade e periculosidade: "
                "<b>perícia obrigatória</b>. Ponto: obrigatório acima de <b>20</b> empregados."])

callout("pal", ["A <b>perícia</b> é obrigatória para provar <b>insalubridade e periculosidade</b>. Há exceções: o <b>local foi desativado</b> (o juiz usa outras provas) e o <b>adicional já era pago</b> espontaneamente pela empresa (Súmula 453). Exemplo: a fábrica fechou; o juiz decide com base em laudos antigos e testemunhas."])
flashcards("fc3", [
    ("O reclamante falta à audiência inicial. O que acontece?",
     "<b>Arquivamento</b>, com custas, mesmo se beneficiário, salvo motivo justificado em <b>15 dias</b> (art. 844, § 2º)."),
    ("O reclamado falta, mas o advogado comparece com a defesa. E agora?",
     "O reclamado é revel, mas a <b>contestação e os documentos são aceitos</b> (art. 844, § 5º)."),
    ("O que é a perempção trabalhista?",
     "Perda por <b>6 meses</b> do direito de reclamar, após <b>dois arquivamentos seguidos</b> (arts. 731 e 732)."),
    ("Ausência do reclamante na audiência de prosseguimento gera arquivamento?",
     "<b>Não</b> (Súmula 9). Se intimado para depor, há <b>confissão ficta</b> (Súmula 74, I)."),
    ("Quando o juiz pode inverter o ônus da prova?",
     "Por decisão <b>fundamentada</b>, <b>antes da instrução</b>, quando a prova for difícil para uma parte (art. 818, § 1º)."),
    ("Quem prova o término do contrato?",
     "O <b>empregador</b>, pela presunção de continuidade (Súmula 212)."),
    ("A testemunha que processa o mesmo empregador é suspeita?",
     "<b>Não</b>, pelo simples fato de litigar (Súmula 357)."),
    ("O juiz pode decidir sobre insalubridade sem perícia?",
     "Em regra, <b>não</b>: a perícia é obrigatória (art. 195, § 2º). Exceção: local desativado (OJ 278)."),
])
