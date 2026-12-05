# -*- coding: utf-8 -*-
# CAPÍTULO IV — PRIVACIDADE, DOMICÍLIO E SIGILOS
opener("IV", "Capítulo IV", "Domicílio, privacidade<br/>e sigilos",
       ["A casa é o lugar onde a pessoa pode ser ela mesma sem ser observada. A Constituição a chama de \"asilo inviolável\" e só "
        "admite a entrada sem consentimento em situações muito precisas.",
        "Junto com o domicílio, a FGV cobra os sigilos (correspondência, dados, telefone, bancário) e o que uma CPI pode ou não fazer."],
       [("O que é \"casa\"", "c4-casa"), ("Quando se pode entrar sem consentimento", "c4-ent"),
        ("Intimidade, vida privada e proteção de dados", "c4-int"), ("Os sigilos e a interceptação telefônica", "c4-sig"),
        ("O que a CPI pode e não pode fazer", "c4-cpi"), ("Flashcards do capítulo", "fc4")],
       "house", "Cap. IV · Domicílio e sigilos", "cap4")

# ---------------------------------------------------------------------
H1("O que é \"casa\"", "c4-casa", kicker="Capítulo IV · Art. 5º, XI")
H2("Um conceito mais amplo que a residência", "c4-casa-a", "alta")
P("\"A casa é asilo inviolável do indivíduo, ninguém nela podendo penetrar sem consentimento do morador, salvo em caso de "
  "flagrante delito ou desastre, ou para prestar socorro, ou, durante o dia, por determinação judicial\" (art. 5º, XI).")
P("Para o STF, \"casa\" não é só a residência. É <b>qualquer compartimento habitado ou de uso privado</b>, onde a pessoa exerce "
  "atividade pessoal ou profissional não aberta ao público.")
table([["É \"casa\" (protegida)", "Não é \"casa\""],
       ["Residência, inclusive a parte do quintal fechada", "Bar, restaurante ou loja na parte <b>aberta ao público</b>"],
       ["<b>Quarto de hotel</b> ou de motel ocupado", "Quarto de hotel <b>desocupado</b>"],
       ["<b>Escritório</b> de advocacia ou de contabilidade, consultório médico", "Veículo em via pública (a regra é a da busca pessoal)"],
       ["Parte privada de um estabelecimento comercial (o escritório nos fundos da loja)", "Terreno baldio ou imóvel abandonado"],
       ["Barraco, trailer ou barco usado como moradia", "Área comum aberta de um condomínio, sem uso privativo"]],
      [0.5, 0.5])
callout("ex", ["O fiscal da Receita ou da vigilância sanitária <b>não pode</b> entrar na parte privada de uma empresa, como o escritório "
               "da contabilidade, sem consentimento ou ordem judicial. A fiscalização administrativa também está submetida ao art. 5º, XI."])
conceito("\"Casa\" é todo espaço <b>privado</b> onde a pessoa mora ou trabalha sem estar aberta ao público: a residência, o quarto de "
         "hotel ocupado, o escritório, o consultório.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Casa</b>, para a Constituição, é qualquer espaço <b>fechado e ocupado</b> por alguém para morar ou trabalhar, onde o público não entra livremente. Exemplo: o quarto de hotel ocupado, o escritório do advogado e o consultório são \"casa\"; o saguão do hotel, não."])
H1("Quando se pode entrar sem consentimento", "c4-ent", kicker="Capítulo IV · As quatro exceções")
H2("Dia e noite", "c4-ent-a", "altissima")
P("É o ponto mais cobrado do tema. Das quatro exceções, três valem <b>a qualquer hora</b>; só a ordem judicial está limitada ao <b>dia</b>.")
ill("Quem pode entrar, e quando", 150, grid_fn(
    ["DE DIA", "À NOITE"],
    [("Com consentimento do morador", [True, True]),
     ("Flagrante delito", [True, True]),
     ("Desastre (incêndio, desabamento)", [True, True]),
     ("Para prestar socorro", [True, True]),
     ("Determinação judicial (mandado)", [True, False])], head_h=24),
    caption="Art. 5º, XI. A ordem judicial é a única exceção limitada ao período diurno.")
B("<b>O que é \"dia\"?</b> A Constituição não diz. A doutrina tradicional usa o critério físico (da aurora ao crepúsculo) ou o "
  "cronológico (das 6h às 18h). A Lei de Abuso de Autoridade (Lei 13.869/2019, art. 22, § 1º, III) pune quem cumpre mandado de "
  "busca e apreensão domiciliar <b>depois das 21h ou antes das 5h</b>; muitos autores passaram a usar esse intervalo.")
B("Mandado cumprido de dia pode <b>continuar à noite</b>, se a diligência começou durante o dia.")
B("A ordem precisa ser <b>judicial</b>: delegado, promotor, CPI ou autoridade administrativa não podem determinar a entrada "
  "(<b>cláusula de reserva de jurisdição</b>).")
callout("pal", ["Sem o consentimento do morador, só se entra: em <b>flagrante delito</b>, em <b>desastre</b> ou para <b>prestar socorro</b>, a qualquer hora; ou por <b>ordem judicial</b>, só <b>durante o dia</b>. Exemplo: com mandado de busca, a polícia chega às 23h; precisa esperar o amanhecer."])
H2("O flagrante e as fundadas razões", "c4-ent-b", "alta")
callout("stf", [
    "<b>RE 603.616, Tema 280 (2015): a entrada sem mandado por suspeita de tráfico.</b> Policiais entraram numa casa sem mandado, à "
    "noite, porque suspeitavam que lá havia drogas guardadas. Como o tráfico na modalidade \"guardar\" é crime permanente, havia "
    "flagrante. A defesa sustentou que a entrada foi ilegal.",
    "O STF fixou que a entrada forçada sem mandado, <b>mesmo à noite</b>, só é lícita quando amparada em <b>fundadas razões</b>, "
    "<b>justificadas depois</b>, que indiquem que dentro da casa ocorre <b>situação de flagrante</b>. Se a justificativa não se "
    "sustentar, o agente responde disciplinar, civil e penalmente, e as provas obtidas são <b>nulas</b>. A mera denúncia anônima "
    "ou a fuga ao ver a polícia, isoladamente, não bastam, segundo a jurisprudência do STJ."])
callout("caso", [
    "<i>Caso fictício.</i> Às 23h, a polícia recebe uma ligação anônima dizendo que há armas na casa de Joana. Os policiais arrombam a "
    "porta e encontram as armas.",
    "A entrada é <b>ilícita</b>: não havia mandado (que, de qualquer forma, não poderia ser cumprido à noite) nem <b>fundadas razões</b> "
    "de flagrante, só uma denúncia anônima. As armas são prova ilícita (art. 5º, LVI). Se, ao contrário, os policiais ouvissem gritos "
    "de socorro, poderiam entrar a qualquer hora."])
conceito("A casa só pode ser invadida sem consentimento em <b>flagrante, desastre ou socorro</b>, a qualquer hora, ou com <b>ordem "
         "judicial, de dia</b>. No flagrante, a polícia precisa de <b>fundadas razões</b> prévias, justificadas depois.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Fundadas razões</b> são indícios concretos, explicados depois por escrito, de que há um crime acontecendo dentro da casa (STF, Tema 280). Uma denúncia anônima ou o nervosismo do morador, sozinhos, não bastam. Exemplo: o policial que entra só porque o suspeito correu para dentro de casa produz prova ilícita."])
H1("Intimidade, vida privada e proteção de dados", "c4-int", kicker="Capítulo IV · Art. 5º, X e LXXIX")
H2("O direito de ser deixado em paz", "c4-int-a", "media")
B("São invioláveis a <b>intimidade</b>, a <b>vida privada</b>, a <b>honra</b> e a <b>imagem</b> das pessoas, assegurado o direito a "
  "<b>indenização</b> pelo dano material ou moral decorrente da sua violação (X).")
B("<b>Intimidade</b> é o círculo mais íntimo (segredos, saúde, sexualidade); <b>vida privada</b> é o círculo das relações familiares e "
  "de amizade. A pessoa pública tem a privacidade reduzida no que se relaciona à sua função, mas não eliminada.")
B("Desde a EC 115/2022, é direito fundamental a <b>proteção dos dados pessoais</b>, inclusive nos meios digitais (LXXIX), e compete "
  "à <b>União</b> legislar sobre o tema (art. 22, XXX).")
callout("ex", ["Uma rede social divulga a foto de uma pessoa comum, sem autorização, para fins comerciais. Há dano à <b>imagem</b>, "
               "indenizável independentemente de prova do prejuízo (Súmula 403 do STJ)."])
conceito("Intimidade, vida privada, honra e imagem são invioláveis, e a sua violação gera <b>indenização</b>. Desde 2022, a "
         "<b>proteção de dados pessoais</b> é direito fundamental expresso.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Intimidade</b> é o círculo mais fechado (segredos, saúde, sexualidade); <b>vida privada</b> é o círculo das relações familiares e de amizade. A <b>proteção de dados pessoais</b> virou direito fundamental expresso (art. 5º, LXXIX). Exemplo: a farmácia que vende a lista dos remédios comprados por cada cliente viola esse direito."])
H1("Os sigilos e a interceptação telefônica", "c4-sig", kicker="Capítulo IV · Art. 5º, XII")
H2("A regra e a única exceção expressa", "c4-sig-a", "altissima")
P("\"É inviolável o sigilo da <b>correspondência</b> e das <b>comunicações telegráficas</b>, de <b>dados</b> e das <b>comunicações "
  "telefônicas</b>, salvo, <b>no último caso</b>, por <b>ordem judicial</b>, nas hipóteses e na forma que a lei estabelecer para fins "
  "de <b>investigação criminal ou instrução processual penal</b>\" (art. 5º, XII).")
ill("A interceptação telefônica exige quatro requisitos", 112, flow_fn([
    ("Ordem judicial", "nunca de delegado, promotor ou CPI", False),
    ("Previsão em lei", "Lei 9.296/1996", False),
    ("Fim penal", "investigação criminal ou instrução processual penal", False),
    ("Último recurso", "só se a prova não puder ser feita por outros meios", True)]))
B("A interceptação <b>não</b> é admitida em processo civil, trabalhista ou administrativo como meio de produção originária. Mas a "
  "prova colhida licitamente no processo penal pode ser <b>emprestada</b> ao processo administrativo disciplinar (Súmula 591 do STJ).")
B("<b>Gravação</b> de conversa feita por um dos interlocutores, sem conhecimento do outro, é <b>lícita</b>, em regra (Tema 237 do STF), "
  "porque não há terceiro interceptando. Interceptação é a captação feita por <b>terceiro</b>.")
B("O sigilo de correspondência também não é absoluto: o STF admite a interceptação da correspondência de <b>presos</b> pela "
  "administração penitenciária, em casos excepcionais, por razões de segurança.")
callout("pal", ["<b>Interceptação</b> é ouvir a conversa <b>enquanto</b> ela acontece, sem que os interlocutores saibam. Só pode haver com <b>ordem judicial</b>, nas hipóteses da <b>lei</b>, para <b>investigação criminal ou processo penal</b>. Exemplo: o juiz não pode autorizar grampo para descobrir bens numa ação de divórcio; pode numa investigação de tráfico."])
H2("Sigilo bancário e fiscal", "c4-sig-b", "alta")
table([["Quem", "Pode quebrar o sigilo bancário?", "Base"],
       ["<b>Juiz</b>", "Sim", "LC 105/2001"],
       ["<b>CPI</b>", "Sim, por decisão fundamentada (poderes de investigação próprios das autoridades judiciais)", "Art. 58, § 3º, da CF"],
       ["<b>Receita Federal</b> e fiscos", "Sim, em procedimento fiscal, sem ordem judicial: há transferência do sigilo, que continua protegido", "RE 601.314 (Tema 225); ADIs 2.390 e outras"],
       ["<b>Ministério Público</b>", "Não diretamente; mas pode receber relatórios do antigo COAF/UIF e da Receita sem autorização judicial", "RE 1.055.941 (Tema 990)"],
       ["<b>Polícia</b> (delegado)", "Não, sem ordem judicial", "LC 105/2001"]],
      [0.2, 0.55, 0.25])
conceito("Os sigilos são a regra. A <b>interceptação telefônica</b> é a exceção expressa: exige <b>ordem judicial</b>, <b>lei</b> e fim "
         "<b>penal</b>. A gravação por um dos interlocutores é lícita. O sigilo bancário pode ser quebrado pelo juiz e pela CPI, e "
         "transferido ao fisco.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Sigilo bancário</b> protege os dados da conta; <b>sigilo fiscal</b>, as informações dadas à Receita. A <b>Receita Federal</b> pode obter dados bancários <b>sem ordem judicial</b> (STF); a <b>CPI</b> pode quebrar os sigilos por decisão fundamentada; a <b>polícia</b> e o <b>MP</b> precisam, em regra, de ordem judicial. Exemplo: o delegado pede ao juiz a quebra do sigilo bancário do suspeito."])
H1("O que a CPI pode e não pode fazer", "c4-cpi", kicker="Capítulo IV · Art. 58, § 3º, e reserva de jurisdição")
H2("Poderes de investigação, não de julgamento", "c4-cpi-a", "alta")
P("A CPI tem \"poderes de investigação próprios das autoridades judiciais\" (art. 58, § 3º). Mas há atos que a Constituição reserva "
  "<b>exclusivamente ao juiz</b>: é a <b>cláusula de reserva de jurisdição</b>.")
ill("A CPI pode?", 182, grid_fn(
    ["PODE?", "OBSERVAÇÃO"],
    [("Quebrar sigilo bancário, fiscal e de dados", [True, "decisão fundamentada"]),
     ("Acessar registros de ligações (dados)", [True, "quem ligou, quando, quanto tempo"]),
     ("Convocar testemunhas e investigados", [True, "eles podem ficar em silêncio"]),
     ("Interceptação telefônica (escuta)", [False, "só o juiz, em processo penal"]),
     ("Busca e apreensão domiciliar", [False, "só o juiz (art. 5º, XI)"]),
     ("Decretar prisão", [False, "só em flagrante"]),
     ("Bloquear bens ou condenar", [False, "não julga ninguém"])], head_h=24),
    caption="A diferença que mais cai: a CPI pode obter os registros das ligações, mas não pode ouvir o conteúdo delas.")
callout("mem", ["Na CPI, lembre da palavra <b>\"pode ver, não pode ouvir\"</b>: vê os <b>dados</b> (extratos, registros de ligações), mas "
                "não <b>ouve</b> as conversas (interceptação), não <b>entra</b> na casa (busca) e não <b>prende</b> (salvo flagrante)."])
conceito("A CPI investiga como um juiz, mas não faz o que a Constituição reserva só ao juiz: <b>interceptar telefones, entrar em casas "
         "e prender</b>, salvo flagrante. Ela pode quebrar sigilos bancário, fiscal e de dados, com fundamentação.")

flashcards("fc4", [
    ("Escritório de advocacia e quarto de hotel ocupado são \"casa\"?",
     "<b>Sim.</b> São espaços privados protegidos pelo art. 5º, XI."),
    ("Em quais hipóteses se entra na casa à noite sem consentimento?",
     "<b>Flagrante</b>, <b>desastre</b> e <b>socorro</b>. Ordem judicial, só <b>de dia</b>."),
    ("O delegado pode autorizar a entrada em uma casa?",
     "<b>Não.</b> Só o <b>juiz</b> (reserva de jurisdição)."),
    ("O que exige a entrada da polícia sem mandado por suspeita de crime permanente?",
     "<b>Fundadas razões</b> de flagrante, justificadas depois (Tema 280)."),
    ("A interceptação telefônica é possível em processo civil?",
     "<b>Não</b> como produção originária: só para <b>investigação criminal ou instrução processual penal</b>."),
    ("Gravar a própria conversa sem avisar o outro é lícito?",
     "Em regra, <b>sim</b>: é gravação, não interceptação (Tema 237)."),
    ("A Receita pode acessar dados bancários sem ordem judicial?",
     "<b>Sim</b>, em procedimento fiscal (LC 105/2001; Tema 225)."),
    ("A CPI pode determinar interceptação telefônica?",
     "<b>Não.</b> Pode quebrar o sigilo dos <b>registros</b>, mas não ouvir as conversas."),
])
