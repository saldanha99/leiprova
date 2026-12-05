# -*- coding: utf-8 -*-
# CAPÍTULO III — REMUNERAÇÃO
opener("III", "Capítulo III", "Salário<br/>e remuneração",
       ["Nem tudo o que o empregado recebe é salário. Saber o que é e o que não é salário decide quanto custa a hora extra, "
        "as férias, o 13º e o FGTS, porque todas essas verbas são calculadas sobre o salário.",
        "A FGV cobra sobretudo as parcelas que <b>não</b> são salário, a equiparação e os descontos."],
       [("Salário, remuneração e parcelas", "c3-sal"), ("Salário-utilidade", "c3-util"),
        ("Equiparação salarial", "c3-eq"), ("Substituição e desvio de função", "c3-subs"),
        ("Descontos e proteção do salário", "c3-desc"), ("Insalubridade e periculosidade", "c3-adic"),
        ("Flashcards do capítulo", "fc3")],
       "coins", "Cap. III · Remuneração", "cap3")

# ---------------------------------------------------------------------
H1("Salário, remuneração e parcelas", "c3-sal", kicker="Capítulo III · Conceitos")
H2("Salário x remuneração", "c3-sal-a", "media")
P("<b>Salário</b> é o que o empregador paga diretamente ao empregado pelo trabalho. <b>Remuneração</b> é o salário <b>mais as "
  "gorjetas</b>, que vêm de terceiros, os clientes (art. 457). A diferença importa porque algumas verbas são calculadas sobre o "
  "salário e outras sobre a remuneração.")
callout("ana", [
    "Pense no <b>garçom de um restaurante</b>.",
    "- <b>\"O que o dono do restaurante paga no fim do mês\"</b> é o <b>salário</b>.",
    "- <b>\"Os 10% que os clientes deixam na conta\"</b> são a <b>gorjeta</b>.",
    "- <b>\"Salário + gorjeta\"</b> é a <b>remuneração</b>.",
    "A gorjeta entra no cálculo das férias, do 13º e do FGTS, mas <b>não</b> no aviso prévio, no adicional noturno, nas horas extras "
    "nem no DSR (Súmula 354; Tema 234 do TST)."])
callout("pal", ["<b>Salário</b> é o que o empregador paga. <b>Remuneração</b> é o salário <b>mais as gorjetas</b>, que vêm dos clientes. A diferença importa porque a gorjeta entra no cálculo de férias, 13º e FGTS, mas não no do aviso prévio, das horas extras e do adicional noturno (Súmula 354 do TST). Exemplo: o garçom ganha R$ 2.000 de salário e R$ 1.000 de gorjetas."])
H2("O que integra e o que não integra o salário", "c3-sal-b", "alta")
P("<b>Integram</b> o salário: a importância fixa, as <b>gratificações legais</b> e as <b>comissões</b> (art. 457, § 1º). "
  "Desde a Reforma de 2017, <b>não integram</b> a remuneração nem servem de base para encargos trabalhistas e previdenciários, "
  "<b>ainda que habituais</b> (art. 457, § 2º):")
B("<b>ajuda de custo</b>;")
B("<b>auxílio-alimentação</b>, vedado o pagamento em dinheiro;")
B("<b>diárias para viagem</b>;")
B("<b>prêmios</b>: liberalidades, em bens, serviços ou dinheiro, pagas por <b>desempenho superior</b> ao esperado (art. 457, § 4º);")
B("<b>abonos</b>.")
callout("corr", ["Antes de 2017, diárias que passassem de 50% do salário e prêmios habituais integravam o salário. Isso <b>acabou</b>: "
                 "hoje, nenhuma dessas parcelas integra, mesmo paga todo mês. A FGV cobra exatamente essa virada."])
H2("13º salário", "c3-sal-c", "baixa")
P("É pago em duas parcelas: a primeira entre <b>fevereiro e novembro</b> (ou com as férias, se o empregado pedir em janeiro) e a "
  "segunda até <b>20 de dezembro</b> (Leis 4.090/1962 e 4.749/1965). Corresponde a 1/12 da remuneração de dezembro por mês "
  "trabalhado, contando como mês inteiro a fração de 15 dias ou mais. Na rescisão, é devido proporcionalmente, salvo na justa causa.")

# ---------------------------------------------------------------------
callout("pal", ["<b>Integrar</b> o salário é a parcela entrar no cálculo de férias, 13º, FGTS e INSS. Depois da Reforma de 2017, <b>ajuda de custo</b>, <b>diárias de viagem</b>, <b>prêmios</b> e <b>abonos</b> não integram, mesmo que pagos com frequência. Exemplo: o prêmio por bater a meta de vendas não aumenta o FGTS."])
H1("Salário-utilidade", "c3-util", kicker="Capítulo III · Salário in natura")
H2("Pelo trabalho ou para o trabalho?", "c3-util-a", "alta")
P("O salário pode ser pago em parte com <b>bens ou serviços</b>, e não só em dinheiro: moradia, alimentação, carro. É o "
  "<b>salário-utilidade</b> ou <i>in natura</i> (art. 458). Mas nem todo benefício é salário. O teste é uma pergunta só:")
callout("key", ["O benefício é fornecido <b>pelo</b> trabalho (como prêmio, contraprestação) ou <b>para</b> o trabalho (como ferramenta)? "
                "<b>Pelo</b> trabalho = salário. <b>Para</b> o trabalho = não é salário."])
callout("ana", [
    "Pense em <b>duas empresas</b> que dão um carro ao empregado.",
    "- <b>\"O vendedor externo que usa o carro para visitar clientes\"</b> recebe o carro <b>para</b> trabalhar: não é salário, "
    "mesmo que ele use o carro no fim de semana (Súmula 367, I).",
    "- <b>\"O diretor que ganha um carro de luxo que fica na garagem dele e só serve para o lazer da família\"</b> recebe o carro "
    "<b>pelo</b> trabalho: é salário-utilidade e entra no cálculo das férias, do 13º e do FGTS."])
P("A lei lista benefícios que <b>nunca</b> são salário (art. 458, § 2º e § 5º):")
B("vestuário, equipamentos e acessórios usados <b>no local de trabalho</b>;")
B("<b>educação</b>, em estabelecimento próprio ou de terceiros, incluindo matrícula, mensalidade e material didático;")
B("<b>transporte</b> para o trabalho e retorno, em percurso servido ou não por transporte público;")
B("<b>assistência médica</b>, hospitalar e odontológica, inclusive reembolso de despesas com medicamentos, óculos e próteses;")
B("<b>seguros</b> de vida e de acidentes pessoais;")
B("<b>previdência privada</b>;")
B("vale-cultura.")
B("<b>Bebidas alcoólicas e drogas nocivas</b> não podem ser pagas como salário (art. 458, caput); o <b>cigarro</b> não é salário-utilidade (Súmula 367, II).")
H3("Limites do salário-utilidade")
table([["", "Urbano (art. 458, § 3º)", "Rural (Lei 5.889/73, art. 9º)"],
       ["Habitação / moradia", "até <b>25%</b> do salário contratual", "até <b>20%</b> do salário mínimo"],
       ["Alimentação", "até <b>20%</b> do salário contratual", "até <b>25%</b> do salário mínimo"]], [0.3, 0.35, 0.35])
callout("mem", ["Urbano: <b>casa 25, comida 20</b>. Rural: <b>inverte</b> (moradia 20, comida 25). E pelo menos <b>30%</b> do salário mínimo "
                "tem de ser pago em dinheiro (art. 82, parágrafo único)."])

# ---------------------------------------------------------------------
H1("Equiparação salarial", "c3-eq", kicker="Capítulo III · Art. 461")
H2("Os requisitos", "c3-eq-a", "altissima")
P("Equiparação salarial é o direito de receber o <b>mesmo salário</b> de um colega (o <b>paradigma</b>) que faz o mesmo trabalho. "
  "É a aplicação, no salário, do princípio da igualdade. Mas a lei só dá esse direito quando os dois são realmente comparáveis.")
callout("ana", [
    "Pense em <b>duas confeiteiras</b> da mesma doceria.",
    "- <b>\"A confeiteira que pede o aumento\"</b> é a <b>equiparanda</b>.",
    "- <b>\"A colega que ganha mais\"</b> é a <b>paradigma</b>.",
    "Para a doceria ter de pagar igual, as duas precisam fazer os mesmos bolos, com a mesma qualidade e no mesmo ritmo, na "
    "mesma loja, e a paradigma não pode ser muito mais antiga na casa nem na função."])
table([["Requisito (art. 461)", "Detalhe"],
       ["Identidade de função", "As mesmas tarefas, não importa o nome do cargo"],
       ["Trabalho de igual valor", "Igual <b>produtividade</b> e mesma <b>perfeição técnica</b>"],
       ["Mesmo empregador", "Grupo econômico não basta para comparar empregados de empresas diferentes"],
       ["Mesmo <b>estabelecimento</b>", "Antes de 2017 era \"mesma localidade\"; hoje é o mesmo estabelecimento"],
       ["Tempo de serviço", "Diferença de no máximo <b>4 anos</b> no empregador <b>e</b> de no máximo <b>2 anos</b> na função"],
       ["Contemporaneidade", "Os dois devem ter trabalhado juntos; proibido o <b>paradigma remoto</b> (§ 5º)"]],
      [0.32, 0.68])
B("<b>Quadro de carreira</b> ou plano de cargos e salários, por norma interna ou coletiva, <b>afasta</b> a equiparação, e não precisa "
  "de homologação nem de registro em órgão público (art. 461, § 2º).")
B("O trabalhador <b>readaptado</b> por deficiência física ou mental atestada pelo INSS não serve de paradigma (art. 461, § 4º).")
B("<b>Ônus da prova</b>: o empregado prova a identidade de função; o empregador prova os fatos impeditivos, como a diferença de "
  "produtividade ou de tempo (Súmula 6, VIII).")
callout("caso", [
    "<i>Caso fictício.</i> Bruno é analista na filial de Campinas há 1 ano. Pede equiparação com Carla, analista na matriz de "
    "São Paulo, com as mesmas tarefas, há 3 anos na empresa e na função.",
    "Não há equiparação: os dois trabalham em <b>estabelecimentos diferentes</b>. Ainda que trabalhassem juntos, Carla tem mais "
    "de <b>2 anos</b> de diferença na função, o que também impediria."])

callout("pal", ["<b>Equiparação salarial</b> é o direito de ganhar o mesmo que um colega (o <b>paradigma</b>) que faz a <b>mesma função</b>, com o <b>mesmo valor</b>, para o <b>mesmo empregador</b>, no <b>mesmo estabelecimento</b>, se a diferença de tempo <b>na empresa</b> for de até <b>4 anos</b> e <b>na função</b>, de até <b>2 anos</b>. Exemplo: dois analistas da mesma filial, com funções iguais, contratados com 1 ano de diferença, devem ganhar igual."])
H2("Discriminação salarial: a Lei 14.611/2023", "c3-eq-b", "alta")
P("A Lei 14.611/2023 reforçou a igualdade salarial entre <b>mulheres e homens</b>. Comprovada a discriminação por <b>sexo, raça, "
  "etnia, origem ou idade</b>, o empregador paga as diferenças salariais e, além disso, uma <b>multa de 10 vezes o valor do novo "
  "salário</b> devido ao empregado discriminado, <b>dobrada na reincidência</b>, sem prejuízo da indenização por danos morais "
  "(art. 461, §§ 6º e 7º).")
callout("corr", ["Antes da Lei 14.611, a multa era de 50% do teto dos benefícios do INSS. Se a alternativa trouxer esse valor, está "
                 "desatualizada. Hoje: <b>10 vezes o novo salário</b>, em dobro na reincidência."])

# ---------------------------------------------------------------------
H1("Substituição e desvio de função", "c3-subs", kicker="Capítulo III · Situações próximas da equiparação")
H2("O substituto e o sucessor", "c3-subs-a", "media")
B("<b>Substituição temporária</b>, que não seja meramente eventual (como nas <b>férias</b> do titular): o substituto recebe o "
  "<b>mesmo salário</b> do substituído enquanto durar (Súmula 159, I).")
B("<b>Vaga definitiva</b> (o titular saiu de vez): quem assume <b>não</b> tem direito ao salário igual ao do antecessor (Súmula 159, II).")
B("<b>Desvio de função</b>: o empregado que faz as tarefas de um cargo mais bem pago tem direito às <b>diferenças salariais</b>, "
  "mas <b>não</b> ao novo enquadramento (OJ 125 da SDI-1).")
B("<b>Acúmulo de função</b>: sem cláusula expressa, o empregado se obriga a todo serviço compatível com a sua condição pessoal "
  "(art. 456, parágrafo único). Acréscimo salarial só por lei, norma coletiva ou contrato.")
callout("mem", ["Substituiu <b>temporariamente</b>? Ganha igual. Ocupou vaga <b>definitiva</b>? Não ganha igual. Desviado? Diferenças, sem reenquadramento."])

# ---------------------------------------------------------------------
callout("pal", ["<b>Substituição</b> é cobrir um colega temporariamente. Se ela <b>não for eventual</b> (férias, por exemplo), o substituto recebe o <b>salário do substituído</b> no período (Súmula 159 do TST). <b>Desvio de função</b> é fazer outra função de forma permanente, sem receber por ela. Exemplo: a assistente que assume a gerência nos 30 dias de férias da gerente recebe o salário de gerente nesse mês."])
H1("Descontos e proteção do salário", "c3-desc", kicker="Capítulo III · Art. 462")
H2("O que pode ser descontado", "c3-desc-a", "alta")
P("A regra é a <b>intangibilidade</b>: o salário não pode ser descontado (art. 462). As exceções são:")
B("<b>adiantamentos</b>;")
B("descontos previstos em <b>lei</b> (INSS, imposto de renda, pensão alimentícia) ou em <b>norma coletiva</b>;")
B("<b>dano causado pelo empregado</b>: se houve <b>dolo</b>, sempre; se houve só <b>culpa</b>, apenas se o desconto foi "
  "<b>combinado</b> no contrato (art. 462, § 1º);")
B("descontos <b>autorizados por escrito</b> pelo empregado para plano de saúde, seguro, previdência privada, associação ou "
  "cooperativa, em seu benefício, salvo prova de coação (Súmula 342).")
callout("caso", [
    "<i>Caso fictício.</i> Um motorista bate o caminhão da empresa por distração. O contrato não fala em desconto por dano. "
    "A empresa desconta o conserto do salário.",
    "O desconto é <b>ilegal</b>: houve culpa, não dolo, e não havia previsão contratual. Se ele tivesse batido de propósito, ou se o "
    "contrato previsse o desconto por culpa, seria válido."])
B("<b>Truck system</b>: o empregador não pode obrigar o empregado a comprar no armazém da empresa nem cobrar preços abusivos (art. 462, §§ 2º a 4º).")
B("O salário mensal deve ser pago até o <b>5º dia útil</b> do mês seguinte (art. 459, § 1º).")
B("O salário é <b>irredutível</b>, salvo por convenção ou acordo coletivo (art. 7º, VI, da CF).")

# ---------------------------------------------------------------------
callout("pal", ["O salário é protegido: o empregador só pode <b>descontar</b> adiantamentos, o que a lei manda (INSS, imposto), o que a norma coletiva prevê e o <b>dano</b> causado pelo empregado, se doloso, ou se culposo e houver acordo. Exemplo: o caixa que, por distração, deixou faltar R$ 100 só sofre desconto se o contrato previr; se furtou, o desconto é permitido."])
H1("Insalubridade e periculosidade", "c3-adic", kicker="Capítulo III · Tema que faltou no seu mapa")
H2("Os dois adicionais", "c3-adic-a", "media")
table([["", "Insalubridade (arts. 189 a 192)", "Periculosidade (art. 193)"],
       ["O que é", "Exposição a agentes nocivos à <b>saúde</b> acima dos limites (ruído, calor, agentes químicos)",
        "Risco acentuado à <b>vida</b>: inflamáveis, explosivos, energia elétrica, roubos na segurança, <b>motocicleta</b>"],
       ["Percentual", "<b>10%, 20% ou 40%</b> (grau mínimo, médio ou máximo)", "<b>30%</b>"],
       ["Base de cálculo", "<b>Salário mínimo</b>, até lei ou norma coletiva dispor de outra forma", "<b>Salário básico</b>, sem gratificações e prêmios"],
       ["Prova", "<b>Perícia</b> obrigatória (art. 195)", "<b>Perícia</b> obrigatória (art. 195)"]],
      [0.18, 0.41, 0.41])
B("Os dois adicionais <b>não se acumulam</b>: o empregado escolhe o mais vantajoso (art. 193, § 2º). O TST confirmou isso mesmo "
  "quando os fatos geradores são diferentes (IRR, Tema 17).")
B("O <b>EPI</b> que elimina a insalubridade exclui o adicional (Súmula 80); o simples fornecimento, sem fiscalizar o uso, não (Súmula 289).")
callout("stf", [
    "<b>Súmula Vinculante 4 e a base da insalubridade.</b> A SV 4 proíbe usar o salário mínimo como indexador de vantagem de "
    "servidor ou empregado, nem substituí-lo por decisão judicial. O TST então mudou a Súmula 228 para usar o salário básico. "
    "O STF suspendeu essa mudança (Rcl 6.266).",
    "Resultado prático: até que lei ou norma coletiva defina outra base, o adicional de insalubridade continua calculado sobre o "
    "<b>salário mínimo</b>, porque o Judiciário não pode criar outra base."])
callout("stf", [
    "<b>ADI 5.938 (2019): a gestante em local insalubre.</b> A Reforma de 2017 permitiu que a gestante trabalhasse em ambiente de "
    "insalubridade média ou mínima, salvo se apresentasse atestado médico pedindo o afastamento. Uma confederação de trabalhadores "
    "questionou a regra.",
    "O STF declarou <b>inconstitucional</b> a exigência do atestado. A gestante e a lactante devem ser <b>afastadas</b> de qualquer "
    "atividade insalubre, em <b>qualquer grau</b>, sem precisar provar nada, para proteger a mulher e a criança (art. 394-A)."])

callout("pal", ["<b>Insalubridade</b> é trabalhar exposto a algo que <b>adoece aos poucos</b> (ruído, produtos químicos): adicional de <b>10%, 20% ou 40%</b> do salário mínimo. <b>Periculosidade</b> é o risco de <b>morte súbita</b> (explosivos, eletricidade, vigilância, moto): <b>30%</b> do salário-base. Não se acumulam: o empregado escolhe um. Exemplo: o motoboy recebe 30% de periculosidade."])
flashcards("fc3", [
    ("Prêmio pago todo mês integra o salário?",
     "<b>Não.</b> Desde 2017, prêmios, abonos, ajuda de custo, diárias e auxílio-alimentação não integram, <b>ainda que habituais</b> (art. 457, § 2º)."),
    ("Gorjeta entra no cálculo das horas extras?",
     "<b>Não.</b> Integra a remuneração, mas não é base do aviso prévio, adicional noturno, horas extras e DSR (Súmula 354)."),
    ("Carro usado no trabalho e também no fim de semana é salário-utilidade?",
     "<b>Não</b>, se indispensável ao trabalho (Súmula 367, I). Fornecido <b>para</b> o trabalho não é salário."),
    ("Quais os limites de tempo para a equiparação salarial?",
     "Diferença de no máximo <b>4 anos</b> no empregador e <b>2 anos</b> na função (art. 461, § 1º), no mesmo estabelecimento."),
    ("Qual a multa por discriminação salarial após a Lei 14.611/2023?",
     "<b>10 vezes o valor do novo salário</b> devido, dobrada na reincidência, além das diferenças e dos danos morais (art. 461, § 7º)."),
    ("Quem assume uma vaga definitiva ganha o salário do antecessor?",
     "<b>Não</b> (Súmula 159, II). Só o substituto <b>temporário</b> ganha igual (Súmula 159, I)."),
    ("Empregado causou dano por culpa: pode haver desconto?",
     "Só se houver <b>acordo</b> prévio. Com <b>dolo</b>, o desconto é sempre lícito (art. 462, § 1º)."),
    ("Insalubridade e periculosidade se acumulam?",
     "<b>Não.</b> O empregado escolhe o mais vantajoso (art. 193, § 2º; TST, Tema 17)."),
])
