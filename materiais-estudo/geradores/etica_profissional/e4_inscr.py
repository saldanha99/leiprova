# -*- coding: utf-8 -*-
# CAPÍTULO IV — INSCRIÇÃO, INCOMPATIBILIDADE E IMPEDIMENTO
opener("IV", "Capítulo IV", "Inscrição e<br/>incompatibilidades",
       ["Para advogar, não basta o diploma: é preciso estar inscrito na OAB e não ocupar cargo que impeça a advocacia. Alguns cargos "
        "proíbem advogar por completo; outros só proíbem advogar contra certas pessoas.",
        "A FGV cobra os requisitos da inscrição, a inscrição principal e a suplementar, o cancelamento, o licenciamento e, "
        "principalmente, a diferença entre incompatibilidade e impedimento."],
       [("Os requisitos da inscrição", "c4-req"), ("Inscrição principal, suplementar e transferência", "c4-sup"),
        ("Cancelamento e licenciamento", "c4-canc"), ("Incompatibilidade × impedimento", "c4-inc"),
        ("Flashcards do capítulo", "fc4")],
       "idcard", "Cap. IV · Inscrição", "cap4")

# ---------------------------------------------------------------------
H1("Os requisitos da inscrição", "c4-req", kicker="Capítulo IV · EAOAB, art. 8º")
H2("Os sete requisitos", "c4-req-a", "alta")
N(["<b>Capacidade civil</b>.",
   "<b>Diploma ou certidão de graduação em Direito</b>, de instituição oficialmente autorizada e credenciada.",
   "<b>Título de eleitor e quitação do serviço militar</b>, se brasileiro.",
   "<b>Aprovação no Exame de Ordem</b>.",
   "<b>Não exercer atividade incompatível</b> com a advocacia.",
   "<b>Idoneidade moral</b>.",
   "<b>Prestar compromisso</b> perante o Conselho."])
B("O estrangeiro ou o brasileiro <b>graduado no exterior</b> precisa <b>revalidar o diploma</b>, além de cumprir os demais requisitos (art. 8º, § 2º).")
callout("stf", [
    "<b>RE 603.583 (2011): o Exame de Ordem é constitucional.</b> Um bacharel alegava que o exame violava a liberdade de profissão.",
    "O STF decidiu que o Exame é <b>constitucional</b>: a advocacia envolve risco a terceiros, e a lei pode exigir qualificação "
    "(CF, art. 5º, XIII)."])
callout("pal", ["Para se inscrever na OAB: <b>capacidade civil</b>; <b>diploma</b> de Direito; título de eleitor e quitação militar; aprovação no <b>Exame de Ordem</b>; <b>não exercer atividade incompatível</b>; <b>idoneidade moral</b>; e prestar <b>compromisso</b>. Exemplo: o bacharel aprovado no Exame que é delegado de polícia não consegue a inscrição, porque a atividade é incompatível."])
H2("A idoneidade moral", "c4-req-b", "alta")
B("A <b>inidoneidade moral</b> pode ser suscitada por <b>qualquer pessoa</b> e deve ser declarada por decisão de, no mínimo, <b>2/3 dos "
  "votos de todos os membros</b> do conselho competente, em procedimento que observe o processo disciplinar (art. 8º, § 3º).")
B("Não atende ao requisito quem foi condenado por <b>crime infamante</b>, salvo <b>reabilitação judicial</b> (§ 4º).")
B("O Conselho Federal editou súmulas (2019) segundo as quais a prática de <b>violência contra a mulher</b>, contra crianças, adolescentes, "
  "idosos e pessoas com deficiência, e contra pessoas LGBTI+, demonstra inidoneidade moral para a inscrição.")
callout("fgv", ["A FGV troca o quórum: é <b>2/3 de todos os membros</b> do conselho, e não maioria absoluta nem 2/3 dos presentes. É o "
                "mesmo quórum da sanção de <b>exclusão</b> (art. 38, parágrafo único)."])
callout("low", ["<b>Defensor público</b> não precisa de inscrição na OAB: a capacidade postulatória decorre da nomeação no cargo "
                "(STF, Tema 1.074, 2021). A Constituição veda ao defensor a advocacia fora das atribuições institucionais (art. 134, § 1º)."])
conceito("Inscreve-se quem tem <b>capacidade civil</b>, diploma, título de eleitor e serviço militar, <b>aprovação no Exame</b>, não exerce "
         "atividade incompatível, tem <b>idoneidade moral</b> e presta compromisso. A inidoneidade exige <b>2/3 de todos os membros</b> do conselho.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Idoneidade moral</b> é ter conduta compatível com a advocacia. A declaração de <b>inidoneidade</b> exige o voto de pelo menos <b>2/3</b> do Conselho Seccional, em processo com defesa. Quem foi condenado por <b>crime infamante</b> é inidôneo, salvo reabilitação judicial. Exemplo: o candidato condenado por estelionato contra idosos, não reabilitado, pode ter a inscrição negada."])
H1("Inscrição principal, suplementar e transferência", "c4-sup", kicker="Capítulo IV · EAOAB, art. 10")
H2("Onde o advogado se inscreve", "c4-sup-a", "altissima")
table([["Tipo", "Onde", "Quando"],
       ["<b>Principal</b>", "No Conselho Seccional onde está o <b>domicílio profissional</b>", "Sempre; é a primeira inscrição"],
       ["<b>Suplementar</b>", "Em cada Seccional onde passar a advogar <b>habitualmente</b>", "Mais de <b>5 causas por ano</b> naquele estado"],
       ["<b>Transferência</b>", "Para a nova Seccional", "<b>Mudança efetiva</b> do domicílio profissional"]],
      [0.2, 0.45, 0.35])
B("O <b>domicílio profissional</b> é a sede principal da atividade de advocacia. Na dúvida, prevalece o <b>domicílio da pessoa física</b> "
  "(art. 10, § 1º).")
B("Se o Conselho verificar vício ou ilegalidade na inscrição principal, deve <b>suspender</b> o pedido de transferência ou de inscrição "
  "suplementar e representar ao Conselho Federal (§ 4º).")
callout("caso", ["<b>Caso fictício.</b> Tiago tem inscrição principal em São Paulo. Neste ano, ajuizou 4 ações no Rio de Janeiro: não precisa "
                 "de inscrição suplementar. Ao ajuizar a <b>6ª</b>, passa a precisar, porque a habitualidade é a intervenção judicial que "
                 "<b>exceder 5 causas por ano</b>. Se Tiago se mudar de vez para o Rio, deve pedir <b>transferência</b>."])
callout("fgv", ["Atenção ao verbo: \"<b>exceder</b> 5 causas\". Cinco ainda pode; a <b>sexta</b> exige a suplementar. E a sociedade que abre "
                "<b>filial</b> em outro estado obriga todos os sócios à inscrição suplementar lá (art. 15, § 5º)."])
conceito("A inscrição <b>principal</b> é no domicílio profissional; a <b>suplementar</b>, onde o advogado atuar em <b>mais de 5 causas por "
         "ano</b>; e a <b>transferência</b>, quando ele se mudar de vez.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Inscrição principal</b>: na Seccional do <b>domicílio profissional</b>. <b>Suplementar</b>: em outra Seccional, quando o advogado atua ali com <b>habitualidade</b> (mais de <b>5 causas por ano</b>). <b>Transferência</b>: quando muda de vez o domicílio profissional. Exemplo: o advogado de São Paulo que tem 8 processos novos por ano no Paraná precisa de inscrição suplementar na OAB-PR."])
H1("Cancelamento e licenciamento", "c4-canc", kicker="Capítulo IV · EAOAB, arts. 11 e 12")
H2("A diferença que a FGV cobra", "c4-canc-a", "altissima")
callout("ana", [
    "Pense numa <b>linha de celular</b>.",
    "- <b>\"Cancelar a linha\"</b> é o cancelamento: o número se perde. Se voltar, recebe um <b>número novo</b>.",
    "- <b>\"Suspender a linha nas férias\"</b> é o licenciamento: o número continua seu, só fica parado."])
table([["", "Cancelamento (art. 11)", "Licenciamento (art. 12)"],
       ["<b>Hipóteses</b>", "1) a pedido; 2) sanção de <b>exclusão</b>; 3) <b>falecimento</b>; 4) atividade incompatível em caráter "
        "<b>definitivo</b>; 5) perda de requisito (capacidade civil, compatibilidade, idoneidade, compromisso)",
        "1) a pedido, por <b>motivo justificado</b>; 2) atividade incompatível em caráter <b>temporário</b>; 3) <b>doença mental curável</b>"],
       ["<b>O número de inscrição</b>", "<b>Não</b> é restaurado num novo pedido", "É mantido"],
       ["<b>Para voltar</b>", "Novo pedido, provando capacidade civil, compatibilidade, idoneidade e compromisso; após exclusão, também a <b>reabilitação</b>",
        "Basta cessar o motivo"]],
      [0.2, 0.46, 0.34])
B("Na exclusão, no falecimento e na atividade incompatível definitiva, o cancelamento é promovido <b>de ofício</b> ou por comunicação de "
  "qualquer pessoa (art. 11, § 1º).")
B("No novo pedido de inscrição depois do cancelamento, <b>não é preciso fazer de novo o Exame de Ordem</b>: o art. 11, § 2º, exige prova "
  "só dos incisos I, V, VI e VII do art. 8º.")
callout("caso", ["<b>Caso fictício.</b> A advogada Vera é nomeada <b>secretária de Estado</b> por dois anos. O cargo de direção na "
                 "Administração é incompatível, mas é <b>temporário</b>: ela pede o <b>licenciamento</b>. Já o advogado Wagner, aprovado "
                 "em concurso para <b>juiz</b>, passa a ocupar cargo incompatível em caráter <b>definitivo</b>: sua inscrição é <b>cancelada</b>."])
callout("mem", ["Doença mental: <b>curável</b> gera licenciamento; <b>incurável</b> leva à perda da capacidade civil e ao cancelamento. "
                "O licenciado não pode advogar: os atos dele são <b>nulos</b> (art. 4º, parágrafo único)."])
conceito("<b>Cancelamento</b> é definitivo e apaga o número; <b>licenciamento</b> é temporário e o mantém. Cargo incompatível "
         "<b>definitivo</b> cancela; <b>temporário</b> licencia. Quem volta após o cancelamento não refaz o Exame de Ordem.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Cancelar</b> é <b>encerrar</b> a inscrição: a pedido, por exclusão, por morte, por passar a exercer <b>de forma definitiva</b> atividade incompatível ou perder um requisito. <b>Licenciar</b> é <b>pausar</b>: a pedido justificado, por atividade incompatível <b>temporária</b> ou por doença mental curável. Exemplo: o advogado que assume como juiz tem a inscrição cancelada; o que vira secretário municipal por 2 anos fica licenciado."])
H1("Incompatibilidade × impedimento", "c4-inc", kicker="Capítulo IV · EAOAB, arts. 27 a 30")
H2("Proibição total e proibição parcial", "c4-inc-a", "altissima")
callout("key", ["A <b>incompatibilidade</b> determina a <b>proibição total</b>, e o <b>impedimento</b>, a <b>proibição parcial</b> do exercício "
                "da advocacia (art. 27). O incompatível não advoga <b>nem em causa própria</b>; o impedido advoga, mas não contra (ou a "
                "favor de) certas pessoas."])
callout("pal", ["<b>Incompatibilidade</b> é a proibição <b>total</b> de advogar, mesmo em causa própria. <b>Impedimento</b> é a proibição <b>parcial</b>: o advogado só não pode atuar <b>contra ou a favor</b> de certas pessoas. Exemplo: o juiz não pode advogar em nada; o servidor municipal só não pode advogar contra o Município que o paga."])
H2("Quem é incompatível (art. 28)", "c4-inc-b", "altissima")
table([["Inciso", "Cargo ou função"],
       ["I", "<b>Chefe do Poder Executivo</b> e <b>membros da Mesa do Poder Legislativo</b>, e seus substitutos legais"],
       ["II", "<b>Membros do Judiciário, do MP, dos tribunais e conselhos de contas</b>, dos juizados, da justiça de paz, e todos que exerçam "
              "<b>função de julgamento</b> em órgãos de deliberação coletiva da Administração"],
       ["III", "Ocupantes de cargos ou funções de <b>direção</b> na Administração direta ou indireta, fundações e concessionárias de serviço público"],
       ["IV", "Ocupantes de cargos ou funções vinculados ao <b>Poder Judiciário</b> (servidores do Judiciário) e os que exercem <b>serviços notariais e de registro</b>"],
       ["V", "Ocupantes de cargos ou funções vinculados à <b>atividade policial</b> de qualquer natureza"],
       ["VI", "<b>Militares</b> de qualquer natureza, <b>na ativa</b>"],
       ["VII", "Ocupantes de cargos com competência de <b>lançamento, arrecadação ou fiscalização de tributos</b>"],
       ["VIII", "Ocupantes de funções de <b>direção e gerência em instituições financeiras</b>, inclusive privadas"]],
      [0.1, 0.9])
B("A incompatibilidade <b>permanece</b> mesmo que o ocupante deixe de exercer o cargo <b>temporariamente</b>, como em férias ou licença "
  "(art. 28, § 1º).")
B("No inciso III, não se incluem os que <b>não detenham poder de decisão relevante</b> sobre interesses de terceiros, a juízo da OAB, nem a "
  "<b>administração acadêmica</b> ligada ao magistério jurídico, como o diretor de faculdade de Direito (§ 2º).")
callout("upd", ["<b>Policiais e militares em causa própria.</b> A Lei 14.365/2022 incluiu o § 3º no art. 28: as incompatibilidades dos "
                "incisos V e VI não se aplicam à advocacia <b>em causa própria</b>, estritamente para a defesa de direitos pessoais, mediante "
                "<b>inscrição especial</b> na OAB, vedada a participação em sociedade de advogados. O dispositivo é questionado no STF (ADI 7227)."])
callout("mem", ["Macete para o art. 28: \"<b>quem manda, julga, prende, cobra imposto ou cuida do dinheiro alheio</b>\" não advoga. Mesa do "
                "Legislativo, sim (incompatível); vereador ou deputado comum, não (apenas impedido)."])
callout("pal", ["São <b>incompatíveis</b>, entre outros: chefes do Executivo e membros das Mesas do Legislativo; juízes, membros do MP e dos Tribunais de Contas; ocupantes de <b>cargos de direção</b> na Administração; <b>policiais</b> de qualquer natureza; <b>militares</b> da ativa; servidores do <b>fisco</b>. Exemplo: o fiscal de tributos estadual não pode advogar."])
H2("Quem é impedido (art. 30)", "c4-inc-c", "altissima")
table([["Quem", "Não pode advogar", "Pode advogar"],
       ["<b>Servidor público</b> da Administração direta, indireta e fundacional (I)", "<b>Contra a Fazenda Pública que o remunera</b> ou à qual se vincula a entidade empregadora",
        "Em todas as demais causas, inclusive contra outros entes"],
       ["<b>Membro do Poder Legislativo</b>, em qualquer nível (II)", "<b>Contra ou a favor</b> de pessoas jurídicas de direito público, empresas públicas, sociedades de economia mista, fundações públicas, paraestatais e concessionárias de serviço público",
        "Nas causas entre particulares"]],
      [0.32, 0.43, 0.25])
B("O impedimento do servidor <b>não alcança os docentes</b> dos cursos jurídicos (art. 30, parágrafo único): o professor de universidade "
  "pública pode advogar contra a Fazenda que o remunera.")
B("Os <b>procuradores-gerais, advogados-gerais, defensores-gerais</b> e dirigentes de órgãos jurídicos da Administração são "
  "<b>exclusivamente legitimados</b> para a advocacia vinculada à função, durante a investidura (art. 29).")
ill("Pode advogar?", 196, grid_fn(
    ["EM CAUSA PRÓPRIA", "CONTRA QUEM O PAGA", "NAS DEMAIS CAUSAS"],
    [("Juiz, promotor, delegado (incompatível)", [False, False, False]),
     ("Prefeito, governador (incompatível)", [False, False, False]),
     ("Servidor municipal (impedido)", [True, False, True]),
     ("Professor de Direito da universidade federal", [True, True, True]),
     ("Vereador (impedido)", [True, "nem contra nem a favor", True])], head_h=28),
    caption="O vereador não pode atuar contra nem a favor das pessoas jurídicas de direito público e das demais do art. 30, II.")
callout("caso", ["<b>Caso fictício.</b> Xavier é servidor do INSS (autarquia federal) e advogado. Ele pode advogar contra o Estado de Minas "
                 "Gerais ou contra o seu município, mas <b>não contra a União</b> e suas autarquias, porque a entidade que o emprega está "
                 "vinculada à Fazenda Federal. Se ele advogar contra o INSS, seus atos são <b>nulos</b> e ele comete infração (art. 34, I)."])
conceito("<b>Incompatível</b> não advoga de jeito nenhum, nem em causa própria; <b>impedido</b> só não advoga contra quem o paga (servidor) ou "
         "contra e a favor do poder público (parlamentar). Professor de Direito escapa do impedimento.")

callout("pal", ["São <b>impedidos</b>: os <b>servidores públicos</b>, contra a Fazenda que os remunera; e os <b>parlamentares</b>, contra ou a favor de entes públicos e suas empresas. Os <b>professores</b> de Direito, mesmo de universidade pública, não sofrem impedimento. Exemplo: o vereador advogado não pode defender a Prefeitura nem processá-la."])
flashcards("fc4", [
    ("Qual o quórum para declarar a inidoneidade moral?",
     "<b>2/3 de todos os membros</b> do conselho competente (art. 8º, § 3º)."),
    ("Quando é exigida a inscrição suplementar?",
     "Quando o advogado atuar em <b>mais de 5 causas por ano</b> em outra seccional (art. 10, § 2º)."),
    ("O advogado nomeado juiz tem a inscrição cancelada ou licenciada?",
     "<b>Cancelada</b>: atividade incompatível em caráter <b>definitivo</b> (art. 11, IV)."),
    ("E o advogado nomeado secretário de Estado?",
     "<b>Licenciado</b>: atividade incompatível em caráter <b>temporário</b> (art. 12, II)."),
    ("Quem volta após o cancelamento recupera o número antigo?",
     "<b>Não</b>. O novo pedido não restaura o número anterior (art. 11, § 2º)."),
    ("Qual a diferença entre incompatibilidade e impedimento?",
     "Incompatibilidade: <b>proibição total</b>. Impedimento: <b>proibição parcial</b> (art. 27)."),
    ("O servidor público pode advogar?",
     "Sim, mas <b>não contra a Fazenda que o remunera</b>. Professor de Direito não tem esse impedimento."),
    ("O vereador pode advogar para a prefeitura?",
     "<b>Não</b>. O parlamentar não advoga <b>contra nem a favor</b> de pessoas jurídicas de direito público (art. 30, II)."),
    ("O policial pode advogar em causa própria?",
     "Pela Lei 14.365/2022, sim, para a defesa de direitos pessoais, com <b>inscrição especial</b> (art. 28, § 3º)."),
])
