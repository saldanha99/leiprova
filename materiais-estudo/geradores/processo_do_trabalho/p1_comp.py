# -*- coding: utf-8 -*-
# CAPÍTULO I — COMPETÊNCIA E RITOS
opener("I", "Capítulo I", "Competência<br/>e ritos",
       ["Antes de qualquer coisa, o advogado precisa saber se a causa é da Justiça do Trabalho, em qual cidade a ação deve ser "
        "proposta e por qual caminho ela vai correr.",
        "A FGV cobra os três: a competência material (o assunto), a territorial (o lugar) e os ritos (sumário, sumaríssimo e ordinário)."],
       [("Competência material", "c1-mat"), ("O que não é da Justiça do Trabalho", "c1-nao"),
        ("Competência territorial", "c1-ter"), ("Exceções de incompetência, suspeição e impedimento", "c1-exc"),
        ("Os ritos: sumário, sumaríssimo e ordinário", "c1-rito"), ("Flashcards do capítulo", "fc1")],
       "temple", "Cap. I · Competência e ritos", "cap1")

# ---------------------------------------------------------------------
H1("Competência material", "c1-mat", kicker="Capítulo I · Art. 114 da Constituição")
H2("A regra: relação de trabalho", "c1-mat-a", "alta")
P("Desde a EC 45/2004, a Justiça do Trabalho julga as ações oriundas da <b>relação de trabalho</b> (art. 114, I, da CF), e não só "
  "da relação de <b>emprego</b>. Relação de emprego é a do empregado com carteira (art. 3º da CLT); relação de trabalho é mais "
  "ampla e alcança outras formas de trabalho prestado por pessoa física, como o avulso e o eventual.")
callout("ana", [
    "Pense na Justiça do Trabalho como um <b>hospital especializado em coração</b>.",
    "- <b>\"Problemas do coração\"</b> são os conflitos que nascem do trabalho: salário, horas extras, acidente, dano moral no emprego.",
    "- <b>\"Um paciente com a perna quebrada\"</b> é, por exemplo, o servidor estatutário: ele também trabalha, mas a relação dele com "
    "o Estado é administrativa. Vai para outro hospital (a Justiça Comum), ainda que entre pela porta errada."])
callout("pal", ["<b>Competência</b> é a \"fatia\" de casos que cada ramo da Justiça pode julgar. <b>Competência material</b> é a definida pelo <b>assunto</b>. A Justiça do Trabalho julga as ações oriundas da <b>relação de trabalho</b>. Exemplo: imagine que um advogado processe uma fábrica pedindo indenização pelo acidente que mutilou um operário: é da Justiça do Trabalho (Súmula Vinculante 22)."])
H2("O que a Justiça do Trabalho julga (art. 114)", "c1-mat-b", "alta")
table([["Inciso", "Ações", "Observação que cai"],
       ["I", "Ações da <b>relação de trabalho</b>, inclusive contra entes da Administração Pública <b>com empregados celetistas</b>",
        "Servidor <b>estatutário</b> e temporário do art. 37, IX, vão à Justiça Comum (ADI 3.395)"],
       ["II", "Ações que envolvam o exercício do <b>direito de greve</b>", "Inclui as <b>possessórias</b> por causa da greve (SV 23)"],
       ["III", "Ações sobre <b>representação sindical</b>, entre sindicatos, entre sindicato e trabalhadores, e entre sindicato e empregadores",
        "Ex.: disputa entre dois sindicatos pela mesma categoria"],
       ["IV", "<b>Mandado de segurança</b>, <i>habeas corpus</i> e <i>habeas data</i>, quando o ato envolver matéria da sua jurisdição",
        "Ex.: MS contra ato de juiz do trabalho ou de auditor fiscal do trabalho"],
       ["V", "<b>Conflitos de competência</b> entre órgãos com jurisdição trabalhista", "Ressalvado o art. 102, I, \"o\" (competência do STF)"],
       ["VI", "<b>Indenização por dano moral ou patrimonial</b> decorrente da relação de trabalho",
        "Inclui o <b>acidente de trabalho</b> contra o empregador (SV 22)"],
       ["VII", "Ações sobre <b>penalidades administrativas</b> impostas pela fiscalização do trabalho",
        "Ex.: empresa contesta multa aplicada pelo auditor fiscal"],
       ["VIII", "Execução, <b>de ofício</b>, das <b>contribuições previdenciárias</b> das sentenças que proferir",
        "Só sobre as parcelas da <b>condenação</b> e dos <b>acordos</b> que homologar (SV 53)"],
       ["IX", "Outras controvérsias da relação de trabalho, na forma da lei", "Cláusula aberta"]],
      [0.08, 0.5, 0.42])
callout("stf", [
    "<b>Súmula Vinculante 22: o acidente de trabalho.</b> Antes da EC 45, as ações de indenização por acidente de trabalho contra o "
    "empregador corriam na Justiça Comum estadual. Com a emenda, surgiu a dúvida sobre os processos que já estavam em andamento.",
    "O STF decidiu que a Justiça do Trabalho é competente para julgar a indenização por dano moral e patrimonial decorrente de "
    "acidente de trabalho <b>proposta pelo empregado contra o empregador</b>, inclusive as ações da Justiça Comum ainda sem "
    "sentença de mérito em 31/12/2004. Atenção: a ação <b>acidentária contra o INSS</b> (o benefício previdenciário) continua na "
    "<b>Justiça Estadual</b> (Súmula 501 do STF)."])
H2("Outros casos que a FGV pergunta", "c1-mat-c", "media")
B("<b>Dano pré-contratual</b> (o candidato que foi aprovado e não foi contratado) e <b>pós-contratual</b> (a referência difamatória "
  "do ex-empregador): Justiça do Trabalho. O conflito nasce de uma relação de trabalho, ainda que futura ou já encerrada.")
B("<b>Cadastramento no PIS</b> e entrega de guias do seguro-desemprego e do FGTS pelo empregador: Justiça do Trabalho (Súmulas 300 e 389, I).")
B("<b>Ação do empregado contra o empregador</b> para cobrar o FGTS não depositado: Justiça do Trabalho. Ação contra a "
  "<b>Caixa Econômica Federal</b> sobre o saque ou a correção da conta: Justiça Federal.")
B("<b>Greve de servidores públicos estatutários</b>: Justiça Comum (STF, Tema 544). A greve de empregados celetistas, inclusive de "
  "empresas estatais, é da Justiça do Trabalho.")
callout("fgv", ["A pegadinha mais comum é trocar <b>trabalhador</b> por <b>servidor</b>. Pergunte sempre: o vínculo é <b>celetista</b> "
                "(contrato de trabalho) ou <b>estatutário/administrativo</b> (lei do ente público)? O primeiro vai à Justiça do Trabalho; "
                "o segundo, à Justiça Comum, federal ou estadual, conforme o ente."])

# ---------------------------------------------------------------------
callout("pal", ["Atenção ao <b>quem</b> do processo. Contra o <b>empregador</b>, pela doença do trabalho: Justiça do Trabalho. Contra o <b>INSS</b>, pedindo o benefício acidentário: <b>Justiça Estadual</b>. Exemplo: o operário acidentado processa a fábrica na Vara do Trabalho e o INSS na Vara Cível."])
H1("O que não é da Justiça do Trabalho", "c1-nao", kicker="Capítulo I · As exceções fixadas pelo STF")
P("O STF interpretou o art. 114 de forma restritiva em vários casos. Esta lista é a fonte de muitas questões:")
table([["Ação", "Justiça", "Fundamento"],
       ["Servidor estatutário ou contratado temporário (art. 37, IX) contra o ente público", "<b>Comum</b>", "ADI 3.395; Tema 43 do STF"],
       ["Ações penais, inclusive por crimes contra a organização do trabalho", "<b>Comum</b> (federal ou estadual)", "ADI 3.684"],
       ["Ação acidentária contra o <b>INSS</b>", "<b>Estadual</b>", "Art. 109, I, da CF; Súmula 501 do STF"],
       ["Complementação de aposentadoria contra entidade de <b>previdência privada</b>", "<b>Comum</b>", "RE 586.453 (Tema 190)"],
       ["Contribuições previdenciárias sobre o vínculo <b>reconhecido</b>, sem condenação em dinheiro", "<b>Federal</b>", "SV 53; Súmula 368, I"],
       ["Cobrança de honorários de <b>profissional liberal</b> contra o cliente", "<b>Estadual</b>", "Súmula 363 do STJ"],
       ["<b>Representante comercial</b> autônomo (Lei 4.886/1965)", "<b>Comum</b>", "RE 606.003 (Tema 550)"],
       ["<b>Transportador autônomo de cargas</b> (Lei 11.442/2007)", "<b>Comum</b>", "ADC 48"]],
      [0.48, 0.24, 0.28])
callout("stf", [
    "<b>Tema 550 (2020): o representante comercial.</b> Um representante comercial autônomo cobrava comissões da empresa que "
    "representava e entrou na Justiça do Trabalho, dizendo que havia uma relação de trabalho.",
    "O STF decidiu que, preenchidos os requisitos da Lei 4.886/1965, a relação é <b>comercial</b>, e não de trabalho: a competência é "
    "da Justiça Comum. Se o representante alegar que, na verdade, era <b>empregado</b> (fraude), a ação de vínculo vai à Justiça do Trabalho."])
callout("upd", [
    "<b>Pendente no STF (Tema 1.389):</b> a competência para julgar a alegação de fraude na contratação de trabalhador como pessoa "
    "jurídica (\"pejotização\") ou como autônomo. Os processos estão suspensos desde abril de 2025 e o mérito não tinha sido julgado "
    "até a conclusão deste guia. Na prova, se o pedido for o <b>reconhecimento de vínculo de emprego</b>, a competência continua "
    "sendo da Justiça do Trabalho."])

# ---------------------------------------------------------------------
callout("pal", ["Ficam <b>fora</b> da Justiça do Trabalho, segundo o STF: os <b>servidores estatutários</b> (concursados com regime próprio), os <b>crimes</b>, ainda que ligados ao trabalho, e a <b>complementação de aposentadoria</b> paga por entidade de previdência privada. Exemplo: o professor concursado do Estado que cobra uma gratificação processa na Justiça comum."])
H1("Competência territorial", "c1-ter", kicker="Capítulo I · Art. 651 da CLT")
H2("A regra: onde o trabalho foi prestado", "c1-ter-a", "alta")
P("A ação trabalhista é proposta no <b>local da prestação dos serviços</b>, ainda que o empregado tenha sido contratado em outro "
  "lugar ou no estrangeiro (art. 651, caput). A lógica é proteger o trabalhador: é ali que estão as testemunhas e as provas.")
table([["Situação", "Onde propor a ação", "Base"],
       ["Regra geral", "Local da <b>prestação dos serviços</b>", "Art. 651, caput"],
       ["<b>Agente ou viajante comercial</b>", "Local da <b>agência ou filial</b> a que estiver subordinado; na falta, o <b>domicílio do empregado</b> ou a localidade mais próxima", "Art. 651, § 1º"],
       ["Empregado <b>brasileiro</b> que trabalha em agência ou filial no <b>estrangeiro</b>", "Justiça do Trabalho brasileira, se não houver convenção internacional em contrário", "Art. 651, § 2º"],
       ["Empregador que promove atividades <b>fora do lugar do contrato</b> (circo, feira, obra itinerante)", "À escolha do empregado: local da <b>celebração do contrato</b> ou da <b>prestação dos serviços</b>", "Art. 651, § 3º"]],
      [0.34, 0.46, 0.2])
callout("caso", [
    "<i>Caso fictício.</i> Lúcio foi contratado em Recife para trabalhar numa obra em Fortaleza, onde ficou os dois anos do contrato. "
    "Dispensado, volta para Recife e quer ajuizar a ação lá.",
    "Pela regra, o foro é <b>Fortaleza</b>, local da prestação dos serviços. Se a ação for proposta em Recife, a empresa pode "
    "apresentar <b>exceção de incompetência territorial</b>. Se ela não fizer isso, a competência se <b>prorroga</b> e Recife passa a "
    "ser competente, porque a incompetência territorial é <b>relativa</b>."])
callout("cor", [
    "<b>O trabalhador pode ajuizar no seu domicílio?</b>",
    "- <b>Pela letra da CLT</b>: não. O domicílio do empregado só é critério para o agente ou viajante comercial.",
    "- <b>Jurisprudência do TST</b>: admite o foro do domicílio do trabalhador, de forma excepcional, quando a empresa atua em "
    "âmbito nacional e o deslocamento inviabilizaria o acesso à Justiça.",
    "Na 1ª fase, a FGV costuma cobrar a <b>letra do art. 651</b>."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Competência territorial</b> é a definida pelo <b>lugar</b>: em regra, onde o empregado <b>prestou o serviço</b>, mesmo que tenha sido contratado em outra cidade. Exemplo: contratado em São Paulo para trabalhar em Manaus, o empregado processa em Manaus."])
H1("Exceções de incompetência, suspeição e impedimento", "c1-exc", kicker="Capítulo I · Arts. 799 a 802 da CLT")
H2("A exceção de incompetência territorial", "c1-exc-a", "alta")
P("A Reforma de 2017 criou um procedimento próprio para a exceção de incompetência territorial (art. 800). Ela é apresentada "
  "<b>antes da audiência</b>, para evitar que o reclamado tenha de viajar só para alegar que o foro está errado.")
N(["O reclamado apresenta a exceção no prazo de <b>5 dias</b> a contar da notificação, <b>antes da audiência</b>, em peça que "
   "sinalize a existência da exceção (art. 800, caput).",
   "Protocolada a exceção, o processo fica <b>suspenso</b> e a audiência não se realiza até a decisão (§ 1º).",
   "O reclamante e os litisconsortes são intimados para se manifestar em <b>5 dias</b> (§ 2º).",
   "Se for necessária prova oral, o juiz designa audiência, e o excipiente e as suas testemunhas podem ser ouvidos por "
   "<b>carta precatória</b> no juízo que ele indicou como competente (§ 3º).",
   "Decidida a exceção, o processo retoma o curso, com nova audiência, defesa e instrução no juízo competente (§ 4º)."])
callout("key", ["A incompetência <b>territorial</b> é <b>relativa</b>: só o réu pode alegá-la, por exceção, no prazo de 5 dias; se não "
                "alegar, a competência se prorroga. A incompetência <b>material</b> é <b>absoluta</b>: pode ser alegada a qualquer tempo, "
                "em preliminar de contestação, e o juiz deve reconhecê-la de ofício."])
callout("pal", ["<b>Exceção</b> é a defesa que reclama de um problema <b>do processo</b>, e não do mérito. A de incompetência territorial é apresentada em <b>5 dias</b> da notificação, <b>antes da audiência</b>, e suspende o processo até ser decidida. Exemplo: a loja de Curitiba, processada em Londrina, alega que o empregado sempre trabalhou em Curitiba."])
H2("A decisão sobre a exceção é recorrível?", "c1-exc-b", "alta")
P("Em regra, <b>não de imediato</b>. É uma decisão interlocutória, e no processo do trabalho as interlocutórias só são impugnadas no "
  "recurso contra a decisão final (art. 799, § 2º, e art. 893, § 1º). Há, porém, uma exceção importante na Súmula 214 do TST:")
callout("ex", ["Se o juiz acolhe a exceção e <b>remete os autos para Vara de outro TRT</b> (de São Paulo para o Rio, por exemplo), cabe "
               "<b>recurso ordinário</b> de imediato (Súmula 214, \"c\"). Se a remessa for para outra Vara <b>do mesmo TRT</b>, não cabe recurso."])
H2("Suspeição e impedimento", "c1-exc-c", "baixa")
callout("low", ["O juiz é <b>suspeito</b> em relação à pessoa dos litigantes: inimizade pessoal, amizade íntima, parentesco até o "
                "terceiro grau civil ou interesse particular na causa (art. 801). As hipóteses de <b>impedimento</b> do CPC (art. 144) "
                "se aplicam de forma supletiva. A suspeição não pode ser alegada por quem a provocou ou aceitou o juiz sem reclamar."])

# ---------------------------------------------------------------------
H1("Os ritos: sumário, sumaríssimo e ordinário", "c1-rito", kicker="Capítulo I · Lei 5.584/1970 e arts. 852-A a 852-I da CLT")
H2("Qual rito segue cada ação", "c1-rito-a", "alta")
P("O rito é escolhido pelo <b>valor da causa</b>, calculado em <b>salários mínimos</b> na data do ajuizamento. Cada rito tem regras "
  "próprias de testemunhas, citação e recurso.")
ill("Os três ritos lado a lado", 168, grid_fn(
    ["VALOR DA CAUSA", "TESTEMUNHAS", "CITAÇÃO POR EDITAL", "ADMINISTRAÇÃO PÚBLICA", "RECURSO"],
    [("Sumário (alçada)", ["até 2 SM", "3 por parte", "admite", "admite", "só se constitucional"]),
     ("Sumaríssimo", ["de 2 a 40 SM", "2 por parte", "não admite", "não admite", "RO e RR restrito"]),
     ("Ordinário", ["acima de 40 SM", "3 por parte", "admite", "admite", "todos"]),
     ("Inquérito (falta grave)", ["qualquer", "6 por parte", "admite", "admite", "todos"])], head_h=30),
    caption="O rito sumário é o da Lei 5.584/1970; o sumaríssimo, o dos arts. 852-A a 852-I da CLT.")
callout("pal", ["<b>Rito</b> é o roteiro do processo, escolhido pelo <b>valor da causa</b>. <b>Sumário</b> (alçada): até <b>2 salários mínimos</b>. <b>Sumaríssimo</b>: até <b>40 salários mínimos</b>, salvo contra a Administração direta, autárquica e fundacional. <b>Ordinário</b>: acima disso. Exemplo: Ana pede R$ 20.000 de horas extras; o rito é sumaríssimo."])
H2("O rito sumaríssimo", "c1-rito-b", "alta")
P("É o rito mais cobrado. Vale para causas de <b>até 40 salários mínimos</b> (art. 852-A), com estas regras:")
B("<b>Não se aplica</b> às causas em que for parte a <b>Administração Pública direta, autárquica e fundacional</b> (art. 852-A, "
  "parágrafo único). Empresas públicas e sociedades de economia mista podem ser rés no sumaríssimo.")
B("O pedido deve ser <b>certo ou determinado</b> e indicar o <b>valor correspondente</b> (art. 852-B, I).")
B("<b>Não há citação por edital</b>: cabe ao autor indicar o nome e o endereço corretos do reclamado (art. 852-B, II).")
B("Descumpridos esses dois requisitos, a reclamação é <b>arquivada</b> e o autor é condenado nas custas (art. 852-B, § 1º).")
B("A demanda deve ser apreciada em até <b>15 dias</b> do ajuizamento (art. 852-B, III), em <b>audiência única</b> (art. 852-C).")
B("Até <b>2 testemunhas</b> por parte, que comparecem independentemente de intimação. Só é intimada a testemunha que, "
  "comprovadamente convidada, deixar de comparecer (art. 852-H, §§ 2º e 3º).")
B("A <b>perícia</b> só é feita quando a prova do fato a exigir ou for legalmente imposta (art. 852-H, § 4º).")
B("A sentença <b>dispensa o relatório</b> (art. 852-I).")
B("<b>Recurso de revista</b> só por contrariedade a <b>súmula do TST</b>, a <b>súmula vinculante do STF</b> ou por <b>violação direta "
  "da Constituição</b> (art. 896, § 9º). Contrariedade a <b>OJ</b> não basta (Súmula 442).")
callout("fgv", ["Pegadinhas do sumaríssimo: (1) \"a reclamação contra autarquia de até 40 salários mínimos segue o sumaríssimo\": "
                "<b>errado</b>, a Administração direta, autárquica e fundacional fica fora; (2) \"admite citação por edital\": "
                "<b>errado</b>; (3) \"cada parte pode levar 3 testemunhas\": <b>errado</b>, são 2."])
callout("pal", ["No <b>sumaríssimo</b>, o pedido precisa ser <b>certo e com valor</b>; não há citação <b>por edital</b>; a audiência é <b>única</b>; cada parte leva até <b>2 testemunhas</b>. Exemplo: se a empresa mudou de endereço e não é encontrada, o processo não pode seguir no sumaríssimo, e o juiz converte o rito."])
H2("Os ritos sumário e ordinário", "c1-rito-c", "media")
B("<b>Sumário (dissídio de alçada)</b>: causas de até <b>2 salários mínimos</b>. Da sentença <b>não cabe recurso</b>, salvo se versar "
  "sobre matéria <b>constitucional</b>, caso em que cabe recurso extraordinário (Lei 5.584/1970, art. 2º, §§ 3º e 4º; Súmula 640 do STF). "
  "Quem discordar do valor fixado à causa pode pedir revisão ao presidente do TRT em <b>48 horas</b> (art. 2º, § 1º).")
B("<b>Ordinário</b>: causas acima de 40 salários mínimos e todas as que envolvem a Administração Pública direta, autárquica e "
  "fundacional. Desde a Reforma, a petição inicial também deve ter pedido <b>certo, determinado e com indicação do valor</b> "
  "(art. 840, § 1º); o pedido sem valor é extinto sem resolução do mérito (§ 3º). O valor pode ser <b>estimado</b> (IN 41/2018 do TST, art. 12, § 2º).")
callout("mem", ["<b>2 – 40 – 2 – 15</b>: sumário até <b>2</b> SM; sumaríssimo até <b>40</b> SM, com <b>2</b> testemunhas e julgamento "
                "em <b>15</b> dias. Sumaríssimo: <b>sem edital e sem Administração direta, autárquica e fundacional</b>."])

flashcards("fc1", [
    ("Servidor público estatutário processa o Município. Qual Justiça julga?",
     "A <b>Justiça Comum</b>. O vínculo é administrativo (ADI 3.395)."),
    ("Quem julga a indenização por acidente de trabalho contra o empregador? E contra o INSS?",
     "Contra o empregador: <b>Justiça do Trabalho</b> (SV 22). Contra o INSS: <b>Justiça Estadual</b> (Súmula 501 do STF)."),
    ("A Justiça do Trabalho executa as contribuições sobre o vínculo apenas reconhecido?",
     "<b>Não.</b> Só sobre as parcelas da <b>condenação</b> e dos <b>acordos</b> (SV 53; Súmula 368, I)."),
    ("Qual a regra da competência territorial trabalhista?",
     "O <b>local da prestação dos serviços</b>, ainda que o contrato tenha sido celebrado em outro lugar (art. 651)."),
    ("Qual o prazo da exceção de incompetência territorial?",
     "<b>5 dias</b> da notificação, <b>antes da audiência</b>; o processo fica suspenso (art. 800)."),
    ("Cabe recurso imediato da decisão que acolhe a exceção de incompetência?",
     "Só se remeter os autos para Vara de <b>outro TRT</b>: cabe recurso ordinário (Súmula 214, \"c\")."),
    ("Quais as três restrições mais cobradas do sumaríssimo?",
     "Sem <b>Administração direta, autárquica e fundacional</b>; sem <b>citação por edital</b>; até <b>2 testemunhas</b>."),
    ("Cabe recurso da sentença no rito sumário (até 2 SM)?",
     "Só se envolver matéria <b>constitucional</b>: recurso extraordinário (Lei 5.584/1970, art. 2º, § 4º)."),
])
