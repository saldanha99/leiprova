# -*- coding: utf-8 -*-
# CAPÍTULO II — CONTRATO E MODALIDADES
opener("II", "Capítulo II", "O contrato<br/>e as suas formas",
       ["Antes de perguntar quais direitos alguém tem, é preciso saber se ele é empregado, e de que tipo. O doméstico, "
        "o temporário, o intermitente, o teletrabalhador, o aprendiz e o estagiário têm regras próprias.",
        "A FGV adora montar o caso com um nome enganoso no contrato e perguntar o que ele é de verdade."],
       [("Quem é empregado (art. 3º)", "c2-emp"), ("Contratos por prazo determinado", "c2-prazo"),
        ("Intermitente e tempo parcial", "c2-inter"), ("Temporário e terceirização", "c2-temp"),
        ("Empregado doméstico", "c2-dom"), ("Teletrabalho", "c2-tele"), ("Aprendiz e estagiário", "c2-apr"),
        ("Hipersuficiente e alteração do contrato", "c2-alt"), ("Flashcards do capítulo", "fc2")],
       "contract", "Cap. II · Contrato e modalidades", "cap2")

# ---------------------------------------------------------------------
H1("Quem é empregado (art. 3º)", "c2-emp", kicker="Capítulo II · A relação de emprego")
H2("Os cinco requisitos", "c2-emp-a", "alta")
P("Nem todo mundo que trabalha para alguém é <b>empregado</b>. O autônomo, o eventual, o voluntário e o estagiário trabalham, mas "
  "não têm vínculo de emprego. Empregado é quem reúne, ao mesmo tempo, os requisitos dos arts. 2º e 3º da CLT. Basta faltar um "
  "para não haver vínculo.")
table([["Requisito", "O que significa", "Exemplo de quando falta"],
       ["<b>Pessoa física</b>", "Só gente pode ser empregado, nunca uma empresa.", "Contrato com uma pessoa jurídica de verdade."],
       ["<b>Pessoalidade</b>", "O empregado não pode mandar outra pessoa no lugar dele.", "O pedreiro que manda o primo quando quer."],
       ["<b>Não eventualidade</b>", "O trabalho é ligado à rotina do negócio, não é um bico isolado.", "O eletricista chamado uma vez para consertar a fiação."],
       ["<b>Onerosidade</b>", "Há salário, ou a promessa dele.", "O voluntário da ONG (Lei 9.608/1998)."],
       ["<b>Subordinação</b>", "O empregado segue as ordens do empregador sobre como trabalhar.", "O autônomo que define o próprio método e horário."]],
      [0.2, 0.42, 0.38])
callout("mem", ["<b>\"PE-PE-NÃO-O-SU\"</b>: <b>PE</b>ssoa física, <b>PE</b>ssoalidade, <b>NÃO</b> eventualidade, <b>O</b>nerosidade, <b>SU</b>bordinação. "
                "Some-se a <b>alteridade</b>: o risco do negócio é do empregador (art. 2º)."])
callout("ana", [
    "Pense num <b>time de futebol</b>.",
    "- <b>\"O jogador do elenco\"</b> é o <b>empregado</b>: joga pessoalmente, todo jogo, recebe salário e obedece ao técnico.",
    "- <b>\"O jogador convidado para um amistoso\"</b> é o <b>eventual</b>: veio uma vez, para um evento isolado.",
    "- <b>\"O preparador físico terceirizado de outra empresa\"</b> é o <b>terceirizado</b>: trabalha ali, mas o empregador dele é outro.",
    "- <b>\"O torcedor que ajuda a lavar os uniformes por amor ao clube\"</b> é o <b>voluntário</b>: sem salário, sem vínculo."])
B("<b>Primazia da realidade:</b> vale o que acontece na prática, não o nome do contrato. Um \"contrato de prestação de serviços\" "
  "com os cinco requisitos é contrato de emprego.")
B("<b>Trabalho a distância</b> não afasta o vínculo: os meios telemáticos de comando equivalem às ordens pessoais (art. 6º).")
B("<b>Autônomo</b>: contratado com as formalidades legais, com ou sem exclusividade, de forma contínua ou não, não é empregado "
  "(art. 442-B), desde que não haja subordinação. Se houver, é fraude, e o vínculo é reconhecido.")
B("<b>Cooperativa</b>: não há vínculo entre a cooperativa e seus associados, nem entre estes e os tomadores (art. 442, parágrafo único), "
  "salvo fraude.")
callout("fgv", ["O caso típico: \"motorista contratado como MEI, com horário fixo, uniforme, metas e chefe que dá ordens\". "
                "A resposta é <b>vínculo de emprego</b>: há subordinação, e o MEI foi só uma roupa para esconder o contrato. "
                "O Tema 1.389 do STF sobre pejotização ainda não foi julgado; até lá, responda pela CLT."])

# ---------------------------------------------------------------------
callout("pal", ["Para ser <b>empregado</b> precisam estar presentes, juntos: <b>pessoa física</b>, <b>pessoalidade</b> (não manda outro no lugar), <b>não eventualidade</b> (trabalho ligado à rotina do negócio), <b>onerosidade</b> (recebe por isso) e <b>subordinação</b> (cumpre ordens). Exemplo: imagine que um advogado processe uma pizzaria pedindo o registro de um motoboy que trabalha todas as noites, com escala e uniforme: há os cinco requisitos."])
H1("Contratos por prazo determinado", "c2-prazo", kicker="Capítulo II · Modalidades")
H2("Quando cabem e quanto duram", "c2-prazo-a", "alta")
P("A regra é o contrato <b>por prazo indeterminado</b>: ninguém é contratado já sabendo a data de saída. O contrato com prazo é "
  "exceção e só vale nas hipóteses do art. 443, § 2º:")
B("<b>serviço</b> cuja natureza ou transitoriedade justifique o prazo (ex.: reforço de equipe para uma obra);")
B("<b>atividades empresariais</b> de caráter transitório (ex.: a loja de fantasias que só abre no Carnaval);")
B("<b>contrato de experiência</b>.")
table([["", "Prazo máximo", "Prorrogação"],
       ["Prazo determinado em geral", "<b>2 anos</b> (art. 445)", "<b>Uma</b> vez, dentro do limite (art. 451)"],
       ["Contrato de experiência", "<b>90 dias</b> (art. 445, parágrafo único)", "<b>Uma</b> vez, dentro dos 90 dias (Súmula 188)"]],
      [0.34, 0.33, 0.33])
B("Prorrogado <b>mais de uma vez</b>, passa a ser por prazo indeterminado (art. 451).")
B("Um novo contrato com prazo com o mesmo empregado, em menos de <b>6 meses</b> do fim do anterior, vira indeterminado, salvo se "
  "o primeiro acabou pela execução de serviços especializados ou por certos acontecimentos (art. 452).")
callout("caso", [
    "<i>Caso fictício.</i> Uma empresa contrata Ana em experiência por 45 dias, prorroga por mais 30 e, no fim, prorroga mais 15, "
    "totalizando 90 dias.",
    "O total respeita os 90 dias, mas houve <b>duas prorrogações</b>. Na segunda, o contrato passou a ser <b>por prazo indeterminado</b>. "
    "Se Ana for dispensada no fim, tem direito às verbas da dispensa sem justa causa, com aviso prévio e multa de 40% do FGTS."])

callout("pal", ["<b>Contrato por prazo determinado</b> já nasce com data para acabar. Dura no máximo <b>2 anos</b>; o <b>de experiência</b>, no máximo <b>90 dias</b>. Cada um pode ser prorrogado <b>uma vez</b>, dentro do limite. Exemplo: experiência de 45 dias prorrogada por mais 45 é válida; uma segunda prorrogação transforma o contrato em prazo indeterminado."])
H2("O fim antes do prazo", "c2-prazo-b", "alta")
B("Se o <b>empregador</b> rompe antes do termo, sem justa causa, paga ao empregado, como indenização, <b>metade</b> da remuneração "
  "a que ele teria direito até o fim do contrato (art. 479).")
B("Se o <b>empregado</b> sai antes, deve indenizar os prejuízos que causou, limitados ao que ele receberia na mesma situação (art. 480).")
B("Se o contrato tiver <b>cláusula assecuratória do direito recíproco de rescisão</b>, a ruptura antecipada segue as regras do "
  "contrato <b>por prazo indeterminado</b>, com aviso prévio (art. 481; Súmula 163).")
callout("mem", ["Rompeu antes? <b>Empregador paga a metade do que faltava</b> (art. 479). Com cláusula assecuratória, vira <b>aviso prévio</b> (art. 481)."])

# ---------------------------------------------------------------------
H1("Intermitente e tempo parcial", "c2-inter", kicker="Capítulo II · Modalidades")
H2("O contrato intermitente", "c2-inter-a", "alta")
P("No <b>intermitente</b> (art. 443, § 3º, e art. 452-A), o empregado só trabalha quando é <b>chamado</b>, alternando períodos "
  "de trabalho e de inatividade. Ele continua sendo empregado, com carteira assinada, mas só recebe pelas horas trabalhadas.")
callout("ana", [
    "Pense no <b>garçom de buffet</b>. \"O buffet\" (empregador) não precisa de garçom toda noite, só nas festas.",
    "- <b>\"Ligar para o garçom com 3 dias de antecedência\"</b> é a <b>convocação</b>.",
    "- <b>\"O garçom ter 1 dia útil para responder\"</b>: se ficar calado, entende-se que recusou.",
    "- <b>\"Recusar a festa de sábado\"</b> não é falta: ele continua empregado e pode aceitar a próxima."])
B("Contrato <b>escrito</b>, com o valor da hora, que não pode ser menor que o valor-hora do salário mínimo nem que o dos "
  "empregados da mesma função na empresa (art. 452-A).")
B("<b>Convocação</b> com pelo menos <b>3 dias corridos</b> de antecedência; resposta em <b>1 dia útil</b>; o silêncio é recusa (§§ 1º e 2º).")
B("A <b>recusa</b> não descaracteriza a subordinação (§ 3º). Aceita a oferta, quem descumprir sem justo motivo paga à outra parte "
  "<b>multa de 50%</b> da remuneração combinada (§ 4º).")
B("Ao fim de cada período de trabalho, o empregado recebe <b>na hora</b>: remuneração, férias proporcionais com 1/3, 13º "
  "proporcional, DSR e adicionais (§ 6º). O empregador recolhe INSS e FGTS (§ 8º).")
B("A cada 12 meses, tem direito a <b>1 mês de férias</b>, em que não pode ser convocado pelo mesmo empregador (§ 9º).")
callout("stf", [
    "<b>ADIs 5.826, 5.829 e 6.154 (dezembro de 2024): o intermitente é constitucional.</b> Federações de trabalhadores alegavam que o "
    "contrato intermitente deixava o empregado sem renda mínima garantida, à mercê das convocações, o que violaria a dignidade e o "
    "valor social do trabalho. O relator, ministro Fachin, chegou a votar pela inconstitucionalidade.",
    "A maioria do STF, porém, <b>validou</b> o modelo: a lei garante salário-hora mínimo, férias, 13º, FGTS e previdência, e o "
    "intermitente é uma forma de formalizar quem antes vivia de bicos sem carteira."])
callout("pal", ["<b>Intermitente</b> é o empregado chamado <b>só quando há serviço</b>. A empresa convoca com <b>3 dias corridos</b> de antecedência; ele tem <b>1 dia útil</b> para responder, e o silêncio vale como recusa, sem punição. Exemplo: o garçom de bufê é chamado para os casamentos de sábado e recebe só pelos eventos trabalhados, com férias, 13º e FGTS proporcionais."])
H2("O tempo parcial", "c2-inter-b", "media")
P("Já visto no Capítulo I: até 30 horas semanais sem hora extra, ou até 26 com até 6 extras (art. 58-A). O salário é "
  "proporcional ao dos empregados de tempo integral na mesma função. As férias seguem a regra geral, e o empregado pode "
  "converter 1/3 em abono (art. 58-A, § 6º).")

# ---------------------------------------------------------------------
H1("Temporário e terceirização", "c2-temp", kicker="Capítulo II · Lei 6.019/1974")
H2("O trabalho temporário", "c2-temp-a", "alta")
P("No <b>temporário</b>, há três personagens. A <b>empresa de trabalho temporário</b> (ETT) contrata o trabalhador e o coloca à "
  "disposição de uma <b>empresa tomadora</b>, que precisa de reforço por um período curto. O vínculo é com a ETT, não com a tomadora.")
callout("ana", [
    "Pense na <b>agência de modelos</b> que envia recepcionistas para uma feira.",
    "- <b>\"A agência\"</b> é a <b>empresa de trabalho temporário</b>: é ela que contrata e paga.",
    "- <b>\"A empresa que monta o estande na feira\"</b> é a <b>tomadora</b>: dá as ordens do dia a dia.",
    "- <b>\"A recepcionista\"</b> é a <b>trabalhadora temporária</b>, empregada da agência.",
    "Se a agência não pagar, a empresa do estande responde <b>subsidiariamente</b>; se a agência <b>falir</b>, responde <b>solidariamente</b>."])
B("Só cabe para <b>substituição transitória de pessoal permanente</b> (férias, licença) ou <b>demanda complementar de serviços</b> "
  "(pico sazonal) (art. 2º). Pode envolver atividade-meio ou atividade-fim da tomadora (art. 9º, § 3º).")
B("<b>Duração</b>: até <b>180 dias</b>, consecutivos ou não, prorrogáveis por mais <b>90 dias</b> (art. 10, §§ 1º e 2º).")
B("<b>Quarentena</b>: terminado o contrato, o mesmo trabalhador só pode voltar à mesma tomadora como temporário depois de <b>90 dias</b> (art. 10, § 5º).")
B("É <b>proibido</b> usar temporário para <b>substituir grevistas</b>, salvo nos casos previstos em lei (art. 2º, § 1º).")
B("<b>Responsabilidade da tomadora</b>: <b>subsidiária</b> pelas obrigações do período (art. 10, § 7º); <b>solidária</b> na falência da ETT (art. 16).")
B("O temporário tem remuneração equivalente à dos empregados da mesma categoria da tomadora (art. 12, a).")
callout("corr", ["<b>Temporário não é \"contrato por prazo determinado\" da CLT.</b> O prazo de 2 anos do art. 445 e o de 90 dias "
                 "da experiência não se aplicam aqui. Os números do temporário são <b>180 + 90</b>."])

callout("pal", ["<b>Trabalho temporário</b> é o de quem é contratado por uma <b>empresa de trabalho temporário</b> para cobrir uma <b>substituição</b> (a funcionária de licença) ou um <b>pico de demanda</b> (o Natal). Dura até <b>180 dias</b>, prorrogáveis por mais <b>90</b>. Exemplo: a loja contrata, pela agência, vendedores extras de novembro a janeiro."])
H2("A terceirização", "c2-temp-b", "alta")
P("Na <b>terceirização</b>, uma empresa (a <b>contratante</b>) transfere uma atividade sua a outra empresa (a <b>prestadora</b>), "
  "que executa o serviço com os seus próprios empregados. Desde 2017, a terceirização pode envolver <b>qualquer atividade</b>, "
  "inclusive a <b>atividade principal</b> (art. 4º-A da Lei 6.019).")
callout("stf", [
    "<b>ADPF 324 e RE 958.252, Tema 725 (2018): a terceirização da atividade-fim.</b> A Súmula 331 do TST só admitia terceirizar "
    "atividades-meio, como limpeza e vigilância. Terceirizar a atividade-fim gerava vínculo direto com a tomadora. Uma empresa de "
    "celulose, condenada por terceirizar o reflorestamento, levou o caso ao STF.",
    "O Supremo decidiu que é <b>lícita a terceirização de qualquer atividade</b>, meio ou fim, mantida a <b>responsabilidade "
    "subsidiária</b> da contratante. A distinção entre atividade-meio e atividade-fim deixou de importar."])
B("A prestadora deve ser pessoa jurídica de direito privado com <b>capacidade econômica</b> compatível (art. 4º-A).")
B("Quando o serviço é feito nas dependências da contratante, os terceirizados têm as mesmas condições de <b>alimentação</b> no "
  "refeitório, <b>transporte</b>, <b>atendimento médico</b> e <b>treinamento</b> dos empregados dela (art. 4º-C). Salário igual "
  "<b>não</b> é obrigatório; só se as empresas combinarem (art. 4º-C, § 1º).")
B("<b>Quarentena de 18 meses</b>: o empregado dispensado pela contratante não pode voltar a trabalhar para ela como terceirizado "
  "antes de 18 meses (art. 5º-D), nem a prestadora pode ter como sócio quem foi empregado da contratante nos últimos 18 meses (art. 5º-C).")
B("Na <b>Administração Pública</b>, a terceirização irregular <b>não gera vínculo</b> com o ente público, porque falta concurso "
  "(art. 37, II, da CF; Súmula 331, II). A responsabilidade dela é tratada no Capítulo VII.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Terceirizar</b> é a empresa (<b>tomadora</b>) contratar outra empresa (<b>prestadora</b>) para fazer um serviço, inclusive na sua <b>atividade principal</b> (STF, 2018). O empregado é da prestadora; a tomadora responde <b>se a prestadora não pagar</b> (subsidiariamente). Exemplo: o vigilante é empregado da empresa de segurança, e o banco paga as verbas se ela sumir."])
H1("Empregado doméstico", "c2-dom", kicker="Capítulo II · LC 150/2015")
H2("Quem é e quais direitos tem", "c2-dom-a", "alta")
P("Doméstico é quem presta serviços de forma contínua, subordinada, onerosa e pessoal, <b>sem finalidade lucrativa</b>, a uma "
  "<b>pessoa ou família</b>, no <b>âmbito residencial</b>, por <b>mais de 2 dias por semana</b> (art. 1º da LC 150). É proibido "
  "contratar menor de 18 anos.")
callout("ana", [
    "Na <b>casa de uma família</b>:",
    "- <b>\"A cozinheira que vem segunda, quarta e sexta\"</b> (3 dias) é <b>empregada doméstica</b>.",
    "- <b>\"A faxineira que vem toda terça\"</b> (1 dia) é <b>diarista</b>, sem vínculo.",
    "- <b>\"O motorista da família\"</b> e <b>\"o caseiro do sítio de lazer\"</b> também são domésticos: o que importa é a falta de lucro, não a tarefa.",
    "- <b>\"A cozinheira que também faz marmitas que a patroa vende\"</b> deixa de ser doméstica: há finalidade lucrativa."])
table([["Tema", "Regra do doméstico (LC 150)"],
       ["Jornada", "8h diárias e 44h semanais, hora extra com 50% (art. 2º)"],
       ["Banco de horas", "As <b>40 primeiras horas</b> extras do mês são pagas; o excesso pode ser compensado em até <b>1 ano</b> (art. 2º, § 5º)"],
       ["12x36", "Por acordo escrito (art. 10)"],
       ["Intervalo", "1 a 2 horas; reduzível a <b>30 minutos</b> por acordo escrito (art. 13)"],
       ["Viagem", "Hora de acompanhamento paga com no mínimo <b>25%</b> a mais (art. 11)"],
       ["Férias", "30 dias + 1/3; fracionáveis em <b>2 períodos</b>, um de no mínimo 14 dias (art. 17)"],
       ["FGTS", "<b>Obrigatório</b>: 8% + <b>3,2%</b> mensais para a indenização da dispensa (art. 22)"],
       ["Seguro-desemprego", "Até <b>3 parcelas</b> de um salário mínimo (art. 26)"],
       ["Descontos proibidos", "Alimentação, vestuário, higiene e moradia no local de trabalho (art. 18)"]],
      [0.24, 0.76])
B("O depósito de <b>3,2%</b> substitui a multa de 40%: na dispensa sem justa causa, o empregado saca tudo; na justa causa, no pedido "
  "de demissão, na aposentadoria ou na morte, o valor volta ao empregador; na culpa recíproca, divide-se pela metade (art. 22).")
B("Contrato de experiência de até 90 dias; prazo determinado para substituir outro doméstico afastado (art. 4º).")
B("Justa causa do doméstico inclui <b>maus-tratos</b> a idoso, enfermo, pessoa com deficiência ou criança sob seus cuidados (art. 27, I).")
callout("fgv", ["Pegadinha frequente: \"diarista que trabalha 2 dias por semana tem vínculo?\" <b>Não</b>: a lei exige <b>mais de 2</b> dias. Com 3, tem."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Doméstico</b> é quem trabalha para uma <b>pessoa ou família</b>, na casa dela, <b>sem fins lucrativos</b>, por <b>mais de 2 dias</b> por semana. Exemplo: a cuidadora que vai 3 vezes por semana à casa da idosa é doméstica; a diarista que vai 1 vez não é."])
H1("Teletrabalho", "c2-tele", kicker="Capítulo II · Arts. 75-A a 75-F")
H2("As regras do trabalho remoto", "c2-tele-a", "alta")
P("<b>Teletrabalho</b> é a prestação de serviços fora das dependências do empregador, de forma <b>preponderante ou não</b>, com uso "
  "de tecnologia, e que não seja trabalho externo (art. 75-B, com a Lei 14.442/2022). Ir à empresa com habitualidade para tarefas "
  "específicas <b>não</b> descaracteriza o teletrabalho (§ 1º).")
B("Pode ser <b>por jornada</b> (com controle e hora extra) ou <b>por produção ou tarefa</b> (fora do capítulo de jornada, art. 62, III) (art. 75-B, § 2º).")
B("Deve constar <b>expressamente</b> do contrato (art. 75-C).")
B("<b>Presencial → teletrabalho</b>: só por <b>mútuo acordo</b>, com aditivo (art. 75-C, § 1º).")
B("<b>Teletrabalho → presencial</b>: por <b>decisão do empregador</b>, com transição mínima de <b>15 dias</b> (art. 75-C, § 2º).")
B("<b>Equipamentos e despesas</b>: a responsabilidade é definida em <b>contrato escrito</b>; o que o empregador fornece <b>não é salário</b> (art. 75-D).")
B("O tempo de uso de aplicativos e equipamentos <b>fora da jornada</b> não é tempo à disposição nem sobreaviso, salvo acordo (art. 75-B, § 5º).")
B("Têm <b>prioridade</b> para o teletrabalho os empregados com deficiência e os com filhos ou crianças sob guarda judicial de até <b>4 anos</b> (art. 75-F).")
B("Aplica-se a lei e a norma coletiva da <b>base territorial do estabelecimento de lotação</b> do empregado (art. 75-B, § 7º).")
callout("caso", [
    "<i>Caso fictício.</i> Carla trabalha em casa e controla sua jornada por login no sistema. A empresa, sem aviso, manda que ela "
    "volte ao escritório na segunda-feira seguinte.",
    "A volta ao presencial é decisão do empregador, mas exige <b>transição mínima de 15 dias</b> e registro em aditivo. E, como "
    "Carla trabalha <b>por jornada</b>, tem direito a horas extras se ultrapassar o limite."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Teletrabalho</b> é o trabalho feito <b>fora da empresa</b>, com uso de tecnologia, de forma preponderante ou não. Quem é contratado <b>por produção ou tarefa</b> fica fora do controle de jornada e não recebe hora extra; quem é contratado <b>por jornada</b>, recebe. Exemplo: a tradutora que ganha por página traduzida não tem hora extra."])
H1("Aprendiz e estagiário", "c2-apr", kicker="Capítulo II · Formação profissional")
H2("O aprendiz (arts. 428 a 433)", "c2-apr-a", "media")
P("O aprendiz é <b>empregado</b>, com carteira assinada, num contrato especial em que o empregador se obriga a dar formação "
  "técnico-profissional, e o aprendiz, a aprender com zelo.")
table([["Ponto", "Regra"],
       ["Idade", "De <b>14 a 24 anos</b>; sem limite máximo para a pessoa com deficiência (art. 428, § 5º)"],
       ["Prazo", "Até <b>2 anos</b>, salvo aprendiz com deficiência (art. 428, § 3º)"],
       ["Salário", "Salário mínimo <b>hora</b>, salvo condição mais favorável (art. 428, § 2º)"],
       ["Jornada", "Até <b>6 horas</b>; até <b>8 horas</b> se já concluiu o ensino fundamental, contando as aulas teóricas. "
                   "<b>Proibidas</b> a prorrogação e a compensação (art. 432)"],
       ["FGTS", "Alíquota de <b>2%</b> (Lei 8.036, art. 15, § 7º)"],
       ["Cota", "De <b>5% a 15%</b> dos trabalhadores cujas funções exijam formação profissional (art. 429)"]],
      [0.18, 0.82])
B("O contrato termina no seu <b>termo</b>, quando o aprendiz faz <b>24 anos</b> (salvo PcD), ou antes por desempenho insuficiente, "
  "falta disciplinar grave, ausência injustificada à escola que cause perda do ano letivo, ou a pedido do aprendiz (art. 433). "
  "Nesses casos <b>não</b> se aplicam as indenizações dos arts. 479 e 480 (art. 433, § 2º).")
H2("O estagiário (Lei 11.788/2008)", "c2-apr-b", "media")
P("O estágio <b>não</b> cria vínculo de emprego, desde que cumpra os requisitos: <b>matrícula e frequência</b> regulares, "
  "<b>termo de compromisso</b> entre aluno, empresa e escola, e <b>compatibilidade</b> entre as atividades e o curso (art. 3º). "
  "Descumprido qualquer requisito, há <b>vínculo de emprego</b> (art. 3º, § 2º).")
table([["Ponto", "Regra"],
       ["Jornada", "<b>4h/dia e 20h/semana</b> (educação especial e anos finais do fundamental na EJA); "
                   "<b>6h/dia e 30h/semana</b> (ensino superior, profissional e médio regular) (art. 10)"],
       ["Duração", "Até <b>2 anos</b> na mesma empresa, salvo estagiário com deficiência (art. 11)"],
       ["Bolsa e transporte", "<b>Obrigatórios</b> no estágio <b>não obrigatório</b> (art. 12)"],
       ["Recesso", "<b>30 dias</b> a cada 1 ano de estágio, remunerado se houver bolsa, de preferência nas férias escolares; proporcional se menor (art. 13)"],
       ["Seguro", "Contra acidentes pessoais, a cargo da empresa ou da escola (art. 9º, IV)"]],
      [0.2, 0.8])
callout("mem", ["Aprendiz é <b>empregado</b> (FGTS 2%, 14 a 24 anos). Estagiário <b>não é</b> (bolsa, recesso, sem FGTS). Os dois: <b>2 anos</b>, salvo PcD."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Aprendiz</b> é empregado, de <b>14 a 24 anos</b>, com contrato de até <b>2 anos</b> e curso de formação; tem carteira assinada e FGTS de <b>2%</b>. <b>Estagiário</b> <b>não é empregado</b>: tem termo de compromisso com a escola e bolsa. Exemplo: se o estagiário de Direito só tira cópias e serve café, o estágio é fraude e ele vira empregado."])
H1("Hipersuficiente e alteração do contrato", "c2-alt", kicker="Capítulo II · Tema que faltou no seu mapa")
H2("O empregado hipersuficiente", "c2-alt-a", "media")
P("O empregado com <b>diploma de nível superior</b> e salário mensal <b>igual ou maior que 2 vezes o teto</b> dos benefícios do "
  "INSS pode negociar diretamente com o empregador, e o que for combinado tem a <b>mesma força de uma norma coletiva</b> nos temas "
  "do art. 611-A (art. 444, parágrafo único).")
B("<b>Cláusula de arbitragem</b> nos contratos individuais: só para salário maior que 2 vezes o teto do INSS, por iniciativa do "
  "empregado ou com a sua concordância expressa (art. 507-A). Aqui <b>não</b> se exige diploma.")
callout("corr", ["Os dois institutos se confundem. <b>Hipersuficiente</b> (art. 444) = diploma <b>e</b> salário ≥ 2x o teto. "
                 "<b>Arbitragem</b> (art. 507-A) = só salário <b>superior</b> a 2x o teto."])
callout("pal", ["<b>Hipersuficiente</b> é o empregado com <b>diploma de curso superior</b> e salário igual ou maior que <b>2 vezes o teto do INSS</b>. Ele pode negociar diretamente com a empresa os temas do art. 611-A, com a mesma força de uma norma coletiva. Exemplo: o diretor financeiro combina sozinho com a empresa um banco de horas diferente."])
H2("Alteração do contrato e transferência", "c2-alt-b", "media")
B("Alteração do contrato só por <b>mútuo consentimento</b> e desde que <b>não cause prejuízo</b> ao empregado, sob pena de nulidade (art. 468).")
B("<b>Reversão</b>: o empregado de confiança pode voltar ao cargo efetivo. A gratificação <b>não se incorpora</b>, qualquer que "
  "seja o tempo na função (art. 468, §§ 1º e 2º). Isso superou a Súmula 372, I, do TST.")
B("<b>Transferência</b> que exige mudança de <b>domicílio</b> depende da concordância do empregado (art. 469). Dispensam a "
  "concordância: cargo de confiança, cláusula contratual com real necessidade de serviço e <b>extinção do estabelecimento</b>.")
B("Na transferência <b>provisória</b>, paga-se <b>adicional de 25%</b> enquanto durar (art. 469, § 3º; OJ 113: devido só na provisória).")
B("As despesas da transferência correm por conta do <b>empregador</b> (art. 470).")

flashcards("fc2", [
    ("Quais os requisitos da relação de emprego?",
     "<b>Pessoa física, pessoalidade, não eventualidade, onerosidade e subordinação</b> (arts. 2º e 3º). Falta um, não há vínculo."),
    ("Contrato de experiência prorrogado duas vezes, dentro dos 90 dias, é válido?",
     "<b>Não.</b> Só cabe <b>uma</b> prorrogação (art. 451; Súmula 188). Com a segunda, vira contrato por prazo indeterminado."),
    ("No intermitente, quanto tempo o empregado tem para responder à convocação?",
     "<b>1 dia útil</b>; o silêncio é recusa. A convocação deve vir com <b>3 dias corridos</b> de antecedência (art. 452-A)."),
    ("Qual a duração máxima do trabalho temporário?",
     "<b>180 dias</b>, consecutivos ou não, + <b>90</b> de prorrogação (Lei 6.019, art. 10). Proibido para substituir grevistas."),
    ("É lícito terceirizar a atividade-fim?",
     "<b>Sim</b> (Lei 6.019, art. 4º-A; Tema 725 do STF), com responsabilidade <b>subsidiária</b> da contratante."),
    ("Faxineira que trabalha 2 dias por semana na mesma casa é doméstica?",
     "<b>Não.</b> A LC 150 exige trabalho por <b>mais de 2 dias</b> por semana."),
    ("O teletrabalhador pode ser mandado de volta ao presencial sem o seu acordo?",
     "<b>Sim</b>, por decisão do empregador, com transição mínima de <b>15 dias</b> (art. 75-C, § 2º)."),
    ("Qual o prazo máximo do estágio na mesma empresa?",
     "<b>2 anos</b>, salvo estagiário com deficiência (Lei 11.788, art. 11)."),
])
