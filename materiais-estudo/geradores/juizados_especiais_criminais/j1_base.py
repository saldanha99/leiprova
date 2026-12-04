# -*- coding: utf-8 -*-
# CAPÍTULO I — O QUE É O JUIZADO
opener("I", "Capítulo I", "O que é<br/>o Juizado",
       ["O Juizado Especial Criminal nasceu de uma ordem da Constituição: julgar os crimes pequenos de forma <b>rápida, oral e "
        "simples</b>, preferindo o <b>acordo</b> à punição.",
        "Este capítulo é a base: de onde vem o Juizado, o que ele busca, quais princípios o guiam e o que acontece quando um crime "
        "pequeno aparece junto com um crime grave."],
       [("Previsão constitucional e objetivos", "c1-cf"), ("Os princípios", "c1-princ"), ("Quem atua no Juizado", "c1-comp"),
        ("Conexão com crime comum", "c1-con"), ("Flashcards do capítulo", "fc1")],
       "scales", "Cap. I · O que é o Juizado", "cap1")

# ---------------------------------------------------------------------
H1("Previsão constitucional e objetivos", "c1-cf", kicker="Capítulo I · CF, art. 98, I; Lei 9.099/1995, art. 62")
H2("De onde vem o Juizado", "c1-cf-a", "media")
P("A Constituição manda criar juizados especiais, providos por juízes <b>togados</b>, ou togados e <b>leigos</b>, competentes para a "
  "conciliação, o julgamento e a execução das <b>infrações penais de menor potencial ofensivo</b>, por procedimento <b>oral e "
  "sumaríssimo</b>, permitida a <b>transação</b> e o julgamento de recursos por <b>turmas de juízes de primeiro grau</b> (CF, art. 98, I).")
table([["Lei", "Onde vale"],
       ["<b>Lei 9.099/1995</b>", "Juizados Especiais Criminais da <b>Justiça Estadual</b>"],
       ["<b>Lei 10.259/2001</b>", "Juizados Especiais Criminais da <b>Justiça Federal</b>, que aplicam a Lei 9.099 no que couber"]],
      [0.3, 0.7])
callout("pal", [
    "<b>Justiça consensual</b> é a ideia de resolver o caso por <b>acordo</b>, e não pela briga até a sentença. No processo comum, acusação "
    "e defesa são adversárias; no Juizado, todos se sentam à mesa para tentar uma saída.",
    "<b>Juiz togado</b> é o juiz de carreira, aprovado em concurso. <b>Juiz leigo</b> e <b>conciliador</b> são auxiliares, em geral formados "
    "em Direito, que ajudam a conduzir o acordo."])
H2("Os dois objetivos", "c1-cf-b", "media")
P("O processo no Juizado busca, sempre que possível, a <b>reparação dos danos</b> sofridos pela vítima e a aplicação de <b>pena não "
  "privativa de liberdade</b> (art. 62).")
callout("ana", [
    "Pense num <b>pronto-atendimento</b> de hospital.",
    "- <b>\"Casos leves são atendidos ali mesmo, rápido\"</b>: os crimes de menor potencial ofensivo vão ao Juizado.",
    "- <b>\"Primeiro se trata a dor do paciente\"</b>: a prioridade é <b>reparar o dano</b> da vítima.",
    "- <b>\"Casos graves ou complicados vão ao hospital central\"</b>: se o caso for complexo, ele sai do Juizado e vai ao juízo comum."])
conceito("O Juizado existe por ordem da Constituição (art. 98, I) para os crimes de <b>menor potencial ofensivo</b>, com rito <b>oral e "
         "sumaríssimo</b>. Seus objetivos são <b>reparar o dano</b> da vítima e evitar a <b>pena de prisão</b> (art. 62).")

# ---------------------------------------------------------------------
H1("Os princípios", "c1-princ", kicker="Capítulo I · Lei 9.099/1995, arts. 2º e 62")
H2("Os critérios do art. 62", "c1-princ-a", "baixa")
P("O processo no Juizado orienta-se pelos critérios da <b>oralidade, simplicidade, informalidade, economia processual e celeridade</b> "
  "(art. 62, com a redação da Lei 13.603/2018). A publicidade vale como em todo processo.")
table([["Princípio", "Em palavras simples", "Exemplo na lei"],
       ["<b>Oralidade</b>", "Prefere-se <b>falar</b> a escrever; só o essencial vai ao papel", "Denúncia oral (art. 77) e sentença em audiência"],
       ["<b>Simplicidade</b>", "Linguagem clara, sem burocracia", "Termo circunstanciado no lugar do inquérito"],
       ["<b>Informalidade</b>", "O ato vale se atingiu o seu objetivo, mesmo fora da forma exata", "Sem prejuízo, não há nulidade (art. 65, § 1º)"],
       ["<b>Economia processual</b>", "Máximo de resultado com o mínimo de atos", "Todas as provas numa só audiência (art. 81, § 1º)"],
       ["<b>Celeridade</b>", "Rapidez, sem perder as garantias", "Atos à noite e em qualquer dia (art. 64); nenhum ato adiado (art. 80)"]],
      [0.22, 0.4, 0.38])
callout("low", ["Princípios do Juizado quase não caem como tema central. Saiba reconhecer os cinco do art. 62 e um exemplo de cada; "
                "a sigla ajuda: <b>\"O SIEC\"</b> (Oralidade, Simplicidade, Informalidade, Economia, Celeridade)."])
callout("upd", ["<b>Dignidade da vítima na audiência</b> (Lei 14.245/2021, a \"Lei Mariana Ferrer\"). O art. 81, § 1º-A, proíbe, sob pena de "
                "responsabilidade civil, penal e administrativa, falar de circunstâncias alheias aos fatos e usar linguagem ou material que "
                "ofenda a dignidade da vítima ou das testemunhas. Cabe ao juiz garantir o cumprimento."])
conceito("O Juizado se guia pela <b>oralidade, simplicidade, informalidade, economia processual e celeridade</b>. Sem prejuízo, não há "
         "nulidade; e a dignidade da vítima deve ser respeitada na audiência (art. 81, § 1º-A).")

# ---------------------------------------------------------------------
H1("Quem atua no Juizado", "c1-comp", kicker="Capítulo I · Lei 9.099/1995, arts. 60 e 73")
H2("Juízes, conciliadores e MP", "c1-comp-a", "baixa")
B("O Juizado é provido por <b>juízes togados</b>, ou togados e <b>leigos</b> (art. 60). Os juízes leigos e os <b>conciliadores</b> atuam na "
  "<b>conciliação</b>, sob a orientação do juiz (art. 73).")
B("Os conciliadores são recrutados, de preferência, entre bacharéis em Direito, excluídos os que exercem funções na administração da "
  "Justiça Criminal (art. 73, parágrafo único).")
B("O <b>Ministério Público</b> participa da audiência preliminar (art. 72) e é quem propõe a transação penal nos crimes de ação pública.")
B("Os <b>recursos</b> são julgados pela <b>Turma Recursal</b>: três juízes de 1º grau, reunidos na sede do Juizado (art. 82).")
conceito("No Juizado atuam o <b>juiz togado</b>, juízes leigos e <b>conciliadores</b> (que ajudam no acordo) e o MP. Os recursos vão à "
         "<b>Turma Recursal</b>, formada por três juízes de 1º grau.")

# ---------------------------------------------------------------------
H1("Conexão com crime comum", "c1-con", kicker="Capítulo I · Lei 9.099/1995, art. 60, parágrafo único; STF, ADI 5.264")
H2("Quando o crime pequeno vai para outro juízo", "c1-con-a", "media")
P("Se o crime de menor potencial ofensivo estiver <b>ligado</b> a um crime comum (conexão ou continência), os dois podem ser julgados "
  "juntos no <b>juízo comum</b> ou no <b>Tribunal do Júri</b>. Mas, quanto ao crime pequeno, o juiz deve oferecer a <b>transação penal</b> e "
  "a <b>composição dos danos civis</b> (art. 60, parágrafo único).")
callout("pal", ["<b>Conexão</b> é quando dois crimes estão <b>ligados</b>, por exemplo porque um foi cometido para esconder o outro. "
                "<b>Continência</b> é quando um mesmo fato envolve várias pessoas ou vários crimes. Nos dois casos, a lei prefere um só "
                "processo, no juízo do crime mais grave, que \"puxa\" o outro."])
callout("caso", ["<b>Caso fictício.</b> Caio xinga a vítima (<b>injúria</b>, menor potencial ofensivo) e, em seguida, furta o carro dela (<b>furto</b>, "
                 "crime comum). Os dois crimes são julgados juntos na <b>Vara Criminal</b>. Mesmo assim, quanto à injúria, Caio tem direito de "
                 "receber a proposta de <b>composição</b> e de <b>transação</b>, como teria no Juizado."])
callout("stf", [
    "<b>ADI 5.264 (2020): o crime pequeno pode sair do Juizado?</b> Discutia-se se a Constituição obrigava que toda infração de menor "
    "potencial ofensivo fosse julgada no Juizado.",
    "O STF decidiu que a competência do Juizado é <b>relativa</b>: é constitucional que, pela conexão ou continência, o crime pequeno seja "
    "julgado em outro juízo, desde que se garantam a <b>transação</b> e a <b>composição dos danos</b>."])
conceito("Ligado a um crime comum, o crime pequeno pode ser julgado na Vara Criminal ou no Júri, mas o réu conserva o direito à "
         "<b>composição</b> e à <b>transação</b> (art. 60, par. único; ADI 5.264).")

flashcards("fc1", [
    ("Qual artigo da Constituição manda criar os Juizados Especiais?",
     "O <b>art. 98, I</b>."),
    ("Quais são os dois objetivos do Juizado Criminal (art. 62)?",
     "<b>Reparar o dano</b> da vítima e aplicar <b>pena não privativa de liberdade</b>."),
    ("Quais os critérios do art. 62?",
     "<b>Oralidade, simplicidade, informalidade, economia processual e celeridade</b>."),
    ("Quem julga os recursos do Juizado Criminal?",
     "A <b>Turma Recursal</b>: três juízes de 1º grau."),
    ("O crime pequeno conexo a um furto é julgado onde? Perde a transação?",
     "No <b>juízo comum</b>, mas <b>não</b> perde a transação nem a composição (art. 60, par. único)."),
    ("A competência do Juizado é absoluta ou relativa, segundo o STF?",
     "<b>Relativa</b> (ADI 5.264)."),
])
