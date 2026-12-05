# -*- coding: utf-8 -*-
# CAPÍTULO III — LIBERDADES
opener("III", "Capítulo III", "As liberdades",
       ["O art. 5º garante a liberdade de pensar e dizer, de crer, de se reunir, de se associar, de ir e vir e de escolher a "
        "própria profissão.",
        "A FGV cobra a letra dos incisos (aviso prévio, sem armas, decisão judicial transitada em julgado) e as decisões do STF "
        "que definiram os limites de cada liberdade. A liberdade profissional, que você listou, fecha o capítulo."],
       [("Liberdade de expressão e de imprensa", "c3-exp"), ("Liberdade religiosa e de consciência", "c3-rel"),
        ("Liberdade de reunião", "c3-reu"), ("Liberdade de associação", "c3-ass"),
        ("Liberdade profissional", "c3-prof"), ("Flashcards do capítulo", "fc3")],
       "people", "Cap. III · Liberdades", "cap3")

# ---------------------------------------------------------------------
H1("Liberdade de expressão e de imprensa", "c3-exp", kicker="Capítulo III · Art. 5º, IV, V, IX e XIV; art. 220")
H2("As regras do texto", "c3-exp-a", "alta")
B("É livre a <b>manifestação do pensamento</b>, sendo <b>vedado o anonimato</b> (IV). Quem fala precisa poder ser identificado, "
  "para responder pelos abusos.")
B("É assegurado o <b>direito de resposta</b>, proporcional ao agravo, além da indenização por dano material, moral ou à imagem (V).")
B("É livre a expressão da atividade intelectual, artística, científica e de comunicação, <b>independentemente de censura ou licença</b> (IX).")
B("É assegurado a todos o acesso à informação, resguardado o <b>sigilo da fonte</b>, quando necessário ao exercício profissional (XIV).")
callout("ana", [
    "Pense na liberdade de expressão como um <b>microfone aberto</b>.",
    "- <b>\"Qualquer um pode falar\"</b>, sem pedir licença antes: não há <b>censura prévia</b>.",
    "- <b>\"Mas o microfone grava o nome de quem fala\"</b>: não há <b>anonimato</b>. Quem ofender responde <b>depois</b>, com direito "
    "de resposta e indenização. O controle é posterior, nunca prévio."])
callout("pal", ["A manifestação do pensamento é livre, mas é <b>vedado o anonimato</b>, para que quem ofende possa ser responsabilizado. O ofendido tem <b>direito de resposta</b>, proporcional ao agravo, além da indenização. Exemplo: o jornal publica acusação falsa contra um empresário; ele tem direito de resposta no mesmo espaço e pode pedir danos morais."])
H2("O que o STF decidiu", "c3-exp-b", "alta")
table([["Caso", "Decisão", "Julgado"],
       ["<b>Biografias não autorizadas</b>", "Não exigem autorização do biografado; eventuais abusos geram indenização posterior", "ADI 4.815 (2015)"],
       ["<b>Marcha da Maconha</b>", "Defender a legalização de drogas em manifestação pública não é apologia ao crime", "ADPF 187 (2011)"],
       ["<b>Lei de Imprensa</b> (1967)", "Não foi recepcionada pela Constituição de 1988", "ADPF 130 (2009)"],
       ["<b>Diploma de jornalista</b>", "Não pode ser exigido para o exercício da profissão", "RE 511.961 (2009)"],
       ["<b>Humor sobre candidatos</b>", "É inconstitucional proibir sátira e charge sobre candidatos em período eleitoral", "ADI 4.451 (2018)"],
       ["<b>Discurso de ódio</b> (antissemitismo)", "Não está protegido pela liberdade de expressão: é crime de racismo", "HC 82.424, caso Ellwanger (2003)"]],
      [0.27, 0.5, 0.23])
callout("stf", [
    "<b>ADI 4.815 (2015): as biografias.</b> O Código Civil (arts. 20 e 21) era lido como exigindo a autorização do biografado, ou da "
    "família, para publicar uma biografia. Na prática, isso permitia que pessoas públicas barrassem livros sobre a própria vida.",
    "O STF decidiu que é <b>inexigível</b> a autorização prévia. A liberdade de expressão e o direito à informação prevalecem no "
    "momento da publicação; se houver mentira ou ofensa, o biografado pode pedir <b>indenização</b> ou direito de resposta depois."])
conceito("A expressão é livre e <b>não admite censura prévia</b>, mas exige identificação (<b>vedado o anonimato</b>). Os abusos se "
         "resolvem depois, com <b>direito de resposta</b> e <b>indenização</b>. O discurso de ódio não está protegido.")

# ---------------------------------------------------------------------
H1("Liberdade religiosa e de consciência", "c3-rel", kicker="Capítulo III · Art. 5º, VI a VIII; art. 19, I")
H2("Estado laico, não ateu", "c3-rel-a", "alta")
B("É inviolável a liberdade de <b>consciência</b> e de <b>crença</b>, com o livre exercício dos cultos e a proteção aos locais de culto (VI).")
B("É assegurada a prestação de <b>assistência religiosa</b> nas entidades civis e militares de internação coletiva, como hospitais e presídios (VII).")
B("O Estado é <b>laico</b>: não pode estabelecer cultos, subvencioná-los, embaraçar o seu funcionamento ou manter com eles relações "
  "de dependência ou aliança, ressalvada a colaboração de interesse público (art. 19, I).")
callout("pal", ["<b>Estado laico</b> é o Estado <b>sem religião oficial</b>, que não favorece nem persegue crenças. Laico não é ateu: protege a liberdade de quem crê e de quem não crê. Exemplo: o Município não pode pagar a construção de um templo, mas deve garantir a segurança das procissões."])
H2("A escusa de consciência", "c3-rel-b", "alta")
P("Ninguém será privado de direitos por motivo de crença religiosa ou de convicção filosófica ou política, <b>salvo</b> se as invocar "
  "para se eximir de <b>obrigação legal a todos imposta</b> e se <b>recusar a cumprir prestação alternativa</b> fixada em lei (VIII).")
callout("caso", [
    "<i>Caso fictício.</i> Pedro, convocado para o serviço militar, alega que a sua religião proíbe o uso de armas.",
    "Pedro pode invocar a <b>escusa de consciência</b> e cumprir um <b>serviço alternativo</b> (art. 143, § 1º). Se recusar também o "
    "serviço alternativo, sofre a <b>perda ou suspensão dos direitos políticos</b> (art. 15, IV). A doutrina majoritária diz que é "
    "caso de perda; parte da doutrina fala em suspensão. Na prova, costuma aparecer a expressão do art. 15: \"perda ou suspensão\"."])
callout("pal", ["<b>Escusa de consciência</b> é recusar uma obrigação legal por motivo de <b>crença ou convicção</b>. Quem recusa deve cumprir uma <b>prestação alternativa</b>; se recusar as duas, sofre restrição dos <b>direitos políticos</b> (art. 15, IV). Exemplo: o jovem que, por convicção religiosa, recusa o serviço militar presta serviço alternativo."])
H2("O que o STF decidiu", "c3-rel-c", "media")
B("<b>Ensino religioso</b> nas escolas públicas pode ser <b>confessional</b> (ligado a uma religião), desde que de matrícula "
  "<b>facultativa</b> (ADI 4.439, 2017).")
B("É constitucional a lei que permite o <b>sacrifício de animais</b> em cultos de religiões de matriz africana (RE 494.601, 2019).")
B("Adulto capaz <b>Testemunha de Jeová</b> pode <b>recusar transfusão de sangue</b> e tem direito a tratamento alternativo no SUS, se "
  "viável (Temas 952 e 1.069, 2024). A recusa não vale para filhos menores.")
conceito("O Brasil é um Estado <b>laico</b>, que protege todas as crenças e a ausência delas. A crença não exime ninguém de obrigação "
         "legal geral, mas a lei deve oferecer <b>prestação alternativa</b>; quem recusa as duas perde ou tem suspensos os direitos políticos.")

# ---------------------------------------------------------------------
H1("Liberdade de reunião", "c3-reu", kicker="Capítulo III · Art. 5º, XVI")
H2("A letra do inciso", "c3-reu-a", "altissima")
P("É um dos incisos mais cobrados pela letra. Leia com atenção cada requisito: todos podem reunir-se")
N(["<b>pacificamente</b> e <b>sem armas</b>,",
   "em <b>locais abertos ao público</b>,",
   "<b>independentemente de autorização</b>,",
   "desde que <b>não frustrem outra reunião</b> anteriormente convocada para o mesmo local,",
   "sendo apenas exigido <b>prévio aviso</b> à autoridade competente."])
callout("stf", [
    "<b>RE 806.339, Tema 855 (2020): aviso não é autorização.</b> Uma manifestação de trabalhadores numa rodovia foi considerada ilegal "
    "porque o aviso à autoridade não tinha sido feito da forma que a Administração exigia.",
    "O STF fixou que a exigência de prévio aviso só se satisfaz com a <b>ciência formal</b> da autoridade, mas o aviso <b>não é pedido "
    "de autorização</b>: a autoridade não pode proibir a reunião, só se organizar (trânsito, segurança) e garantir que outra reunião "
    "já marcada não seja frustrada."])
callout("fgv", ["Pegadinhas: (1) \"a reunião depende de autorização da autoridade\": <b>errado</b>, basta o <b>aviso</b>; (2) \"é livre a "
                "reunião com armas, desde que com porte\": <b>errado</b>, deve ser <b>sem armas</b>; (3) o direito de reunião pode ser "
                "restringido no <b>estado de defesa</b> e suspenso no <b>estado de sítio</b> (arts. 136, § 1º, I, \"a\", e 139, IV). "
                "Se a reunião for ilegalmente impedida, o remédio é o <b>mandado de segurança</b>, não o <i>habeas corpus</i>."])
conceito("Reunir-se é livre: <b>pacificamente, sem armas, em local aberto, sem autorização</b>, só com <b>prévio aviso</b> e sem frustrar "
         "reunião já marcada. Aviso informa; não pede licença.")

# ---------------------------------------------------------------------
callout("pal", ["A reunião precisa ser <b>pacífica</b>, <b>sem armas</b>, em local aberto ao público, e <b>não depende de autorização</b>: basta <b>avisar antes</b> a autoridade, para não frustrar outra reunião já marcada para o mesmo lugar. Exemplo: o sindicato avisa a Prefeitura da passeata; a Prefeitura não pode proibi-la, mas pode organizar o trânsito."])
H1("Liberdade de associação", "c3-ass", kicker="Capítulo III · Art. 5º, XVII a XXI")
H2("Os cinco incisos", "c3-ass-a", "altissima")
table([["Inciso", "Regra"],
       ["XVII", "Plena liberdade de associação para <b>fins lícitos</b>, <b>vedada</b> a de caráter <b>paramilitar</b>"],
       ["XVIII", "A criação de associações e, na forma da lei, a de cooperativas <b>independem de autorização</b>, vedada a interferência estatal no seu funcionamento"],
       ["XIX", "As associações só podem ser <b>compulsoriamente dissolvidas</b> ou ter as atividades <b>suspensas</b> por <b>decisão judicial</b>, "
        "exigindo-se, no primeiro caso, o <b>trânsito em julgado</b>"],
       ["XX", "Ninguém poderá ser compelido a <b>associar-se</b> ou a <b>permanecer associado</b>"],
       ["XXI", "As entidades associativas, quando <b>expressamente autorizadas</b>, têm legitimidade para <b>representar</b> os filiados judicial ou extrajudicialmente"]],
      [0.1, 0.9])
ill("Dissolver ou suspender uma associação", 112, grid_fn(
    ["DECISÃO ADMINISTRATIVA", "DECISÃO JUDICIAL", "EXIGE TRÂNSITO EM JULGADO"],
    [("Suspender as atividades", [False, True, False]),
     ("Dissolver compulsoriamente", [False, True, True])], head_h=28),
    caption="Art. 5º, XIX. Nenhuma autoridade administrativa pode dissolver ou suspender uma associação.")
callout("pal", ["- <b>Criar</b> associação não depende de autorização do Estado.",
    "- <b>Suspender</b> suas atividades: só por <b>decisão judicial</b>.",
    "- <b>Dissolver</b> à força: só por decisão judicial <b>transitada em julgado</b>.",
    "- Ninguém é obrigado a <b>se associar</b> nem a <b>permanecer</b> associado.",
    "Exemplo: o Prefeito não pode fechar por decreto a associação de moradores que o critica."])
H2("Representação × substituição processual", "c3-ass-b", "alta")
callout("cor", [
    "<b>Quando a associação precisa de autorização dos associados?</b>",
    "- <b>Ação comum</b> em nome dos associados (art. 5º, XXI): é <b>representação</b>. O STF exige <b>autorização expressa</b>, individual "
    "ou em assembleia, e a sentença só beneficia quem estava na lista de associados ao propor a ação (RE 573.232, Tema 82, e RE 612.043, Tema 499).",
    "- <b>Mandado de segurança coletivo</b> (art. 5º, LXX): é <b>substituição processual</b>. <b>Não</b> precisa de autorização "
    "(Súmula 629 do STF) e pode defender o interesse de só uma parte da categoria (Súmula 630).",
    "Na prova: XXI = autorização expressa; MS coletivo = dispensa autorização."])
conceito("Associar-se é livre para fins lícitos, sem autorização do Estado e sem obrigação de entrar ou ficar. Só o <b>Judiciário</b> "
         "dissolve ou suspende uma associação, e a <b>dissolução</b> exige <b>trânsito em julgado</b>.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Representação</b>: a associação age <b>em nome</b> dos associados e precisa de <b>autorização expressa</b> deles (em ata ou individual) para as ações comuns. <b>Substituição processual</b>: age <b>em nome próprio</b>, defendendo direito dos membros, <b>sem autorização</b>, como no mandado de segurança coletivo (Súmula 629). Exemplo: para uma ação comum de cobrança, a associação junta a ata da assembleia que autorizou."])
H1("Liberdade profissional", "c3-prof", kicker="Capítulo III · Art. 5º, XIII")
H2("A regra e os limites", "c3-prof-a", "alta")
P("\"É livre o exercício de qualquer trabalho, ofício ou profissão, <b>atendidas as qualificações profissionais que a lei "
  "estabelecer</b>\" (art. 5º, XIII). É o exemplo clássico de norma de <b>eficácia contida</b>: o direito vale desde já, mas a "
  "<b>lei</b> pode restringi-lo, exigindo diploma, registro ou exame.")
callout("ana", [
    "Pense numa <b>estrada aberta</b> com pedágios só onde há perigo.",
    "- <b>\"A estrada é livre\"</b>: qualquer pessoa pode trabalhar no que quiser.",
    "- <b>\"O pedágio\"</b> (diploma, exame, registro) só pode ser cobrado nos trechos em que a atividade traz <b>risco à "
    "sociedade</b> ou exige <b>conhecimento técnico</b>: o médico, o engenheiro, o advogado. Para o músico ou o jornalista, o STF "
    "mandou retirar o pedágio."])
callout("pal", ["O trabalho é livre, mas a <b>lei pode exigir qualificação</b> quando a atividade oferece <b>risco</b> à sociedade. Exemplo: o médico e o advogado precisam de diploma e de registro; o <b>músico</b> não precisa de inscrição na ordem (STF) e o <b>jornalista</b> não precisa de diploma (STF). O Exame de Ordem é constitucional."])
H2("O que o STF decidiu", "c3-prof-b", "altissima")
ill("A exigência é válida?", 178, grid_fn(
    ["VÁLIDA?", "JULGADO"],
    [("Exame de Ordem para advogar", [True, "RE 603.583 (2011)"]),
     ("Diploma de jornalismo", [False, "RE 511.961 (2009)"]),
     ("Registro de músico na OMB", [False, "RE 414.426; Tema 738"]),
     ("Suspensão por anuidade não paga", [False, "RE 647.885 (Tema 732)"]),
     ("Proibir transporte por aplicativo", [False, "ADPF 449; Tema 967"]),
     ("Inscrição de médico no CRM", [True, "risco à saúde"])], head_h=26),
    caption="A regra do STF: só se restringe a profissão que ofereça risco à sociedade ou exija conhecimento técnico específico.")
callout("stf", [
    "<b>RE 647.885, Tema 732 (2020): a anuidade atrasada.</b> O Estatuto da Advocacia permitia que a OAB suspendesse o advogado que "
    "não pagasse a anuidade, impedindo-o de trabalhar até quitar a dívida.",
    "O STF decidiu que a suspensão por <b>inadimplência</b> é <b>inconstitucional</b>: é uma sanção política, que usa a proibição de "
    "trabalhar como meio de cobrança. O conselho profissional deve cobrar a dívida pelos meios normais, como a execução fiscal. "
    "A tese vale para todos os conselhos de fiscalização profissional."])
callout("stf", [
    "<b>RE 1.054.110, Tema 967 (2019): o transporte por aplicativo.</b> Municípios aprovaram leis proibindo o transporte individual de "
    "passageiros por aplicativos, para proteger o serviço de táxi.",
    "O STF decidiu que a proibição ou a restrição desproporcional é <b>inconstitucional</b>, por violar a <b>livre iniciativa</b>, a "
    "<b>livre concorrência</b> e a liberdade profissional. Os Municípios podem <b>regulamentar e fiscalizar</b> a atividade, mas não "
    "proibi-la nem criar exigências que a inviabilizem."])
conceito("A liberdade profissional é a regra e a restrição é exceção: só a <b>lei</b> pode exigir qualificações, e apenas para profissões "
         "que tragam <b>risco à sociedade</b> ou exijam <b>conhecimento técnico</b>. Por isso vale o Exame de Ordem, mas não o diploma de jornalista.")

flashcards("fc3", [
    ("A liberdade de expressão admite anonimato?",
     "<b>Não</b>: é <b>vedado o anonimato</b> (art. 5º, IV)."),
    ("Biografia exige autorização do biografado?",
     "<b>Não</b> (ADI 4.815). Abusos geram indenização posterior."),
    ("Quem recusa obrigação legal e prestação alternativa por crença sofre o quê?",
     "<b>Perda ou suspensão</b> dos direitos políticos (arts. 5º, VIII, e 15, IV)."),
    ("Reunião pública depende de autorização?",
     "<b>Não.</b> Só de <b>prévio aviso</b>, pacífica, sem armas, em local aberto (art. 5º, XVI)."),
    ("Quem pode dissolver uma associação?",
     "Só o <b>Judiciário</b>, com <b>trânsito em julgado</b>. Para suspender, basta decisão judicial (art. 5º, XIX)."),
    ("A associação precisa de autorização para impetrar MS coletivo?",
     "<b>Não</b> (Súmula 629). Para representar em ação comum (XXI), precisa."),
    ("O Exame de Ordem é constitucional? E o diploma de jornalista?",
     "Exame de Ordem: <b>sim</b> (RE 603.583). Diploma de jornalista: <b>não</b> (RE 511.961)."),
    ("O conselho profissional pode suspender quem não paga a anuidade?",
     "<b>Não</b>: é sanção política inconstitucional (Tema 732)."),
])
