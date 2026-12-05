# -*- coding: utf-8 -*-
# CAPÍTULO VIII — DIREITO COLETIVO
opener("VIII", "Capítulo VIII", "Direito<br/>coletivo",
       ["Sozinho, o empregado tem pouca força para negociar com a empresa. Juntos, por meio do sindicato, os empregados podem "
        "criar regras próprias para a sua categoria, que às vezes valem até mais que a lei.",
        "Desde 2017, a pergunta central é: até onde a negociação coletiva pode mudar o que a lei garante?"],
       [("Sindicatos e contribuições", "c8-sind"), ("Convenção e acordo coletivo", "c8-inst"),
        ("Vigência e ultratividade", "c8-vig"), ("O negociado sobre o legislado", "c8-neg"),
        ("Greve", "c8-greve"), ("Flashcards do capítulo", "fc8")],
       "people", "Cap. VIII · Direito coletivo", "cap8")

# ---------------------------------------------------------------------
H1("Sindicatos e contribuições", "c8-sind", kicker="Capítulo VIII · Organização sindical")
H2("Liberdade e unicidade", "c8-sind-a", "media")
P("A Constituição garante a <b>liberdade sindical</b>: ninguém é obrigado a se filiar nem a manter-se filiado, e o Estado não pode "
  "interferir na organização do sindicato (art. 8º, I e V). Mas mantém a <b>unicidade</b>: só pode existir <b>um</b> sindicato da "
  "mesma categoria na mesma base territorial, que não pode ser menor que um <b>Município</b> (art. 8º, II).")
B("<b>Categoria econômica</b>: a dos empregadores do mesmo ramo. <b>Categoria profissional</b>: a dos empregados desse ramo. "
  "<b>Categoria diferenciada</b>: a de profissões com estatuto próprio, como motoristas e secretárias, que se organizam à parte (art. 511).")
B("O sindicato adquire personalidade sindical com o <b>registro no Ministério do Trabalho</b>, que verifica a unicidade (Súmula 677 do STF).")
callout("pal", ["<b>Unicidade sindical</b>: só pode existir <b>um sindicato</b> da mesma categoria na mesma <b>base territorial</b>, que é no mínimo <b>um Município</b>. Exemplo: não pode haver dois sindicatos dos bancários em Campinas."])
H2("As contribuições", "c8-sind-b", "alta")
table([["Contribuição", "Quem paga", "Base"],
       ["<b>Sindical</b> (o antigo \"imposto sindical\")", "Só quem <b>autorizar prévia e expressamente</b>", "Arts. 578 e 579; ADI 5.794"],
       ["<b>Confederativa</b>", "Só os <b>filiados</b>", "Súmula Vinculante 40"],
       ["<b>Assistencial</b> (fixada em norma coletiva)", "Toda a categoria, <b>inclusive não filiados</b>, assegurado o <b>direito de oposição</b>", "Tema 935 do STF (2023)"],
       ["<b>Mensalidade</b> associativa", "Só os <b>filiados</b>", "Estatuto do sindicato"]], [0.32, 0.43, 0.25])
callout("stf", [
    "<b>ARE 1.018.459, Tema 935 (2023): a contribuição assistencial.</b> Em 2017, o STF tinha dito que a contribuição assistencial "
    "não podia ser cobrada de quem não era filiado. Com o fim da contribuição sindical obrigatória, os sindicatos perderam a maior "
    "parte da receita, e o tema voltou ao tribunal.",
    "O STF mudou de posição: é <b>constitucional</b> instituir, em acordo ou convenção coletiva, contribuição assistencial cobrada "
    "de <b>todos os empregados da categoria</b>, ainda que não sindicalizados, desde que lhes seja assegurado o <b>direito de oposição</b>. "
    "Afinal, todos se beneficiam do que o sindicato negocia."])

# ---------------------------------------------------------------------
callout("pal", ["- <b>Contribuição sindical</b> (o antigo \"imposto sindical\"): desde 2017, só com <b>autorização prévia e expressa</b> do empregado.",
    "- <b>Contribuição assistencial</b>: pode ser cobrada de <b>todos</b> da categoria, sindicalizados ou não, se a norma coletiva prever e for garantido o <b>direito de oposição</b> (STF, Tema 935).",
    "Exemplo: Ana não é sindicalizada; a convenção cria contribuição assistencial e ela pode apresentar sua oposição para não pagar."])
H1("Convenção e acordo coletivo", "c8-inst", kicker="Capítulo VIII · Os instrumentos")
H2("Quem assina e quem é alcançado", "c8-inst-a", "alta")
table([["", "Convenção coletiva (CCT)", "Acordo coletivo (ACT)"],
       ["Quem assina", "Sindicato dos <b>empregados</b> + sindicato dos <b>empregadores</b>", "Sindicato dos <b>empregados</b> + uma ou mais <b>empresas</b>"],
       ["Quem é alcançado", "Toda a <b>categoria</b> na base territorial", "Só os empregados da(s) <b>empresa(s)</b> signatária(s)"],
       ["Base", "Art. 611, caput", "Art. 611, § 1º"]], [0.2, 0.4, 0.4])
callout("ana", [
    "Pense nas <b>regras de um condomínio</b>.",
    "- <b>\"O regulamento de todos os prédios do bairro\"</b>, combinado pela associação dos moradores com a associação dos "
    "síndicos, é a <b>convenção coletiva</b>: vale para todo mundo da categoria.",
    "- <b>\"A regra especial do seu prédio\"</b>, combinada pela associação dos moradores com o seu síndico, é o <b>acordo coletivo</b>.",
    "- Quando as duas regras tratam do mesmo assunto, vale a <b>do seu prédio</b>, porque é a mais específica (art. 620)."])
B("As condições do <b>acordo coletivo sempre prevalecem</b> sobre as da convenção (art. 620, com a Reforma de 2017). Antes, valia "
  "a norma mais favorável ao empregado.")
B("A convenção e o acordo devem ser <b>escritos</b> e depositados no Ministério do Trabalho em até <b>8 dias</b> da assinatura; "
  "entram em vigor <b>3 dias</b> após a entrega (art. 614).")
callout("corr", ["Se a alternativa disser que, entre convenção e acordo, \"prevalece a norma mais favorável\", está errada desde 2017. "
                 "Hoje, o <b>acordo coletivo prevalece sempre</b> (art. 620)."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Convenção coletiva</b> é assinada <b>entre sindicatos</b> (dos empregados e das empresas) e vale para toda a categoria. <b>Acordo coletivo</b> é assinado pelo sindicato dos empregados com <b>uma ou mais empresas</b>. Havendo conflito, o <b>acordo prevalece</b> (art. 620). Exemplo: a convenção dá vale-refeição de R$ 30; o acordo da fábrica, R$ 25; vale o acordo."])
H1("Vigência e ultratividade", "c8-vig", kicker="Capítulo VIII · Quanto tempo vale a norma coletiva")
H2("No máximo 2 anos, e sem ultratividade", "c8-vig-a", "alta")
P("A convenção e o acordo coletivo podem durar no máximo <b>2 anos</b>, e é <b>proibida a ultratividade</b> (art. 614, § 3º). "
  "Ultratividade é a norma continuar valendo depois de vencida, até que outra a substitua.")
callout("ana", [
    "Pense num <b>contrato de aluguel de 2 anos</b>. Se ele vence e ninguém assina outro, o contrato antigo não continua valendo "
    "sozinho para sempre. Na norma coletiva é igual: venceu, acabou. As cláusulas não se incorporam aos contratos."])
callout("stf", [
    "<b>ADPF 323 (2022): o fim da Súmula 277 do TST.</b> Em 2012, o TST mudou a Súmula 277 para dizer que as cláusulas das normas "
    "coletivas se incorporavam aos contratos e só podiam ser retiradas por nova negociação. Na prática, um benefício negociado uma "
    "vez ficava para sempre. Uma confederação de estabelecimentos de ensino questionou a súmula no STF.",
    "O Supremo declarou <b>inconstitucional</b> a ultratividade criada pela Súmula 277. O TST não podia criar, por interpretação, "
    "uma regra que a lei não previa e que desestimulava a negociação. A Reforma de 2017 já tinha proibido a ultratividade no art. 614, § 3º."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Ultratividade</b> seria a norma coletiva continuar valendo <b>depois de vencida</b>, até a próxima. A CLT <b>proíbe</b> (art. 614, § 3º) e o STF confirmou (ADPF 323). A norma vale no máximo <b>2 anos</b>. Exemplo: a convenção de 2024-2026 venceu e não foi renovada; o vale-refeição que ela criou deixa de ser devido."])
H1("O negociado sobre o legislado", "c8-neg", kicker="Capítulo VIII · Arts. 611-A e 611-B")
H2("O que a norma coletiva pode mudar (art. 611-A)", "c8-neg-a", "altissima")
P("Desde 2017, a convenção e o acordo coletivo <b>prevalecem sobre a lei</b> em vários temas. O art. 611-A traz uma lista "
  "<b>exemplificativa</b> (\"entre outros\"):")
B("<b>jornada</b>, respeitados os limites constitucionais, e <b>banco de horas anual</b>;")
B("<b>intervalo intrajornada</b>, respeitado o mínimo de <b>30 minutos</b> para jornadas acima de 6 horas;")
B("plano de cargos e salários, regulamento empresarial, representante dos empregados, <b>teletrabalho</b>, sobreaviso e trabalho intermitente;")
B("remuneração por produtividade, gorjetas, <b>prêmios</b> e <b>participação nos lucros</b> (PLR);")
B("modalidade de <b>registro de jornada</b> e <b>troca do dia de feriado</b>;")
B("<b>enquadramento do grau de insalubridade</b> e <b>prorrogação de jornada em ambiente insalubre</b> sem licença prévia.")
H3("As regras de funcionamento")
B("A falta de <b>contrapartida</b> expressa <b>não</b> torna a cláusula nula (art. 611-A, § 2º).")
B("Se a norma <b>reduzir o salário ou a jornada</b>, deve proteger os empregados contra a <b>dispensa imotivada</b> durante a sua vigência (§ 3º).")
B("Se uma cláusula for anulada, a <b>contrapartida</b> ligada a ela também é anulada, sem devolução do que foi pago (§ 4º).")
B("Na ação para anular cláusula, os <b>sindicatos</b> que assinaram são litisconsortes necessários (§ 5º).")
B("A Justiça do Trabalho analisa só os <b>elementos essenciais</b> do negócio jurídico, pelo princípio da <b>intervenção mínima</b> na autonomia coletiva (art. 8º, § 3º).")
callout("pal", ["<b>Negociado sobre o legislado</b> quer dizer que a norma coletiva <b>prevalece sobre a lei</b> nos temas do art. 611-A, como banco de horas, intervalo de almoço de 30 minutos (jornada acima de 6 horas), plano de cargos e troca de feriado. O STF validou (Tema 1.046), desde que respeitados os direitos absolutamente indisponíveis. Exemplo: convenção reduz o almoço para 30 minutos: é válida."])
H2("O que a norma coletiva não pode tirar (art. 611-B)", "c8-neg-b", "altissima")
P("O art. 611-B traz uma lista <b>taxativa</b> (\"exclusivamente\") de direitos que não podem ser suprimidos nem reduzidos. Os mais cobrados:")
table([["Grupo", "Direitos protegidos"],
       ["Dinheiro do empregado", "Salário mínimo, <b>13º</b>, valor dos depósitos e multa do <b>FGTS</b>, seguro-desemprego, salário-família, proteção do salário"],
       ["Tempo", "<b>Adicional de hora extra</b> de no mínimo 50%, <b>adicional noturno</b> maior que o diurno, <b>DSR</b>, <b>férias</b> + 1/3"],
       ["Família", "<b>Licença-maternidade</b> de 120 dias, <b>licença-paternidade</b>, proteção ao trabalho da mulher e da gestante"],
       ["Saída", "<b>Aviso prévio</b> proporcional de no mínimo 30 dias"],
       ["Saúde e risco", "Normas de saúde, higiene e segurança previstas em lei ou NR; adicionais de remuneração para atividade penosa, insalubre ou perigosa"],
       ["Outros", "Anotação na CTPS, prescrição, proibição de trabalho do menor, liberdade sindical, direito de greve, tributos"]],
      [0.24, 0.76])
callout("key", ["A armadilha do parágrafo único: as regras sobre <b>duração do trabalho e intervalos</b> <b>não</b> são consideradas normas "
                "de saúde, higiene e segurança (art. 611-B, parágrafo único). Por isso a norma coletiva <b>pode</b> mexer no intervalo "
                "(até 30 minutos) e na jornada, mas <b>não pode</b> reduzir o adicional de hora extra abaixo de 50%."])
callout("stf", [
    "<b>ARE 1.121.633, Tema 1.046 (2022): as horas de trajeto da mineradora.</b> Uma mineradora de Goiás fazia o transporte dos "
    "empregados até a mina, em local de difícil acesso. Um acordo coletivo dizia que esse tempo de trajeto não seria pago. O "
    "empregado foi à Justiça cobrar as horas <i>in itinere</i>, e o TST anulou a cláusula por suprimir um direito previsto em lei.",
    "O STF reformou a decisão e fixou a tese: são <b>constitucionais</b> os acordos e convenções coletivas que, considerando a "
    "<b>adequação setorial negociada</b>, limitam ou afastam direitos trabalhistas, <b>independentemente de vantagens compensatórias "
    "explícitas</b>, desde que respeitados os <b>direitos absolutamente indisponíveis</b>."])
callout("cor", [
    "<b>Até onde vai a negociação coletiva?</b>",
    "- <b>Corrente da adequação setorial negociada</b> (Mauricio Godinho Delgado, majoritária na doutrina trabalhista): a norma "
    "coletiva pode <b>elevar</b> direitos ou trocar direitos de <b>indisponibilidade relativa</b>, mas nunca tocar o patamar "
    "civilizatório mínimo. O STF usou essa expressão no Tema 1.046.",
    "- <b>Corrente da autonomia ampla</b>: a negociação pode tudo o que não estiver no art. 611-B, sem necessidade de contrapartida.",
    "Para a prova: <b>611-A pode</b> (lista exemplificativa); <b>611-B não pode</b> (lista taxativa); contrapartida <b>não</b> é obrigatória; "
    "direitos <b>absolutamente indisponíveis</b> são o limite."])
callout("caso", [
    "<i>Caso fictício.</i> Uma convenção coletiva de vigilantes fixa: intervalo de 40 minutos; adicional de hora extra de 30%; troca "
    "do feriado de 1º de maio por outro dia; e banco de horas anual.",
    "São <b>válidos</b>: o intervalo (acima de 30 minutos), a troca do feriado e o banco anual (art. 611-A). É <b>inválido</b> o adicional "
    "de 30%: o mínimo de 50% está no art. 611-B, X."])

# ---------------------------------------------------------------------
callout("pal", ["O art. 611-B lista o que a norma coletiva <b>não pode reduzir nem suprimir</b>: salário mínimo, 13º, FGTS, férias com 1/3, licença-maternidade, normas de saúde e segurança, entre outros. Atenção: regras de <b>duração do trabalho e intervalos não</b> são consideradas normas de saúde (parágrafo único). Exemplo: cláusula que acaba com o 13º é nula."])
H1("Greve", "c8-greve", kicker="Capítulo VIII · Lei 7.783/1989")
H2("Como a greve é legítima", "c8-greve-a", "media")
P("A greve é a <b>suspensão coletiva, temporária e pacífica</b> da prestação de serviços, total ou parcial (art. 2º). É um direito "
  "dos trabalhadores, que decidem quando exercê-lo e quais interesses defender (art. 9º da CF).")
B("Antes, deve haver tentativa de <b>negociação</b> e decisão em <b>assembleia</b>.")
B("<b>Aviso prévio</b> ao empregador: <b>48 horas</b>; nas <b>atividades essenciais</b> (hospitais, transporte coletivo, energia, "
  "água, telecomunicações), <b>72 horas</b>, com aviso também aos usuários (arts. 3º e 13).")
B("Durante a greve, o contrato fica <b>suspenso</b>: em regra, os dias parados não são pagos, salvo acordo (art. 7º).")
B("É proibido <b>dispensar</b> os grevistas e <b>contratar substitutos</b> durante a greve, salvo para manter equipamentos essenciais "
  "ou em caso de abuso (arts. 7º, parágrafo único, 9º e 14).")
B("Nas atividades essenciais, deve-se garantir o atendimento das <b>necessidades inadiáveis</b> da comunidade (art. 11).")
B("É <b>abuso</b> manter a greve depois de acordo, convenção ou decisão da Justiça do Trabalho (art. 14).")
B("O <b><i>lockout</i></b>, a paralisação feita pelo <b>empregador</b> para frustrar a negociação, é <b>proibido</b> e os salários do período são devidos (art. 17).")
callout("mem", ["Greve: <b>48 h</b> de aviso; essencial: <b>72 h</b>. Suspende o contrato. Não pode dispensar nem substituir. <i>Lockout</i>: proibido."])

callout("pal", ["<b>Greve</b> é a paralisação coletiva e pacífica do trabalho. Exige <b>negociação frustrada</b>, decisão em <b>assembleia</b> e aviso prévio de <b>48 horas</b> (<b>72 horas</b> nos serviços essenciais, que precisam manter o atendimento mínimo). Exemplo: os motoristas de ônibus avisam a greve com 72 horas e mantêm parte da frota rodando."])
flashcards("fc8", [
    ("Quem não é filiado ao sindicato paga a contribuição assistencial?",
     "<b>Sim</b>, se prevista em norma coletiva, assegurado o <b>direito de oposição</b> (Tema 935 do STF)."),
    ("A contribuição sindical ainda é obrigatória?",
     "<b>Não.</b> Depende de autorização <b>prévia e expressa</b> do empregado (arts. 578 e 579; ADI 5.794)."),
    ("Entre convenção e acordo coletivo, qual prevalece?",
     "O <b>acordo coletivo</b>, sempre (art. 620)."),
    ("Qual a vigência máxima da norma coletiva? Há ultratividade?",
     "<b>2 anos</b>, sem ultratividade (art. 614, § 3º; ADPF 323)."),
    ("Norma coletiva pode reduzir o intervalo intrajornada?",
     "<b>Sim</b>, até <b>30 minutos</b> para jornadas acima de 6 horas (art. 611-A, III)."),
    ("Norma coletiva pode fixar adicional de hora extra de 30%?",
     "<b>Não.</b> O mínimo de 50% está no art. 611-B (direito que não pode ser reduzido)."),
    ("A cláusula que reduz direito precisa de contrapartida expressa?",
     "<b>Não</b> (art. 611-A, § 2º; Tema 1.046), respeitados os direitos absolutamente indisponíveis."),
    ("Qual o aviso prévio da greve em atividade essencial?",
     "<b>72 horas</b>, com aviso aos usuários. Nas demais, 48 horas."),
])
