# -*- coding: utf-8 -*-
# CAPÍTULO III — PRERROGATIVAS
opener("III", "Capítulo III", "Prerrogativas<br/>do advogado",
       ["Prerrogativa não é privilégio do advogado: é a garantia do cliente. Quando o Estatuto protege o escritório, a conversa com o "
        "preso ou o acesso aos autos, está protegendo o direito de defesa de quem o advogado representa.",
        "É um dos temas campeões da prova. A FGV cobra a busca no escritório, a prisão do advogado, o acesso aos autos e ao inquérito, "
        "a comunicação com o preso, os direitos da advogada gestante e lactante e o desagravo."],
       [("Independência e imunidade", "c3-imun"), ("O escritório e a busca", "c3-busca"), ("A prisão do advogado", "c3-pris"),
        ("Acesso ao preso e ao investigado", "c3-preso"), ("Acesso aos autos", "c3-autos"),
        ("Advogada gestante, lactante e adotante", "c3-gest"), ("Outros direitos do art. 7º", "c3-out"),
        ("O desagravo público", "c3-desag"), ("Flashcards do capítulo", "fc3")],
       "key", "Cap. III · Prerrogativas", "cap3")

# ---------------------------------------------------------------------
H1("Independência e imunidade", "c3-imun", kicker="Capítulo III · EAOAB, arts. 6º e 7º, § 2º")
H2("Sem hierarquia", "c3-imun-a", "alta")
P("Não há <b>hierarquia nem subordinação</b> entre advogados, magistrados e membros do Ministério Público: todos devem tratar-se com "
  "consideração e respeito recíprocos (art. 6º). As autoridades e servidores devem dispensar ao advogado tratamento compatível com a "
  "dignidade da advocacia.")
callout("pal", ["<b>Não há hierarquia</b> entre advogados, juízes e membros do MP: todos devem se tratar com <b>respeito recíproco</b>. Exemplo: o juiz não pode dar ordens pessoais ao advogado nem tratá-lo como subordinado."])
H2("A imunidade profissional", "c3-imun-b", "altissima")
P("O advogado tem <b>imunidade profissional</b>: não constitui <b>injúria ou difamação</b> puníveis qualquer manifestação de sua parte, "
  "no exercício de sua atividade, em juízo ou fora dele, sem prejuízo das <b>sanções disciplinares</b> pelos excessos (art. 7º, § 2º). "
  "O advogado é inviolável por seus atos e manifestações no exercício da profissão, nos limites da lei (art. 2º, § 3º).")
callout("stf", [
    "<b>ADI 1127 (2006): o desacato ficou de fora.</b> O texto original do § 2º também incluía o crime de <b>desacato</b> na imunidade.",
    "O STF declarou inconstitucional a expressão \"ou desacato\". Assim, a imunidade cobre só a <b>injúria</b> e a <b>difamação</b>. "
    "O advogado que desacata um juiz ou uma autoridade responde pelo crime. A <b>calúnia</b> (imputar falsamente um crime) também nunca "
    "esteve coberta."])
ill("O que a imunidade cobre", 118, grid_fn(
    ["COBERTO PELA IMUNIDADE?", "POR QUÊ"],
    [("Injúria e difamação", [True, "art. 7º, § 2º"]),
     ("Desacato", [False, "derrubado na ADI 1127"]),
     ("Calúnia", [False, "nunca esteve no texto"])], head_h=26),
    caption="Mesmo nos casos cobertos, o excesso pode gerar punição disciplinar na OAB.")
conceito("Advogado, juiz e promotor estão no <b>mesmo nível</b>. A imunidade cobre a <b>injúria e a difamação</b> no exercício da "
         "profissão, mas não o desacato nem a calúnia, e não impede a punição disciplinar pelos excessos.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Imunidade profissional</b>: o advogado não comete <b>injúria nem difamação</b> pelo que diz ou escreve no exercício da profissão, embora responda na OAB por excessos. O <b>desacato</b> não está coberto (STF). Exemplo: na petição, o advogado diz que a decisão é \"absurda e contrária à lei\"; isso não é crime."])
H1("O escritório e a busca", "c3-busca", kicker="Capítulo III · EAOAB, art. 7º, II e §§ 6º a 7º")
H2("A inviolabilidade", "c3-busca-a", "altissima")
P("É direito do advogado a <b>inviolabilidade</b> do seu escritório ou local de trabalho, dos seus instrumentos de trabalho, da sua "
  "correspondência escrita, eletrônica, telefônica e telemática, desde que relativas ao <b>exercício da advocacia</b> (art. 7º, II).")
callout("pal", ["<b>Inviolabilidade do escritório</b>: o local de trabalho, os arquivos, os dados e as comunicações do advogado são protegidos, porque guardam os <b>segredos dos clientes</b>. Exemplo: a polícia não pode entrar no escritório para procurar provas contra um cliente do advogado."])
H2("Quando a busca é possível", "c3-busca-b", "altissima")
P("Havendo <b>indícios de autoria e materialidade</b> de crime praticado <b>pelo próprio advogado</b>, o juiz pode quebrar a "
  "inviolabilidade (art. 7º, § 6º). As condições:")
ill("Os requisitos da busca no escritório", 128, steps([
    ("Indícios", "de crime praticado pelo próprio advogado"),
    ("Juiz", "decisão motivada"),
    ("Mandado", "específico e pormenorizado"),
    ("OAB presente", "representante acompanha o cumprimento"),
    ("Clientes", "documentos deles ficam protegidos")]))
B("É <b>vedada</b> a utilização dos documentos, mídias e objetos dos <b>clientes</b> do advogado investigado, bem como dos instrumentos "
  "de trabalho com informações sobre clientes (§ 6º).")
B("Essa proteção <b>não se estende</b> aos clientes que estejam sendo formalmente investigados como <b>partícipes ou coautores</b> do "
  "advogado (§ 7º).")
callout("ana", [
    "Pense no escritório como o <b>cofre dos clientes</b>, e não do advogado.",
    "- <b>\"O cofre\"</b> só é aberto se o próprio <b>dono da chave</b> (o advogado) for suspeito de crime.",
    "- <b>\"O que está dentro\"</b> pertence a outras pessoas (os clientes) e não pode ser usado contra elas, salvo se forem cúmplices."])
callout("pal", ["A busca no escritório só cabe se houver indícios de que <b>o próprio advogado</b> cometeu crime, com <b>decisão judicial motivada</b>, <b>mandado específico</b> e a presença de um <b>representante da OAB</b>. Os documentos dos clientes não podem ser usados, salvo se eles forem coautores do crime. Exemplo: o advogado investigado por lavagem de dinheiro tem o escritório revistado na presença de um conselheiro da OAB."])
H2("O que a Lei 14.365/2022 acrescentou", "c3-busca-c", "alta")
B("A medida cautelar que viole o escritório <b>não pode ser fundamentada exclusivamente</b> em declarações de <b>colaborador premiado</b> "
  "sem confirmação por outros meios de prova (§ 6º-A).")
B("O representante da OAB tem o direito de ser respeitado e deve zelar pelo fiel cumprimento do mandado; a análise do material "
  "apreendido também pode ser acompanhada pela OAB e pelo advogado investigado.")
B("É <b>vedado ao advogado</b> fazer <b>colaboração premiada contra quem seja ou tenha sido seu cliente</b>. A violação gera processo "
  "disciplinar que pode levar à <b>exclusão</b>, sem prejuízo do crime de violação de segredo profissional (§ 6º-I).")
callout("caso", ["<b>Caso fictício.</b> A Polícia Federal investiga o advogado Hugo por lavagem de dinheiro. O juiz expede mandado genérico, "
                 "\"para apreender o que for encontrado\", e a diligência ocorre sem ninguém da OAB. A busca é ilegal duas vezes: o mandado "
                 "precisa ser <b>específico e pormenorizado</b> e deve ser cumprido <b>na presença de representante da OAB</b>."])
callout("upd", ["Violar o escritório, a correspondência ou os instrumentos de trabalho (art. 7º, II) é <b>crime</b> (art. 7º-B). Desde "
                "a Lei 14.365/2022, a pena é de <b>detenção de 2 a 4 anos, e multa</b>. Antes, era de 3 meses a 1 ano."])
conceito("O escritório é <b>inviolável</b>. A busca só cabe com indícios de crime <b>do próprio advogado</b>, por decisão motivada, com "
         "mandado <b>específico</b> e na presença da <b>OAB</b>; os documentos dos clientes não podem ser usados, salvo se forem coautores.")

# ---------------------------------------------------------------------
callout("pal", ["A Lei 14.365/2022 reforçou as proteções: proibiu que o advogado faça <b>colaboração premiada contra o próprio cliente</b> e detalhou a busca, inclusive a análise do material apreendido. Exemplo: o advogado investigado não pode delatar os segredos que o cliente lhe confiou."])
H1("A prisão do advogado", "c3-pris", kicker="Capítulo III · EAOAB, art. 7º, IV, V e § 3º")
H2("Flagrante por motivo profissional", "c3-pris-a", "altissima")
P("O advogado só pode ser preso em <b>flagrante</b>, <b>por motivo ligado ao exercício da profissão</b>, em caso de <b>crime inafiançável</b> "
  "(art. 7º, § 3º).")
table([["Situação", "Regra"],
       ["Flagrante por <b>motivo ligado à profissão</b>", "Só em crime <b>inafiançável</b>, com a <b>presença de representante da OAB</b> na lavratura do auto, sob pena de <b>nulidade</b> (art. 7º, IV e § 3º)"],
       ["Flagrante por <b>outro motivo</b> (fora da profissão)", "Pode ser preso como qualquer pessoa; basta a <b>comunicação expressa</b> à seccional da OAB (art. 7º, IV)"],
       ["Prisão <b>antes do trânsito em julgado</b>", "Em <b>sala de Estado-Maior</b>, com instalações e comodidades condignas; na falta dela, em <b>prisão domiciliar</b> (art. 7º, V)"]],
      [0.34, 0.66])
callout("caso", ["<b>Caso fictício.</b> Durante uma audiência, o advogado Ivo xinga o juiz, que dá voz de prisão por desacato. O desacato "
                 "é crime <b>afiançável</b> e está ligado ao exercício da profissão: Ivo <b>não pode</b> ser preso em flagrante. Mas pode "
                 "responder ao processo penal depois. Se, no fim de semana, Ivo fosse flagrado dirigindo embriagado, poderia ser preso "
                 "como qualquer pessoa, com comunicação à OAB."])
callout("stf", [
    "<b>ADI 1127: a sala de Estado-Maior.</b> O texto original dizia que as instalações deviam ser \"assim reconhecidas pela OAB\". "
    "O STF derrubou essa expressão: a OAB não decide se a sala é adequada.",
    "O STF entende que sala de Estado-Maior é um compartimento em unidade das Forças Armadas ou de forças auxiliares, <b>sem grades</b>, "
    "e não uma cela. Na falta dela, o advogado tem direito à <b>prisão domiciliar</b>. O direito vale até o <b>trânsito em julgado</b> da condenação."])
conceito("Por motivo profissional, o advogado só é preso em flagrante de crime <b>inafiançável</b>, com a <b>OAB presente</b>. Fora "
         "da profissão, basta comunicar a OAB. Antes do trânsito em julgado, fica em <b>sala de Estado-Maior</b> ou em casa.")

# ---------------------------------------------------------------------
callout("pal", ["Por fato ligado à profissão, o advogado só é preso em <b>flagrante de crime inafiançável</b>, com a presença de um <b>representante da OAB</b>. Antes do trânsito em julgado, tem direito a <b>sala de Estado-Maior</b> (sala sem grades, em quartel) ou, na falta, a prisão domiciliar. Exemplo: o advogado que xinga o delegado na delegacia não pode ser preso em flagrante por isso."])
H1("Acesso ao preso e ao investigado", "c3-preso", kicker="Capítulo III · EAOAB, art. 7º, III e XXI")
H2("Falar com o cliente preso", "c3-preso-a", "altissima")
P("O advogado tem direito de se comunicar com seus clientes, <b>pessoal e reservadamente</b>, <b>mesmo sem procuração</b>, quando "
  "estiverem presos, detidos ou recolhidos em estabelecimentos civis ou militares, <b>ainda que considerados incomunicáveis</b> (art. 7º, III).")
callout("fgv", ["Três palavras que a FGV troca: <b>reservadamente</b> (sem ninguém ouvindo), <b>sem procuração</b> e <b>ainda que "
                "incomunicável</b>. O delegado que exige procuração para o advogado falar com o preso viola a prerrogativa, o que é "
                "crime (art. 7º-B)."])
callout("pal", ["O advogado pode falar com o cliente preso <b>pessoal e reservadamente</b>, <b>mesmo sem procuração</b> e mesmo que o preso esteja incomunicável. Exemplo: a família pede a um advogado que vá à delegacia; ele entra e conversa a sós com o preso, sem procuração."])
H2("Assistir o cliente na investigação", "c3-preso-b", "altissima")
P("O advogado pode <b>assistir a seus clientes investigados</b> durante a apuração de infrações, <b>sob pena de nulidade absoluta</b> do "
  "interrogatório ou depoimento e de todos os elementos dele derivados. Pode, inclusive, apresentar <b>razões e quesitos</b> "
  "(art. 7º, XXI, Lei 13.245/2016).")
callout("caso", ["<b>Caso fictício.</b> O investigado chega à delegacia com a advogada Lara. O delegado diz que ela pode esperar do lado de "
                 "fora durante o interrogatório. A recusa gera <b>nulidade absoluta</b> do interrogatório e das provas que dele "
                 "decorrerem. Lara pode acompanhar o ato e formular quesitos."])
conceito("O advogado fala com o cliente preso <b>pessoal e reservadamente</b>, sem procuração, mesmo que ele esteja incomunicável; e "
         "acompanha o cliente investigado, sob pena de <b>nulidade absoluta</b> do interrogatório.")

# ---------------------------------------------------------------------
callout("pal", ["O advogado pode <b>assistir o cliente investigado</b> durante a investigação, inclusive nos depoimentos, sob pena de <b>nulidade</b> do ato; pode apresentar <b>razões e quesitos</b>. Exemplo: o delegado não pode impedir o advogado de acompanhar o interrogatório do cliente."])
H1("Acesso aos autos", "c3-autos", kicker="Capítulo III · EAOAB, art. 7º, XIII a XVI e §§ 1º, 10 a 12; SV 14")
H2("Processos e investigações", "c3-autos-a", "altissima")
table([["Direito", "Procuração?", "Regra"],
       ["<b>Examinar</b> autos de processos, findos ou em andamento, no Judiciário, Legislativo ou Administração (XIII)", "<b>Não</b>, salvo sigilo",
        "Pode obter cópias, em meio físico ou digital"],
       ["<b>Examinar</b> autos de flagrante e de <b>investigações de qualquer natureza</b>, em qualquer instituição (XIV)", "<b>Não</b>, salvo sigilo",
        "Ainda que conclusos à autoridade; pode copiar e tomar apontamentos"],
       ["<b>Ter vista</b> dos processos e <b>retirá-los</b> pelos prazos legais (XV)", "<b>Sim</b> (é advogado da causa)",
        "Não vale em processo sigiloso ou com documentos originais de difícil restauração"],
       ["<b>Retirar</b> autos de processos <b>findos</b> (XVI)", "<b>Não</b>", "Pelo prazo de <b>10 dias</b>"]],
      [0.46, 0.2, 0.34])
B("Nos autos <b>sigilosos</b>, o advogado precisa apresentar <b>procuração</b> (§ 10).")
B("A autoridade pode <b>delimitar</b> o acesso aos elementos de prova relativos a <b>diligências em andamento e ainda não documentadas</b>, "
  "quando houver risco de comprometer a eficácia delas (§ 11).")
B("Negar o acesso, fornecer autos incompletos ou retirar peças já incluídas gera <b>responsabilização criminal e funcional</b> por abuso de "
  "autoridade (§ 12).")
callout("stf", [
    "<b>Súmula Vinculante 14: o acesso ao inquérito.</b> Defensores não conseguiam ver as provas de inquéritos sigilosos, nem mesmo as que "
    "já tinham sido colhidas contra o cliente.",
    "O STF editou a súmula: é direito do defensor, no interesse do representado, ter <b>acesso amplo</b> aos elementos de prova que, <b>já "
    "documentados</b> em procedimento investigatório realizado por órgão com competência de polícia judiciária, digam respeito ao exercício "
    "do direito de defesa. Diligência <b>em curso</b> (uma interceptação telefônica ainda em andamento, por exemplo) não precisa ser mostrada."])
callout("fgv", ["Não confunda: <b>retirar autos findos</b>, sem procuração, por <b>10 dias</b> (XVI). Perde esse direito, até o fim do "
                "processo, o advogado que deixou de devolver autos no prazo e só o fez depois de intimado (§ 1º, 3)."])
conceito("O advogado examina processos e investigações <b>mesmo sem procuração</b>, salvo sigilo, e pode ver tudo o que já está "
         "<b>documentado</b>. Só as diligências em curso podem ser escondidas (SV 14).")

# ---------------------------------------------------------------------
callout("pal", ["O advogado pode examinar autos de <b>processos e investigações</b>, mesmo <b>sem procuração</b>. Se forem <b>sigilosos</b>, precisa de procuração. Na investigação, tem acesso às provas <b>já documentadas</b>, mas não às diligências em andamento (Súmula Vinculante 14). Exemplo: o advogado vê o depoimento já colhido, mas não o pedido de busca que ainda vai ser cumprido."])
H1("Advogada gestante, lactante e adotante", "c3-gest", kicker="Capítulo III · EAOAB, art. 7º-A (Lei 13.363/2016)")
H2("Os quatro direitos", "c3-gest-a", "alta")
table([["Quem", "Direito", "Por quanto tempo"],
       ["<b>Gestante</b>", "Entrar nos tribunais <b>sem passar por detector de metais e raio X</b>; <b>vaga reservada</b> na garagem do fórum",
        "Enquanto durar a gravidez"],
       ["<b>Lactante, adotante ou que deu à luz</b>", "Acesso a <b>creche</b>, onde houver, ou a local adequado para atender o bebê",
        "Período do art. 392 da CLT (120 dias) para adotante e quem deu à luz"],
       ["<b>Gestante, lactante, adotante ou que deu à luz</b>", "<b>Preferência</b> na ordem das sustentações orais e das audiências do dia, comprovando a condição",
        "Gravidez e amamentação; 120 dias para adotante e quem deu à luz"],
       ["<b>Adotante ou que deu à luz</b>", "<b>Suspensão dos prazos</b> processuais, quando for a <b>única patrona</b> da causa, notificando o cliente por escrito",
        "<b>30 dias</b> (CPC, art. 313, IX e § 6º)"]],
      [0.26, 0.48, 0.26])
callout("mem", ["O pai também tem direito: quando o advogado <b>único patrono</b> da causa se torna pai, o processo é suspenso por "
                "<b>8 dias</b> (CPC, art. 313, X e § 7º), notificando o cliente por escrito. Mãe: <b>30 dias</b>. Pai: <b>8 dias</b>."])
callout("caso", ["<b>Caso fictício.</b> A advogada Nina deu à luz e é a única advogada da cliente num processo. Ela notifica a cliente por "
                 "escrito e junta a certidão de nascimento. Os prazos ficam suspensos por <b>30 dias</b>. Se houvesse outro advogado na "
                 "procuração, não haveria suspensão."])
conceito("A gestante passa sem detector e tem vaga na garagem; lactante e mãe recente têm creche e preferência nas audiências; quem deu "
         "à luz ou adotou, sendo a <b>única patrona</b>, suspende os prazos por <b>30 dias</b>. O pai, por 8.")

# ---------------------------------------------------------------------
callout("pal", ["Os direitos da <b>advogada gestante, lactante ou adotante</b> incluem: não passar por <b>detectores de metal e raio X</b> na entrada dos fóruns; <b>vaga reservada</b> nas garagens; acesso a <b>creche</b> ou local adequado; <b>preferência</b> nas audiências e sustentações orais; e <b>suspensão de prazos</b> quando for a única advogada da causa. Exemplo: a advogada que acabou de dar à luz pede a suspensão dos prazos de um processo em que atua sozinha."])
H1("Outros direitos do art. 7º", "c3-out", kicker="Capítulo III · EAOAB, art. 7º")
H2("A lista que mais cai", "c3-out-a", "media")
B("<b>Ingressar livremente</b> nas salas de sessões, secretarias, cartórios, delegacias e prisões, mesmo fora do expediente, desde que "
  "haja alguém presente (VI).")
B("<b>Dirigir-se diretamente aos magistrados</b> nas salas e gabinetes, independentemente de horário marcado, observada a ordem de chegada (VIII).")
B("<b>Usar a palavra, pela ordem</b>, em qualquer tribunal, para esclarecer equívoco ou dúvida sobre fatos, documentos ou afirmações (X).")
B("<b>Falar sentado ou em pé</b> em juízo, tribunal ou órgão de deliberação coletiva (XII).")
B("<b>Retirar-se</b> do local onde aguarda o pregão depois de <b>30 minutos</b> do horário designado, se a autoridade ainda não chegou, "
  "mediante comunicação protocolizada em juízo (XX).")
B("<b>Recusar-se a depor</b> como testemunha sobre fato de cliente ou ex-cliente, mesmo que autorizado por ele (XIX).")
B("Ter <b>salas especiais permanentes</b> nos fóruns, tribunais, delegacias e presídios (§ 4º).")
callout("upd", ["A Lei 14.365/2022 garantiu a <b>sustentação oral</b> no recurso contra <b>decisão monocrática</b> do relator que julgar o "
                "mérito ou não conhecer de apelação, recurso ordinário, recurso especial, extraordinário, embargos de divergência e ações "
                "originárias, como mandado de segurança, habeas corpus e rescisória (art. 7º, § 2º-B)."])
callout("mem", ["Os <b>30 minutos</b> do inciso XX: a autoridade não chegou, o advogado pode ir embora, mas precisa <b>protocolar</b> a "
                "comunicação. O atraso da <b>audiência anterior</b>, com o juiz presente, não dá esse direito."])
conceito("O advogado entra livremente nos órgãos públicos, fala com o juiz sem hora marcada, usa a palavra pela ordem, pode ir embora "
         "após <b>30 minutos</b> de atraso da autoridade e nunca é obrigado a depor sobre o cliente.")

# ---------------------------------------------------------------------
callout("pal", ["Outros direitos que caem: <b>ingressar livremente</b> nas salas de audiência e repartições; <b>falar sentado ou em pé</b>; <b>retirar-se</b> do recinto se o juiz se atrasar mais de <b>30 minutos</b>, comunicando por escrito; recusar-se a depor sobre fato coberto pelo sigilo. Exemplo: a audiência marcada para as 14h não começou às 14h40; o advogado comunica por escrito e vai embora."])
H1("O desagravo público", "c3-desag", kicker="Capítulo III · EAOAB, art. 7º, XVII; RG, arts. 18 e 19")
H2("A resposta da OAB à ofensa", "c3-desag-a", "alta")
P("O advogado ofendido no <b>exercício da profissão ou em razão dela</b> tem direito a ser <b>publicamente desagravado</b> (art. 7º, XVII). "
  "É uma sessão pública em que a OAB declara a solidariedade ao advogado e repudia a ofensa.")
B("O desagravo pode ser promovido <b>de ofício</b>, a pedido do ofendido ou de <b>qualquer pessoa</b> (RG, art. 18).")
B("<b>Não depende da concordância</b> do ofendido, que <b>não pode dispensá-lo</b>: é instrumento de defesa das prerrogativas de toda a classe.")
B("Também cabe ao inscrito ofendido em razão de <b>cargo ou função na OAB</b>.")
ill("Quem promove o desagravo", 128, grid_fn(
    ["CONSELHO SECCIONAL", "CONSELHO FEDERAL"],
    [("Regra geral (ofensa a advogado)", [True, False]),
     ("Ofendido é conselheiro federal ou presidente de seccional", [False, True]),
     ("Ofensa grave a prerrogativas, com repercussão nacional", [False, True])], head_h=26),
    caption="RG, art. 19. A sessão é feita, de preferência, no local onde a ofensa ocorreu.")
callout("caso", ["<b>Caso fictício.</b> Um delegado expulsa a advogada Olga da delegacia, dizendo que \"advogado atrapalha\". Olga prefere "
                 "esquecer o episódio. Mesmo assim, a seccional pode promover o desagravo de ofício: ele <b>não depende</b> da vontade "
                 "dela, porque protege toda a advocacia."])
conceito("O desagravo é a <b>defesa pública</b> do advogado ofendido no exercício da profissão. Pode ser de ofício ou a pedido de "
         "qualquer pessoa, <b>não depende</b> da concordância do ofendido e, em regra, é feito pelo Conselho Seccional.")

callout("pal", ["<b>Desagravo</b> é o ato público da OAB em defesa do advogado <b>ofendido no exercício</b> da profissão. Pode ser pedido por <b>qualquer pessoa</b> ou feito de ofício, e <b>não depende da concordância</b> do ofendido, porque protege a classe. Exemplo: o juiz chama o advogado de \"incompetente\" diante do cliente; a OAB faz sessão pública de desagravo."])
flashcards("fc3", [
    ("A imunidade profissional cobre quais crimes?",
     "Só <b>injúria e difamação</b>. O desacato saiu na ADI 1127; a calúnia nunca esteve coberta."),
    ("Quais são os requisitos da busca no escritório de advocacia?",
     "Indícios de crime <b>do advogado</b>, decisão motivada, mandado <b>específico</b> e presença de <b>representante da OAB</b>."),
    ("Os documentos dos clientes apreendidos podem ser usados?",
     "<b>Não</b>, salvo se o cliente for investigado como <b>partícipe ou coautor</b> do advogado (art. 7º, § 7º)."),
    ("Quando o advogado pode ser preso em flagrante por motivo profissional?",
     "Só em crime <b>inafiançável</b>, com representante da OAB na lavratura, sob pena de nulidade."),
    ("O advogado precisa de procuração para falar com o cliente preso?",
     "<b>Não</b>, e o contato é <b>reservado</b>, ainda que o preso esteja incomunicável (art. 7º, III)."),
    ("O que diz a Súmula Vinculante 14?",
     "O defensor tem acesso amplo às provas <b>já documentadas</b> no inquérito; diligências em curso podem ser preservadas."),
    ("Por quanto tempo o advogado pode retirar autos findos sem procuração?",
     "<b>10 dias</b> (art. 7º, XVI)."),
    ("Por quanto tempo ficam suspensos os prazos da advogada que deu à luz?",
     "<b>30 dias</b>, se for a única patrona e notificar o cliente por escrito. O pai: 8 dias."),
    ("Após quanto tempo de atraso da autoridade o advogado pode se retirar?",
     "<b>30 minutos</b>, com comunicação protocolizada em juízo (art. 7º, XX)."),
    ("O desagravo depende da concordância do ofendido?",
     "<b>Não</b>. Pode ser de ofício e o ofendido não pode dispensá-lo (RG, art. 18)."),
])
