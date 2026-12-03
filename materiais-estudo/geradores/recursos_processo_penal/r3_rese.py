# -*- coding: utf-8 -*-
# CAPÍTULO III — RECURSO EM SENTIDO ESTRITO
opener("III", "Capítulo III", "Recurso em<br/>sentido estrito",
       ["O recurso em sentido estrito (RESE) ataca decisões <b>interlocutórias</b>, tomadas no meio do caminho do processo, e só "
        "nas hipóteses que a lei lista. A lista principal está no art. 581 do CPP.",
        "A marca do RESE é o <b>juízo de retratação</b>: antes de o recurso subir, o próprio juiz pode mudar a decisão. A FGV cobra o "
        "rol, a pronúncia, a rejeição da denúncia, os prazos de 5 e 2 dias e as súmulas 707 e 709."],
       [("Cabimento: o rol do art. 581", "c3-rol"), ("Decisões que não têm RESE", "c3-nao"), ("Prazos e procedimento", "c3-proc"),
        ("Retratação e efeitos", "c3-efe"), ("As súmulas da rejeição da denúncia", "c3-sum"), ("Flashcards do capítulo", "fc3")],
       "doc", "Cap. III · RESE", "cap3")

# ---------------------------------------------------------------------
H1("Cabimento: o rol do art. 581", "c3-rol", kicker="Capítulo III · CPP, art. 581")
H2("Um rol taxativo", "c3-rol-a", "alta")
P("O RESE só cabe nas hipóteses previstas em lei. O rol do art. 581 é <b>taxativo</b>, embora a jurisprudência admita "
  "<b>interpretação extensiva</b> (por exemplo, a decisão que não recebe o <b>aditamento</b> da denúncia equivale à que não recebe a denúncia).")
callout("pal", [
    "- <b>Decisão interlocutória</b>: tomada no meio do processo, sem encerrá-lo.",
    "- <b>Rol taxativo</b>: lista fechada. Se a decisão não está no art. 581, não cabe RESE.",
    "- <b>Interpretação extensiva</b>: aplicar a palavra da lei a um caso equivalente. <b>Aditamento</b> é o acréscimo que o MP faz à "
    "denúncia já apresentada (um novo réu, um novo fato). Rejeitar o aditamento é, na prática, rejeitar uma denúncia.",
    "- <b>Fiança</b>: valor pago para responder em liberdade. <b>Relaxar o flagrante</b>: soltar porque a prisão em flagrante foi ilegal. "
    "<b>Liberdade provisória</b>: soltar quem foi preso legalmente, porque não precisa ficar preso."])
table([["Inciso", "Cabe RESE da decisão que...", "Incidência"],
       ["<b>I</b>", "<b>Não receber</b> a denúncia ou a queixa", '<font color="#7A1E2A"><b>altíssima</b></font>'],
       ["<b>II</b>", "Concluir pela <b>incompetência</b> do juízo", "alta"],
       ["<b>III</b>", "Julgar procedentes as <b>exceções</b>, salvo a de suspeição", "média"],
       ["<b>IV</b>", "<b>Pronunciar</b> o réu", '<font color="#7A1E2A"><b>altíssima</b></font>'],
       ["<b>V</b>", "Conceder, negar, arbitrar, cassar ou julgar inidônea a <b>fiança</b>; <b>indeferir</b> a preventiva ou <b>revogá-la</b>; "
                    "conceder liberdade provisória ou <b>relaxar</b> o flagrante", '<font color="#7A1E2A"><b>altíssima</b></font>'],
       ["<b>VII</b>", "Julgar <b>quebrada</b> a fiança ou perdido o seu valor", "média"],
       ["<b>VIII</b>", "Decretar a <b>prescrição</b> ou julgar extinta a punibilidade", "alta"],
       ["<b>IX</b>", "<b>Indeferir</b> o pedido de reconhecimento da prescrição ou de outra causa extintiva", "média"],
       ["<b>X</b>", "Conceder ou negar <b>habeas corpus</b>", "alta"],
       ["<b>XIII</b>", "<b>Anular</b> o processo da instrução criminal, no todo ou em parte", "média"],
       ["<b>XIV</b>", "Incluir jurado na lista geral ou dela o excluir", "baixa"],
       ["<b>XV</b>", "<b>Denegar</b> a apelação ou julgá-la <b>deserta</b>", "alta"],
       ["<b>XVI</b>", "Ordenar a suspensão do processo por <b>questão prejudicial</b>", "média"],
       ["<b>XVIII</b>", "Decidir o <b>incidente de falsidade</b>", "baixa"],
       ["<b>XXV</b>", "<b>Recusar homologação</b> ao acordo de não persecução penal (ANPP)", "alta"]],
      [0.11, 0.69, 0.2])
callout("upd", ["Os incisos ligados à <b>execução da pena</b> (sursis, livramento condicional, unificação de penas, medida de segurança, "
                "conversão da multa) estão <b>tacitamente revogados</b> pela LEP: decididas pelo juiz da execução, essas questões desafiam "
                "<b>agravo em execução</b> (art. 197 da LEP). O inciso VI (antiga absolvição sumária) foi revogado em 2008."])
callout("mem", ["Os campeões do RESE: <b>\"Não recebe, Incompetente, Pronuncia, Preso, Prescreve, HC e ANPP\"</b>. Se a questão falar em "
                "rejeição da denúncia, pronúncia, fiança/preventiva/flagrante, extinção da punibilidade, habeas corpus de 1º grau ou "
                "recusa do ANPP, pense em RESE."])
H2("Quando o RESE é da acusação e quando é da defesa", "c3-rol-b", "alta")
B("Repare que o inciso V é desenhado para a <b>acusação</b>: cabe RESE da decisão que <b>indefere</b> ou <b>revoga</b> a preventiva, concede "
  "liberdade provisória ou relaxa o flagrante.")
B("Contra a decisão que <b>decreta</b> a prisão preventiva ou <b>nega</b> a liberdade provisória, a defesa não tem RESE: usa o "
  "<b>habeas corpus</b>.")
callout("caso", ["<b>Caso fictício.</b> O juiz relaxa a prisão em flagrante de Igor, por ilegalidade. O MP discorda: cabe <b>RESE</b> "
                 "(art. 581, V). Dias depois, outro juiz decreta a preventiva de Igor. A defesa discorda: o caminho é o <b>habeas corpus</b>."])
conceito("O RESE cabe contra as decisões listadas no art. 581: <b>não recebimento</b> da denúncia, <b>incompetência</b>, <b>pronúncia</b>, fiança e "
         "liberdade da acusação (inciso V), <b>extinção da punibilidade</b>, <b>habeas corpus</b> de 1º grau e <b>recusa do ANPP</b>. As matérias da "
         "execução foram para o agravo.")

# ---------------------------------------------------------------------
H1("Decisões que não têm RESE", "c3-nao", kicker="Capítulo III · As pegadinhas de cabimento")
H2("Onde o candidato erra", "c3-nao-a", "altissima")
table([["Decisão", "Recurso ou meio", "Por quê"],
       ["<b>Recebe</b> a denúncia", "Irrecorrível; cabe <b>HC</b>", "O art. 581, I, só fala em não receber"],
       ["<b>Decreta</b> a preventiva", "<b>HC</b>", "Não está no art. 581"],
       ["Rejeita a denúncia no <b>JECrim</b>", "<b>Apelação</b>", "Lei 9.099, art. 82"],
       ["<b>Impronúncia</b> / <b>absolvição sumária</b> no júri", "<b>Apelação</b>", "Art. 416"],
       ["Julga <b>improcedente</b> a exceção", "Não cabe RESE; alega-se na apelação ou por HC", "O inciso III só fala em procedentes"],
       ["Julga procedente a exceção de <b>suspeição</b>", "Irrecorrível", "Excluída do inciso III"],
       ["Desclassifica o crime no <b>recebimento</b> da denúncia", "<b>Correição parcial</b> (conforme o regimento local)", "O juiz não pode alterar a capitulação nessa fase"]],
      [0.4, 0.32, 0.28])
callout("fgv", ["A FGV costuma escrever: \"contra a decisão que recebeu a denúncia, cabe recurso em sentido estrito\". <b>Errado.</b> A decisão "
                "que <b>recebe</b> a denúncia é irrecorrível; se não houver justa causa, impetra-se <b>habeas corpus</b> para trancar a ação penal."])
H2("A desclassificação no júri", "c3-nao-b", "alta")
callout("pal", [
    "O júri tem <b>duas fases</b>. Na 1ª, um juiz sozinho decide se o caso vai ou não aos jurados. As quatro saídas possíveis:",
    "- <b>Pronúncia</b>: \"há provas suficientes, o réu vai a julgamento pelos jurados\".",
    "- <b>Impronúncia</b>: \"não há provas suficientes, o réu não vai a julgamento\". O processo acaba, mas pode recomeçar se surgir prova nova.",
    "- <b>Absolvição sumária</b>: \"está provado que o réu é inocente, absolvo já\".",
    "- <b>Desclassificação</b>: \"não é crime doloso contra a vida\" (por exemplo, foi lesão corporal seguida de morte), e o caso vai para um juiz comum."])
B("Na 1ª fase do júri, se o juiz entende que o crime <b>não é doloso contra a vida</b> e remete o processo ao juiz singular (art. 419), "
  "a decisão é de <b>desclassificação</b>, e o recurso é o <b>RESE</b> (art. 581, II: decisão que conclui pela incompetência).")
ill("As quatro saídas da primeira fase do júri", 128, grid_fn(
    ["DECISÃO", "RECURSO"],
    [("Pronúncia (art. 413)", ["vai a plenário", "RESE"]),
     ("Impronúncia (art. 414)", ["encerra sem julgar", "apelação"]),
     ("Absolvição sumária (art. 415)", ["absolve", "apelação"]),
     ("Desclassificação (art. 419)", ["juiz singular", "RESE"])], head_h=26),
    caption="Só a impronúncia e a absolvição sumária vão por apelação (art. 416).")
conceito("Não cabe RESE da decisão que <b>recebe</b> a denúncia nem da que <b>decreta</b> a preventiva: a defesa usa o <b>habeas corpus</b>. No "
         "júri, pronúncia e desclassificação vão por RESE; impronúncia e absolvição sumária, por apelação.")

# ---------------------------------------------------------------------
H1("Prazos e procedimento", "c3-proc", kicker="Capítulo III · CPP, arts. 583, 586 a 588")
H2("Os prazos do RESE", "c3-proc-a", "alta")
table([["Ato", "Prazo", "Base"],
       ["Interposição", "<b>5 dias</b>", "Art. 586"],
       ["Interposição contra a inclusão ou exclusão de jurado da <b>lista geral</b>", "<b>20 dias</b>, da publicação definitiva da lista", "Art. 586, par. único"],
       ["Razões e contrarrazões", "<b>2 dias</b>", "Art. 588"],
       ["Juízo de retratação", "<b>2 dias</b>", "Art. 589"]],
      [0.5, 0.3, 0.2])
ill("A linha do tempo do RESE", 120, steps([
    ("5 dias", "interposição"),
    ("2 dias", "razões"),
    ("2 dias", "contrarrazões"),
    ("Retratação", "juiz: 2 dias"),
    ("Tribunal", "se mantida")]),
    caption="O passo que a apelação não tem é a retratação do próprio juiz.")
H2("Nos próprios autos ou por instrumento", "c3-proc-b", "media")
B("O RESE sobe <b>nos próprios autos</b> quando o processo não precisa continuar em 1º grau: recursos de ofício, não recebimento da denúncia, "
  "procedência de exceções, pronúncia, extinção da punibilidade, habeas corpus e quando não prejudicar o andamento (art. 583).")
B("Nos demais casos, sobe por <b>instrumento</b> (traslado de peças), para que o processo siga em 1º grau.")
callout("pal", ["<b>Subir nos próprios autos</b>: o processo inteiro vai ao tribunal. <b>Subir por instrumento</b>: tiram-se <b>cópias</b> das peças "
                "importantes, que formam um caderno separado e vão ao tribunal, enquanto o processo original fica com o juiz e continua andando."])
callout("low", ["Na pronúncia, o recurso sobe em traslado se, havendo mais de um réu, algum deles se conformar com a decisão ou nem todos "
                "tiverem sido intimados (art. 583, par. único). Detalhe pouco cobrado."])
conceito("RESE: <b>5 dias</b> para interpor (20 na lista de jurados) e <b>2 dias</b> para as razões. Depois das contrarrazões, o juiz tem "
         "2 dias para se retratar ou manter a decisão.")

# ---------------------------------------------------------------------
H1("Retratação e efeitos", "c3-efe", kicker="Capítulo III · CPP, arts. 584 e 589")
H2("O juízo de retratação", "c3-efe-a", "alta")
P("Com a resposta do recorrido, o juiz, em <b>2 dias</b>, <b>reformará ou sustentará</b> o seu despacho (art. 589). É o efeito "
  "<b>regressivo</b> (ou iterativo).")
B("Se o juiz <b>mantém</b> a decisão, o recurso sobe ao tribunal.")
B("Se o juiz <b>reforma</b> a decisão, a parte contrária, agora prejudicada, pode recorrer por <b>simples petição</b>, se a nova decisão "
  "também admitir recurso. Nesse caso, o juiz <b>não pode mais</b> modificá-la (art. 589, par. único).")
callout("ana", [
    "Pense num <b>árbitro de futebol</b> com o VAR.",
    "- <b>\"O time reclama\"</b>: é o RESE.",
    "- <b>\"O árbitro revê o lance e pode mudar a marcação\"</b>: é a retratação.",
    "- <b>\"Se ele muda, o outro time pode reclamar, mas o árbitro não muda de novo\"</b>: a decisão vai ao tribunal por simples petição."])
callout("caso", ["<b>Caso fictício.</b> O juiz rejeita a denúncia contra Júlia. O MP interpõe RESE. No juízo de retratação, o juiz se convence e "
                 "<b>recebe</b> a denúncia. A defesa não pode usar a \"simples petição\" do art. 589, porque a decisão que recebe a denúncia "
                 "é irrecorrível; resta-lhe o <b>habeas corpus</b>."])
H2("Efeito suspensivo", "c3-efe-b", "alta")
P("Em regra, o RESE <b>não tem efeito suspensivo</b>. Tem nos casos do art. 584:")
N(["Perda da <b>fiança</b>.",
   "Concessão de <b>livramento condicional</b> (hoje, matéria do agravo em execução).",
   "Denegação da apelação ou deserção (inciso XV), unificação de penas (XVII) e conversão da multa (XXIV).",
   "O recurso da <b>pronúncia</b> suspende <b>apenas o julgamento</b> em plenário (art. 584, § 2º)."])
callout("upd", [
    "<b>Lei 15.358/2026 (Marco Legal do Combate ao Crime Organizado), de 24/03/2026.</b> Incluiu o <b>§ 4º no art. 584</b>: no RESE do "
    "<b>inciso V</b> do art. 581 (fiança, preventiva, liberdade provisória e relaxamento do flagrante), sem prejuízo da retratação, o "
    "recorrente pode pedir ao <b>tribunal</b>, até o julgamento, efeito <b>suspensivo</b> ou <b>ativo</b> ao recurso, demonstrando a relevância "
    "dos fundamentos, a probabilidade do direito e o risco de dano grave ou de difícil reparação. <b>Efeito suspensivo</b> congela a "
    "decisão recorrida; <b>efeito ativo</b> é o tribunal já conceder, provisoriamente, o que o recorrente pediu.",
    "A lei é anterior ao edital do 48º Exame (21/09/2026), por isso <b>pode ser cobrada</b>. Na prática: o MP, inconformado com o "
    "relaxamento do flagrante, pode pedir ao tribunal que dê efeito ativo ao RESE para restabelecer a prisão."])
callout("corr", ["Antes dessa lei, o MP costumava impetrar <b>mandado de segurança</b> para dar efeito suspensivo ao seu recurso, e o STJ "
                 "não admitia essa via (Súmula 604). Agora o pedido é feito no próprio RESE, nos casos do inciso V."])
conceito("O juiz pode se <b>retratar</b> no RESE; se reformar, a outra parte recorre por simples petição, e ele não muda de novo. Em regra, "
         "o RESE não suspende a decisão; a pronúncia recorrida só suspende o plenário. Desde 2026, no inciso V, pode-se pedir efeito suspensivo ou ativo ao tribunal.")

# ---------------------------------------------------------------------
H1("As súmulas da rejeição da denúncia", "c3-sum", kicker="Capítulo III · Súmulas 707 e 709 do STF")
H2("Contrarrazões do denunciado e efeito do acórdão", "c3-sum-a", "alta")
B("<b>Súmula 707 do STF</b>: constitui <b>nulidade</b> a falta de intimação do denunciado para oferecer <b>contrarrazões</b> ao recurso "
  "interposto da rejeição da denúncia, <b>não a suprindo</b> a nomeação de defensor dativo.")
B("<b>Súmula 709 do STF</b>: salvo quando nula a decisão de primeiro grau, o acórdão que provê o recurso contra a rejeição da denúncia "
  "<b>vale, desde logo, pelo recebimento dela</b>.")
callout("caso", ["<b>Caso fictício.</b> A denúncia contra Leonardo é rejeitada por falta de justa causa. O MP interpõe RESE. Leonardo "
                 "<b>tem de ser intimado</b> para contra-arrazoar, ainda que nem tenha sido citado (Súmula 707). Se o tribunal der provimento, "
                 "o acórdão <b>já vale como recebimento</b> da denúncia, e o processo segue sem nova decisão do juiz (Súmula 709)."])
callout("fgv", ["A exceção da Súmula 709 cai muito: se o tribunal dá provimento porque a decisão de 1º grau era <b>nula</b> (por exemplo, sem "
                "fundamentação), ele devolve os autos para o juiz decidir de novo; aí o acórdão <b>não</b> vale como recebimento."])
conceito("Recorrida a rejeição da denúncia, o denunciado tem de ser intimado para <b>contrarrazões</b> (Súmula 707). Provido o recurso, o "
         "acórdão <b>já recebe</b> a denúncia, salvo se a decisão de 1º grau era nula (Súmula 709).")

flashcards("fc3", [
    ("Cabe RESE da decisão que recebe a denúncia?",
     "<b>Não</b>. É irrecorrível; a defesa usa o <b>habeas corpus</b>."),
    ("Qual o recurso contra a pronúncia? E contra a desclassificação no júri?",
     "<b>RESE</b> nos dois casos (art. 581, IV e II)."),
    ("Quais os prazos do RESE?",
     "<b>5 dias</b> para interpor e <b>2 dias</b> para as razões (arts. 586 e 588)."),
    ("Qual o prazo do RESE contra a lista geral de jurados?",
     "<b>20 dias</b>, da publicação definitiva da lista."),
    ("Se o juiz se retrata no RESE, o que a outra parte pode fazer?",
     "Recorrer por <b>simples petição</b>, se cabível; o juiz não pode mudar de novo."),
    ("O que diz a Súmula 707 do STF?",
     "É nula a falta de intimação do denunciado para <b>contrarrazões</b> ao recurso contra a rejeição da denúncia."),
    ("O que diz a Súmula 709 do STF?",
     "O acórdão que provê o recurso contra a rejeição <b>vale pelo recebimento</b>, salvo nulidade da decisão de 1º grau."),
    ("Qual recurso contra a recusa de homologação do ANPP?",
     "<b>RESE</b> (art. 581, XXV)."),
    ("O que a Lei 15.358/2026 mudou no RESE?",
     "Permite pedir ao tribunal efeito <b>suspensivo ou ativo</b> no RESE do inciso V (art. 584, § 4º)."),
])
