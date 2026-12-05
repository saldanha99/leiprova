# -*- coding: utf-8 -*-
# CAPÍTULO IV — ESPÉCIES NORMATIVAS
opener("IV", "Capítulo IV", "As espécies<br/>normativas",
       ["Nem toda norma nasce pelo caminho comum. A emenda à Constituição exige mais votos, a medida provisória nasce pronta "
        "na mesa do Presidente, a lei delegada depende de autorização do Congresso.",
        "Aqui estão as sete espécies do art. 59 e o decreto autônomo. A medida provisória é, de longe, o tema mais cobrado do material."],
       [("Lei ordinária e lei complementar", "c4-lolc"), ("Emenda à Constituição", "c4-pec"),
        ("Medidas provisórias", "c4-mp"), ("Lei delegada", "c4-ld"),
        ("Decreto legislativo, resolução e decreto autônomo", "c4-dl"), ("Flashcards do capítulo", "fc4")],
       "hourglass", "Cap. IV · Espécies normativas", "cap4")

H1("Lei ordinária e lei complementar", "c4-lolc", kicker="Capítulo IV · Material, itens 6 e 7")
H2("Lei ordinária", "c4-lolc-a", "media")
P("A lei ordinária é a lei <b>comum</b>, a ferramenta padrão do Legislativo. Ela trata de <b>tudo o que a Constituição não reservou</b> a "
  "outra espécie. Quando a Constituição diz apenas \"a lei disporá\" ou \"nos termos da lei\", está falando dela. É aprovada por maioria "
  "simples, com a maioria absoluta presente para abrir a votação.")
H2("Lei complementar", "c4-lolc-b", "alta")
P("A lei complementar existe para temas que o constituinte quis deixar <b>mais estáveis</b>, protegidos de maiorias ocasionais: normas gerais "
  "de direito tributário, o Estatuto da Magistratura, os casos de inelegibilidade, a organização do MP. Para mudá-los, é preciso reunir a "
  "maioria absoluta da Casa, e não só a maioria dos presentes num dia de sessão vazia.")
P("Como você viu no Capítulo I, a diferença entre as duas está só na <b>matéria reservada</b> e no <b>quórum</b>, e não na hierarquia. "
  "Daí as regras práticas:")
B("Lei ordinária sobre matéria de LC é <b>formalmente inconstitucional</b>. LC sobre matéria de lei ordinária é válida, mas pode ser alterada por lei ordinária.")
B("Lei ordinária anterior a 1988 sobre tema hoje reservado à LC foi recebida <b>como LC</b>, e só outra LC pode alterá-la. Exemplos: o <b>CTN</b> (Lei 5.172/66) e a <b>Lei 4.320/64</b>, de finanças públicas.")
B("Tratado comum não pode tratar de matéria de LC, porque tem status de lei ordinária.")
callout("ana", [
    "O <b>CTN</b> é como um funcionário antigo de uma empresa que foi contratado como \"auxiliar\", mas que, depois de uma reestruturação, "
    "passou a ocupar uma vaga que hoje só pode ser preenchida por um \"gerente\". Ele continua no posto, mas agora com a proteção de gerente: só "
    "outro gerente pode substituí-lo.",
    "- <b>\"Contratado como auxiliar\"</b>: o CTN nasceu como <b>lei ordinária</b>, em 1966.",
    "- <b>\"A reestruturação\"</b>: a <b>Constituição de 1988</b>, que exigiu LC para normas gerais tributárias.",
    "- <b>\"A proteção de gerente\"</b>: o CTN foi <b>recepcionado como lei complementar</b>."])
callout("stf", [
    "<b>ADI 5.003 (2019): Santa Catarina e as leis complementares a mais.</b> A Constituição de Santa Catarina exigia lei complementar para "
    "vários temas que a Constituição Federal deixa para a lei ordinária: o regime dos servidores, a organização da Polícia Militar, o sistema "
    "estadual de educação, a convocação de plebiscito.",
    "O STF declarou essas exigências <b>inconstitucionais</b>. Ao exigir maioria absoluta onde a Constituição Federal exige maioria simples, o "
    "Estado engessava o processo democrático e criava um obstáculo que o modelo federal não prevê. A Constituição Estadual <b>não pode criar novas "
    "hipóteses de lei complementar</b>. O material lembra que havia julgado antigo em sentido contrário (Informativo 790), mas a ADI 5.003 é a posição atual."])

callout("pal", ["<b>Matéria reservada à lei complementar</b> é o assunto que a Constituição manda tratar <b>só</b> por lei complementar, escrevendo expressamente \"lei complementar\". Exemplo: normas gerais de direito tributário (art. 146). Se a Constituição diz só \"lei\", basta lei ordinária."])
H1("Emenda à Constituição", "c4-pec", kicker="Capítulo IV · Material, item 8.1 · art. 60")
H2("Quem propõe e como se aprova", "c4-pec-a", "altissima")
P("A Constituição precisa ser estável, mas não imutável: a sociedade muda, e ela precisa acompanhar. A <b>emenda constitucional</b> é o "
  "instrumento para isso. Por mexer no documento mais importante do país, ela tem o processo mais difícil de todos: menos gente pode propor, "
  "são necessárias duas votações em cada Casa e uma maioria qualificada de três quintos. Essa dificuldade tem nome: <b>rigidez constitucional</b>.")
callout("ana", [
    "Pense no <b>estatuto de um clube</b>. Para mudar uma regra do regulamento do bar, basta a diretoria. Para mudar o próprio estatuto, o "
    "clube exige proposta de um grupo grande de sócios, duas assembleias em datas diferentes e o voto de três quintos dos associados.",
    "- <b>\"O regulamento do bar\"</b> é a <b>lei comum</b>.",
    "- <b>\"O estatuto\"</b> é a <b>Constituição</b>.",
    "- <b>\"Duas assembleias com três quintos\"</b> são os <b>dois turnos com 3/5 em cada Casa</b>.",
    "Quanto mais importante a regra, mais difícil mudá-la. Assim, ninguém altera o estatuto num impulso."])
table([["Etapa", "Regra"],
       ["Quem propõe (lista fechada)", "<b>1/3 da Câmara</b> (171) ou <b>1/3 do Senado</b> (27) · <b>Presidente</b> · <b>mais da metade das Assembleias</b> (14 de 27, contando a Câmara Legislativa do DF), cada uma pela maioria simples dos membros"],
       ["Quem não propõe", "Cidadãos, Municípios, um deputado sozinho, o STF"],
       ["Votação", "<b>Dois turnos em cada Casa</b>, com <b>3/5 dos membros</b> em cada turno: <b>308 deputados</b> e <b>49 senadores</b>"],
       ["Promulgação", "Pelas <b>Mesas da Câmara e do Senado</b>, com número de ordem. <b>Sem sanção nem veto</b>"],
       ["Rejeitada ou prejudicada", "Não volta na <b>mesma sessão legislativa</b>, em hipótese alguma: irrepetibilidade <b>absoluta</b>"],
       ["Quando não pode haver emenda", "Durante <b>intervenção federal</b>, <b>estado de defesa</b> ou <b>estado de sítio</b>"]],
      [0.28, 0.72], first_col_bold=True)
P("Repare em duas ausências importantes. O <b>Presidente não sanciona nem veta</b> emenda constitucional: ela é obra exclusiva do poder "
  "constituinte derivado, exercido pelo Congresso. E o <b>STF</b> não tem iniciativa, embora tenha para leis sobre o Judiciário.")
callout("caso", [
    "<i>Caso fictício.</i> Uma PEC que reduz a idade mínima para concorrer a senador é votada no Senado: no 1º turno, recebe 52 votos; no 2º turno, "
    "48. A PEC está <b>rejeitada</b>: em cada turno são necessários 49 votos (3/5 de 81). E, rejeitada em março, ela só poderá ser reapresentada "
    "no ano legislativo seguinte, mesmo que uma maioria absoluta peça antes."])
callout("fgv", ["Diferença que cai: na <b>lei</b>, o projeto rejeitado pode voltar no mesmo ano com a maioria absoluta (irrepetibilidade relativa). Na <b>PEC</b>, não existe essa saída."])
callout("pal", ["A PEC exige <b>3/5</b> dos votos, em <b>dois turnos</b>, em cada Casa: na Câmara, 308 dos 513 deputados, duas vezes; no Senado, 49 dos 81, duas vezes. Não há sanção nem veto: quem promulga é a <b>Mesa</b> da Câmara e do Senado. Exemplo: a Reforma da Previdência de 2019 foi promulgada pelas Mesas, sem passar pelo Presidente."])
H2("Decisões do STF sobre PEC", "c4-pec-b", "media")
B("A Constituição Estadual não pode exigir quórum diferente de 3/5 para as emendas a ela. A de Rondônia exigia 2/3 e caiu (ADI 6.453).")
callout("stf", [
    "<b>ADI 2.135 (novembro/2024): a EC 19/98 e o Regime Jurídico Único.</b> A Reforma Administrativa de 1998 retirou da Constituição a obrigação "
    "de todos os entes adotarem um regime jurídico único para os servidores. Alegou-se que, na Câmara, o texto aprovado no 2º turno tinha sido "
    "deslocado de um parágrafo para outro sem ter passado do mesmo modo pelo 1º turno. Em 2007, o STF suspendeu liminarmente a mudança.",
    "No julgamento final, em 2024, o Tribunal concluiu que mudar a <b>posição</b> de um dispositivo, sem mudar o <b>conteúdo</b> já aprovado nos dois "
    "turnos, <b>não gera vício</b>. A EC 19 foi validada: os entes podem contratar também pela CLT, com efeitos daqui para frente e sem mudar o "
    "regime de quem já é servidor. Essa decisão cai também em Direito Administrativo."])

H1("Medidas provisórias", "c4-mp", kicker="Capítulo IV · Material, item 8.2 · art. 62")
P("A medida provisória é o tema mais cobrado deste material. Vale estudar cada item com calma, porque a FGV costuma juntar dois ou três "
  "detalhes diferentes numa mesma questão.", "lead")
H2("O que é e de onde veio", "c4-mp-a", "alta")
P("Imagine uma situação em que o país não pode esperar meses pela aprovação de uma lei: uma crise econômica repentina, uma calamidade. "
  "Para esses casos, a Constituição permite que o <b>Presidente</b> edite uma norma que <b>já vale como lei a partir da publicação</b>, "
  "antes de o Congresso votar. Essa norma é a <b>medida provisória</b>. Ela exige dois requisitos ao mesmo tempo: <b>relevância</b> e "
  "<b>urgência</b>. E é provisória mesmo: o Congresso tem um prazo para transformá-la em lei ou deixá-la cair.")
callout("ana", [
    "Num <b>hospital</b>, só a diretoria pode aprovar a compra de equipamentos. Mas, numa emergência, o <b>médico de plantão</b> pode "
    "autorizar o uso imediato de um aparelho alugado, desde que comunique a diretoria na hora. A diretoria então decide: mantém o aparelho "
    "e formaliza a compra, ou manda devolver.",
    "- <b>\"O médico de plantão\"</b> é o <b>Presidente</b>, que edita a MP.",
    "- <b>\"A emergência\"</b> é a <b>relevância e urgência</b>.",
    "- <b>\"Comunicar a diretoria na hora\"</b> é enviar a MP <b>de imediato</b> ao Congresso.",
    "- <b>\"Formalizar a compra\"</b> é a <b>conversão em lei</b>; <b>\"mandar devolver\"</b> é a <b>rejeição</b>.",
    "O plantonista não pode usar a emergência para comprar o que quiser: há equipamentos que ele nunca pode autorizar sozinho. São as matérias proibidas à MP."])
P("A MP substituiu o antigo <b>decreto-lei</b> da ditadura e se inspira no modelo italiano, que é parlamentarista. No início, os Presidentes "
  "reeditavam a mesma MP dezenas de vezes, governando por elas. A <b>EC 32/2001</b> criou os limites atuais e acabou com as reedições sem fim.")
callout("low", ["A crítica de Nelson Nery Jr. (a MP seria típica do parlamentarismo, onde seu mau uso derruba o Primeiro-Ministro) é só contexto histórico."])

callout("pal", ["<b>Medida provisória</b> é uma \"lei de emergência\" do Presidente: vale desde a publicação, mas morre se o Congresso não a aprovar em até <b>120 dias</b> (60 + 60). <b>Relevância e urgência</b> são os dois requisitos. Exemplo: numa enchente, o Presidente edita MP liberando crédito extraordinário para socorrer as cidades atingidas."])
H2("O que a MP não pode tratar", "c4-mp-b", "altissima")
P("Há assuntos tão sensíveis que a Constituição não aceita que sejam decididos por uma só pessoa, nem por pouco tempo. São temas que mexem "
  "com a liberdade, com o voto, com a Justiça e com o dinheiro das pessoas. Use o macete <b>NA·DI·PE·PRO·JU·OR·PO·CO·PE</b> (art. 62, § 1º):")
tiles = [("NA", "Nacionalidade e cidadania"), ("DI", "Direitos políticos, partidos e direito eleitoral"),
         ("PE", "Direito penal"), ("PRO", "Processo penal e processo civil"),
         ("JU", "Organização do Judiciário e do MP, carreira e garantias"), ("OR", "Orçamento: PPA, LDO, LOA, créditos (salvo extraordinário)"),
         ("PO", "Poupança: detenção ou sequestro de bens e ativos"), ("CO", "Matéria de lei complementar"),
         ("PE", "Projeto pendente de sanção ou veto")]
cells = []
for big, small in tiles:
    cells.append([Paragraph('<font name="BD" size="21" color="#D9C59C">%s</font>' % big,
                            ParagraphStyle("tb", fontName="BD", fontSize=21, leading=24, alignment=TA_CENTER)),
                  Paragraph(small, ParagraphStyle("ts", fontName="UI", fontSize=7.6, leading=9.8, textColor=SOFT, alignment=TA_CENTER))])
story.append(KeepTogether([grid(cells, 3, [("BACKGROUND", (0, 0), (-1, -1), CHAR), ("LINEAFTER", (0, 0), (-2, -1), 0.4, FAINT),
                                           ("LINEBELOW", (0, 0), (-1, -2), 0.4, FAINT)])]))
story.append(Spacer(1, 8))
B("<b>Poupança</b> é o \"trauma do Plano Collor\": em 1990, uma MP bloqueou o dinheiro das poupanças e contas de todo o país. A proibição nasceu dessa lembrança.")
B("<b>Crédito extraordinário</b> por MP é permitido, para despesas imprevisíveis e urgentes, como guerra, comoção interna ou calamidade (art. 167, § 3º).")
B("Também não pode: matéria de competência <b>exclusiva</b> do Congresso ou das Casas, nem matéria de <b>iniciativa reservada</b> a outros Poderes.")
callout("stf", [
    "<b>RE 254.818 (2000): a MP penal que beneficiou o réu.</b> Uma medida provisória dos anos 1990 permitiu extinguir a punibilidade de crimes "
    "tributários e previdenciários para quem pagasse o débito. Discutiu-se se uma MP poderia tratar de direito penal.",
    "O STF admitiu a MP, porque ela era <b>favorável ao réu</b>: a proibição existe para proteger a liberdade contra o arbítrio, e uma norma que "
    "amplia a liberdade não viola essa finalidade. O julgado é anterior à EC 32/2001, que tornou expressa a proibição de MP penal, e por isso "
    "a FGV o cobra com cuidado: a regra é a <b>proibição</b>; a MP penal <b>benéfica</b> foi admitida como exceção pelo STF."])
callout("corr", ["A nota 16 do material diz que \"já se admitiu <b>emenda</b>\" em matéria penal favorável ao réu. O certo é <b>medida provisória</b>."])
callout("key", ["<b>O que a MP pode tratar:</b> direito tributário, civil, do trabalho e direitos individuais. "
                "<b>Meio ambiente</b>, só para proteger: MP que reduz a proteção, como a que diminui unidade de conservação, é inconstitucional."])
callout("stf", [
    "<b>ADI 4.717 (2018): as unidades de conservação da Amazônia.</b> Uma medida provisória reduziu os limites de parques e florestas nacionais "
    "na Amazônia para permitir obras de hidrelétricas. O STF entendeu que a Constituição exige <b>lei</b> para alterar ou suprimir espaços "
    "ambientais protegidos (art. 225, § 1º, III), e que a MP, por sua natureza precária, não serve para reduzir proteção ambiental. A MP foi "
    "declarada inconstitucional, sem anular os efeitos já produzidos."])

H2("Como a MP tramita", "c4-mp-c", "alta")
P("Editada e publicada, a MP passa a valer imediatamente e vai ao Congresso. Primeiro é analisada por uma <b>comissão mista</b> de deputados e "
  "senadores, que dá um parecer. Depois é votada no Plenário da <b>Câmara</b> e, em seguida, no do <b>Senado</b>, em sessões separadas.")
ill("O caminho da MP no Congresso", 96, flow_fn([
    ("Presidente edita", "efeito imediato, com força de lei", True),
    ("Comissão mista", "parecer obrigatório, mas não vinculante", False),
    ("Câmara", "vota primeiro, em sessão separada", True),
    ("Senado", "vota depois, em sessão separada", True)]))
N(["<b>Aprovada sem mudanças:</b> o Presidente da Mesa do Congresso promulga. Não há sanção, porque o texto já é do Presidente.",
   "<b>Aprovada com mudanças:</b> vira <b>projeto de lei de conversão</b> e vai para sanção ou veto. Enquanto isso, a MP continua valendo como foi editada (§ 12).",
   "<b>Rejeitada</b>, expressa ou tacitamente (por perda do prazo): perde os efeitos <b>desde o início</b> (<i>ex tunc</i>)."])
callout("stf", [
    "<b>ADI 4.029 (2012): o caso do ICMBio.</b> O Instituto Chico Mendes de Conservação da Biodiversidade foi criado por medida provisória, "
    "depois convertida em lei. Na tramitação, a comissão mista não chegou a se reunir: um relator deu o parecer sozinho e a MP foi direto ao "
    "Plenário, como uma resolução do Congresso permitia.",
    "O STF declarou que o parecer da comissão mista é <b>obrigatório</b>: ele não vincula o Plenário, mas tem de existir. A prática era "
    "inconstitucional. Como centenas de MPs tinham passado pelo mesmo rito, o Tribunal salvou as já convertidas (incluindo o ICMBio) e aplicou a "
    "regra só às MPs seguintes."])
callout("corr", ["O material chama a comissão mista de \"meramente opinativa\". O parecer <b>não obriga</b> o Plenário, mas é <b>obrigatório existir</b>: "
                 "o relator não pode pular a comissão e levar a MP direto ao Plenário (ADI 4.029)."])

H2("Prazo de eficácia e trancamento da pauta", "c4-mp-d", "altissima")
P("A MP vive <b>60 dias</b>, prorrogáveis automaticamente por <b>mais 60</b>, uma única vez. O relógio para durante o recesso do Congresso. "
  "E, para forçar o Congresso a decidir, a Constituição criou uma pressão: se a MP não for votada em <b>45 dias</b>, ela entra em regime de "
  "urgência e passa a <b>trancar a pauta</b> da Casa onde estiver.")
ill("O relógio da medida provisória", 126, mp_fn,
    caption="O prazo para no recesso do Congresso: de 18 a 31 de julho e de 23 de dezembro a 1º de fevereiro.")
table([["Prazo", "O que acontece"],
       ["<b>45 dias</b> da publicação", "A MP entra em regime de urgência e <b>tranca a pauta da Casa</b> onde estiver."],
       ["<b>60 + 60 dias</b>", "Prazo de vida da MP. A prorrogação é automática e única."]],
      [0.3, 0.7])
B("Antes da EC 32/2001, o prazo era de 30 dias e a MP podia ser reeditada sem limite. Pela <b>Súmula Vinculante 54</b>, a MP reeditada dentro do prazo mantinha os efeitos desde a primeira edição. As MPs editadas antes da EC 32 continuam valendo até serem revogadas ou votadas (art. 2º da EC 32).")
P("O ponto delicado é <b>o que</b> fica trancado. Se toda a pauta parasse, o Congresso ficaria refém do Presidente: bastaria editar MPs em série "
  "para impedir qualquer outra votação. Por isso o STF validou uma interpretação mais restrita.")
callout("stf", [
    "<b>MS 27.931 (2017): a interpretação do trancamento.</b> Em 2009, o então Presidente da Câmara, Michel Temer, decidiu que o trancamento só "
    "atingiria os projetos de <b>lei ordinária</b> sobre temas que poderiam ser tratados por MP. Deputados da oposição impetraram mandado de "
    "segurança, dizendo que a Constituição mandava sobrestar \"todas as demais deliberações\".",
    "O STF manteve a interpretação de Temer. O trancamento é <b>parcial</b>: a Casa continua votando PEC, lei complementar, resolução, decreto "
    "legislativo e lei ordinária sobre temas proibidos à MP. A leitura protege a separação dos Poderes, impedindo que o Executivo paralise o Legislativo."])
B("Se a Câmara demorou, a MP chega ao Senado <b>já trancando a pauta</b>. Não há nova contagem de 45 dias. Se o Senado emendar, a volta à Câmara também tranca a pauta dela.")
callout("caso", [
    "<i>Caso fictício.</i> Uma MP que cria um auxílio para pescadores atingidos por uma enchente é publicada em 3 de março. Sem votação, "
    "por volta de 17 de abril a pauta da Câmara fica trancada para projetos de lei ordinária que poderiam ser objeto de MP. No mesmo dia, "
    "a Câmara vota normalmente uma PEC e um projeto de lei complementar. A MP é prorrogada automaticamente no 60º dia. Sem conversão até o "
    "120º dia, ela perde a eficácia, e os pagamentos feitos durante a vigência dependem do decreto legislativo (próximo item)."])

callout("pal", ["<b>Trancar a pauta</b> (sobrestar) é paralisar as outras votações da Casa até a MP ser votada. Isso acontece a partir do <b>45º dia</b>. O prazo da MP <b>não corre</b> no recesso. Exemplo: a MP chegou ao 46º dia sem votação; a Câmara não pode votar outros projetos de lei ordinária até decidir a MP (o STF admite votar matérias que a MP não poderia tratar)."])
H2("Se a MP cair: o decreto legislativo", "c4-mp-e", "alta")
P("Quando uma MP é rejeitada ou perde o prazo, ela some do mundo jurídico <b>desde o início</b>. Mas, enquanto valeu, pessoas e empresas agiram "
  "com base nela. O que acontece com essas situações? A Constituição dá ao Congresso <b>60 dias</b> para editar um <b>decreto legislativo</b> "
  "regulando essas relações. Se o Congresso não o fizer, as relações <b>já constituídas</b> durante a vigência continuam regidas pela MP (§ 11).")
callout("stf", [
    "<b>ADPF 216 (2018): os \"portos secos\".</b> Uma MP de 2006 permitiu que empresas privadas abrissem centros de logística aduaneira mediante "
    "simples licença. Muitas empresas protocolaram pedidos, e a MP foi rejeitada pelo Congresso sem decreto legislativo. As empresas que "
    "só tinham protocolado o pedido queriam que ele fosse analisado pelas regras da MP.",
    "O STF disse que <b>não</b>. Protocolar um pedido não é \"relação jurídica constituída\": é só uma expectativa. A MP rejeitada continua "
    "regendo apenas as situações que se completaram durante a vigência, como as licenças <b>já concedidas</b>."])

callout("pal", ["<b>Decreto legislativo</b> é o ato do Congresso, sem sanção do Presidente, usado para regular o que aconteceu enquanto a MP vigorou. Se ele não sair em 60 dias, as relações daquele período continuam regidas pela MP. Exemplo: a MP deu um benefício e caiu; quem recebeu no período fica com ele se o Congresso não editar o decreto legislativo."])
H2("Reedição", "c4-mp-f", "alta")
B("É proibido reeditar, <b>na mesma sessão legislativa</b>, MP <b>rejeitada</b> ou que <b>perdeu a eficácia</b> pelo prazo (§ 10).")
B("Vale também para o <b>conteúdo</b>: nova MP com o mesmo conteúdo é reedição disfarçada (ADI 5.717).")
B("No ano legislativo seguinte, pode. E também não pode editar MP sobre matéria de <b>projeto de lei rejeitado</b> na mesma sessão legislativa (art. 67).")
callout("stf", [
    "<b>ADI 6.062 (2019): a demarcação de terras indígenas.</b> No início de 2019, a MP 870 reorganizou os ministérios e transferiu a demarcação "
    "de terras indígenas para o Ministério da Agricultura. O Congresso, ao convertê-la em lei, retirou esse ponto. Semanas depois, o Presidente "
    "editou a MP 886, devolvendo a demarcação à Agricultura.",
    "O STF suspendeu o trecho e depois o declarou inconstitucional: era <b>reedição, na mesma sessão legislativa, de matéria já rejeitada</b> "
    "pelo Congresso. Admitir isso transformaria a MP numa forma de desafiar a decisão do Parlamento."])

H2("O Judiciário controla a relevância e a urgência?", "c4-mp-g", "alta")
P("Relevância e urgência são conceitos abertos, avaliados politicamente pelo Presidente e depois pelo Congresso. Em regra, o Judiciário não "
  "entra nessa análise. Mas, quando a falta de urgência salta aos olhos, o STF admite intervir.")
B("<b>Em regra, não</b>: é juízo político, controlado pelo Congresso.")
B("<b>Excepcionalmente, sim</b>, quando a falta de urgência é <b>evidente</b> (ADI 5.599).")
B("Em MP de matéria tipicamente financeira e tributária, prevalece em regra o juízo do Executivo (ADI 1.055).")
B("A MP <b>pode ser objeto de ADI</b>, porque já é norma em vigor.")
callout("stf", [
    "<b>ADI 1.910 (2004): a ação rescisória do poder público.</b> Uma MP aumentou de dois para cinco anos o prazo para a União, os Estados e os "
    "Municípios proporem ação rescisória, sem estender o benefício aos particulares. O STF suspendeu a MP: não havia <b>urgência</b> alguma em "
    "alterar prazo processual a favor do poder público, e a mudança ainda feria a igualdade entre as partes.",
    "<b>ADI 7.232 (2022): as leis de cultura.</b> Logo depois de o Congresso derrubar vetos às leis Paulo Gustavo e Aldir Blanc 2, uma MP adiou "
    "os repasses previstos nelas. O STF viu uso da MP para contornar a vontade do Parlamento e suspendeu seus efeitos."])
callout("cor", [
    "- <b>Posição predominante no STF:</b> o controle judicial de relevância e urgência é <b>excepcional</b>, só para abuso evidente. É o que você marca na prova.",
    "- <b>Posição mais restritiva:</b> parte da doutrina entende que o Judiciário nunca poderia entrar nesse juízo, por ser exclusivamente político.",
    "- <b>Posição mais ampla:</b> outros autores defendem controle pleno, já que relevância e urgência são requisitos constitucionais como quaisquer outros."])
callout("corr", ["O material diz que a conversão em lei \"supera\" o vício e faz a ADI perder o objeto, e que uma liminar suspende o prazo da MP. "
                 "A posição mais segura é que <b>a lei de conversão não conserta os vícios da MP</b> e a ADI deve ser <b>aditada</b>. "
                 "A suspensão do prazo por liminar não tem base sólida."])

H2("MP nos Estados e Municípios", "c4-mp-h", "media")
B("<b>Estados</b> podem ter MP se a Constituição Estadual previr, seguindo o modelo federal (o STF reconheceu isso, por exemplo, para o Tocantins).")
callout("cor", [
    "- <b>Posição majoritária na doutrina (Alexandrino e outros):</b> os <b>Municípios</b> também podem prever MP na Lei Orgânica, desde que haja "
    "previsão na Constituição Estadual ou, pelo menos, respeito ao modelo federal.",
    "- <b>Posição minoritária:</b> não caberia MP municipal, porque a medida é exceção à separação dos Poderes e deveria ser interpretada de forma restritiva. "
    "O STF não fechou a questão; na OAB, a cobrança costuma ser a dos Estados."])

H2("MP e tributos", "c4-mp-i", "alta")
P("A MP pode tratar de tributos, exceto do que exige lei complementar. Mas há uma regra especial para os <b>impostos</b>, criada para impedir "
  "que o Presidente aumente imposto no fim do ano e cobre logo no ano seguinte, sem que o Congresso tenha votado a medida.")
B("<b>Regra do § 2º:</b> MP que <b>cria ou aumenta imposto</b> só produz efeitos no ano seguinte se for <b>convertida em lei até 31/12</b> do ano em que foi editada.")
B("Ficam fora os impostos que não seguem a anterioridade anual: <b>II, IE, IPI, IOF e o imposto extraordinário de guerra</b>.")
B("A regra vale só para <b>impostos</b>. Nas <b>contribuições</b>, a noventena conta da publicação da MP.")
callout("caso", [
    "<i>Caso fictício.</i> Em novembro de 2026, o Presidente edita MP aumentando a alíquota do Imposto de Renda. Se for convertida até 31/12/2026, "
    "o aumento vale em 2027. Se a conversão só acontecer em fevereiro de 2027, o aumento só vale em <b>2028</b>. Se a MP aumentasse o <b>IOF</b>, "
    "a regra não se aplicaria e o aumento valeria de imediato."])

H2("MP e a lei anterior; MP x lei delegada", "c4-mp-j", "media")
P("A MP <b>não revoga</b> a lei anterior: apenas a <b>suspende</b>. Convertida, é a <b>lei de conversão</b> que revoga a lei antiga. Se a MP cair, "
  "a lei antiga volta a valer, como se tivesse apenas \"saído de cena\" por um tempo.")
table([["", "Medida provisória", "Lei delegada"],
       ["Autorização do Congresso", "Não precisa", "Precisa, por <b>resolução</b>"],
       ["Relevância e urgência", "Exige", "Não exige"],
       ["Duração", "Temporária: 60 + 60 dias", "Sem prazo de validade"],
       ["Proibições", "Art. 62, § 1º", "Art. 68, § 1º (não são idênticas)"]],
      [0.3, 0.35, 0.35], first_col_bold=True)

H1("Lei delegada", "c4-ld", kicker="Capítulo IV · Material, item 8.3 · art. 68")
H2("Como funciona", "c4-ld-a", "media")
P("Na lei delegada, o Congresso <b>empresta</b> ao Presidente o poder de legislar sobre um tema específico. O Presidente <b>pede</b> a delegação, e "
  "o Congresso a concede por <b>resolução</b>, que define o conteúdo, os limites e o prazo. Delegação genérica, um \"cheque em branco\", é "
  "inconstitucional. Na prática, a lei delegada caiu em desuso depois que a MP se tornou comum: a última é de 1992.")
callout("ana", [
    "Um <b>dono de restaurante</b> que vai viajar dá uma procuração ao gerente para renegociar o contrato com o fornecedor de carnes, até "
    "determinado valor e por 30 dias.",
    "- <b>\"O dono\"</b> é o <b>Congresso</b>, titular do poder de legislar.",
    "- <b>\"O gerente\"</b> é o <b>Presidente</b>.",
    "- <b>\"A procuração com limites\"</b> é a <b>resolução</b> de delegação.",
    "Se o gerente renegociar também o aluguel do imóvel, extrapolou a procuração: o dono pode anular esse ato. É a <b>sustação</b> por decreto legislativo."])
H3("O que não pode ser delegado")
B("Atos de competência <b>exclusiva</b> do Congresso e <b>privativa</b> da Câmara ou do Senado.")
B("Matéria de <b>lei complementar</b>.")
B("Organização do <b>Judiciário e do MP</b>, carreira e garantias de seus membros.")
B("<b>Nacionalidade, cidadania e direitos individuais, políticos e eleitorais</b>.")
B("<b>PPA, diretrizes orçamentárias e orçamentos</b>.")
table([["Delegação", "Como funciona"],
       ["Típica (a regra)", "O Presidente elabora, promulga e publica sozinho."],
       ["Atípica", "A resolução exige que o Congresso vote o projeto: <b>votação única, sem emendas</b>. Aprova ou rejeita por inteiro."]],
      [0.28, 0.72], first_col_bold=True)
B("O Presidente <b>pode desistir</b> e não editar a lei delegada.")
B("O Congresso <b>pode legislar sobre o tema</b> mesmo durante o prazo, ou <b>revogar a delegação</b>.")
B("Se o Presidente exceder os limites, o Congresso <b>susta</b> o ato por decreto legislativo (art. 49, V). O ato de sustação pode ser controlado pelo STF.")

callout("pal", ["<b>Lei delegada</b> é a lei feita pelo <b>próprio Presidente</b>, com autorização do Congresso dada por <b>resolução</b>. Exemplo: o Presidente pede ao Congresso para fazer, ele mesmo, uma lei sobre a organização de um Ministério; o Congresso autoriza com limites e prazo. Não pode tratar de lei complementar, de nacionalidade, de direitos individuais nem de orçamento."])
H1("Decreto legislativo, resolução e decreto autônomo", "c4-dl", kicker="Capítulo IV · Material, itens 8.4 a 8.6")
H2("Decreto legislativo", "c4-dl-a", "media")
P("O Congresso também tem assuntos que são só dele, nos quais o Presidente não participa: a <b>competência exclusiva</b> do art. 49. Para "
  "decidir sobre eles, usa o <b>decreto legislativo</b>. Ele <b>não tem sanção</b>, é aprovado por <b>maioria simples</b> e "
  "<b>promulgado pelo Presidente do Senado</b>. Principais usos:")
B("aprovar <b>tratados</b> que gerem encargos ao patrimônio nacional;")
B("autorizar o Presidente a <b>declarar guerra</b> e celebrar a paz;")
B("autorizar o Presidente e o Vice a <b>sair do país por mais de 15 dias</b>;")
B("<b>aprovar</b> estado de defesa e intervenção federal; <b>autorizar</b> estado de sítio;")
B("<b>sustar atos do Executivo</b> que exorbitem do poder regulamentar ou da delegação;")
B("fixar os <b>subsídios</b> de parlamentares, Presidente, Vice e Ministros;")
B("<b>julgar as contas</b> do Presidente; convocar <b>plebiscito</b> e autorizar <b>referendo</b>; regular os efeitos de MP rejeitada.")
callout("mem", ["Atenção aos verbos: estado de defesa e intervenção são <b>aprovados</b> depois de decretados; o estado de sítio é <b>autorizado</b> antes."])
H2("Resoluções", "c4-dl-b", "media")
P("A <b>resolução</b> é o ato pelo qual cada Casa, ou o Congresso, decide os assuntos de sua competência <b>privativa</b> e os de organização "
  "interna. Também não tem sanção.")
table([["Matéria", "Quem decide"],
       ["Autorizar, por <b>2/3</b>, processo contra Presidente, Vice e Ministros", "Câmara"],
       ["Regimento interno", "Cada Casa"],
       ["Julgar o Presidente por crime de responsabilidade (e ministros do STF, PGR, AGU, CNJ, CNMP)", "Senado"],
       ["Suspender lei declarada inconstitucional pelo STF (art. 52, X)", "Senado"],
       ["Delegar poderes ao Presidente (lei delegada)", "Congresso"],
       ["Tomar as contas do Presidente não prestadas em 60 dias", "Câmara"]],
      [0.74, 0.26])
B("Promulgação: pelo Presidente da Casa. Resolução do Congresso: pelo <b>Presidente do Senado</b>.")
callout("pal", ["<b>Decreto legislativo</b> trata de assuntos <b>exclusivos do Congresso</b> (art. 49), como aprovar tratados. <b>Resolução</b> trata de assuntos <b>de cada Casa</b> (arts. 51 e 52) e da delegação ao Presidente. Nenhum dos dois passa por sanção. Exemplo: o Senado fixa por resolução as alíquotas do ICMS nas operações interestaduais."])
H2("Decreto autônomo (art. 84, VI)", "c4-dl-c", "alta")
P("Em regra, o decreto do Presidente só <b>regulamenta</b> uma lei. Mas há dois casos em que ele age <b>sem lei</b>, direto com base na "
  "Constituição. É o <b>decreto autônomo</b>, criado pela EC 32/2001 para dar ao Presidente agilidade na gestão da própria máquina:")
B("<b>extinguir cargos ou funções VAGOS</b>;")
B("dispor sobre <b>organização e funcionamento</b> da administração federal, <b>sem aumentar despesa</b> nem <b>criar ou extinguir órgãos</b>.")
callout("caso", [
    "<i>Caso fictício.</i> O Presidente edita decreto que transfere a Coordenação de Arquivos de um departamento para outro dentro do Ministério da "
    "Cultura e extingue 30 cargos de datilógrafo que estavam vagos há anos. O decreto é <b>válido</b>. Se o mesmo decreto extinguisse cargos "
    "<b>ocupados</b> ou criasse uma nova secretaria, seria inválido: para isso é preciso <b>lei</b>. Esse tema também cai em Direito Administrativo."])
callout("corr", ["O material diz que é delegável só aos Ministros. Pode ser delegado aos <b>Ministros, ao PGR e ao AGU</b> (art. 84, parágrafo único)."])

flashcards("fc4", [
    ("Qual o quórum e quantos turnos tem uma PEC?",
     "<b>3/5 dos membros</b> (308 deputados e 49 senadores), em <b>dois turnos em cada Casa</b>. Promulgação pelas Mesas, sem sanção."),
    ("Cidadãos podem propor emenda à Constituição Federal?",
     "Não. Propõem: 1/3 da Câmara ou do Senado, o Presidente e mais da metade das Assembleias. A CE pode prever iniciativa popular para emenda estadual (ADI 825)."),
    ("MP pode tratar de direito penal?",
     "Em regra, <b>não</b> (art. 62, § 1º, I, \"b\"). O STF admitiu MP penal <b>benéfica</b> ao réu (RE 254.818)."),
    ("Quando a MP tranca a pauta e quando morre?",
     "Tranca no <b>45º dia</b>, só para projetos de lei ordinária sobre temas possíveis de MP (MS 27.931). Vive <b>60 + 60 dias</b>, com o prazo parado no recesso. Sem conversão, perde a eficácia desde a edição."),
    ("MP de novembro aumenta o IR e só é convertida em fevereiro. Quando o aumento vale?",
     "Só no ano seguinte ao da conversão. Para impostos, a conversão tem que ocorrer até 31/12 do ano da edição (exceto II, IE, IPI, IOF e imposto de guerra)."),
    ("MP rejeitada em março pode ser reeditada em outubro do mesmo ano?",
     "Não: é vedada a reedição na <b>mesma sessão legislativa</b> (art. 62, § 10; ADI 6.062). No ano seguinte, pode."),
    ("Decreto autônomo pode extinguir cargos ocupados?",
     "Não. Só cargos e funções <b>vagos</b>. Também organiza a administração, sem aumentar despesa nem criar ou extinguir órgãos."),
    ("A comissão mista pode deixar de dar parecer sobre a MP?",
     "Não. O parecer não vincula o Plenário, mas é <b>obrigatório</b> (ADI 4.029, caso ICMBio)."),
])
