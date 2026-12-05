# -*- coding: utf-8 -*-
# CAPÍTULO VIII — NACIONALIDADE
opener("VIII", "Capítulo VIII", "Nacionalidade",
       ["Nacionalidade é o vínculo jurídico que liga uma pessoa a um Estado. É ela que define quem é brasileiro, quem pode ocupar "
        "certos cargos e quem pode ser extraditado.",
        "A FGV cobra quem é nato, quem pode se naturalizar, os cargos privativos e a perda da nacionalidade, que mudou com a "
        "Emenda Constitucional 131/2023."],
       [("Brasileiros natos", "c8-nato"), ("Brasileiros naturalizados", "c8-nat"),
        ("Diferenças entre nato e naturalizado", "c8-dif"), ("Perda e reaquisição da nacionalidade", "c8-perda"),
        ("Flashcards do capítulo", "fc8")],
       "passport", "Cap. VIII · Nacionalidade", "cap8")

# ---------------------------------------------------------------------
H1("Brasileiros natos", "c8-nato", kicker="Capítulo VIII · Art. 12, I")
H2("Solo e sangue", "c8-nato-a", "altissima")
P("A nacionalidade originária (de quem nasce brasileiro) pode seguir dois critérios: o do <b>solo</b> (<i>ius soli</i>: é nacional quem "
  "nasce no território) e o do <b>sangue</b> (<i>ius sanguinis</i>: é nacional o filho de nacional). O Brasil adota o solo como regra e "
  "o sangue em três situações. São <b>brasileiros natos</b> (art. 12, I):")
table([["Alínea", "Quem", "Critério"],
       ["\"a\"", "Os nascidos na <b>República Federativa do Brasil</b>, ainda que de pais estrangeiros, <b>desde que estes não estejam a serviço "
        "de seu país</b>", "Solo"],
       ["\"b\"", "Os nascidos no <b>estrangeiro</b>, de pai brasileiro ou mãe brasileira, desde que <b>qualquer deles esteja a serviço da "
        "República Federativa do Brasil</b>", "Sangue + serviço"],
       ["\"c\"", "Os nascidos no <b>estrangeiro</b> de pai brasileiro ou de mãe brasileira, desde que sejam <b>registrados em repartição "
        "brasileira competente</b> ou venham a <b>residir no Brasil</b> e <b>optem</b>, em qualquer tempo, depois de atingida a "
        "<b>maioridade</b>, pela nacionalidade brasileira", "Sangue + registro ou residência e opção"]],
      [0.09, 0.71, 0.2])
callout("ana", [
    "Pense na nacionalidade como a <b>torcida de um time</b> que a pessoa herda.",
    "- <b>\"Nasceu no estádio\"</b> (no Brasil): é torcedor, salvo se os pais eram <b>da comissão técnica do time adversário</b> "
    "(diplomatas estrangeiros a serviço do seu país).",
    "- <b>\"Nasceu fora, mas os pais estavam jogando pelo time\"</b> (a serviço do Brasil): é torcedor.",
    "- <b>\"Nasceu fora, e os pais estavam lá por conta própria\"</b>: é torcedor se for <b>registrado no consulado</b> ou se vier morar "
    "aqui e <b>escolher</b> o time depois de adulto."])
callout("pal", ["<b>Jus soli</b> (critério do solo): é brasileiro nato quem <b>nasce no Brasil</b>, salvo se os pais estrangeiros estiverem a serviço do <b>país deles</b>. <b>Jus sanguinis</b> (critério do sangue): quem nasce no exterior, filho de pai ou mãe brasileiros, se um deles estiver <b>a serviço do Brasil</b>, se for <b>registrado</b> em repartição brasileira ou se vier morar no Brasil e <b>optar</b>, depois dos 18 anos. Exemplo: filha de casal francês de turistas, nascida em Salvador, é brasileira nata."])
H2("Os detalhes que caem", "c8-nato-b", "alta")
B("\"A serviço\" inclui a administração direta e indireta de qualquer ente: União, Estados, Municípios, autarquias e empresas estatais.")
B("O filho de diplomatas estrangeiros nascido no Brasil <b>não</b> é brasileiro nato. Mas o filho de estrangeiros que estão aqui a "
  "turismo, a trabalho particular ou de forma irregular <b>é</b> brasileiro nato.")
B("A <b>opção</b> da alínea \"c\" é <b>personalíssima</b> e só pode ser feita depois dos <b>18 anos</b>. É processada na <b>Justiça "
  "Federal</b> (art. 109, X). Antes da opção, a pessoa que veio morar no Brasil é considerada brasileira nata sob condição suspensiva.")
callout("caso", [
    "<i>Caso fictício.</i> Laura, brasileira, mudou-se para a Itália por conta própria e lá teve o filho Marco, que não foi registrado no "
    "consulado. Aos 20 anos, Marco vem morar em São Paulo e quer ser brasileiro.",
    "Marco pode ser <b>brasileiro nato</b>: é filho de mãe brasileira, veio residir no Brasil e, já maior de idade, pode fazer a "
    "<b>opção</b> na Justiça Federal (alínea \"c\"). Se tivesse sido registrado no consulado italiano, já seria nato desde o registro, "
    "sem precisar de opção."])
conceito("É <b>nato</b> quem nasce no Brasil (salvo filho de estrangeiros a serviço do seu país) e o filho de brasileiro nascido fora, "
         "se o pai ou a mãe estiver <b>a serviço do Brasil</b>, se for <b>registrado</b> no consulado ou se vier <b>residir</b> aqui e "
         "<b>optar</b> após os 18 anos.")

# ---------------------------------------------------------------------
H1("Brasileiros naturalizados", "c8-nat", kicker="Capítulo VIII · Art. 12, II, e Lei 13.445/2017")
H2("As formas de naturalização", "c8-nat-a", "alta")
table([["Tipo", "Requisitos", "Natureza"],
       ["<b>Ordinária</b> (lei)", "Os requisitos da Lei de Migração (Lei 13.445/2017), como <b>4 anos</b> de residência, capacidade civil, "
        "comunicação em português e ausência de condenação penal", "Ato <b>discricionário</b>: o governo pode negar"],
       ["<b>Ordinária</b> para originários de países de <b>língua portuguesa</b>", "Residência por <b>1 ano ininterrupto</b> e <b>idoneidade moral</b> "
        "(art. 12, II, \"a\")", "Discricionário"],
       ["<b>Extraordinária</b> (quinzenária)", "Residência no Brasil há mais de <b>15 anos ininterruptos</b> e <b>sem condenação penal</b>, "
        "desde que <b>requeiram</b> (art. 12, II, \"b\")", "<b>Direito subjetivo</b>: preenchidos os requisitos, o governo deve conceder"]],
      [0.26, 0.5, 0.24])
callout("fgv", ["Pegadinhas: (1) \"o estrangeiro com 15 anos de residência adquire a nacionalidade automaticamente\": <b>errado</b>, "
                "precisa <b>requerer</b>; (2) \"a naturalização de quem vem de país de língua portuguesa exige 4 anos\": <b>errado</b>, "
                "exige <b>1 ano</b> e idoneidade moral; (3) a naturalização extraordinária é <b>vinculada</b>, a ordinária é "
                "<b>discricionária</b>."])
callout("pal", ["<b>Naturalização ordinária</b>: para os originários de <b>países de língua portuguesa</b>, basta <b>1 ano</b> de residência ininterrupta e idoneidade moral; para os demais, a lei fixa os requisitos. <b>Extraordinária</b>: <b>15 anos</b> de residência, sem condenação penal, mediante requerimento. Exemplo: o angolano que mora há 1 ano no Brasil pode pedir a naturalização."])
H2("Os portugueses: a quase-nacionalidade", "c8-nat-b", "alta")
P("Aos <b>portugueses</b> com <b>residência permanente</b> no Brasil, se houver <b>reciprocidade</b> em favor dos brasileiros, serão "
  "atribuídos os <b>direitos inerentes ao brasileiro</b>, salvo os casos previstos na Constituição (art. 12, § 1º).")
B("O português equiparado <b>não</b> se torna brasileiro: continua português, mas com os direitos de um brasileiro <b>naturalizado</b>. "
  "Ele não pode, por exemplo, ocupar cargos privativos de brasileiro nato.")
B("O português equiparado pode ter <b>direitos políticos</b> no Brasil, se requerer, após 3 anos de residência (Estatuto da Igualdade).")
conceito("A naturalização <b>ordinária</b> depende da lei e da vontade do governo (1 ano para quem vem de país de língua portuguesa); a "
         "<b>extraordinária</b> é direito de quem mora aqui há <b>15 anos</b> sem condenação e requer. O português residente, com "
         "reciprocidade, tem os direitos de brasileiro sem deixar de ser português.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Quase-nacionalidade</b>: o <b>português</b> com residência permanente no Brasil, havendo <b>reciprocidade</b>, recebe os direitos de brasileiro <b>sem se naturalizar</b>, exceto os exclusivos do nato. Exemplo: o português pode votar e ser vereador, mas não pode ser Presidente."])
H1("Diferenças entre nato e naturalizado", "c8-dif", kicker="Capítulo VIII · Art. 12, §§ 2º e 3º")
H2("Só a Constituição pode distinguir", "c8-dif-a", "altissima")
P("A <b>lei não poderá estabelecer distinção</b> entre brasileiros natos e naturalizados, salvo nos casos previstos na Constituição "
  "(art. 12, § 2º). Os casos são estes:")
ill("Nato e naturalizado: as únicas diferenças", 168, grid_fn(
    ["NATO", "NATURALIZADO"],
    [("Ocupar os cargos do art. 12, § 3º", [True, False]),
     ("Ser extraditado", [False, "2 casos (art. 5º, LI)"]),
     ("Integrar o Conselho da República (6 vagas)", [True, False]),
     ("Ser dono de empresa jornalística e de rádio e TV", [True, "após 10 anos"]),
     ("Perder a nacionalidade por cancelamento", [False, True])], head_h=24),
    caption="Art. 12, § 3º; art. 5º, LI; art. 89, VII; art. 222; art. 12, § 4º, I.")
callout("pal", ["Só a <b>Constituição</b> pode tratar nato e naturalizado de forma diferente; a lei não pode. As diferenças estão nos <b>cargos</b> privativos, na <b>extradição</b>, no <b>Conselho da República</b> e na <b>propriedade de empresa jornalística</b> (naturalizado há menos de 10 anos não pode)."])
H2("Os cargos privativos de brasileiro nato", "c8-dif-b", "altissima")
table([["Cargo (art. 12, § 3º)", "Por quê"],
       ["<b>Presidente</b> e <b>Vice-Presidente</b> da República", "Chefia do Estado"],
       ["<b>Presidente da Câmara</b> dos Deputados", "Linha sucessória da Presidência"],
       ["<b>Presidente do Senado</b> Federal", "Linha sucessória da Presidência"],
       ["<b>Ministro do Supremo Tribunal Federal</b>", "Linha sucessória (o Presidente do STF)"],
       ["Carreira <b>diplomática</b>", "Representação do país no exterior"],
       ["<b>Oficial das Forças Armadas</b>", "Segurança nacional"],
       ["<b>Ministro de Estado da Defesa</b>", "Segurança nacional (EC 23/1999)"]],
      [0.55, 0.45])
callout("mem", [
    "Macete <b>MP3.COM</b>: <b>M</b>inistro do STF; <b>P</b>residente e vice da República, <b>P</b>residente da Câmara, <b>P</b>residente "
    "do Senado (os 3 P); <b>C</b>arreira diplomática; <b>O</b>ficial das Forças Armadas; <b>M</b>inistro de Estado da Defesa.",
    "Atenção ao que <b>não</b> está na lista: deputado, senador, Ministro do STJ ou do TST, Procurador-Geral da República e os demais "
    "Ministros de Estado podem ser naturalizados. O <b>senador</b> naturalizado pode até presidir uma comissão, mas não o Senado."])
conceito("Só a <b>Constituição</b> distingue nato e naturalizado: os cargos do <b>MP3.COM</b>, a extradição, o Conselho da República, a "
         "propriedade de empresa jornalística e a perda por cancelamento da naturalização.")

# ---------------------------------------------------------------------
callout("pal", ["Os cargos privativos de nato, pelo macete <b>MP3.COM</b>: <b>M</b>inistro do STF, <b>P</b>residente e vice da República, <b>P</b>residente da Câmara, <b>P</b>residente do Senado, <b>C</b>arreira diplomática, <b>O</b>ficial das Forças Armadas e <b>M</b>inistro de Estado da Defesa. Exemplo: um naturalizado pode ser senador e ministro da Fazenda, mas não Presidente do Senado."])
H1("Perda e reaquisição da nacionalidade", "c8-perda", kicker="Capítulo VIII · Art. 12, §§ 4º e 5º, com a EC 131/2023")
H2("As duas hipóteses de perda", "c8-perda-a", "altissima")
P("Desde a <b>EC 131/2023</b>, será declarada a perda da nacionalidade do brasileiro que (art. 12, § 4º):")
N(["tiver <b>cancelada a sua naturalização</b>, por <b>sentença judicial</b>, em virtude de <b>fraude</b> relacionada ao processo de "
   "naturalização ou de <b>atentado contra a ordem constitucional e o Estado Democrático</b> (só atinge o <b>naturalizado</b>);",
   "fizer <b>pedido expresso</b> de perda da nacionalidade brasileira perante autoridade brasileira competente, <b>ressalvadas</b> "
   "situações que acarretem <b>apatridia</b> (atinge o nato e o naturalizado)."])
B("A renúncia da nacionalidade, nos termos do inciso II, <b>não impede</b> o interessado de <b>readquirir</b> a sua nacionalidade "
  "brasileira <b>originária</b>, nos termos da lei (art. 12, § 5º).")
callout("upd", [
    "<b>O que mudou com a EC 131/2023:</b> antes, perdia a nacionalidade o brasileiro que <b>adquirisse outra nacionalidade</b>, salvo "
    "quando a outra nacionalidade fosse originária ou imposta pela lei estrangeira como condição de permanência ou de exercício de "
    "direitos civis.",
    "Essa hipótese <b>acabou</b>. Hoje, adquirir outra nacionalidade <b>não</b> faz ninguém perder a brasileira. Só se perde por "
    "<b>cancelamento judicial</b> da naturalização (fraude ou atentado à democracia) ou por <b>pedido expresso</b>. E o cancelamento "
    "deixou de ter como causa a \"atividade nociva ao interesse nacional\". A emenda é de 2023, anterior ao edital: cai na prova."])
callout("stf", [
    "<b>MS 33.864 (2016): a brasileira extraditada.</b> Uma brasileira nata se mudou para os Estados Unidos, adquiriu voluntariamente a "
    "cidadania americana, que não era necessária para morar lá (ela já tinha o green card), e depois foi acusada de matar o marido "
    "americano e fugiu para o Brasil.",
    "Pelas regras da época, o STF entendeu que ela tinha <b>perdido</b> a nacionalidade brasileira ao adquirir outra sem necessidade. "
    "Como estrangeira, pôde ser <b>extraditada</b>. O caso foi o primeiro de extradição de quem tinha nascido brasileiro, e é o exemplo "
    "do que a EC 131/2023 mudou: <b>hoje, ela não perderia a nacionalidade</b> e não poderia ser extraditada."])
callout("fgv", ["Pegadinha atualizada: \"o brasileiro nato que se naturaliza voluntariamente em outro país perde a nacionalidade "
                "brasileira\". Depois da EC 131/2023, <b>errado</b>: só perde se fizer <b>pedido expresso</b> e desde que não fique apátrida."])
conceito("Desde a EC 131/2023, só se perde a nacionalidade brasileira por <b>cancelamento judicial da naturalização</b> (fraude ou atentado "
         "à democracia) ou por <b>pedido expresso</b>, sem gerar apatridia. Adquirir outra nacionalidade não basta, e quem renunciou pode readquirir a originária.")

callout("pal", ["Depois da EC 131/2023, a nacionalidade se perde em dois casos: <b>cancelamento da naturalização</b> por sentença judicial, por <b>fraude</b> no processo ou atentado contra a ordem constitucional e o Estado Democrático; e <b>pedido expresso</b> da própria pessoa, salvo se isso a deixar sem nenhuma nacionalidade (apátrida). Exemplo: o brasileiro que adota a cidadania americana <b>não perde mais</b> a brasileira por isso."])
flashcards("fc8", [
    ("Filho de diplomatas franceses nascido em Brasília é brasileiro nato?",
     "<b>Não</b>: os pais estão a serviço do seu país (art. 12, I, \"a\")."),
    ("Filho de brasileira, nascido na Itália, sem registro consular, pode ser nato?",
     "<b>Sim</b>, se vier residir no Brasil e <b>optar</b> após os 18 anos, na Justiça Federal."),
    ("Qual o requisito da naturalização para quem vem de país de língua portuguesa?",
     "<b>1 ano</b> ininterrupto de residência e <b>idoneidade moral</b>."),
    ("A naturalização extraordinária é automática?",
     "<b>Não.</b> Exige 15 anos de residência, ausência de condenação e <b>requerimento</b>; é direito subjetivo."),
    ("Quais cargos são privativos de brasileiro nato?",
     "<b>MP3.COM</b>: Ministro do STF; Presidente e Vice, Presidente da Câmara e do Senado; carreira diplomática; oficial das FA; Ministro da Defesa."),
    ("Deputado federal e Ministro do STJ podem ser naturalizados?",
     "<b>Sim.</b> Não estão no art. 12, § 3º."),
    ("Depois da EC 131/2023, quem adquire outra nacionalidade perde a brasileira?",
     "<b>Não.</b> Só por cancelamento judicial da naturalização ou <b>pedido expresso</b>."),
    ("Quem renunciou à nacionalidade pode readquiri-la?",
     "<b>Sim</b>, a nacionalidade <b>originária</b>, nos termos da lei (art. 12, § 5º)."),
])
