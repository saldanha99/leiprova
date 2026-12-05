# -*- coding: utf-8 -*-
# CAPÍTULO VI — PROCEDIMENTOS ESPECIAIS
opener("VI", "Capítulo VI", "Procedimentos<br/>e ações especiais",
       ["Além da reclamação trabalhista comum, a Justiça do Trabalho tem caminhos próprios para situações específicas: homologar um "
        "acordo feito fora do processo, atacar um ato ilegal do juiz, cobrar uma norma coletiva ou dispensar um empregado estável.",
        "O acordo extrajudicial é o mais cobrado. O mandado de segurança e a ação de cumprimento vêm logo depois."],
       [("Acordo extrajudicial", "c6-acordo"), ("Acordo judicial e Comissão de Conciliação Prévia", "c6-jud"),
        ("Mandado de segurança", "c6-ms"), ("Ação de cumprimento", "c6-cump"),
        ("Inquérito para apuração de falta grave", "c6-inq"), ("Ação rescisória e dissídio coletivo", "c6-ar"),
        ("Flashcards do capítulo", "fc6")],
       "contract", "Cap. VI · Procedimentos especiais", "cap6")

# ---------------------------------------------------------------------
H1("Acordo extrajudicial", "c6-acordo", kicker="Capítulo VI · Arts. 855-B a 855-E da CLT")
H2("O processo de jurisdição voluntária", "c6-acordo-a", "altissima")
P("A Reforma de 2017 criou um processo para o juiz <b>homologar um acordo</b> feito pelas partes <b>fora da Justiça</b>. Não há "
  "conflito a julgar: empregado e empregador já se entenderam e querem a segurança de uma sentença homologatória. É um processo de "
  "<b>jurisdição voluntária</b>.")
ill("Do pedido à sentença", 120, flow_fn([
    ("Petição conjunta", "assinada pelas duas partes, cada uma com o seu advogado", False),
    ("15 dias", "o juiz analisa o acordo; se quiser, marca audiência", False),
    ("Sentença", "homologa ou nega; se negar, cabe recurso ordinário", True)]))
N(["O processo começa por <b>petição conjunta</b>, e é <b>obrigatória</b> a representação por <b>advogado</b> (art. 855-B, caput).",
   "As partes <b>não podem ter advogado comum</b>: cada uma tem o seu (§ 1º). O trabalhador pode ser assistido pelo advogado do "
   "<b>sindicato</b> da sua categoria (§ 2º).",
   "No prazo de <b>15 dias</b> da distribuição, o juiz analisa o acordo, designa audiência se entender necessário e profere a "
   "<b>sentença</b> (art. 855-D).",
   "O pedido <b>suspende a prescrição</b> quanto aos direitos nele especificados. Se o juiz negar a homologação, o prazo volta a "
   "correr no dia útil seguinte ao trânsito em julgado da decisão (art. 855-E)."])
B("O acordo extrajudicial <b>não afasta</b> o prazo de <b>10 dias</b> para pagar as verbas rescisórias nem a <b>multa</b> do art. 477, "
  "§ 8º (art. 855-C).")
callout("ana", [
    "Pense num <b>contrato de compra de imóvel</b> levado ao cartório.",
    "- <b>\"Comprador e vendedor\"</b> já combinaram tudo (o acordo entre empregado e empregador).",
    "- <b>\"O tabelião\"</b> (o juiz) confere se está tudo certo e dá fé pública ao negócio. Ele <b>não é obrigado</b> a registrar um "
    "contrato que pareça fraudulento ou abusivo."])
callout("pal", ["<b>Acordo extrajudicial</b> é empregado e empresa fazerem um acordo <b>fora do processo</b> e pedirem ao juiz que o <b>homologue</b> (aprove). A petição é conjunta e cada parte tem <b>advogado diferente</b>. O juiz analisa em <b>15 dias</b>. Exemplo: Ana e a loja acertam R$ 8.000 e pedem a homologação, cada uma com seu advogado."])
H2("O juiz é obrigado a homologar?", "c6-acordo-b", "alta")
callout("stf", [
    "<b>Súmula 418: a homologação é uma faculdade.</b> Empresas e empregados impetravam mandado de segurança quando o juiz se "
    "recusava a homologar um acordo, dizendo que tinham direito líquido e certo à homologação.",
    "O TST firmou que a homologação de acordo <b>constitui faculdade do juiz</b>, e não há direito líquido e certo a ela: <b>não cabe "
    "mandado de segurança</b>. No acordo extrajudicial, contra a sentença que <b>nega</b> a homologação cabe <b>recurso ordinário</b>, "
    "porque é decisão terminativa."], title="O TST JÁ DECIDIU")
callout("fgv", ["Pegadinhas do acordo extrajudicial: (1) \"as partes podem ser representadas pelo mesmo advogado\": <b>errado</b>; "
                "(2) \"o empregado pode apresentar o pedido sem advogado, pelo jus postulandi\": <b>errado</b>; (3) \"o acordo afasta a "
                "multa por atraso nas verbas rescisórias\": <b>errado</b>; (4) \"o juiz tem 30 dias para decidir\": <b>errado</b>, são <b>15</b>."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Homologar</b> é o juiz aprovar o acordo, que passa a valer como sentença. Ele <b>não é obrigado</b> a homologar (Súmula 418): pode recusar se achar o acordo prejudicial ao empregado. Exemplo: o acordo dá quitação geral por R$ 500 a quem tem 10 anos de casa; o juiz recusa."])
H1("Acordo judicial e Comissão de Conciliação Prévia", "c6-jud", kicker="Capítulo VI · Arts. 831 e 625-A a 625-H da CLT")
H2("O termo de conciliação judicial", "c6-jud-a", "alta")
B("O termo de conciliação homologado em juízo vale como <b>decisão irrecorrível</b> para as partes (art. 831, parágrafo único).")
B("A única exceção é a <b>Previdência Social</b> (a União), que pode recorrer quanto às <b>contribuições</b> devidas (art. 831, "
  "parágrafo único, e art. 832, § 4º).")
B("Para as partes, o termo só pode ser desconstituído por <b>ação rescisória</b> (Súmula 259).")
B("No acordo, se não houver discriminação das parcelas, as contribuições previdenciárias incidem sobre o <b>valor total</b> "
  "(art. 43 da Lei 8.212/1991). Por isso, as partes devem indicar a natureza de cada parcela (art. 832, § 3º).")
callout("pal", ["O acordo feito na audiência vale como <b>decisão irrecorrível</b> para as partes; só pode ser desfeito por <b>ação rescisória</b> (Súmula 259). A Previdência pode recorrer quanto às contribuições. Exemplo: arrependida do acordo, Ana não pode recorrer ao TRT."])
H2("Comissão de Conciliação Prévia", "c6-jud-b", "baixa")
callout("low", ["As empresas e os sindicatos podem criar Comissões de Conciliação Prévia para tentar o acordo antes da ação (art. 625-A). "
                "Passar pela comissão é <b>facultativo</b>: o STF decidiu que o empregado pode ir direto à Justiça (ADIs 2.139 e 2.160). "
                "O termo de conciliação firmado na comissão é <b>título executivo extrajudicial</b> (art. 625-E, parágrafo único) e "
                "tem eficácia liberatória, salvo quanto às parcelas expressamente ressalvadas (art. 625-E)."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Comissão de Conciliação Prévia</b> é um grupo, na empresa ou no sindicato, que tenta o acordo antes do processo. Passar por ela <b>não é obrigatório</b> (STF). Exemplo: Ana pode processar a loja diretamente, sem passar pela comissão."])
H1("Mandado de segurança", "c6-ms", kicker="Capítulo VI · Art. 114, IV, da CF e Lei 12.016/2009")
H2("Quando cabe e quem julga", "c6-ms-a", "alta")
P("O mandado de segurança protege <b>direito líquido e certo</b>, provado por documentos, contra ato ilegal ou abusivo de "
  "autoridade. Na Justiça do Trabalho, ele aparece sobretudo contra atos do <b>juiz</b>, já que as interlocutórias não têm recurso imediato.")
table([["Ato atacado", "Quem julga"],
       ["Ato de <b>juiz de Vara do Trabalho</b>", "<b>TRT</b>, em competência originária"],
       ["Ato de juiz do TRT ou do próprio TRT", "O próprio <b>TRT</b> (órgão indicado no regimento)"],
       ["Ato de <b>auditor fiscal do trabalho</b> (multa, interdição)", "<b>Vara do Trabalho</b> (art. 114, IV e VII)"]],
      [0.55, 0.45])
B("O prazo para impetrar é <b>decadencial</b> de <b>120 dias</b>, contados da ciência do ato (art. 23 da Lei 12.016/2009).")
B("Da decisão do TRT em mandado de segurança de sua competência originária cabe <b>recurso ordinário</b> ao TST (art. 895, II; Súmula 201).")
B("O <b>jus postulandi não alcança</b> o mandado de segurança: é preciso advogado (Súmula 425).")
B("Não há honorários de sucumbência no mandado de segurança (art. 25 da Lei 12.016/2009).")
callout("pal", ["<b>Mandado de segurança</b> é a ação contra o ato de uma autoridade que viola <b>direito líquido e certo</b> (provado por documento). Contra ato do juiz do Trabalho, vai ao <b>TRT</b>. Exemplo: o juiz bloqueia a conta de quem não é parte do processo; ela impetra MS no TRT."])
H2("Quando não cabe", "c6-ms-b", "alta")
table([["Situação", "Cabe MS?", "Base"],
       ["Tutela provisória concedida ou negada <b>antes da sentença</b>", "<b>Sim</b>, por não haver recurso próprio", "Súmula 414, II"],
       ["Tutela provisória concedida <b>na sentença</b>", "<b>Não</b>: cabe recurso ordinário, com pedido de efeito suspensivo", "Súmula 414, I"],
       ["Decisão contra a qual <b>cabe recurso</b>", "<b>Não</b>", "OJ 92 da SDI-2; Súmula 267 do STF"],
       ["Decisão <b>transitada em julgado</b>", "<b>Não</b>: cabe ação rescisória", "Súmula 33"],
       ["Recusa do juiz em <b>homologar acordo</b>", "<b>Não</b>: a homologação é faculdade do juiz", "Súmula 418"],
       ["Penhora em <b>dinheiro</b>", "<b>Não</b>: não fere direito líquido e certo", "Súmula 417"]],
      [0.42, 0.38, 0.2])
callout("fgv", ["O raciocínio que resolve a maioria das questões: <b>há recurso próprio?</b> Se há, não cabe mandado de segurança. "
                "Como as interlocutórias trabalhistas não têm recurso imediato, o MS acaba sendo o caminho contra a interlocutória "
                "<b>ilegal</b> que causa dano imediato, como a tutela antecipada concedida antes da sentença."])

# ---------------------------------------------------------------------
callout("pal", ["O MS <b>não cabe</b> quando há <b>recurso próprio</b> contra a decisão. Exemplo da Súmula 414: a tutela concedida <b>antes</b> da sentença é atacada por MS; a concedida <b>na sentença</b>, por recurso ordinário."])
H1("Ação de cumprimento", "c6-cump", kicker="Capítulo VI · Art. 872, parágrafo único, da CLT")
H2("Cobrar a norma coletiva", "c6-cump-a", "alta")
P("Quando o empregador não paga o que foi fixado numa <b>sentença normativa</b> (decisão do tribunal em dissídio coletivo), os "
  "empregados ou o seu <b>sindicato</b> propõem a <b>ação de cumprimento</b> na <b>Vara do Trabalho</b>.")
B("O sindicato age como <b>substituto processual</b>, <b>independentemente de outorga de poderes</b> dos associados (art. 872, parágrafo único).")
B("Na ação de cumprimento é <b>vedado discutir</b> de novo a matéria de fato e de direito já decidida na sentença normativa.")
B("É <b>dispensável o trânsito em julgado</b> da sentença normativa para propor a ação (Súmula 246).")
B("A legitimidade do sindicato se estende ao cumprimento de <b>convenção</b> e <b>acordo coletivo</b> (Súmula 286), e a Justiça do "
  "Trabalho é competente também para a ação entre sindicato e empresa sobre o cumprimento dessas normas (Lei 8.984/1995).")
B("A <b>prescrição</b> da ação de cumprimento de decisão normativa só começa a correr do <b>trânsito em julgado</b> da sentença normativa (Súmula 350).")
callout("caso", [
    "<i>Caso fictício.</i> O TRT julga um dissídio coletivo e fixa reajuste de 6% para os metalúrgicos. A empresa Gama recorre ao TST "
    "e, enquanto isso, não paga o reajuste. O sindicato quer cobrá-lo já.",
    "O sindicato pode propor a <b>ação de cumprimento</b> imediatamente, sem esperar o trânsito em julgado (Súmula 246), e sem "
    "procuração dos trabalhadores. Se o TST depois reformar a sentença normativa e excluir o reajuste, a execução da ação de "
    "cumprimento perde a base: a empresa se defende por exceção de pré-executividade ou mandado de segurança, e não por ação "
    "rescisória (Súmula 397)."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Ação de cumprimento</b> é a ação para cobrar o que uma <b>sentença normativa</b> ou norma coletiva garantiu e a empresa não pagou. O <b>sindicato</b> pode propor em nome dos trabalhadores, sem autorização de cada um, e não precisa esperar o trânsito em julgado da sentença normativa (Súmula 246). Exemplo: o reajuste de 5% da convenção não foi pago e o sindicato processa a empresa."])
H1("Inquérito para apuração de falta grave", "c6-inq", kicker="Capítulo VI · Arts. 853 a 855 da CLT")
H2("Para dispensar o estável que exige inquérito", "c6-inq-a", "alta")
P("Alguns empregados estáveis só podem ser dispensados por justa causa depois de um processo judicial que comprove a <b>falta "
  "grave</b>: é o inquérito, ajuizado pelo <b>empregador</b>.")
B("É obrigatório para o <b>dirigente sindical</b> (Súmula 379; Súmula 197 do STF) e para o antigo estável decenal (art. 494). Não é "
  "exigido para a gestante, o cipeiro ou o acidentado.")
B("O empregador pode <b>suspender</b> o empregado e, nesse caso, tem <b>30 dias</b> para ajuizar o inquérito. O prazo é "
  "<b>decadencial</b> (art. 853; Súmula 403 do STF).")
B("Cada parte pode levar até <b>6 testemunhas</b> (art. 821).")
B("Se a falta grave não for reconhecida, o empregador deve <b>readmitir</b> o empregado e pagar os <b>salários</b> do período de "
  "suspensão (art. 495).")
callout("mem", ["Inquérito: <b>30 dias</b> (decadência) e <b>6 testemunhas</b>. Obrigatório para <b>dirigente sindical</b>."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Inquérito para apuração de falta grave</b> é a ação que a empresa precisa propor para dispensar quem tem estabilidade especial (como o dirigente sindical). A empresa pode suspender o empregado e tem <b>30 dias</b> para entrar com a ação, sob pena de <b>decadência</b>. Exemplo: o dirigente sindical agrediu um colega; a empresa o suspende e ajuíza o inquérito em 30 dias."])
H1("Ação rescisória e dissídio coletivo", "c6-ar", kicker="Capítulo VI · Art. 836 da CLT e art. 114, § 2º, da CF")
H2("Ação rescisória", "c6-ar-a", "media")
B("Serve para desconstituir decisão de mérito <b>transitada em julgado</b>, nas hipóteses do art. 966 do CPC, em até <b>2 anos</b> do "
  "trânsito (art. 975 do CPC). É julgada pelo <b>TRT</b> ou pelo <b>TST</b>, nunca pela Vara.")
B("Exige <b>depósito prévio de 20%</b> do valor da causa, salvo prova de miserabilidade jurídica do autor (art. 836).")
B("É o único meio de desconstituir o <b>termo de conciliação</b> homologado (Súmula 259). Exige advogado (Súmula 425).")
H2("Dissídio coletivo", "c6-ar-b", "baixa")
callout("low", ["O dissídio coletivo <b>de natureza econômica</b> exige <b>comum acordo</b> entre as partes para ser ajuizado (art. 114, "
                "§ 2º, da CF), exigência que o STF considerou constitucional. Em caso de <b>greve em atividade essencial</b> com "
                "possibilidade de lesão ao interesse público, o <b>Ministério Público do Trabalho</b> pode ajuizá-lo (§ 3º). É julgado "
                "originariamente pelo <b>TRT</b> ou, se exceder a área de um TRT, pelo <b>TST</b>."])

callout("pal", ["<b>Ação rescisória</b> desfaz uma decisão já <b>transitada em julgado</b>, em hipóteses graves (juiz corrupto, prova falsa). Exige <b>depósito prévio de 20%</b> do valor da causa, salvo miserabilidade. <b>Dissídio coletivo</b> é o processo em que o tribunal cria normas para uma categoria; o de natureza econômica exige <b>comum acordo</b> entre as partes. Exemplo: a sentença se baseou num documento falsificado; cabe rescisória."])
flashcards("fc6", [
    ("O acordo extrajudicial pode ter um advogado comum às partes?",
     "<b>Não.</b> Cada parte tem o seu advogado (art. 855-B, § 1º)."),
    ("Em quanto tempo o juiz analisa o acordo extrajudicial?",
     "<b>15 dias</b> da distribuição (art. 855-D)."),
    ("O que acontece com a prescrição no pedido de acordo extrajudicial?",
     "Fica <b>suspensa</b> quanto aos direitos especificados; volta a correr após o trânsito da decisão que negar a homologação (art. 855-E)."),
    ("O juiz que se recusa a homologar acordo viola direito líquido e certo?",
     "<b>Não.</b> A homologação é <b>faculdade</b> do juiz; não cabe MS (Súmula 418)."),
    ("Quem julga o MS contra ato do juiz da Vara? E contra auditor fiscal?",
     "Contra juiz: o <b>TRT</b>. Contra auditor fiscal: a <b>Vara do Trabalho</b>."),
    ("A ação de cumprimento exige o trânsito em julgado da sentença normativa?",
     "<b>Não</b> (Súmula 246). O sindicato age sem outorga dos associados."),
    ("Qual o prazo do inquérito para apuração de falta grave?",
     "<b>30 dias</b> da suspensão do empregado, prazo <b>decadencial</b> (art. 853; Súmula 403 do STF)."),
    ("Qual o depósito prévio da ação rescisória trabalhista?",
     "<b>20%</b> do valor da causa, salvo miserabilidade (art. 836)."),
])
