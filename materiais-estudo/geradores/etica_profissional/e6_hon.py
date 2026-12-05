# -*- coding: utf-8 -*-
# CAPÍTULO VI — HONORÁRIOS
opener("VI", "Capítulo VI", "Honorários<br/>advocatícios",
       ["Honorário é a remuneração do advogado, e é o tema que mais cai em Ética. Há três espécies, regras para cobrar, prazos, "
        "proibições e, desde 2026, a afirmação expressa de que todos têm natureza alimentar.",
        "A FGV cobra a divisão em terços, o contrato juntado aos autos, a sucumbência que pertence ao advogado, o acordo feito sem "
        "o advogado, a quota litis, a proibição de duplicata, a prescrição em 5 anos e o desbloqueio de bens para pagar a defesa."],
       [("As três espécies", "c6-esp"), ("O contrato e o pagamento", "c6-contr"), ("A sucumbência", "c6-suc"),
        ("O acordo feito sem o advogado", "c6-acordo"), ("Como cobrar", "c6-cobr"), ("Bloqueio de bens do cliente", "c6-bloq"),
        ("Flashcards do capítulo", "fc6")],
       "coins", "Cap. VI · Honorários", "cap6")

# ---------------------------------------------------------------------
H1("As três espécies", "c6-esp", kicker="Capítulo VI · EAOAB, art. 22")
H2("Convencionados, arbitrados e de sucumbência", "c6-esp-a", "alta")
P("A prestação de serviço profissional assegura ao advogado o direito aos honorários <b>convencionados</b>, aos fixados por "
  "<b>arbitramento judicial</b> e aos de <b>sucumbência</b> (art. 22).")
table([["Espécie", "Quem paga", "Como nasce"],
       ["<b>Convencionados</b> (contratuais)", "O <b>cliente</b>", "Pelo contrato entre advogado e cliente, de preferência escrito"],
       ["<b>Arbitrados</b>", "O <b>cliente</b>", "Pelo juiz, quando <b>não há contrato</b> ou acordo sobre o valor (art. 22, § 2º)"],
       ["<b>De sucumbência</b>", "A <b>parte vencida</b>", "Pela sentença, em favor do advogado do vencedor (art. 23; CPC, art. 85)"]],
      [0.28, 0.2, 0.52])
callout("ana", [
    "Pense num <b>jogo de futebol</b> com um treinador contratado.",
    "- <b>\"O salário do treinador\"</b>, combinado com o clube, são os honorários <b>contratuais</b>.",
    "- <b>\"O valor que um juiz fixa se ninguém combinou o salário\"</b> são os <b>arbitrados</b>.",
    "- <b>\"O prêmio que o time adversário paga por ter perdido\"</b> é a <b>sucumbência</b>: vai para o treinador vencedor, e não para o clube."])
B("O <b>arbitramento</b> deve ser compatível com o trabalho e o valor econômico da questão, observando obrigatoriamente os parâmetros "
  "do art. 85 do CPC (art. 22, § 2º, Lei 14.365/2022).")
B("O advogado nomeado para causa de necessitado, quando a <b>Defensoria Pública</b> não puder atuar no local, recebe honorários fixados "
  "pelo juiz segundo a tabela da Seccional e <b>pagos pelo Estado</b> (art. 22, § 1º).")
callout("upd", [
    "<b>Lei 15.472/2026 (22/07/2026): natureza alimentar de todos os honorários.</b> O novo § 9º do art. 22 diz que os honorários são "
    "direito dos inscritos na OAB, têm <b>natureza alimentar</b> e gozam dos <b>mesmos privilégios dos créditos trabalhistas</b>, sejam "
    "convencionados, arbitrados ou de sucumbência, com tratamento privilegiado em qualquer concurso de credores.",
    "Antes, a natureza alimentar estava expressa para a sucumbência (CPC, art. 85, § 14; Súmula Vinculante 47). Agora vale também para os "
    "<b>contratuais</b>. A lei entrou em vigor na publicação, antes do edital, e pode ser cobrada."])
conceito("Há três espécies: <b>contratuais</b> e <b>arbitrados</b>, pagos pelo cliente, e de <b>sucumbência</b>, pagos pelo vencido ao "
         "advogado do vencedor. Desde a Lei 15.472/2026, todos têm <b>natureza alimentar</b>.")

# ---------------------------------------------------------------------
callout("pal", ["- <b>Convencionados</b>: os combinados com o cliente, de preferência por escrito.",
    "- <b>Arbitrados</b>: fixados pelo <b>juiz</b> quando não houve acordo, nunca abaixo da tabela da OAB.",
    "- <b>De sucumbência</b>: pagos por quem perde ao advogado de quem ganha.",
    "Exemplo: o advogado cobra R$ 5.000 do cliente (convencionados) e, vencendo, recebe mais 10% do réu (sucumbência)."])
H1("O contrato e o pagamento", "c6-contr", kicker="Capítulo VI · EAOAB, art. 22, §§ 3º e 4º; CED, arts. 48 a 50")
H2("Os três terços", "c6-contr-a", "alta")
P("Salvo estipulação em contrário, <b>1/3</b> dos honorários é devido no <b>início</b> do serviço, outro terço até a <b>decisão de primeira "
  "instância</b> e o restante no <b>final</b> (art. 22, § 3º).")
ill("Quando se paga, se o contrato não disser nada", 118, steps([
    ("1/3 no início", "ao começar o serviço"),
    ("1/3 na sentença", "até a decisão de 1ª instância"),
    ("1/3 no final", "ao terminar o serviço")]))
callout("pal", ["Se o contrato não disser como pagar, os honorários são pagos em <b>três terços</b>: <b>1/3 no início</b> do serviço, <b>1/3 até a decisão de primeira instância</b> e <b>1/3 no final</b>. Exemplo: honorários de R$ 9.000 sem forma de pagamento definida: R$ 3.000 em cada etapa."])
H2("O contrato juntado aos autos", "c6-contr-b", "alta")
P("Se o advogado juntar aos autos o seu <b>contrato de honorários</b> antes de expedir-se o mandado de levantamento ou o precatório, o juiz "
  "deve determinar que os honorários lhe sejam <b>pagos diretamente</b>, por dedução da quantia a ser recebida pelo cliente, salvo se este "
  "provar que já os pagou (art. 22, § 4º).")
callout("caso", ["<b>Caso fictício.</b> A advogada Ana ganha uma ação de R$ 100 mil para o cliente, com contrato de 20%. Antes do alvará, ela "
                 "junta o contrato. O juiz manda pagar R$ 20 mil direto a Ana e R$ 80 mil ao cliente, salvo se o cliente provar que já "
                 "pagou. É o chamado <b>destaque</b> dos honorários contratuais."])
callout("pal", ["Se o advogado <b>juntar o contrato</b> de honorários aos autos antes de o dinheiro ser liberado ao cliente, o juiz manda <b>pagar o advogado diretamente</b>, descontando do valor que o cliente vai receber. Exemplo: o cliente vai receber R$ 100.000; com o contrato de 20% nos autos, o juiz libera R$ 20.000 ao advogado e R$ 80.000 ao cliente."])
H2("O contrato, de preferência escrito", "c6-contr-c", "alta")
B("A prestação de serviços será contratada, <b>preferentemente, por escrito</b> (CED, art. 48). O contrato verbal é válido, mas só o "
  "escrito é título executivo.")
B("Os honorários devem ser fixados com <b>moderação</b>, considerando a complexidade, o trabalho, o tempo, o valor da causa, a condição "
  "econômica do cliente, o proveito, o lugar e a praxe do foro (CED, art. 49).")
B("O advogado deve observar o <b>valor mínimo da tabela</b> da Seccional; cobrar abaixo é <b>aviltamento</b> (CED, art. 48, § 6º).")
B("É vedada a <b>diminuição</b> dos honorários contratados porque o litígio foi resolvido por mediação, conciliação ou outro meio "
  "extrajudicial (CED, art. 48, § 5º).")
B("A <b>compensação</b> de créditos do cliente com os honorários só é admitida se o contrato a autorizar ou se houver autorização especial "
  "do cliente (CED, art. 48, § 2º).")
callout("pal", ["O contrato deve ser, de preferência, <b>escrito</b>, e deve prever a <b>moderação</b>: os honorários levam em conta o trabalho, o tempo, a complexidade e a condição do cliente. Exemplo: cobrar 80% do que um idoso pobre vai receber de pensão é imoderado."])
H2("A cláusula quota litis", "c6-contr-d", "alta")
P("É o contrato em que o advogado recebe um <b>percentual do resultado</b> da causa (\"se ganharmos, fico com 30%\"). É permitido, com "
  "limites (CED, art. 50):")
N(["Os honorários devem ser representados por <b>dinheiro</b> (pecúnia).",
   "Somados à sucumbência, <b>não podem superar</b> as vantagens obtidas pelo cliente.",
   "A participação do advogado em <b>bens particulares</b> do cliente só é admitida em caráter <b>excepcional</b>, quando o cliente comprovadamente "
   "não tiver dinheiro para pagar e isso estiver ajustado em contrato."])
callout("fgv", ["A FGV gosta da quota litis em que o advogado ficaria com <b>mais do que o cliente</b> (contratuais + sucumbência). É "
                "<b>vedado</b>: o advogado nunca pode ganhar mais do que o próprio cliente na causa."])
conceito("Sem cláusula, paga-se em <b>três terços</b>: início, sentença e final. O contrato juntado antes do alvará permite o pagamento "
         "<b>direto</b> ao advogado. Na quota litis, o pagamento é em dinheiro e o advogado <b>nunca ganha mais que o cliente</b>.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Quota litis</b> é o honorário em <b>percentual</b> do resultado. Deve ser em <b>dinheiro</b> e, somado à sucumbência, <b>não pode superar</b> o que o cliente recebe. O pagamento em <b>bens</b> só é admitido excepcionalmente, se o cliente não tiver dinheiro, e por escrito. Exemplo: \"30% do que você ganhar\" é quota litis válida."])
H1("A sucumbência", "c6-suc", kicker="Capítulo VI · EAOAB, arts. 23 e 24")
H2("Pertence ao advogado", "c6-suc-a", "alta")
P("Os honorários incluídos na condenação, por arbitramento ou sucumbência, <b>pertencem ao advogado</b>, que tem <b>direito autônomo</b> "
  "para executar a sentença nessa parte e pode pedir que o precatório seja expedido <b>em seu favor</b> (art. 23).")
B("A execução dos honorários pode ser feita <b>nos mesmos autos</b> da ação, se o advogado preferir (art. 24, § 1º).")
B("No <b>falecimento</b> ou <b>incapacidade civil</b> do advogado, a sucumbência proporcional ao trabalho realizado é recebida pelos "
  "<b>sucessores</b> ou representantes legais (art. 24, § 2º).")
B("No <b>substabelecimento</b>, a sucumbência é dividida entre substabelecente e substabelecido, na proporção do trabalho de cada um ou "
  "como ajustarem (CED, art. 51, § 1º).")
callout("pal", ["Os honorários de <b>sucumbência pertencem ao advogado</b>, e não ao cliente. O advogado pode executá-los em nome próprio, no mesmo processo. Exemplo: o cliente vence e o réu paga R$ 5.000 de sucumbência; esse valor é do advogado, e o cliente não pode ficar com ele."])
H2("Quando o advogado sai antes do fim", "c6-suc-b", "alta")
P("Salvo <b>renúncia expressa</b> aos honorários, o advogado que deixa a causa, por encerramento da relação com o cliente, mantém o direito "
  "aos honorários <b>proporcionais</b> ao trabalho realizado nos processos em que atuou (art. 24, § 5º, Lei 14.365/2022).")
callout("caso", ["<b>Caso fictício.</b> O cliente revoga a procuração do advogado Bento depois de três anos de processo e contrata outra "
                 "advogada, que ganha a causa um ano depois. Bento tem direito à <b>sucumbência proporcional</b> ao seu trabalho e aos "
                 "honorários contratados (CED, art. 17; EAOAB, art. 24, § 5º)."])
conceito("A sucumbência é do <b>advogado</b>, não do cliente: ele a executa sozinho, nos mesmos autos, e a recebe em proporção ao "
         "trabalho se sair antes do fim. Se ele morrer, ela vai aos <b>sucessores</b>.")

# ---------------------------------------------------------------------
callout("pal", ["Se o advogado <b>sai antes do fim</b> (revogação ou substituição), recebe os honorários de sucumbência <b>proporcionais</b> ao trabalho que fez. Exemplo: o advogado atuou até a sentença e foi substituído na fase de recurso; ele recebe uma parte proporcional da sucumbência."])
H1("O acordo feito sem o advogado", "c6-acordo", kicker="Capítulo VI · EAOAB, art. 24, § 4º")
H2("O acordo não prejudica os honorários", "c6-acordo-a", "alta")
P("O acordo feito pelo cliente com a parte contrária, <b>salvo aquiescência do advogado</b>, não lhe prejudica os honorários, quer os "
  "<b>convencionados</b>, quer os concedidos por <b>sentença</b> (art. 24, § 4º).")
callout("ana", [
    "Pense em dois vizinhos brigando, cada um com seu advogado.",
    "- <b>\"Os vizinhos fazem as pazes no churrasco\"</b>: é o acordo direto entre as partes, que é válido.",
    "- <b>\"A conta dos advogados não some\"</b>: o acordo não apaga os honorários do advogado que não concordou com ele."])
callout("caso", ["<b>Caso fictício.</b> Já há sentença condenando a empresa e fixando 15% de sucumbência para a advogada Clara. Sem avisá-la, "
                 "o cliente faz acordo com a empresa e \"perdoa\" a sucumbência. O acordo vale entre as partes, mas <b>não atinge</b> os "
                 "honorários de Clara, que pode executá-los, porque ela não concordou."])
callout("fgv", ["O advogado que, por sua vez, fecha acordo com a parte contrária <b>sem autorização do cliente</b> comete infração "
                "(art. 34, VIII). E receber valores da parte contrária sem autorização expressa do cliente também é infração "
                "(art. 34, XIX), punida com <b>suspensão</b>."])
conceito("O cliente pode fazer acordo sozinho com a parte contrária, mas, sem a concordância do advogado, o acordo <b>não prejudica</b> "
         "os honorários contratuais nem os de sucumbência.")

# ---------------------------------------------------------------------
callout("pal", ["O <b>acordo</b> feito entre o cliente e a outra parte <b>sem o advogado</b> não tira os honorários dele, nem os convencionados nem os de sucumbência. Exemplo: o cliente faz acordo direto com a empresa, sem avisar o advogado; os honorários continuam devidos."])
H1("Como cobrar", "c6-cobr", kicker="Capítulo VI · EAOAB, arts. 24, 25 e 26; CED, arts. 52 a 54")
H2("Título executivo e crédito privilegiado", "c6-cobr-a", "alta")
P("O ato judicial que fixar ou arbitrar honorários e o <b>contrato escrito</b> que os estipular são <b>títulos executivos</b> e constituem "
  "<b>crédito privilegiado</b> na falência, na concordata, na <b>recuperação judicial e extrajudicial</b>, no concurso de credores, na "
  "insolvência civil e na liquidação extrajudicial (art. 24, redação da Lei 15.472/2026).")
callout("pal", ["O contrato escrito de honorários e a decisão que os fixa são <b>títulos executivos</b>: podem ser cobrados diretamente por execução, sem processo de conhecimento. Na <b>falência</b> do cliente, o crédito do advogado é <b>privilegiado</b>. Exemplo: o cliente não pagou o contrato; o advogado executa o contrato escrito."])
H2("O que o advogado pode e não pode usar", "c6-cobr-b", "alta")
ill("Instrumentos de cobrança", 168, grid_fn(
    ["PODE?", "OBSERVAÇÃO"],
    [("Duplicata ou título mercantil", [False, "vedado (CED, art. 52)"]),
     ("Fatura, a pedido do cliente", [True, "mas não pode ser protestada"]),
     ("Protestar cheque ou promissória do cliente", [True, "após tentar receber amigavelmente"]),
     ("Cartão de crédito", [True, "credenciamento na operadora (art. 53)"]),
     ("Cobrar na Justiça sem renunciar antes", [False, "deve renunciar ao mandato (art. 54)"])], head_h=24),
    caption="CED, arts. 52 a 54.")
B("Para promover o <b>arbitramento ou a cobrança judicial</b> de honorários, o advogado deve <b>renunciar previamente</b> ao mandato que "
  "recebeu do cliente em débito (CED, art. 54).")
B("O substabelecido <b>com reserva</b> de poderes não pode cobrar honorários sem a intervenção de quem lhe substabeleceu (EAOAB, art. 26).")
callout("pal", ["Para cobrar, o advogado <b>não pode</b> sacar <b>duplicata</b> ou outro título de crédito contra o cliente; pode, porém, receber cheque ou nota promissória <b>emitidos pelo cliente</b>. Pode levar o contrato a <b>protesto</b> depois de frustrada a tentativa de receber amigavelmente. Exemplo: o advogado emite duplicata contra o cliente que não pagou: infração ética."])
H2("Prescrição: 5 anos", "c6-cobr-c", "alta")
P("Prescreve em <b>5 anos</b> a ação de cobrança de honorários, contado o prazo (art. 25):")
N(["Do <b>vencimento do contrato</b>, se houver.",
   "Do <b>trânsito em julgado</b> da decisão que os fixar.",
   "Da <b>ultimação do serviço extrajudicial</b>.",
   "Da <b>desistência ou transação</b>.",
   "Da <b>renúncia ou revogação</b> do mandato."])
B("Também prescreve em <b>5 anos</b> a ação de <b>prestação de contas</b> pelas quantias que o advogado recebeu do cliente ou de terceiros "
  "por conta dele (art. 25-A).")
callout("mem", ["Na OAB quase tudo prescreve em <b>5 anos</b>: a cobrança de honorários (art. 25), a prestação de contas (art. 25-A) e a "
                "punibilidade das infrações disciplinares (art. 43). O que tem <b>3 anos</b> é a prescrição intercorrente do processo "
                "disciplinar parado."])
conceito("Contrato escrito e decisão judicial são <b>títulos executivos</b> e créditos <b>privilegiados</b>. Duplicata, nunca; para cobrar "
         "na Justiça, o advogado <b>renuncia antes</b>. A cobrança prescreve em <b>5 anos</b>.")

# ---------------------------------------------------------------------
callout("pal", ["A ação de cobrança de honorários <b>prescreve em 5 anos</b>, contados do vencimento do contrato, do trânsito em julgado da decisão que os fixou, do fim do serviço extrajudicial, da desistência ou transação, ou da renúncia ou revogação. Exemplo: o processo transitou em julgado em março de 2022; o advogado tem até março de 2027 para cobrar."])
H1("Bloqueio de bens do cliente", "c6-bloq", kicker="Capítulo VI · EAOAB, art. 24-A (Lei 14.365/2022)")
H2("Até 20% para pagar a defesa", "c6-bloq-a", "alta")
P("No caso de <b>bloqueio universal do patrimônio</b> do cliente por decisão judicial, garante-se ao advogado a liberação de <b>até 20%</b> "
  "dos bens bloqueados para o recebimento de honorários e o reembolso de gastos com a defesa (art. 24-A).")
table([["Regra", "Como funciona"],
       ["<b>Exceção</b>", "Não vale nas causas relacionadas aos crimes da <b>Lei de Drogas</b> (Lei 11.343/2006), observado o art. 243 da Constituição"],
       ["<b>Pedido</b>", "Em <b>autos apartados</b>, que tramitam em <b>sigilo</b>, com a apresentação do contrato (§ 1º)"],
       ["<b>Ordem</b>", "De preferência, a ordem de penhora do art. 835 do CPC (§ 2º)"],
       ["<b>Dinheiro</b>", "Transferido direto para a conta do advogado ou do escritório (§ 3º)"],
       ["<b>Outros bens</b>", "O advogado escolhe a <b>adjudicação</b> do bem ou a venda em hasta pública (§ 4º); o excedente vai para conta judicial (§ 5º)"]],
      [0.2, 0.8])
callout("caso", ["<b>Caso fictício.</b> Um empresário acusado de fraude tem todo o patrimônio bloqueado. Ele contrata o advogado Diogo, mas "
                 "não tem como pagar. Diogo pede, em autos apartados e sigilosos, a liberação de parte dos bens, até <b>20%</b>, mediante "
                 "o contrato. Se a acusação fosse de <b>tráfico de drogas</b>, a regra não se aplicaria."])
conceito("No bloqueio universal do patrimônio, o advogado pode pedir a liberação de <b>até 20%</b> dos bens para honorários e despesas "
         "da defesa, em autos <b>sigilosos</b> e com o contrato, salvo nos crimes da <b>Lei de Drogas</b>.")

callout("pal", ["Se a Justiça <b>bloquear todos os bens</b> do cliente, o advogado pode pedir a liberação de até <b>20%</b> para pagar os honorários e os gastos com a defesa, salvo nos crimes ligados ao <b>tráfico</b> e casos semelhantes previstos em lei. Exemplo: o empresário investigado tem R$ 1 milhão bloqueado; até R$ 200.000 podem ser liberados para pagar a defesa."])
flashcards("fc6", [
    ("Quais são as três espécies de honorários?",
     "<b>Convencionados</b>, <b>arbitrados</b> judicialmente e de <b>sucumbência</b> (art. 22)."),
    ("Sem cláusula sobre pagamento, como se dividem os honorários?",
     "<b>1/3 no início</b>, 1/3 até a decisão de 1ª instância e 1/3 no final (art. 22, § 3º)."),
    ("O que acontece se o advogado junta o contrato antes do alvará?",
     "O juiz manda pagar os honorários <b>diretamente</b> a ele, por dedução do valor do cliente (art. 22, § 4º)."),
    ("Qual o limite da cláusula quota litis?",
     "Pagamento em <b>dinheiro</b> e, somada à sucumbência, <b>não pode superar</b> a vantagem do cliente (CED, art. 50)."),
    ("A quem pertence a sucumbência?",
     "Ao <b>advogado</b>, com direito autônomo de executá-la (art. 23)."),
    ("O acordo feito sem o advogado prejudica os honorários?",
     "<b>Não</b>, salvo se ele concordar (art. 24, § 4º)."),
    ("O advogado pode emitir duplicata pelos honorários?",
     "<b>Não</b>. Só fatura, que não pode ser protestada (CED, art. 52)."),
    ("O que o advogado deve fazer antes de cobrar o cliente na Justiça?",
     "<b>Renunciar</b> ao mandato (CED, art. 54)."),
    ("Qual o prazo de prescrição da cobrança de honorários?",
     "<b>5 anos</b> (art. 25)."),
    ("Quanto dos bens bloqueados pode ser liberado para a defesa?",
     "<b>Até 20%</b>, salvo nos crimes da Lei de Drogas (art. 24-A)."),
])
