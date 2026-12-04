# -*- coding: utf-8 -*-
# CAPÍTULO IV — TRANSAÇÃO PENAL
opener("IV", "Capítulo IV", "Transação<br/>penal",
       ["Se não houve composição, ou se ela não encerrou o caso, vem o segundo degrau: o <b>MP</b> propõe ao autor do fato cumprir "
        "<b>já</b> uma pena alternativa, como pagar cestas básicas ou prestar serviços, e assim <b>não há processo</b>.",
        "A FGV cobra os requisitos e os impedimentos (os famosos <b>5 anos</b>), o que acontece se o acordo for descumprido (Súmula "
        "Vinculante 35) e quem propõe a transação na ação privada."],
       [("O que é a transação", "c4-conc"), ("Requisitos e impedimentos", "c4-req"), ("A proposta e a homologação", "c4-prop"),
        ("Efeitos e descumprimento", "c4-efe"), ("Flashcards do capítulo", "fc4")],
       "rings", "Cap. IV · Transação penal", "cap4")

# ---------------------------------------------------------------------
H1("O que é a transação", "c4-conc", kicker="Capítulo IV · Lei 9.099/1995, art. 76")
H2("Pena alternativa sem processo", "c4-conc-a", "media")
P("Havendo representação ou tratando-se de crime de ação penal pública incondicionada, não sendo caso de arquivamento, o Ministério "
  "Público poderá propor a <b>aplicação imediata de pena restritiva de direitos ou multa</b>, a ser especificada na proposta (art. 76).")
callout("pal", [
    "<b>Transação</b> quer dizer <b>acordo</b>. Na transação penal, o MP diz: \"em vez de eu te processar, você cumpre agora esta medida "
    "leve\". Se o autor aceitar e cumprir, o caso acaba.",
    "- Não há <b>confissão</b>, nem <b>condenação</b>, nem <b>processo</b>. É um acordo antes mesmo da denúncia.",
    "- <b>Pena restritiva de direitos</b>: prestar serviços à comunidade, pagar uma quantia (prestação pecuniária), limitar o fim de semana."])
callout("ana", [
    "Pense numa <b>multa de trânsito com desconto para pagamento à vista</b>.",
    "- <b>\"Pagar logo e encerrar o assunto\"</b>: é aceitar a transação.",
    "- <b>\"Recorrer e discutir\"</b>: é recusar e enfrentar o processo, correndo o risco de uma condenação.",
    "- <b>\"Pagar não significa admitir a infração\"</b>: a transação não gera reincidência nem antecedentes."])
B("A transação é uma exceção ao <b>princípio da obrigatoriedade</b>: preenchidos os requisitos, o MP deixa de denunciar e propõe o acordo.")
conceito("Transação penal é o acordo pelo qual o autor do fato cumpre <b>de imediato</b> uma pena restritiva de direitos ou multa e, em "
         "troca, <b>não é processado</b>. Não há confissão nem condenação.")

# ---------------------------------------------------------------------
H1("Requisitos e impedimentos", "c4-req", kicker="Capítulo IV · Lei 9.099/1995, art. 76, § 2º")
H2("Quando cabe", "c4-req-a", "media")
N(["A infração é de <b>menor potencial ofensivo</b> (pena máxima até 2 anos ou contravenção).",
   "Não é caso de <b>arquivamento</b>: se o fato é atípico ou não há indício de autoria, arquiva-se; não se propõe acordo.",
   "Nos crimes de ação <b>condicionada</b>, houve <b>representação</b>.",
   "Não há nenhum dos <b>impedimentos</b> do § 2º."])
H2("Os três impedimentos", "c4-req-b", "alta")
table([["Não se admite a proposta se ficar comprovado...", "Em palavras simples"],
       ["<b>I</b> — ter sido o autor da infração <b>condenado</b>, pela prática de <b>crime</b>, à pena <b>privativa de liberdade</b>, por "
        "sentença definitiva", "Já tem condenação definitiva a <b>prisão</b> por <b>crime</b>. Condenação só a multa, ou por contravenção, "
        "não impede"],
       ["<b>II</b> — ter sido o agente beneficiado anteriormente, no prazo de <b>cinco anos</b>, pela aplicação de pena restritiva ou multa, "
        "nos termos deste artigo", "Já fez <b>outra transação</b> nos últimos 5 anos"],
       ["<b>III</b> — não indicarem os antecedentes, a conduta social e a personalidade do agente, bem como os motivos e as circunstâncias, "
        "ser necessária e suficiente a adoção da medida", "O histórico e o caso mostram que o acordo não basta"]],
      [0.6, 0.4])
callout("caso", ["<b>Caso fictício.</b> Tiago responde no Juizado por ameaça. Há dois anos, ele já aceitou uma transação penal por outra ameaça. "
                 "O MP <b>não pode</b> propor nova transação: ele foi beneficiado nos últimos <b>5 anos</b> (art. 76, § 2º, II). Mas, se a pena "
                 "mínima permitir, ainda pode haver suspensão condicional do processo."])
callout("mem", ["Os 5 anos aparecem em três lugares: não se faz nova <b>transação</b> em 5 anos (art. 76, § 2º, II); a transação fica registrada "
                "<b>só</b> para isso (§ 4º); e quem recebeu transação, suspensão do processo ou ANPP nos 5 anos anteriores não recebe "
                "<b>ANPP</b> (CPP, art. 28-A, § 2º, III)."])
H2("Ação privada e crime ambiental", "c4-req-c", "media")
B("Embora o art. 76 fale só em ação pública, o STJ admite a transação também na ação penal <b>privada</b>. Quem a propõe é o <b>querelante</b> "
  "(a vítima), e não o MP; se ele não quiser, o processo segue (STJ, AP 634).")
callout("stf", [
    "<b>STJ, REsp 2.083.823 (5ª Turma, 2025): e o ANPP na ação privada?</b> O querelante ficou inerte e não propôs o acordo de não "
    "persecução penal.",
    "O STJ decidiu que, no <b>ANPP</b>, a inércia ou a recusa injustificada do querelante autoriza o <b>MP</b> a agir. E destacou a "
    "diferença: na <b>transação penal</b>, continua valendo que <b>só o querelante</b> pode propor."], title="O STJ JÁ DECIDIU")
B("<b>Crime ambiental</b> de menor potencial ofensivo: a transação só pode ser proposta se houver <b>prévia composição do dano ambiental</b>, "
  "salvo comprovada impossibilidade (Lei 9.605/1998, art. 27).")
conceito("Cabe transação na infração de menor potencial ofensivo, se não for caso de arquivamento. Impedem: condenação definitiva a "
         "<b>prisão por crime</b>, outra transação nos <b>últimos 5 anos</b> e antecedentes desfavoráveis. Na ação privada, quem propõe é o "
         "<b>querelante</b>.")

# ---------------------------------------------------------------------
H1("A proposta e a homologação", "c4-prop", kicker="Capítulo IV · Lei 9.099/1995, art. 76, §§ 1º, 3º e 5º; Súmula 696 do STF")
H2("Do oferecimento ao aceite", "c4-prop-a", "media")
B("O MP propõe pena <b>restritiva de direitos</b> ou <b>multa</b>. Se a multa for a única pena aplicável, o juiz poderá <b>reduzi-la até a "
  "metade</b> (art. 76, § 1º).")
B("A proposta precisa ser <b>aceita pelo autor do fato e por seu defensor</b> (§ 3º). Depois, o juiz a <b>homologa</b>.")
B("Da sentença que homologa a transação cabe <b>apelação</b>, em 10 dias, à Turma Recursal (§ 5º, com o art. 82).")
callout("cor", [
    "<b>E se o MP se recusar a propor, mesmo presentes os requisitos?</b> O juiz não pode propor no lugar do MP, porque o acordo é do "
    "titular da ação.",
    "- <b>Solução tradicional</b>: o juiz, discordando, remete o caso ao <b>Procurador-Geral</b>, por analogia à Súmula 696 do STF (feita para a "
    "suspensão do processo).",
    "- <b>Solução atual de parte da doutrina</b>: a defesa pede a remessa ao órgão superior do MP, como no ANPP (CPP, art. 28-A, § 14)."])
H2("Quando a transação pode acontecer", "c4-prop-b", "media")
P("O momento natural é a <b>audiência preliminar</b>. Mas, se o caso começou fora do Juizado e, durante o processo, o crime for "
  "<b>desclassificado</b> para um de menor potencial ofensivo, o juiz deve abrir a oportunidade da transação (CPP, art. 383, § 2º).")
callout("caso", ["<b>Caso fictício.</b> Joana é denunciada por usurpação de função pública com vantagem (pena de 2 a 5 anos). Na instrução, fica "
                 "provado que ela não teve vantagem: o crime passa a ser o do caput (3 meses a 2 anos), de menor potencial ofensivo. O juiz "
                 "remete o caso ao Juizado, ou abre ele mesmo a oportunidade de <b>transação</b>."])
B("Segundo o STJ, ocorre <b>preclusão</b> se a proposta de transação ou de suspensão do processo for feita <b>depois da sentença condenatória</b>.")
conceito("O MP propõe; o autor e o defensor aceitam; o juiz homologa, e dessa sentença cabe <b>apelação</b>. Se o MP se recusar sem motivo, "
         "o caso vai ao órgão superior do MP; o juiz não propõe de ofício.")

# ---------------------------------------------------------------------
H1("Efeitos e descumprimento", "c4-efe", kicker="Capítulo IV · Art. 76, §§ 4º e 6º; Súmula Vinculante 35; RE 795.567")
H2("O que a transação não gera", "c4-efe-a", "alta")
table([["A transação...", "Por quê"],
       ["<b>Não</b> gera reincidência", "Fica registrada só para impedir nova transação em 5 anos (art. 76, § 4º)"],
       ["<b>Não</b> aparece na certidão de antecedentes", "Art. 76, § 6º"],
       ["<b>Não</b> tem efeitos civis", "A vítima que quiser indenização ajuíza ação no cível (art. 76, § 6º)"],
       ["<b>Não</b> gera o confisco do art. 91 do CP", "Não há condenação (STF, RE 795.567, 2015)"]],
      [0.45, 0.55])
H2("Se o autor não cumprir", "c4-efe-b", "altissima")
callout("stf", [
    "<b>Súmula Vinculante 35.</b> A homologação da transação penal <b>não faz coisa julgada material</b> e, descumpridas suas cláusulas, "
    "<b>retoma-se a situação anterior</b>, possibilitando-se ao MP a continuidade da persecução penal mediante oferecimento de denúncia ou "
    "requisição de inquérito policial."], title="A SÚMULA VINCULANTE")
callout("pal", ["<b>Não faz coisa julgada material</b> quer dizer que a homologação <b>não encerra o caso de vez</b>. Se o autor não pagar as "
                "cestas ou não prestar os serviços, é como se o acordo nunca tivesse existido: o MP pode <b>denunciar</b>. A pena alternativa "
                "<b>não</b> se converte em prisão."])
callout("caso", ["Imagine que Rafael e Lúcia não fizeram acordo de indenização. Lúcia representou pela lesão leve, e o MP propôs a Rafael "
                 "prestar 2 meses de serviços a uma creche. Ele aceitou, o juiz homologou, mas Rafael não apareceu na creche. O MP "
                 "<b>oferece denúncia</b> pela lesão leve, e o processo começa (Súmula Vinculante 35). Rafael <b>não</b> é preso por ter "
                 "descumprido o acordo."], title="CASO-GUIA · LÚCIA × RAFAEL")
callout("fgv", ["Pegadinha: \"descumprida a transação, converte-se a pena restritiva em privativa de liberdade\". <b>Errado.</b> Não houve condenação "
                "para converter. O caminho é a <b>denúncia</b>."])
conceito("A transação não gera reincidência, antecedentes nem efeitos civis. <b>Descumprida</b>, não vira prisão: retoma-se o caso e o MP "
         "pode <b>denunciar</b> (Súmula Vinculante 35).")

flashcards("fc4", [
    ("O que é transação penal?",
     "Acordo em que o autor cumpre <b>de imediato</b> pena restritiva ou multa e <b>não é processado</b> (art. 76)."),
    ("Condenação anterior só a multa impede a transação?",
     "<b>Não</b>. Impede a condenação definitiva a pena <b>privativa de liberdade</b> por <b>crime</b>."),
    ("Em quanto tempo não se pode fazer nova transação?",
     "<b>5 anos</b> (art. 76, § 2º, II)."),
    ("A transação gera reincidência ou antecedentes?",
     "<b>Não</b> (art. 76, §§ 4º e 6º)."),
    ("Qual recurso contra a sentença que homologa a transação?",
     "<b>Apelação</b>, em 10 dias (art. 76, § 5º)."),
    ("Descumprida a transação, o que acontece?",
     "Retoma-se a situação anterior e o MP pode <b>denunciar</b> (Súmula Vinculante 35)."),
    ("Na ação penal privada, quem propõe a transação?",
     "O <b>querelante</b> (STJ)."),
    ("No crime ambiental, o que se exige antes da transação?",
     "A <b>prévia composição do dano ambiental</b>, salvo impossibilidade (Lei 9.605, art. 27)."),
])
