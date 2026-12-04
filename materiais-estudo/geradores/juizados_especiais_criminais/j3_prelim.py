# -*- coding: utf-8 -*-
# CAPÍTULO III — A FASE PRELIMINAR
opener("III", "Capítulo III", "A fase<br/>preliminar",
       ["No Juizado, o caso começa sem inquérito e, em regra, sem prisão: a polícia faz um <b>termo circunstanciado</b> e manda autor e "
        "vítima ao Juizado, onde acontece a <b>audiência preliminar</b>.",
        "Nessa audiência vem o primeiro acordo, a <b>composição dos danos civis</b>. O efeito dela muda conforme o tipo de ação penal, e é "
        "esse o ponto que a prova gosta de explorar."],
       [("Termo circunstanciado", "c3-tc"), ("Sem prisão em flagrante", "c3-flag"), ("A audiência preliminar", "c3-aud"),
        ("Composição dos danos civis", "c3-comp"), ("A representação da vítima", "c3-rep"), ("Flashcards do capítulo", "fc3")],
       "doc", "Cap. III · Fase preliminar", "cap3")

# ---------------------------------------------------------------------
H1("Termo circunstanciado", "c3-tc", kicker="Capítulo III · Lei 9.099/1995, art. 69")
H2("O registro simples do fato", "c3-tc-a", "baixa")
P("A autoridade policial que tomar conhecimento da ocorrência lavrará <b>termo circunstanciado</b> e o encaminhará imediatamente ao "
  "Juizado, com o autor do fato e a vítima, providenciando as requisições dos exames periciais necessários (art. 69).")
callout("pal", [
    "O <b>termo circunstanciado</b> (TC) é um \"mini-inquérito\": nomes dos envolvidos, um resumo do que aconteceu, as testemunhas e os "
    "exames pedidos. <b>Lavrar</b> é simplesmente escrever e assinar o documento.",
    "Não é o mesmo que o boletim de ocorrência, que costuma ir junto. E, se o caso for complicado, nada impede que se abra inquérito."])
callout("stf", [
    "<b>Quem pode lavrar o TC?</b> A lei fala em \"autoridade policial\", e discutia-se se só o delegado poderia.",
    "O STF decidiu que o TC <b>não é investigação</b>, mas peça informativa; por isso não é função exclusiva da polícia judiciária "
    "(ADI 3.807, 2020). Admitiu lei estadual que atribui o TC à <b>Polícia Militar</b> e aos bombeiros (ADI 5.637, 2022) e a lavratura pela "
    "<b>Polícia Rodoviária Federal</b> (ADI 6.264, 2023)."])
B("No TC não há <b>indiciamento</b>: a transação nem aparece na certidão de antecedentes (art. 76, § 6º).")
conceito("No Juizado, a polícia faz um <b>termo circunstanciado</b>, e não inquérito. Ele não é investigação, e pode ser lavrado também pela "
         "PM e pela PRF (STF).")

# ---------------------------------------------------------------------
H1("Sem prisão em flagrante", "c3-flag", kicker="Capítulo III · Lei 9.099/1995, art. 69, parágrafo único")
H2("O compromisso de comparecer", "c3-flag-a", "media")
P("Ao autor do fato que, após a lavratura do termo, for imediatamente encaminhado ao Juizado ou assumir o <b>compromisso de a ele "
  "comparecer</b>, <b>não se imporá prisão em flagrante, nem se exigirá fiança</b> (art. 69, parágrafo único).")
callout("pal", ["Ele pode ser <b>detido</b> no momento, para parar a briga e ser levado à delegacia. O que não acontece é a <b>prisão em flagrante</b> "
                "formal (o auto de prisão e o recolhimento ao cárcere). Basta assinar que vai comparecer ao Juizado."])
callout("caso", ["A PM leva Rafael e Lúcia à delegacia. O delegado lavra o <b>termo circunstanciado</b> da lesão leve e do dano. Rafael assina o "
                 "compromisso de comparecer ao Juizado na data marcada e vai para casa: <b>sem prisão</b> e <b>sem fiança</b>. Se ele se "
                 "recusasse a assinar, o delegado lavraria o <b>auto de prisão em flagrante</b>, e a liberdade provisória poderia ser concedida "
                 "depois."], title="CASO-GUIA · LÚCIA × RAFAEL")
H2("Outros casos sem prisão", "c3-flag-b", "media")
B("<b>Trânsito</b>: o condutor que presta <b>pronto e integral socorro</b> à vítima não é preso em flagrante nem paga fiança (CTB, art. 301).")
B("<b>Drogas para consumo próprio</b>: nunca se impõe prisão em flagrante; lavra-se termo circunstanciado e o autor é encaminhado ao "
  "juízo (Lei 11.343/2006, art. 48, § 2º).")
callout("stf", [
    "<b>STF, Tema 506 (RE 635.659, 2024): o porte de maconha para uso próprio.</b> Discutia-se se é crime portar droga para consumo pessoal.",
    "Quanto à <b>maconha</b>, o STF decidiu que o porte para consumo próprio não é crime, mas <b>ilícito administrativo</b>, sem efeito penal. "
    "Presume-se usuário quem tiver até <b>40 gramas</b> ou <b>seis plantas-fêmeas</b>, presunção que pode ser afastada com fundamentação. "
    "Enquanto o CNJ não regulamentar, o Juizado continua cuidando desses casos, em procedimento <b>não penal</b>, com advertência e "
    "medida educativa."])
conceito("No Juizado, quem assume o compromisso de comparecer <b>não é preso em flagrante</b> nem paga fiança (art. 69, par. único). O mesmo "
         "vale para quem socorre a vítima no trânsito e para o usuário de drogas.")

# ---------------------------------------------------------------------
H1("A audiência preliminar", "c3-aud", kicker="Capítulo III · Lei 9.099/1995, arts. 70 a 73")
H2("Quem está à mesa", "c3-aud-a", "media")
P("Na audiência preliminar, presentes o representante do Ministério Público, o autor do fato e a vítima e, se possível, o responsável "
  "civil, acompanhados por seus advogados, o juiz esclarecerá sobre a possibilidade da <b>composição dos danos</b> e da aceitação da "
  "proposta de <b>aplicação imediata de pena não privativa de liberdade</b> (art. 72).")
callout("pal", ["<b>Responsável civil</b> é quem responde pela indenização junto com o autor do fato, como o dono do carro dirigido por outra pessoa "
                "ou a empresa do motorista. A audiência é conduzida pelo juiz ou por um <b>conciliador</b>, sob orientação do juiz (art. 73)."])
ill("A ordem da audiência preliminar", 130, flowbox_fn([
    ("Composição dos danos", "autor e vítima tentam um acordo de indenização"),
    ("Representação", "sem acordo, a vítima diz se quer o processo"),
    ("Transação penal", "o MP propõe uma pena alternativa imediata"),
    ("Denúncia oral", "sem nenhum acordo, começa o processo")], dark=3),
    caption="Cada etapa só acontece se a anterior não encerrar o caso.")
conceito("Na audiência preliminar sentam-se MP, autor, vítima e advogados. Primeiro se tenta a <b>composição dos danos</b>; depois, a "
         "<b>transação penal</b>.")

# ---------------------------------------------------------------------
H1("Composição dos danos civis", "c3-comp", kicker="Capítulo III · Lei 9.099/1995, art. 74")
H2("O acordo de indenização", "c3-comp-a", "media")
P("A composição dos danos civis será reduzida a escrito e, homologada pelo juiz mediante <b>sentença irrecorrível</b>, terá eficácia de "
  "<b>título executivo</b> no juízo cível (art. 74).")
callout("pal", [
    "<b>Composição dos danos civis</b> é o autor do fato e a vítima combinarem uma <b>indenização</b>: dinheiro, conserto, devolução de um "
    "bem, um pedido de desculpas por escrito.",
    "<b>Título executivo</b>: se o autor não pagar, a vítima vai direto à <b>cobrança</b> no juízo cível, sem precisar provar tudo de novo. "
    "<b>Irrecorrível</b>: ninguém recorre do acordo que aceitou."])
H2("O efeito depende do tipo de ação", "c3-comp-b", "alta")
P("Tratando-se de ação penal de iniciativa <b>privada</b> ou de ação pública <b>condicionada à representação</b>, o acordo homologado "
  "acarreta a <b>renúncia</b> ao direito de queixa ou de representação (art. 74, parágrafo único). Com a renúncia, extingue-se a "
  "punibilidade.")
table([["Tipo de ação penal", "Exemplo", "O que o acordo faz"],
       ["<b>Privada</b>", "Dano simples; injúria", "<b>Encerra o caso</b>: renúncia ao direito de queixa"],
       ["<b>Pública condicionada</b> à representação", "Lesão leve; ameaça", "<b>Encerra o caso</b>: renúncia ao direito de representação"],
       ["<b>Pública incondicionada</b>", "Incêndio culposo", "<b>Não</b> encerra: só adianta a indenização; o MP pode propor transação ou denunciar"]],
      [0.3, 0.25, 0.45])
callout("caso", ["Na audiência preliminar, Rafael oferece <b>R$ 1.500</b> pelo retrovisor e pelo corte, e Lúcia aceita. O juiz homologa.",
                 "- O <b>dano simples</b> é de ação <b>privada</b>: o acordo vale como renúncia ao direito de queixa.",
                 "- A <b>lesão leve</b> é de ação pública <b>condicionada</b> à representação (art. 88): o acordo vale como renúncia à representação.",
                 "Resultado: <b>extinção da punibilidade</b> nos dois crimes. Não haverá processo. Se Rafael não pagar, Lúcia cobra no juízo "
                 "cível com o próprio acordo."], title="CASO-GUIA · LÚCIA × RAFAEL")
B("O acordo pode ser <b>parcial</b> e, ainda assim, produz a renúncia; quem quer ver o autor processado simplesmente não aceita.")
B("Não há limite de valor: a composição no Juizado Criminal não fica presa aos 40 salários-mínimos do Juizado Cível (Enunciado 37 do FONAJE).")
callout("fgv", ["Pegadinha: \"feito o acordo de indenização, o MP não pode mais denunciar\". Depende. Na ação pública <b>incondicionada</b>, o acordo "
                "<b>não</b> impede o MP (Código Civil, art. 846). Só nas ações <b>privada</b> e <b>condicionada</b> ele encerra o caso."])
conceito("Homologada, a composição é <b>irrecorrível</b> e vira <b>título executivo</b>. Na ação <b>privada</b> e na <b>condicionada</b>, ela é "
         "renúncia e <b>extingue a punibilidade</b>; na <b>incondicionada</b>, não impede a transação nem a denúncia.")

# ---------------------------------------------------------------------
H1("A representação da vítima", "c3-rep", kicker="Capítulo III · Lei 9.099/1995, arts. 75 e 88")
H2("Lesão leve e culposa dependem de representação", "c3-rep-a", "alta")
P("Dependerá de representação a ação penal relativa aos crimes de <b>lesões corporais leves</b> e <b>lesões culposas</b> (art. 88).")
P("Não obtida a composição, a vítima pode exercer o direito de representação <b>verbalmente</b>, na própria audiência. Se não o fizer ali, "
  "não perde o direito: pode exercê-lo dentro do <b>prazo legal</b> (art. 75), que é de <b>6 meses</b> a contar do dia em que soube quem é o "
  "autor (CPP, art. 38).")
callout("pal", ["<b>Representação</b> é a vítima dizer \"eu quero que o Estado processe\". Sem ela, nos crimes condicionados, o MP fica de mãos atadas. "
                "<b>Decadência</b> é perder esse direito porque o prazo de 6 meses acabou."])
callout("corr", ["Lembre a exceção que já vimos: na lesão corporal contra a mulher em <b>violência doméstica</b>, a ação é <b>incondicionada</b> "
                 "(Súmula 542 do STJ). O art. 88 não se aplica ali."])
conceito("Lesão <b>leve</b> e lesão <b>culposa</b> dependem de <b>representação</b> (art. 88). Sem acordo, a vítima pode representar na audiência "
         "ou depois, no prazo de <b>6 meses</b>.")

flashcards("fc3", [
    ("No Juizado, o que substitui o inquérito policial?",
     "O <b>termo circunstanciado</b> (art. 69)."),
    ("A Polícia Militar pode lavrar termo circunstanciado?",
     "<b>Sim</b>, segundo o STF: o TC não é investigação (ADI 3.807 e 5.637)."),
    ("Quem assume o compromisso de ir ao Juizado pode ser preso em flagrante?",
     "<b>Não</b>, nem se exige fiança (art. 69, par. único)."),
    ("Cabe recurso da sentença que homologa a composição dos danos?",
     "<b>Não</b>. É irrecorrível e vale como título executivo (art. 74)."),
    ("Na ação privada, o que a composição homologada provoca?",
     "<b>Renúncia</b> ao direito de queixa e extinção da punibilidade."),
    ("Na ação pública incondicionada, a composição impede a denúncia?",
     "<b>Não</b>. Só adianta a indenização."),
    ("Quais crimes passaram a depender de representação pelo art. 88?",
     "<b>Lesão corporal leve</b> e <b>lesão culposa</b>."),
    ("Se a vítima não representar na audiência, perde o direito?",
     "<b>Não</b>. Pode representar no prazo de <b>6 meses</b> (art. 75)."),
])
