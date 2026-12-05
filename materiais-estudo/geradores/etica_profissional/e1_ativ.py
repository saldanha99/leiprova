# -*- coding: utf-8 -*-
# CAPÍTULO I — ATIVIDADE DE ADVOCACIA E MANDATO
opener("I", "Capítulo I", "Atividade<br/>e mandato",
       ["Antes de falar de ética, é preciso saber o que só o advogado pode fazer e como nasce, funciona e termina a relação com "
        "o cliente. É o ponto de partida da matéria.",
        "A FGV cobra os atos privativos (e as exceções em que não se precisa de advogado), a atuação sem procuração em caso de "
        "urgência, a renúncia com o prazo de 10 dias e as regras do Código de Ética sobre o mandato."],
       [("Os atos privativos de advogado", "c1-priv"), ("O estagiário", "c1-est"), ("A procuração e a urgência", "c1-proc"),
        ("A relação com o cliente", "c1-cli"), ("Como o mandato termina", "c1-fim"), ("Flashcards do capítulo", "fc1")],
       "scales", "Cap. I · Atividade e mandato", "cap1")

# ---------------------------------------------------------------------
H1("Os atos privativos de advogado", "c1-priv", kicker="Capítulo I · EAOAB, arts. 1º a 4º")
H2("Só o advogado pode", "c1-priv-a", "alta")
P("O art. 1º do Estatuto diz quais são as <b>atividades privativas</b> de advocacia, isto é, as que só um inscrito na OAB pode exercer:")
N(["A <b>postulação</b> a órgão do Poder Judiciário e aos juizados especiais: pedir ao juiz em nome de alguém.",
   "As atividades de <b>consultoria, assessoria e direção jurídicas</b>."])
B("Os <b>atos e contratos constitutivos de pessoas jurídicas</b> só podem ser registrados se tiverem o <b>visto de um advogado</b> "
  "(art. 1º, § 2º). A exceção são as microempresas e as empresas de pequeno porte (Lei Complementar 123/2006, art. 9º, § 2º).")
B("É vedada a divulgação de advocacia <b>em conjunto com outra atividade</b> (art. 1º, § 3º). O tema volta no Capítulo II, na publicidade.")
B("A advocacia é <b>indispensável à administração da justiça</b> (CF, art. 133; EAOAB, art. 2º). No seu ministério privado, o "
  "advogado presta serviço público e exerce função social. Desde a Lei 14.365/2022, o art. 2º-A diz também que o advogado pode "
  "contribuir com o processo legislativo e a elaboração de normas.")
callout("ana", [
    "Pense no advogado como o <b>único com a chave do fórum</b>.",
    "- <b>\"A chave\"</b> é a <b>capacidade postulatória</b>: o poder de pedir ao juiz. A parte tem o direito; quem fala por ela é o advogado.",
    "- <b>\"As portas sem tranca\"</b> são as exceções em que a própria pessoa pode entrar sozinha: o habeas corpus, os juizados "
    "até 20 salários mínimos e a Justiça do Trabalho."])
callout("pal", ["<b>Ato privativo</b> é o que <b>só o advogado</b> pode fazer: <b>postular</b> em juízo (pedir ao juiz em nome de alguém) e dar <b>consultoria, assessoria e direção jurídicas</b>. Exemplo: o contador que redige e assina, em nome do cliente, uma petição ao juiz pratica ato privativo de advogado."])
H2("Onde não se precisa de advogado", "c1-priv-b", "alta")
table([["Situação", "Precisa de advogado?", "Fundamento"],
       ["Impetrar <b>habeas corpus</b>", "<b>Não</b>, em qualquer instância ou tribunal", "EAOAB, art. 1º, § 1º"],
       ["Juizado Especial Cível, causa de <b>até 20 salários mínimos</b>, 1º grau", "<b>Não</b> (acima disso, sim; no recurso, sempre)", "Lei 9.099/1995, arts. 9º e 41"],
       ["Juizado Especial Federal, 1º grau", "<b>Não</b>", "Lei 10.259/2001, art. 10; STF, ADI 3168"],
       ["Reclamação trabalhista (<i>jus postulandi</i>)", "<b>Não</b>, até o TRT; no TST, ação rescisória, cautelar e MS, sim", "CLT, art. 791; Súmula 425 do TST"],
       ["Revisão criminal", "<b>Não</b>; o próprio condenado pode pedir", "CPP, art. 623"],
       ["Ação de alimentos, pedido inicial", "<b>Não</b>, para iniciar", "Lei 5.478/1968, art. 2º"]],
      [0.42, 0.3, 0.28])
callout("stf", [
    "<b>ADI 1127 (2006): a palavra \"qualquer\".</b> O texto original do art. 1º, I, dizia que era privativa a postulação a "
    "<b>\"qualquer\"</b> órgão do Judiciário. Associações de magistrados questionaram o Estatuto inteiro.",
    "O STF declarou <b>inconstitucional</b> a palavra \"qualquer\": a lei pode criar situações em que a parte atua sem advogado, "
    "como nos juizados e na Justiça do Trabalho. O mesmo julgamento derrubou outros trechos do Estatuto, que aparecem ao longo do guia."])
callout("pal", ["Há casos em que a parte pode ir sozinha à Justiça: o <b>habeas corpus</b>, a <b>Justiça do Trabalho</b> (nas Varas e TRTs) e os <b>Juizados Especiais Cíveis</b> em causas de até <b>20 salários mínimos</b>. Exemplo: o consumidor que cobra R$ 3.000 de uma loja pode ir ao Juizado sem advogado."])
H2("Atos nulos", "c1-priv-c", "media")
P("São <b>nulos</b> os atos privativos praticados por quem não é inscrito na OAB. Também são nulos os atos praticados por advogado "
  "<b>impedido</b> (no âmbito do impedimento), <b>suspenso</b>, <b>licenciado</b> ou que passou a exercer atividade "
  "<b>incompatível</b> (art. 4º e parágrafo único). E quem não é advogado e pratica esses atos comete contravenção penal de "
  "exercício ilegal da profissão.")
callout("fgv", ["A FGV gosta do advogado <b>suspenso</b> que assina uma petição durante a suspensão: o ato é <b>nulo</b> e ele "
                "ainda comete nova infração (art. 34, I: exercer a profissão quando impedido)."])
conceito("Postular em juízo e prestar consultoria, assessoria e direção jurídicas são atos <b>privativos</b> do inscrito na OAB. "
         "A lei pode dispensar o advogado (habeas corpus, juizados, Justiça do Trabalho); fora disso, o ato de quem não pode advogar é <b>nulo</b>.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Nulo</b> é o ato que <b>não vale</b>. São nulos os atos privativos praticados por quem <b>não é inscrito</b> na OAB ou por advogado <b>impedido, suspenso, licenciado</b> ou que exerça atividade <b>incompatível</b>. Exemplo: a contestação assinada por advogado suspenso é nula."])
H1("O estagiário", "c1-est", kicker="Capítulo I · EAOAB, arts. 3º e 9º; RG, art. 29")
H2("O que o estagiário pode fazer", "c1-est-a", "media")
P("O estagiário inscrito na OAB pode praticar os atos de advogado <b>em conjunto</b> com o advogado e <b>sob a responsabilidade "
  "deste</b> (art. 3º, § 2º). Sozinho, pode apenas alguns atos simples (RG, art. 29):")
N(["Retirar e devolver autos em cartório, assinando a carga.",
   "Obter certidões de peças ou autos de processos em curso ou findos.",
   "Assinar petições de juntada de documentos a processos judiciais ou administrativos.",
   "Praticar atos extrajudiciais, quando receber autorização ou substabelecimento do advogado."])
callout("caso", ["<b>Caso fictício.</b> Júlia, estagiária inscrita, assina sozinha uma contestação porque o advogado viajou. "
                 "A contestação é ato privativo que ela só pode praticar em conjunto com o advogado: comete a infração do "
                 "art. 34, <b>XXIX</b> (ato excedente de sua habilitação), punida com <b>censura</b>."])
callout("mem", ["Estágio: <b>2 anos</b>, nos últimos anos do curso (art. 9º, § 1º). O aluno que exerce atividade <b>incompatível</b> "
                "pode frequentar o estágio da faculdade para aprender, mas <b>não pode se inscrever</b> na OAB como estagiário (§ 3º)."])
conceito("O estagiário atua <b>junto com o advogado e sob a responsabilidade dele</b>; sozinho, só os atos simples do art. 29 do RG. "
         "Passar disso é infração (art. 34, XXIX), punida com censura.")

# ---------------------------------------------------------------------
callout("pal", ["O <b>estagiário</b> atua <b>junto com o advogado</b> e sob a responsabilidade dele. Sozinho, só pode <b>retirar e devolver autos</b>, obter <b>certidões</b> e assinar petições de <b>juntada de documentos</b>. Exemplo: o estagiário pode ir ao cartório buscar uma certidão, mas não pode assinar sozinho uma contestação."])
H1("A procuração e a urgência", "c1-proc", kicker="Capítulo I · EAOAB, art. 5º; CPC, art. 104")
H2("Atuar sem procuração", "c1-proc-a", "altissima")
P("O advogado postula, em juízo ou fora dele, fazendo prova do <b>mandato</b>, que é a procuração (art. 5º). Mas há uma porta "
  "de emergência:")
callout("key", ["Afirmando <b>urgência</b>, o advogado pode atuar sem procuração, obrigando-se a apresentá-la no prazo de <b>15 dias</b>, "
                "prorrogável por <b>igual período</b> (art. 5º, § 1º). São, no máximo, 30 dias."])
ill("O relógio da urgência", 120, steps([
    ("Atua sem procuração", "afirma a urgência no próprio ato"),
    ("15 dias", "prazo para juntar a procuração"),
    ("+ 15 dias", "prorrogação por igual período"),
    ("Sem procuração", "no CPC, o ato não ratificado é ineficaz")]))
B("O CPC tem regra parecida: o advogado pode atuar sem procuração para evitar <b>preclusão, decadência ou prescrição</b> ou para "
  "praticar ato considerado urgente, e deve exibir a procuração em 15 dias, prorrogáveis por mais 15 por despacho do juiz (art. 104). "
  "O ato não ratificado é <b>ineficaz</b> em relação àquele em nome de quem foi praticado.")
callout("caso", ["<b>Caso fictício.</b> Na sexta à noite, a mãe de Pedro, preso em flagrante, pede ao advogado Rui que entre com um "
                 "pedido de liberdade. Pedro não assinou procuração. Rui pode atuar afirmando a urgência e terá 15 dias, prorrogáveis "
                 "por mais 15, para juntar o instrumento. Se fosse um habeas corpus, nem precisaria de procuração, porque qualquer "
                 "pessoa pode impetrá-lo."])
callout("pal", ["<b>Procuração</b> é o documento que prova que o cliente escolheu aquele advogado. Em caso de <b>urgência</b>, o advogado pode agir sem ela, comprometendo-se a apresentá-la em <b>15 dias</b>, prorrogáveis por mais 15. Exemplo: o cliente é preso na sexta à noite; o advogado impetra o pedido de liberdade e junta a procuração depois."])
H2("Os poderes da procuração", "c1-proc-b", "media")
B("A procuração para o <b>foro em geral</b> habilita o advogado a praticar <b>todos os atos judiciais</b>, em qualquer juízo ou instância, "
  "salvo os que exijam <b>poderes especiais</b> (art. 5º, § 2º).")
B("Pelo CPC, exigem poderes especiais: receber citação, confessar, reconhecer a procedência do pedido, transigir, desistir, renunciar "
  "ao direito, receber, dar quitação, firmar compromisso e assinar declaração de hipossuficiência (art. 105).")
B("A <b>consultoria e a assessoria</b> jurídicas podem ser feitas de forma verbal ou escrita e <b>independem de procuração</b> ou de "
  "contrato de honorários formalizado (art. 5º, § 4º, incluído pela Lei 14.365/2022).")
B("A procuração é outorgada <b>ao advogado</b>, pessoa física, e não à sociedade; mas deve indicar a sociedade de que ele faça parte "
  "(art. 15, § 3º).")
callout("pal", ["A procuração <b>para o foro em geral</b> serve para quase todos os atos do processo. Alguns exigem <b>poderes especiais</b>, escritos expressamente: receber citação, <b>confessar</b>, <b>transigir</b> (fazer acordo), desistir, renunciar ao direito, <b>receber e dar quitação</b>. Exemplo: sem poder especial, o advogado não pode receber o dinheiro do acordo em nome do cliente."])
H2("Procuração de quem já tem advogado", "c1-proc-c", "alta")
P("O advogado <b>não deve aceitar procuração</b> de quem já tenha patrono constituído <b>sem prévio conhecimento deste</b>, salvo por "
  "motivo plenamente justificável ou para adotar <b>medidas judiciais urgentes e inadiáveis</b> (CED, art. 14).")
callout("fgv", ["Pegadinha clássica: a FGV diz que o novo advogado precisa da <b>autorização</b> do colega. Errado: basta o "
                "<b>prévio conhecimento</b>. O cliente é livre para trocar de advogado; o colega antigo só precisa saber."])
conceito("Sem procuração, o advogado só atua em <b>urgência</b>, e deve juntá-la em <b>15 dias, prorrogáveis por mais 15</b>. A procuração "
         "para o foro em geral vale para todos os atos, salvo os de poderes especiais; e para assumir causa de colega basta dar-lhe "
         "<b>conhecimento prévio</b>.")

# ---------------------------------------------------------------------
callout("pal", ["Se o cliente já tem advogado, o novo profissional deve <b>avisar o colega</b> antes de aceitar a causa, salvo motivo justificável ou para tomar <b>medidas urgentes</b>. Exemplo: Maria quer trocar de advogado no meio do processo; o novo advogado comunica ao anterior antes de assumir."])
H1("A relação com o cliente", "c1-cli", kicker="Capítulo I · CED, arts. 9º a 26")
H2("Confiança, informação e independência", "c1-cli-a", "alta")
B("O advogado deve informar o cliente, de forma <b>clara e inequívoca</b>, sobre os <b>riscos</b> da pretensão e as consequências da "
  "demanda (CED, art. 9º).")
B("A relação se baseia na <b>confiança recíproca</b>. Se o advogado sentir que ela falta, deve dizer isso ao cliente e, persistindo a "
  "dúvida, substabelecer ou renunciar (art. 10).")
B("O advogado é <b>patrono</b> da parte: define a estratégia que lhe pareça mais adequada, sem se subordinar a intenções contrárias "
  "do cliente, mas procurando esclarecê-lo (art. 11).")
B("É <b>direito e dever</b> do advogado assumir a <b>defesa criminal</b>, sem considerar sua própria opinião sobre a culpa do acusado (art. 23).")
B("O advogado não é obrigado a aceitar outros advogados que o cliente queira impor na causa (art. 24) e não pode funcionar no mesmo "
  "processo, ao mesmo tempo, como <b>patrono e preposto</b> do cliente (art. 25).")
callout("ana", [
    "Pense no <b>médico e no paciente</b>.",
    "- <b>\"O paciente\"</b> escolhe ser operado ou não: é o cliente, que decide sobre o seu direito (aceitar acordo, desistir).",
    "- <b>\"O cirurgião\"</b> escolhe a técnica: é o advogado, que define a estratégia técnica, sem obedecer a ordens erradas.",
    "Se a confiança acaba, o médico encaminha o paciente a outro colega: é o substabelecimento ou a renúncia."])
H2("Substabelecimento", "c1-cli-b", "alta")
table([["Tipo", "O que acontece", "Regra"],
       ["<b>Com reserva de poderes</b>", "O advogado original continua na causa e divide com o colega", "Ato pessoal do advogado; o substabelecido ajusta antes seus honorários com o substabelecente (CED, art. 26, § 2º)"],
       ["<b>Sem reserva de poderes</b>", "O advogado original sai da causa e transfere tudo", "Exige <b>prévio e inequívoco conhecimento do cliente</b> (CED, art. 26, § 1º)"]],
      [0.22, 0.34, 0.44])
callout("mem", ["O substabelecido <b>com reserva</b> não pode cobrar honorários do cliente <b>sem a intervenção</b> de quem lhe "
                "substabeleceu (EAOAB, art. 26). A sucumbência é dividida na proporção do trabalho de cada um, ou como combinarem "
                "(CED, art. 51, § 1º)."])
callout("pal", ["<b>Substabelecer</b> é passar os poderes a outro advogado. <b>Com reserva</b>: o advogado original <b>continua</b> no caso, e não precisa avisar o cliente. <b>Sem reserva</b>: ele <b>sai</b> do caso, e o cliente precisa saber antes, de forma inequívoca. Exemplo: Paulo substabelece com reserva a Lúcia só para a audiência de amanhã."])
H2("Conflito de interesses", "c1-cli-c", "altissima")
B("Advogados da <b>mesma sociedade</b>, ou reunidos em caráter permanente para cooperação recíproca, <b>não podem</b> representar clientes "
  "com interesses opostos, em juízo ou fora dele (CED, art. 19; EAOAB, art. 15, § 6º).")
B("Surgindo conflito entre dois clientes do mesmo advogado e não sendo possível harmonizá-los, ele deve <b>optar por um dos mandatos</b> "
  "e renunciar aos demais, sempre resguardando o sigilo (CED, art. 20).")
B("Ao atuar <b>contra ex-cliente</b> ou ex-empregador, o advogado pode fazê-lo, mas deve <b>resguardar o sigilo</b> do que soube na "
  "relação anterior (CED, art. 21).")
B("O advogado deve se abster de patrocinar causa contrária à <b>validade de ato jurídico</b> em cuja formação tenha colaborado (CED, art. 22).")
callout("caso", ["<b>Caso fictício.</b> A advogada Lia redigiu o contrato de compra e venda entre Ana e Beto. Meses depois, Beto quer "
                 "anular o contrato e procura Lia. Ela <b>não pode</b> aceitar: estaria atacando a validade de ato que ajudou a formar "
                 "(CED, art. 22). Se Ana a procurasse para cobrar o preço, também haveria conflito, e Lia deveria recusar."])
conceito("O cliente decide sobre o seu direito; o advogado decide a <b>técnica</b>. Substabelecer sem reserva exige conhecimento "
         "do cliente; e o conflito de interesses obriga o advogado a escolher um mandato e guardar o sigilo do outro.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Conflito de interesses</b>: o advogado não pode defender, ao mesmo tempo, clientes com <b>interesses opostos</b>. Se o conflito surgir depois, ele escolhe um deles e <b>guarda sigilo</b> sobre o outro. Exemplo: o advogado dos dois sócios de uma empresa não pode defender um deles quando passam a brigar entre si."])
H1("Como o mandato termina", "c1-fim", kicker="Capítulo I · EAOAB, art. 5º, § 3º; CED, arts. 12 a 18")
H2("Renúncia: os 10 dias", "c1-fim-a", "altissima")
P("O advogado que <b>renuncia</b> continua representando o cliente durante os <b>10 dias</b> seguintes à notificação, salvo se for "
  "substituído antes (EAOAB, art. 5º, § 3º; CPC, art. 112).")
B("A renúncia é feita <b>sem mencionar o motivo</b> (CED, art. 16). Depois dos 10 dias, cessa a responsabilidade pelo acompanhamento da causa.")
B("A renúncia <b>não exclui</b> a responsabilidade por danos já causados ao cliente ou a terceiros (art. 16, § 1º).")
B("Abandonar a causa sem justo motivo, ou <b>antes</b> dos 10 dias da comunicação da renúncia, é infração (EAOAB, art. 34, XI), punida com censura.")
B("Diante de dificuldades insuperáveis ou da <b>inércia do cliente</b>, é recomendável renunciar, em vez de deixar a causa ao abandono (CED, art. 15).")
ill("Renúncia × revogação", 112, grid_fn(
    ["QUEM ENCERRA", "O QUE ACONTECE COM OS HONORÁRIOS"],
    [("Renúncia", ["o advogado", "fica 10 dias; recebe o proporcional"]),
     ("Revogação", ["o cliente", "paga contrato e sucumbência"])], head_h=26),
    caption="CED, arts. 16 e 17; EAOAB, art. 24, § 5º.")
callout("pal", ["<b>Renúncia</b> é o advogado <b>deixar o caso</b>, sem precisar dizer o motivo. Ele avisa o cliente e continua responsável por <b>10 dias</b>, salvo se for substituído antes. Exemplo: o advogado renuncia no dia 1º; se o prazo de um recurso vencer no dia 8, ele ainda precisa cuidar disso."])
H2("Revogação pelo cliente", "c1-fim-b", "alta")
P("O cliente pode revogar o mandato a qualquer tempo. Mas a revogação <b>não o desobriga</b> de pagar os honorários contratados, nem "
  "retira do advogado o direito à <b>sucumbência proporcional</b> ao serviço efetivamente prestado (CED, art. 17).")
callout("pal", ["<b>Revogação</b> é o <b>cliente</b> dispensar o advogado, a qualquer tempo, sem precisar de motivo. O advogado <b>não perde</b> o direito aos honorários do contrato e, proporcionalmente, aos de sucumbência. Exemplo: o cliente troca de advogado na metade do processo; o primeiro recebe pelo que trabalhou."])
H2("Outras formas de extinção", "c1-fim-c", "media")
B("Concluída a causa ou arquivado o processo, presume-se <b>cumprido e extinto</b> o mandato (CED, art. 13).")
B("O mandato <b>não se extingue pelo decurso do tempo</b>, salvo se a procuração disser o contrário (CED, art. 18).")
B("Terminada a causa, ou havendo desistência, o advogado deve <b>devolver</b> bens, valores e documentos e <b>prestar contas</b> "
  "pormenorizadamente. A parte dos honorários já paga pelos serviços prestados não precisa ser devolvida (CED, art. 12).")
callout("fgv", ["A FGV pergunta se a procuração \"vence\" depois de alguns anos. Não vence: o mandato <b>não se extingue pelo tempo</b>, "
                "salvo cláusula expressa. E o fim do processo faz presumir o mandato <b>cumprido</b>."])
conceito("Quem renuncia fica <b>10 dias</b> na causa, sem dizer o motivo; quem revoga continua devendo os honorários. O mandato não "
         "vence com o tempo, termina com a causa, e o advogado sempre devolve o que é do cliente e presta contas.")

flashcards("fc1", [
    ("Quais são as atividades privativas de advocacia?",
     "A <b>postulação</b> ao Judiciário e a <b>consultoria, assessoria e direção jurídicas</b> (EAOAB, art. 1º)."),
    ("É preciso advogado para impetrar habeas corpus?",
     "<b>Não</b>, em nenhuma instância ou tribunal (art. 1º, § 1º)."),
    ("O que o STF decidiu na ADI 1127 sobre o art. 1º, I?",
     "Derrubou a palavra <b>\"qualquer\"</b>: a lei pode dispensar o advogado em certos casos (juizados, Justiça do Trabalho)."),
    ("Qual o prazo para juntar a procuração após atuar em urgência?",
     "<b>15 dias</b>, prorrogáveis por <b>igual período</b> (art. 5º, § 1º)."),
    ("Por quanto tempo o advogado que renuncia continua na causa?",
     "<b>10 dias</b> após a notificação, salvo se for substituído antes (art. 5º, § 3º)."),
    ("O novo advogado precisa de autorização do antigo para assumir a causa?",
     "<b>Não</b>. Basta o <b>prévio conhecimento</b> do antigo, salvo motivo justificável ou urgência (CED, art. 14)."),
    ("O substabelecimento sem reserva exige o quê?",
     "<b>Prévio e inequívoco conhecimento do cliente</b> (CED, art. 26, § 1º)."),
    ("A procuração perde a validade com o passar do tempo?",
     "<b>Não</b>, salvo cláusula expressa (CED, art. 18). Concluída a causa, presume-se cumprido o mandato."),
])
