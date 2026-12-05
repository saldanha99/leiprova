# -*- coding: utf-8 -*-
# CAPÍTULO VIII — ORGANIZAÇÃO DA OAB, ELEIÇÕES E QUINTO CONSTITUCIONAL
opener("VIII", "Capítulo VIII", "Organização<br/>da OAB",
       ["A OAB não é uma autarquia comum, nem uma associação privada: o STF a chama de entidade <b>sui generis</b>. Ela tem quatro "
        "órgãos, eleições a cada três anos e um papel na escolha de desembargadores e ministros.",
        "A FGV cobra a natureza jurídica da OAB, os órgãos e suas competências, as regras das eleições, os requisitos para ser "
        "candidato e a lista sêxtupla do quinto constitucional."],
       [("A natureza jurídica da OAB", "c8-nat"), ("Os quatro órgãos", "c8-org"), ("As eleições", "c8-elei"),
        ("Elegibilidade: quem pode ser candidato", "c8-cand"), ("O quinto constitucional", "c8-quinto"),
        ("Flashcards do capítulo", "fc8")],
       "ballot", "Cap. VIII · Organização da OAB", "cap8")

# ---------------------------------------------------------------------
H1("A natureza jurídica da OAB", "c8-nat", kicker="Capítulo VIII · EAOAB, arts. 44 a 47")
H2("Serviço público independente", "c8-nat-a", "alta")
P("A OAB é <b>serviço público</b>, dotada de <b>personalidade jurídica</b> e <b>forma federativa</b> (art. 44). Tem duas finalidades:")
N(["Defender a <b>Constituição</b>, a ordem jurídica do Estado democrático de direito, os <b>direitos humanos</b>, a justiça social, e pugnar "
   "pela boa aplicação das leis e pela rápida administração da justiça.",
   "Promover, <b>com exclusividade</b>, a representação, a defesa, a seleção e a disciplina dos advogados em todo o país."])
B("A OAB <b>não mantém vínculo funcional ou hierárquico</b> com órgãos da Administração Pública (art. 44, § 1º).")
B("Goza de <b>imunidade tributária total</b> sobre bens, rendas e serviços (art. 45, § 5º).")
B("Fixa e cobra contribuições, preços e multas; a certidão da diretoria sobre esses créditos é <b>título executivo extrajudicial</b> (art. 46).")
B("O pagamento da anuidade <b>isenta</b> o inscrito da contribuição sindical obrigatória (art. 47).")
callout("stf", [
    "<b>ADI 3026 (2006): a OAB é sui generis.</b> O Procurador-Geral da República queria que a OAB contratasse seus empregados por "
    "<b>concurso público</b>, como as autarquias.",
    "O STF decidiu que a OAB <b>não integra a Administração Pública indireta</b>: é um serviço público independente, categoria ímpar no "
    "direito brasileiro. Por isso <b>não precisa</b> fazer concurso público para contratar seus empregados, que seguem a CLT."])
callout("stf", [
    "<b>RE 1.182.189 (2023): a OAB e o Tribunal de Contas.</b> Discutia-se se a OAB deveria prestar contas ao <b>TCU</b>, como os "
    "demais conselhos profissionais.",
    "O STF decidiu que a OAB <b>não está obrigada</b> a prestar contas ao TCU nem a qualquer outra entidade externa, por sua autonomia e "
    "independência."])
callout("mem", ["Outros pontos do STF: a anuidade da OAB <b>não tem natureza tributária</b>; a cobrança de anuidades é de competência da "
                "<b>Justiça Federal</b> (Tema 258). A OAB, diferente dos outros conselhos, é entidade sui generis."])
conceito("A OAB é <b>serviço público independente</b>, sui generis: não integra a Administração indireta, <b>não faz concurso</b>, não "
         "presta contas ao <b>TCU</b> e tem imunidade tributária total.")

# ---------------------------------------------------------------------
callout("pal", ["A OAB presta <b>serviço público</b>, mas é <b>independente</b>: não pertence à Administração Pública, não precisa fazer concurso para contratar e <b>não presta contas ao TCU</b> (STF). Seus bens, rendas e serviços têm <b>imunidade tributária</b>. Exemplo: o TCU não pode auditar as contas da OAB-SP."])
H1("Os quatro órgãos", "c8-org", kicker="Capítulo VIII · EAOAB, arts. 45 e 51 a 62")
H2("Quem tem personalidade jurídica", "c8-org-a", "altissima")
table([["Órgão", "Personalidade jurídica própria?", "O essencial"],
       ["<b>Conselho Federal</b>", "<b>Sim</b>", "Órgão <b>supremo</b>, sede em Brasília; delegações de <b>3 conselheiros</b> por unidade da federação"],
       ["<b>Conselho Seccional</b>", "<b>Sim</b>", "Um por estado e DF; número de conselheiros proporcional aos inscritos"],
       ["<b>Subseção</b>", "<b>Não</b>", "Parte autônoma do Conselho Seccional; mínimo de <b>15 advogados</b>; conselho próprio se tiver <b>mais de 100</b>"],
       ["<b>Caixa de Assistência</b>", "<b>Sim</b>", "Criada pela Seccional com <b>mais de 1.500 inscritos</b>; recebe <b>metade</b> da receita das anuidades, após as deduções"]],
      [0.22, 0.24, 0.54])
callout("ana", [
    "Pense na OAB como uma <b>rede de lojas com franquias</b>.",
    "- <b>\"A matriz\"</b> é o <b>Conselho Federal</b>, que dita as regras gerais.",
    "- <b>\"As franquias estaduais\"</b> são os <b>Conselhos Seccionais</b>, com CNPJ próprio.",
    "- <b>\"As filiais de bairro\"</b> são as <b>Subseções</b>: funcionam sozinhas, mas sem CNPJ próprio.",
    "- <b>\"O plano de saúde dos funcionários\"</b> é a <b>Caixa de Assistência</b>, com CNPJ próprio."])
callout("pal", ["Os órgãos da OAB são o <b>Conselho Federal</b>, os <b>Conselhos Seccionais</b> (um por Estado e no DF), as <b>Subseções</b> e as <b>Caixas de Assistência dos Advogados</b>. Têm <b>personalidade jurídica</b> o Conselho Federal, os Seccionais e as Caixas; as <b>Subseções não têm</b>: são partes do Seccional. Exemplo: a Subseção de Campinas não pode ser processada sozinha; processa-se a OAB-SP."])
H2("Detalhes que caem", "c8-org-b", "alta")
B("Os <b>ex-presidentes</b> do Conselho Federal são membros honorários vitalícios, <b>só com direito a voz</b> (art. 51). O mesmo vale para "
  "os ex-presidentes das Seccionais (art. 56, § 1º).")
B("No Conselho Federal, o voto é tomado <b>por delegação</b>, e não pode ser exercido nas matérias de interesse da unidade que ela "
  "representa. O Presidente exerce apenas o <b>voto de qualidade</b> (art. 53).")
B("O Conselho Seccional pode <b>intervir</b> nas Subseções e na Caixa de Assistência, pelo voto de <b>2/3 de seus membros</b>, em caso de grave "
  "violação da lei ou descumprimento de finalidades (arts. 60, § 6º, e 62, § 7º).")
B("O cargo de conselheiro ou de diretor da OAB é de exercício <b>gratuito e obrigatório</b>, considerado serviço público relevante (art. 48).")
B("Os Presidentes dos Conselhos e das Subseções podem agir judicial e extrajudicialmente contra quem infringir o Estatuto e intervir, "
  "inclusive como <b>assistentes</b>, nos processos em que inscritos sejam acusados ou ofendidos (art. 49).")
callout("low", ["<b>Lei 15.511/2026</b>, de 21/09/2026 (mesmo dia do edital), alterou a estrutura da diretoria do Conselho Federal, com "
                "novos cargos, e permitiu às Seccionais criar diretorias regimentais temporárias. Como entrou em vigor na data do edital, "
                "a chance de cobrança no 48º Exame é baixa. A diretoria tradicional, prevista no art. 55, é: Presidente, Vice-Presidente, "
                "Secretário-Geral, Secretário-Geral Adjunto e Tesoureiro."])
conceito("São quatro órgãos: <b>Conselho Federal</b>, <b>Conselhos Seccionais</b>, <b>Subseções</b> e <b>Caixas de Assistência</b>. Só a "
         "Subseção <b>não tem</b> personalidade jurídica própria. Subseção: 15 advogados; Caixa: mais de 1.500 inscritos.")

# ---------------------------------------------------------------------
callout("pal", ["A <b>Caixa de Assistência</b> cuida da seguridade e do bem-estar dos advogados (convênios, auxílios) e recebe parte das anuidades. O <b>Conselho Federal</b> tem sede em Brasília e representa a advocacia em nível nacional. Exemplo: o advogado doente recebe auxílio da Caixa de Assistência do seu Estado."])
H1("As eleições", "c8-elei", kicker="Capítulo VIII · EAOAB, arts. 63 a 67")
H2("Quando e como", "c8-elei-a", "altissima")
table([["Ponto", "Regra"],
       ["<b>Quando</b>", "Na <b>segunda quinzena de novembro</b> do último ano do mandato (art. 63)"],
       ["<b>Como</b>", "Cédula única e <b>votação direta</b> dos advogados regularmente inscritos"],
       ["<b>Voto</b>", "<b>Obrigatório</b> para todos os advogados inscritos (art. 63, § 1º)"],
       ["<b>Quem vence</b>", "A <b>chapa</b> que obtiver a <b>maioria dos votos válidos</b> (art. 64)"],
       ["<b>Mandato</b>", "<b>3 anos</b>, começando em <b>1º de janeiro</b> do ano seguinte; os conselheiros federais começam em <b>1º de fevereiro</b> (art. 65)"],
       ["<b>Diretoria do Conselho Federal</b>", "Eleição <b>indireta</b>, pelos conselheiros federais, em <b>31 de janeiro</b>; posse no dia seguinte (art. 67)"]],
      [0.28, 0.72])
B("A chapa do Conselho Seccional é composta dos candidatos ao conselho e à diretoria, à <b>delegação ao Conselho Federal</b> e à diretoria "
  "da <b>Caixa de Assistência</b>, numa eleição conjunta (art. 64, § 1º).")
B("Para registrar candidatura à presidência do Conselho Federal, é preciso o apoio de, no mínimo, <b>6 Conselhos Seccionais</b> (art. 67, II). "
  "Salvo o candidato a Presidente, os demais integrantes da chapa devem ser conselheiros federais eleitos.")
callout("upd", ["<b>Paridade de gênero e cotas raciais.</b> Por decisão do Conselho Federal (2020), as chapas devem ter <b>50% de "
                "mulheres</b> e <b>30% de pessoas negras</b> (pretas e pardas), regra aplicada desde as eleições de 2021."])
callout("pal", ["As eleições da OAB acontecem em <b>chapas</b>, com <b>voto obrigatório</b> dos advogados, e os mandatos duram <b>3 anos</b>. Exemplo: o advogado que não vota sem justificativa paga multa à OAB."])
H2("Extinção do mandato", "c8-elei-b", "media")
P("O mandato se extingue automaticamente, antes do término, quando (art. 66):")
N(["Ocorrer <b>cancelamento</b> da inscrição ou <b>licenciamento</b> do profissional.",
   "O titular sofrer <b>condenação disciplinar</b>.",
   "O titular faltar, sem motivo justificado, a <b>três reuniões ordinárias consecutivas</b>; não pode ser reconduzido no mesmo período."])
conceito("Eleições na <b>segunda quinzena de novembro</b>, voto direto e <b>obrigatório</b>, por chapa, para mandato de <b>3 anos</b> a "
         "partir de 1º de janeiro (conselheiros federais, 1º de fevereiro). A diretoria do Conselho Federal é eleita pelos conselheiros.")

# ---------------------------------------------------------------------
callout("pal", ["O mandato na OAB <b>se extingue</b> antes do fim quando o eleito tem a inscrição <b>cancelada ou licenciada</b>, sofre <b>condenação disciplinar</b>, falta sem motivo a <b>3 reuniões</b> seguidas, entre outros casos. Exemplo: o conselheiro que assume um cargo incompatível perde o mandato."])
H1("Elegibilidade: quem pode ser candidato", "c8-cand", kicker="Capítulo VIII · EAOAB, art. 63, § 2º")
H2("Os requisitos do candidato", "c8-cand-a", "altissima")
N(["Comprovar <b>situação regular</b> perante a OAB (estar em dia).",
   "<b>Não ocupar cargo exonerável ad nutum</b> (cargo em comissão de livre nomeação e exoneração).",
   "<b>Não ter sido condenado</b> por infração disciplinar, salvo reabilitação.",
   "Exercer <b>efetivamente a profissão</b> há <b>mais de 3 anos</b>, para conselheiro seccional e das Subseções, e há <b>mais de 5 anos</b>, "
   "para os demais cargos."])
ill("Tempo de exercício exigido", 108, grid_fn(
    ["MAIS DE 3 ANOS", "MAIS DE 5 ANOS"],
    [("Conselheiro seccional e de Subseção", [True, False]),
     ("Diretoria, conselheiro federal, Caixa", [False, True])], head_h=26),
    caption="EAOAB, art. 63, § 2º. Os dois prazos são de exercício efetivo da advocacia.")
callout("caso", ["<b>Caso fictício.</b> Íris advoga há 4 anos e quer ser presidente da Subseção. Ela <b>não pode</b>: presidente é cargo de "
                 "diretoria, que exige mais de 5 anos. Mas pode se candidatar a <b>conselheira</b> da Subseção, que exige mais de 3."])
conceito("Para ser candidato: estar em dia, <b>não ocupar cargo em comissão</b>, não ter condenação disciplinar (salvo reabilitação) e "
         "advogar há <b>mais de 3 anos</b> (conselheiro seccional e de Subseção) ou <b>mais de 5 anos</b> (os demais cargos).")

# ---------------------------------------------------------------------
callout("pal", ["Para ser <b>candidato</b> na OAB: estar regularmente inscrito e <b>em dia com as anuidades</b>; não ocupar cargo <b>exonerável ad nutum</b> (de livre nomeação); <b>não ter condenação disciplinar</b>, salvo reabilitação; e ter tempo mínimo de <b>exercício efetivo</b> da advocacia. Exemplo: o advogado que deve anuidades não pode registrar candidatura."])
H1("O quinto constitucional", "c8-quinto", kicker="Capítulo VIII · CF, arts. 94 e 104; EAOAB, arts. 54, XIII, e 58, XIV")
H2("A lista sêxtupla", "c8-quinto-a", "altissima")
P("Um <b>quinto</b> dos lugares dos <b>Tribunais Regionais Federais</b>, dos <b>Tribunais de Justiça</b> dos Estados e do DF é composto de membros do "
  "Ministério Público com mais de 10 anos de carreira e de <b>advogados</b> de <b>notório saber jurídico</b> e <b>reputação ilibada</b>, com <b>mais "
  "de 10 anos de efetiva atividade profissional</b>, indicados em <b>lista sêxtupla</b> pelos órgãos de representação das classes (CF, art. 94).")
ill("Como um advogado vira desembargador", 128, steps([
    ("OAB", "lista de 6 nomes"),
    ("Tribunal", "reduz a 3 nomes"),
    ("Executivo", "escolhe um, em 20 dias"),
    ("Nomeação", "novo desembargador")]))
B("A lista dos tribunais estaduais e regionais é feita pelo <b>Conselho Seccional</b>; a dos tribunais de âmbito nacional ou interestadual, "
  "pelo <b>Conselho Federal</b> (EAOAB, arts. 58, XIV, e 54, XIII).")
B("É <b>vedada</b> a inclusão na lista de membros do próprio Conselho ou de qualquer órgão da OAB.")
B("<b>Efetivo exercício</b> da advocacia é a participação anual mínima em <b>5 atos privativos</b> em causas ou questões distintas (RG, art. 5º).")
table([["Tribunal", "Vaga de advogados", "Quem indica"],
       ["TJ e TRF", "<b>1/5</b> (art. 94)", "OAB: lista sêxtupla"],
       ["TRT e TST", "<b>1/5</b> (arts. 111-A e 115)", "OAB: lista sêxtupla"],
       ["STJ", "<b>1/3</b>, em partes iguais e alternadas com o MP (art. 104)", "OAB: lista sêxtupla; o STJ forma a tríplice; o Presidente nomeia após aprovação do Senado"],
       ["TSE e TRE", "2 juízes advogados (arts. 119 e 120)", "<b>Não é a OAB</b>: o STF (TSE) ou o TJ (TRE) indica"],
       ["STF", "Não há vaga reservada", "Escolha livre do Presidente (art. 101)"]],
      [0.17, 0.38, 0.45])
callout("fgv", ["Pegadinha: a <b>Justiça Eleitoral</b> não tem quinto constitucional da OAB. Os juízes da classe dos advogados no TSE e "
                "nos TREs são nomeados pelo Presidente a partir de listas do <b>STF</b> ou do <b>TJ</b>, sem lista sêxtupla da OAB."])
conceito("No quinto constitucional, a OAB indica <b>6 advogados</b> com mais de <b>10 anos</b> de efetiva atividade, o tribunal reduz a <b>3</b> "
         "e o Executivo escolhe <b>1 em 20 dias</b>. Membros de órgãos da OAB não podem entrar na lista.")

callout("pal", ["<b>Quinto constitucional</b>: <b>1/5</b> das vagas de alguns tribunais é de <b>advogados</b> e membros do <b>MP</b>. A OAB forma uma <b>lista sêxtupla</b> (6 nomes) de advogados com mais de <b>10 anos</b> de atividade, notório saber jurídico e reputação ilibada; o tribunal reduz para uma <b>lista tríplice</b>; o <b>chefe do Executivo</b> escolhe um em 20 dias. Exemplo: a advogada escolhida pelo Governador vira desembargadora do TJ."])
flashcards("fc8", [
    ("A OAB integra a Administração Pública indireta?",
     "<b>Não</b>. É serviço público independente, sui generis, sem concurso público (ADI 3026)."),
    ("A OAB presta contas ao TCU?",
     "<b>Não</b> (STF, RE 1.182.189, 2023)."),
    ("Qual órgão da OAB não tem personalidade jurídica?",
     "A <b>Subseção</b>, parte autônoma do Conselho Seccional."),
    ("Quando a Seccional pode criar a Caixa de Assistência?",
     "Quando tiver <b>mais de 1.500 inscritos</b> (art. 45, § 4º)."),
    ("Quando ocorrem as eleições da OAB?",
     "Na <b>segunda quinzena de novembro</b> do último ano do mandato (art. 63)."),
    ("Qual a duração do mandato e quando começa?",
     "<b>3 anos</b>, a partir de 1º de janeiro; conselheiros federais, 1º de fevereiro (art. 65)."),
    ("Quanto tempo de advocacia exige a candidatura a presidente de Seccional?",
     "<b>Mais de 5 anos</b> de efetivo exercício (art. 63, § 2º)."),
    ("Quantos anos de atividade exige o quinto constitucional?",
     "<b>Mais de 10 anos</b> de efetiva atividade profissional (CF, art. 94)."),
    ("O que é efetivo exercício da advocacia, pelo RG?",
     "Participação anual mínima em <b>5 atos privativos</b> em causas distintas (RG, art. 5º)."),
])
