# -*- coding: utf-8 -*-
# CAPÍTULO V — PROTEÇÃO E ESTABILIDADE
opener("V", "Capítulo V", "Proteção<br/>e estabilidade",
       ["Em regra, o empregador pode dispensar o empregado quando quiser, pagando as verbas. Em algumas situações, a lei proíbe: "
        "a gestante, o acidentado, o dirigente sindical, o cipeiro. São as garantias provisórias de emprego.",
        "Ao lado delas, a proteção do menor, da mulher e contra a dispensa discriminatória."],
       [("Estabilidade e garantia provisória", "c5-conc"), ("Gestante", "c5-gest"), ("Acidentado", "c5-acid"),
        ("Dirigente sindical e cipeiro", "c5-sind"), ("Outras garantias", "c5-outras"),
        ("Proteção do menor e da mulher", "c5-menor"), ("Dispensa discriminatória", "c5-disc"),
        ("Flashcards do capítulo", "fc5")],
       "shield", "Cap. V · Proteção e estabilidade", "cap5")

# ---------------------------------------------------------------------
H1("Estabilidade e garantia provisória", "c5-conc", kicker="Capítulo V · Conceitos")
H2("O que a garantia protege", "c5-conc-a", "media")
P("A antiga <b>estabilidade decenal</b> (de quem completava 10 anos na empresa) acabou com a Constituição de 1988, que trocou "
  "esse sistema pelo FGTS. Hoje existem as <b>garantias provisórias de emprego</b>: durante um certo período, o empregado "
  "<b>não pode ser dispensado sem justa causa</b>.")
callout("ana", [
    "Pense num <b>escudo com prazo de validade</b>.",
    "- <b>\"O escudo\"</b> impede \"o empregador\" de dispensar sem justa causa enquanto durar.",
    "- <b>\"A justa causa\"</b> atravessa o escudo: o empregado garantido pode ser dispensado se cometer falta grave.",
    "- <b>\"O prazo de validade\"</b> é o período da garantia: acabou, o empregador volta a poder dispensar livremente."])
B("Dispensado durante a garantia, o empregado tem direito à <b>reintegração</b>, com os salários do período.")
B("Se a reintegração for <b>desaconselhável</b> pela incompatibilidade entre as partes, o juiz converte em <b>indenização</b> (art. 496).")
B("Se o período da garantia <b>já acabou</b> quando a sentença sai, cabem só os <b>salários do período</b>, sem reintegração (Súmula 396, I).")
B("O <b>pedido de demissão</b> do empregado estável só vale com a <b>assistência do sindicato</b> ou da autoridade competente (art. 500). "
  "O TST aplica a regra à gestante.")
callout("mem", ["Dispensou o garantido? <b>Reintegra</b>. Não dá para conviver? <b>Indeniza</b>. A garantia já acabou? <b>Só os salários do período</b>."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Garantia provisória</b> é a proibição de dispensar sem justa causa por um tempo. Se a empresa dispensar mesmo assim, o empregado pede <b>reintegração</b> (voltar ao emprego, com os salários do período); se o tempo de garantia já passou, recebe <b>indenização</b> no lugar. Exemplo: a gestante dispensada que só processa depois do fim da garantia recebe os salários do período, sem voltar."])
H1("Gestante", "c5-gest", kicker="Capítulo V · A garantia mais cobrada")
H2("Da confirmação da gravidez a 5 meses após o parto", "c5-gest-a", "altissima")
P("A empregada gestante não pode ser dispensada sem justa causa desde a <b>confirmação da gravidez</b> até <b>5 meses após o parto</b> "
  "(art. 10, II, b, do ADCT). A garantia protege, antes de tudo, a <b>criança</b>: por isso ela é tão ampla.")
callout("key", ["O que importa é que a gravidez <b>exista</b> na data da dispensa. Não importa se o empregador sabia, nem se a própria "
                "empregada sabia (Súmula 244, I; Tema 497 do STF)."])
B("<b>Desconhecimento</b> do empregador não afasta a garantia (Súmula 244, I).")
B("Gravidez confirmada <b>durante o aviso prévio</b>, trabalhado ou indenizado: há garantia (art. 391-A).")
B("A garantia vale também no <b>contrato por prazo determinado</b>, inclusive o de <b>experiência</b> (Súmula 244, III).")
B("A garantia se estende ao <b>adotante</b> com guarda provisória para adoção (art. 391-A, parágrafo único).")
B("A reintegração só é devida <b>durante</b> o período; depois dele, cabe a indenização dos salários e demais direitos (Súmula 244, II).")
B("Ajuizar a ação <b>depois</b> de terminada a garantia, dentro do prazo prescricional, <b>não é abuso</b> do direito de ação: a "
  "indenização continua devida (OJ 399 da SDI-1).")
callout("stf", [
    "<b>RE 629.053, Tema 497 (2018): basta a gravidez ser anterior à dispensa.</b> Uma empregada foi dispensada sem justa causa quando já estava "
    "grávida, mas a empresa não sabia da gravidez. A discussão era se a garantia dependia de o empregador ter conhecimento dela.",
    "O STF decidiu que a garantia exige <b>apenas</b> que a gravidez seja <b>anterior</b> à dispensa sem justa causa. Não é necessária "
    "comunicação ao empregador nem conhecimento prévio da própria gestante. A proteção é objetiva."])
callout("caso", [
    "<i>Caso fictício.</i> Luíza é dispensada sem justa causa em 10/03, com aviso prévio indenizado. Em 25/03 descobre que está "
    "grávida de 6 semanas. A empresa diz que já tinha encerrado o contrato e que não sabia da gravidez.",
    "Luíza <b>tem garantia</b>: a gravidez existia antes da dispensa (Tema 497), e, de todo modo, foi confirmada no curso do aviso "
    "prévio indenizado (art. 391-A). Ela pode pedir a reintegração; se a sentença vier depois de 5 meses do parto, recebe a indenização."])
callout("cor", [
    "<b>Gestante em contrato temporário (Lei 6.019) tem garantia?</b>",
    "- <b>TST (IAC, 2019)</b>: <b>não</b>. A garantia da Súmula 244, III, não se aplica ao <b>trabalho temporário</b> da Lei 6.019, que tem "
    "regime próprio. É a posição que a FGV tem seguido para o setor privado.",
    "- <b>STF (Tema 542, 2023)</b>: a gestante contratada por <b>prazo determinado</b> ou em <b>cargo em comissão</b> na Administração "
    "Pública tem direito à licença-maternidade e à estabilidade. Parte da doutrina usa esse precedente para defender a garantia "
    "também ao temporário privado.",
    "Na prova: gestante em <b>experiência</b> ou prazo determinado da CLT = <b>tem</b>. Temporária da Lei 6.019, pela linha do TST = <b>não tem</b>."])

# ---------------------------------------------------------------------
callout("pal", ["A gestante tem garantia <b>da confirmação da gravidez até 5 meses após o parto</b>. Não importa se o patrão sabia: basta a gravidez existir na data da dispensa (STF, Tema 497). Exemplo: Júlia é dispensada e descobre, 1 mês depois, que já estava grávida de 3 semanas na data da dispensa; tem direito à reintegração."])
H1("Acidentado", "c5-acid", kicker="Capítulo V · Art. 118 da Lei 8.213/1991")
H2("12 meses depois da alta", "c5-acid-a", "alta")
P("O empregado que sofreu <b>acidente do trabalho</b> tem garantia de emprego por <b>12 meses</b> após a <b>cessação do "
  "auxílio-doença acidentário</b>, recebendo ou não auxílio-acidente depois (Lei 8.213, art. 118).")
B("Pressupostos: afastamento <b>superior a 15 dias</b> e recebimento do <b>auxílio-doença acidentário</b> (Súmula 378, II).")
B("Exceção: se a <b>doença profissional</b> for constatada só <b>depois</b> da dispensa, mas tiver relação com o trabalho, há garantia "
  "mesmo sem o afastamento e o benefício (Súmula 378, II, parte final).")
B("Vale também no contrato por <b>prazo determinado</b> (Súmula 378, III).")
callout("caso", [
    "<i>Caso fictício.</i> Pedro corta a mão na máquina e fica afastado 10 dias, pagos pela empresa. Volta e é dispensado um mês depois.",
    "<b>Não há garantia</b>: o afastamento não passou de 15 dias e ele não recebeu auxílio-doença acidentário. Se tivesse ficado 40 dias "
    "afastado pelo INSS, teria 12 meses de garantia contados da alta."])

# ---------------------------------------------------------------------
callout("pal", ["O empregado que sofre acidente do trabalho tem <b>12 meses</b> de garantia, contados do <b>fim do auxílio por incapacidade acidentário</b>. Requisitos: afastamento de mais de <b>15 dias</b> e recebimento do benefício, salvo doença ocupacional descoberta depois da dispensa (Súmula 378 do TST). Exemplo: o operador que voltou ao trabalho em março de 2026, após 2 meses afastado, não pode ser dispensado sem justa causa até março de 2027."])
H1("Dirigente sindical e cipeiro", "c5-sind", kicker="Capítulo V · Garantias de representação")
H2("Dirigente sindical", "c5-sind-a", "alta")
P("O empregado eleito para <b>cargo de direção ou representação sindical</b>, titular ou suplente, tem garantia desde o "
  "<b>registro da candidatura</b> até <b>1 ano após o fim do mandato</b>, salvo falta grave (art. 8º, VIII, da CF; art. 543, § 3º).")
B("A garantia é limitada a <b>7 titulares e 7 suplentes</b> (Súmula 369, II; art. 522).")
B("O sindicato deve comunicar o registro ao empregador em 24 horas; a comunicação fora do prazo não tira a garantia se o empregador "
  "teve ciência durante o contrato (Súmula 369, I).")
B("Registro da candidatura <b>durante o aviso prévio</b>, ainda que indenizado: <b>não</b> há garantia (Súmula 369, V).")
B("<b>Extinção da atividade</b> da empresa na base territorial do sindicato: acaba a garantia (Súmula 369, IV).")
B("<b>Falta grave</b> do dirigente só se apura por <b>inquérito judicial</b> (arts. 494 e 853; Súmula 379). Sem ele, a dispensa é nula.")
B("Não têm garantia: o membro do <b>conselho fiscal</b> do sindicato (OJ 365) e o <b>delegado sindical</b> (OJ 369).")
callout("fgv", ["Contraste preferido da FGV: a gestante <b>tem</b> garantia se a gravidez for confirmada no aviso prévio (art. 391-A); "
                "o dirigente sindical <b>não tem</b> se registrar a candidatura no aviso prévio (Súmula 369, V)."])
callout("pal", ["O <b>dirigente sindical</b> tem garantia <b>desde o registro da candidatura</b> até <b>1 ano após o fim do mandato</b>. Para dispensá-lo por falta grave, a empresa precisa de um <b>inquérito judicial</b>, em que o juiz confirma a falta (Súmula 379 do TST). Exemplo: o presidente do sindicato não pode ser dispensado com uma simples carta de justa causa."])
H2("Cipeiro", "c5-sind-b", "alta")
B("O empregado <b>eleito</b> para cargo de direção da <b>CIPA</b>, como representante dos <b>empregados</b>, tem garantia desde o registro "
  "da candidatura até 1 ano após o fim do mandato (art. 10, II, a, do ADCT).")
B("O <b>suplente</b> também tem (Súmula 339, I). Os representantes indicados pelo <b>empregador</b> não têm.")
B("A garantia não é absoluta: o cipeiro pode ser dispensado por motivo <b>disciplinar, técnico, econômico ou financeiro</b> (art. 165).")
B("<b>Extinto o estabelecimento</b>, não há reintegração nem indenização: a garantia protege a atividade da CIPA, não a pessoa "
  "(Súmula 339, II; Tema 281 do TST, vinculante).")

# ---------------------------------------------------------------------
callout("pal", ["<b>Cipeiro</b> é o membro da CIPA (comissão de prevenção de acidentes) <b>eleito pelos empregados</b>, titular ou suplente. Tem garantia da <b>candidatura até 1 ano após o mandato</b>, mas pode ser dispensado por motivo <b>disciplinar, técnico, econômico ou financeiro</b>. Exemplo: o cipeiro indicado pela empresa não tem garantia; o eleito tem."])
H1("Outras garantias", "c5-outras", kicker="Capítulo V · Quadro-resumo")
table([["Quem", "Período", "Base"],
       ["Gestante", "Confirmação da gravidez até 5 meses após o parto", "ADCT, art. 10, II, b"],
       ["Acidentado", "12 meses após a cessação do auxílio-doença acidentário", "Lei 8.213, art. 118"],
       ["Dirigente sindical (7 + 7)", "Registro da candidatura até 1 ano após o mandato", "CF, art. 8º, VIII"],
       ["Cipeiro eleito (titular e suplente)", "Registro da candidatura até 1 ano após o mandato", "ADCT, art. 10, II, a"],
       ["Membro da Comissão de Conciliação Prévia (representante dos empregados)", "Até 1 ano após o mandato", "Art. 625-B, § 1º"],
       ["Membro da comissão de representantes dos empregados (empresas com mais de 200)", "Registro da candidatura até 1 ano após o mandato", "Art. 510-D, § 3º"],
       ["Diretor de cooperativa criada pelos empregados", "Igual ao dirigente sindical", "Lei 5.764/1971, art. 55"],
       ["Pré-aposentadoria", "Só se prevista em <b>norma coletiva</b>", "Não há na lei"]],
      [0.4, 0.38, 0.22])
ill("Garantias: quem tem e em que situação", 196, grid_fn(
    ["Contrato a prazo", "Confirmação no aviso prévio", "Extinção da empresa / estabelecimento", "Falta grave exige inquérito"],
    [("Gestante", [True, True, "indeniza", False]),
     ("Acidentado", [True, "—", "—", False]),
     ("Dirigente sindical", ["—", False, False, True]),
     ("Cipeiro", ["—", "—", False, False])]),
    caption="✔ tem a garantia ou a exigência · ✘ não tem · — sem regra específica cobrada.")

# ---------------------------------------------------------------------
H1("Proteção do menor e da mulher", "c5-menor", kicker="Capítulo V · Trabalho protegido")
H2("O menor", "c5-menor-a", "alta")
table([["Idade", "O que pode"],
       ["Menos de 14", "Nenhum trabalho"],
       ["De 14 a 16", "Só como <b>aprendiz</b>"],
       ["De 16 a 18", "Qualquer trabalho, <b>menos</b> noturno, perigoso, insalubre ou prejudicial à moralidade"]], [0.25, 0.75])
B("Base: art. 7º, XXXIII, da CF e arts. 403 a 405 da CLT.")
B("<b>Hora extra</b>: proibida, salvo para <b>compensação</b> por convenção ou acordo coletivo, ou por <b>força maior</b>, até 12 horas, "
  "com adicional (art. 413).")
B("Com mais de um emprego, as horas de todos se <b>somam</b> para o limite (art. 414).")
B("O menor pode dar quitação do <b>salário</b> mensal sozinho, mas a quitação da <b>rescisão</b> exige a assistência dos responsáveis legais (art. 439).")
B("<b>Não corre prescrição</b> contra o menor de 18 anos (art. 440). Veja o Capítulo VII.")
callout("pal", ["O <b>menor de 16 anos</b> não pode trabalhar, salvo como <b>aprendiz</b>, a partir dos 14. O <b>menor de 18</b> não pode trabalhar à noite, em atividade perigosa ou insalubre. Exemplo: o rapaz de 17 anos não pode ser frentista de posto (periculosidade) nem trabalhar no turno das 22h."])
H2("A mulher", "c5-menor-b", "media")
B("É proibido usar sexo, idade, cor, situação familiar ou <b>gravidez</b> como critério de admissão, promoção ou dispensa, exigir "
  "atestado de gravidez ou de esterilização e fazer <b>revistas íntimas</b> (art. 373-A).")
B("Limite de carga muscular: <b>20 kg</b> no trabalho contínuo e <b>25 kg</b> no ocasional (art. 390).")
B("Intervalos para amamentação e afastamento da gestante e lactante de atividade insalubre: veja os Capítulos I e III.")

# ---------------------------------------------------------------------
H1("Dispensa discriminatória", "c5-disc", kicker="Capítulo V · Lei 9.029/1995")
H2("A escolha do empregado", "c5-disc-a", "alta")
P("A Lei 9.029/1995 proíbe qualquer prática discriminatória para admitir ou manter alguém no emprego, por motivo de sexo, origem, "
  "raça, cor, estado civil, situação familiar, deficiência, idade, entre outros. Exigir <b>atestado de gravidez ou de esterilização</b> "
  "é <b>crime</b> (art. 2º).")
P("Se a dispensa for discriminatória, o <b>empregado escolhe</b> (art. 4º), além da indenização por dano moral:")
B("a <b>readmissão</b>, com <b>ressarcimento integral</b> de todo o período de afastamento, com correção e juros; <b>ou</b>")
B("o recebimento, <b>em dobro</b>, da remuneração do período de afastamento, com correção e juros.")
callout("stf", [
    "<b>Súmula 443 do TST: a dispensa do empregado com doença grave.</b> Trabalhadores com HIV ou outras doenças estigmatizantes eram "
    "dispensados logo após a empresa saber do diagnóstico, sem que ninguém conseguisse provar o motivo real.",
    "O TST consolidou que, nesses casos, a dispensa se <b>presume discriminatória</b>. O empregado não precisa provar a discriminação: "
    "é a empresa que tem de provar outro motivo. Se não provar, há direito à <b>reintegração</b>."],
    title="O TST JÁ DECIDIU")
callout("caso", [
    "<i>Caso fictício.</i> Rita conta à chefe que está em tratamento de câncer. Duas semanas depois, é dispensada sem justa causa, e a "
    "empresa não apresenta nenhum motivo técnico ou econômico.",
    "A dispensa se presume discriminatória (Súmula 443). Rita pode escolher entre a <b>readmissão</b> com ressarcimento integral ou a "
    "<b>remuneração em dobro</b> do período de afastamento (Lei 9.029, art. 4º), além do dano moral."])

callout("pal", ["<b>Dispensa discriminatória</b> é mandar embora por preconceito (sexo, raça, idade, doença). A dispensa de quem tem <b>HIV</b> ou outra <b>doença grave que cause estigma</b> é <b>presumida</b> discriminatória (Súmula 443 do TST): a empresa é que precisa provar outro motivo. O empregado escolhe entre a <b>reintegração</b> e a <b>remuneração em dobro</b> do período. Exemplo: dispensa uma semana depois de o empregado contar ao chefe que tem câncer."])
flashcards("fc5", [
    ("A gestante dispensada sem que o empregador soubesse da gravidez tem garantia?",
     "<b>Sim.</b> Basta a gravidez ser anterior à dispensa (Tema 497 do STF; Súmula 244, I)."),
    ("Gestante em contrato de experiência tem garantia?",
     "<b>Sim</b> (Súmula 244, III). Na temporária da Lei 6.019, o TST entende que <b>não</b>."),
    ("Quais os pressupostos da garantia do acidentado?",
     "Afastamento <b>superior a 15 dias</b> e recebimento do <b>auxílio-doença acidentário</b>, salvo doença profissional constatada depois da dispensa (Súmula 378, II)."),
    ("Dirigente sindical que registra a candidatura no aviso prévio tem garantia?",
     "<b>Não</b> (Súmula 369, V)."),
    ("Como se dispensa o dirigente sindical por falta grave?",
     "Por <b>inquérito judicial</b> para apuração de falta grave (art. 494; Súmula 379)."),
    ("O suplente da CIPA tem garantia?",
     "<b>Sim</b> (Súmula 339, I), se eleito pelos empregados. Extinto o estabelecimento, a garantia acaba."),
    ("Menor de 18 anos pode assinar sozinho a rescisão?",
     "<b>Não.</b> Precisa da assistência dos responsáveis (art. 439). Recibo de salário mensal, pode."),
    ("Dispensa discriminatória: o que o empregado pode pedir?",
     "<b>Readmissão</b> com ressarcimento integral <b>ou</b> remuneração <b>em dobro</b> do afastamento, à sua escolha (Lei 9.029, art. 4º), mais dano moral."),
])
