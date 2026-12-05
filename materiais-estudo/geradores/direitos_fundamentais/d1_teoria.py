# -*- coding: utf-8 -*-
# CAPÍTULO I — TEORIA GERAL
opener("I", "Capítulo I", "Teoria geral<br/>dos direitos",
       ["Antes dos direitos em espécie, a FGV cobra as regras que valem para todos eles: quem é titular, contra quem eles valem, "
        "se podem ser limitados e qual a força dos tratados internacionais de direitos humanos.",
        "São poucas regras, mas elas resolvem muitas questões."],
       [("O que são e quais as suas características", "c1-conc"), ("As dimensões (ou gerações)", "c1-dim"),
        ("Quem é titular e contra quem valem", "c1-tit"), ("Os parágrafos do art. 5º e os tratados", "c1-par"),
        ("Limites e colisão de direitos", "c1-lim"), ("Flashcards do capítulo", "fc1")],
       "doc", "Cap. I · Teoria geral", "cap1")

# ---------------------------------------------------------------------
H1("O que são e quais as suas características", "c1-conc", kicker="Capítulo I · Conceito")
H2("Direitos e garantias", "c1-conc-a", "media")
P("<b>Direitos fundamentais</b> são os direitos básicos da pessoa reconhecidos e protegidos pela Constituição de um país. Quando o "
  "mesmo direito aparece em tratados internacionais, costuma ser chamado de <b>direito humano</b>. A Constituição distingue:")
B("<b>Direitos</b>: os bens protegidos em si mesmos, como a vida, a liberdade e a propriedade (o que se protege).")
B("<b>Garantias</b>: os instrumentos que asseguram esses direitos, como o devido processo legal e o <i>habeas corpus</i> (como se protege). "
  "Os <b>remédios constitucionais</b> são garantias que se exercem por meio de uma ação judicial.")
callout("ana", [
    "Pense na sua <b>casa</b> e no <b>cadeado</b> da porta.",
    "- <b>\"A casa\"</b> é o direito: a inviolabilidade do domicílio.",
    "- <b>\"O cadeado\"</b> é a garantia: a regra de que só se entra com ordem judicial, de dia.",
    "- <b>\"Chamar a polícia\"</b> quando alguém arromba é o remédio: a ação que você usa quando o direito já foi atingido."])
callout("pal", ["<b>Direito</b> é o bem protegido; <b>garantia</b> é a ferramenta que o protege. Exemplo: a <b>liberdade de locomoção</b> é o direito; o <b>habeas corpus</b> é a garantia. Ou: a <b>propriedade</b> é o direito; a <b>indenização prévia</b> na desapropriação é a garantia."])
H2("As características que caem", "c1-conc-b", "media")
table([["Característica", "O que significa"],
       ["<b>Historicidade</b>", "Surgem e evoluem ao longo da história; o rol de hoje não é o de 1988"],
       ["<b>Universalidade</b>", "Pertencem a todas as pessoas, sem distinção"],
       ["<b>Inalienabilidade</b>", "Não podem ser vendidos nem transferidos"],
       ["<b>Imprescritibilidade</b>", "Não se perdem pelo tempo em que deixaram de ser exercidos"],
       ["<b>Irrenunciabilidade</b>", "O titular pode deixar de exercê-los num caso concreto, mas não renunciar a eles de forma definitiva"],
       ["<b>Relatividade (limitabilidade)</b>", "Não são absolutos: podem ser limitados por outros direitos ou pelo interesse público"],
       ["<b>Concorrência</b>", "Podem ser exercidos ao mesmo tempo (o jornalista que informa e opina)"]],
      [0.32, 0.68])
callout("fgv", ["A pegadinha clássica: \"os direitos fundamentais são absolutos\". <b>Errado</b>. Até a vida pode ser limitada: a "
                "Constituição admite a pena de morte em caso de <b>guerra declarada</b> (art. 5º, XLVII, \"a\"). A doutrina aponta como "
                "praticamente absolutas só a proibição da <b>tortura</b> e a da <b>escravidão</b>."])
conceito("Direitos fundamentais são os direitos básicos da pessoa protegidos pela Constituição; as garantias são os instrumentos que "
         "os asseguram. São universais, históricos, inalienáveis e imprescritíveis, mas <b>não absolutos</b>.")

# ---------------------------------------------------------------------
callout("pal", ["- <b>Inalienáveis</b>: não podem ser vendidos.",
    "- <b>Irrenunciáveis</b>: a pessoa pode deixar de exercer, mas não abrir mão para sempre.",
    "- <b>Imprescritíveis</b>: não se perdem pelo tempo sem uso.",
    "- <b>Relativos</b>: nenhum é absoluto; todos podem ser limitados quando se chocam com outros.",
    "Exemplo: o contrato em que alguém \"renuncia para sempre\" à sua privacidade, em troca de dinheiro, não vale."])
H1("As dimensões (ou gerações)", "c1-dim", kicker="Capítulo I · Liberdade, igualdade, fraternidade")
H2("Três dimensões, um lema", "c1-dim-a", "media")
P("A doutrina divide os direitos fundamentais em <b>dimensões</b>, conforme o momento histórico em que surgiram. O lema da "
  "Revolução Francesa ajuda a memorizar: <b>liberdade, igualdade, fraternidade</b>.")
ill("As três dimensões", 132, flow_fn([
    ("1ª · Liberdade", "direitos civis e políticos; o Estado deve se abster (vida, propriedade, voto). Séc. XVIII", False),
    ("2ª · Igualdade", "direitos sociais, econômicos e culturais; o Estado deve agir (saúde, educação, trabalho). Séc. XX", False),
    ("3ª · Fraternidade", "direitos difusos e coletivos; pertencem à humanidade (meio ambiente, paz, consumidor)", True)]))
B("A <b>1ª dimensão</b> traz direitos <b>negativos</b>: exigem que o Estado <b>não interfira</b>. A <b>2ª</b> traz direitos "
  "<b>positivos</b>: exigem <b>prestações</b> do Estado.")
B("Alguns autores falam em <b>4ª dimensão</b> (democracia, informação, pluralismo, bioética) e <b>5ª</b> (a paz, para Paulo Bonavides).")
B("A doutrina prefere \"dimensões\" a \"gerações\", porque uma não substitui a outra: elas se <b>somam</b>.")
conceito("As dimensões contam a história dos direitos: primeiro a <b>liberdade</b> contra o Estado, depois a <b>igualdade</b> por meio "
         "do Estado e, por fim, a <b>fraternidade</b>, com direitos de todos, como o meio ambiente.")

# ---------------------------------------------------------------------
H1("Quem é titular e contra quem valem", "c1-tit", kicker="Capítulo I · Art. 5º, caput")
H2("Os titulares", "c1-tit-a", "alta")
P("O caput do art. 5º garante os direitos \"aos brasileiros e aos estrangeiros <b>residentes</b> no País\". O STF, porém, lê a "
  "expressão de forma ampla: o <b>estrangeiro não residente</b>, como o turista ou o estrangeiro de passagem, também é titular dos "
  "direitos fundamentais. Ele pode, por exemplo, impetrar <i>habeas corpus</i>.")
B("<b>Pessoas jurídicas</b> são titulares dos direitos compatíveis com a sua natureza: propriedade, sigilo, honra objetiva (a "
  "pessoa jurídica pode sofrer dano moral, Súmula 227 do STJ), acesso à Justiça.")
B("<b>Pessoas jurídicas de direito público</b> também podem ser titulares de alguns direitos, sobretudo os processuais, como o "
  "contraditório e a ampla defesa.")
callout("pal", ["<b>Titular</b> é quem tem o direito. Apesar de o art. 5º falar em \"brasileiros e estrangeiros residentes\", o STF estende os direitos aos <b>estrangeiros de passagem</b> e, no que couber, às <b>pessoas jurídicas</b>. Exemplo: o turista preso no aeroporto pode impetrar habeas corpus."])
H2("Eficácia vertical, horizontal e diagonal", "c1-tit-b", "alta")
B("<b>Vertical</b>: os direitos valem contra o <b>Estado</b>. É a origem histórica dos direitos fundamentais.")
B("<b>Horizontal</b>: os direitos valem também nas relações entre <b>particulares</b>.")
B("<b>Diagonal</b>: valem entre particulares <b>desiguais</b>, como empregado e empregador ou consumidor e fornecedor.")
callout("stf", [
    "<b>RE 201.819 (2005): o sócio excluído sem defesa.</b> Uma associação privada de compositores excluiu um sócio sem lhe dar a "
    "chance de se defender. A associação dizia que, sendo uma entidade particular, podia aplicar o seu estatuto como quisesse.",
    "O STF decidiu que os direitos fundamentais também se aplicam às relações privadas, e que a exclusão de um associado exige "
    "<b>contraditório e ampla defesa</b>. É o precedente clássico da <b>eficácia horizontal</b>."])
conceito("Os direitos fundamentais protegem brasileiros e estrangeiros, residentes ou não, e também as pessoas jurídicas no que for "
         "compatível. Valem contra o Estado (<b>vertical</b>) e entre particulares (<b>horizontal</b>).")

# ---------------------------------------------------------------------
callout("pal", ["- <b>Vertical</b>: o direito vale contra o <b>Estado</b> (a polícia não pode torturar).",
    "- <b>Horizontal</b>: vale <b>entre particulares</b> (o clube não expulsa um sócio sem lhe dar defesa, STF, RE 201.819).",
    "- <b>Diagonal</b>: vale entre particulares <b>desiguais</b>, como empregador e empregado.",
    "Exemplo: a empresa que revista os empregados de forma humilhante viola direito fundamental, mesmo sendo particular."])
H1("Os parágrafos do art. 5º e os tratados", "c1-par", kicker="Capítulo I · Art. 5º, §§ 1º a 4º")
H2("Os quatro parágrafos", "c1-par-a", "alta")
table([["Parágrafo", "Regra", "O que cai"],
       ["§ 1º", "As normas definidoras dos direitos e garantias fundamentais têm <b>aplicação imediata</b>",
        "Não dependem de lei para começar a valer, embora algumas precisem de regulamentação para ter efeito pleno"],
       ["§ 2º", "Os direitos expressos <b>não excluem outros</b> decorrentes do regime, dos princípios ou dos tratados",
        "O rol é <b>exemplificativo</b>: há direitos fundamentais fora do art. 5º (a anterioridade tributária, por exemplo)"],
       ["§ 3º", "Tratados de direitos humanos aprovados em <b>cada Casa</b> do Congresso, em <b>2 turnos</b>, por <b>3/5</b> dos votos, "
        "equivalem a <b>emendas constitucionais</b>", "Incluído pela EC 45/2004"],
       ["§ 4º", "O Brasil se submete à jurisdição do <b>Tribunal Penal Internacional</b>", "Também incluído pela EC 45/2004"]],
      [0.15, 0.48, 0.37])
callout("pal", ["- <b>§ 1º</b>: os direitos têm <b>aplicação imediata</b>; não precisam esperar lei.",
    "- <b>§ 2º</b>: a lista é <b>aberta</b>; há direitos fora do art. 5º.",
    "- <b>§ 3º</b>: tratado de direitos humanos aprovado como emenda (3/5, dois turnos, nas duas Casas) <b>vale como emenda constitucional</b>.",
    "- <b>§ 4º</b>: o Brasil se submete ao <b>Tribunal Penal Internacional</b>."])
H2("A hierarquia dos tratados", "c1-par-b", "altissima")
P("O tratado internacional tem força diferente conforme o assunto e a forma de aprovação:")
ill("Onde fica cada tratado", 150, flow_fn([
    ("Status de emenda", "tratado de direitos humanos aprovado pelo rito do § 3º (3/5, 2 turnos, cada Casa)", True),
    ("Supralegal", "tratado de direitos humanos aprovado pelo rito comum: abaixo da Constituição, acima das leis", False),
    ("Lei ordinária", "tratado que não é de direitos humanos (comércio, tributação)", False)]))
callout("stf", [
    "<b>RE 466.343 (2008): o fim da prisão do depositário infiel.</b> A Constituição permite a prisão civil do devedor de alimentos e do "
    "\"depositário infiel\" (art. 5º, LXVII). Mas o Pacto de São José da Costa Rica, aprovado antes da EC 45 pelo rito comum, só "
    "admite a prisão por dívida de alimentos.",
    "O STF decidiu que esse tratado tem status <b>supralegal</b>: fica acima das leis que regulavam a prisão do depositário e as "
    "torna inaplicáveis. Daí a <b>Súmula Vinculante 25</b>: é ilícita a prisão civil de depositário infiel, qualquer que seja a "
    "modalidade do depósito. Hoje, só existe prisão civil do <b>devedor de alimentos</b>."])
callout("ex", ["Exemplos de tratados aprovados pelo rito do § 3º, com força de emenda: a <b>Convenção sobre os Direitos das Pessoas com "
               "Deficiência</b> e o seu protocolo, o <b>Tratado de Marraqueche</b> (acesso a obras para pessoas cegas) e a "
               "<b>Convenção Interamericana contra o Racismo</b>."])
conceito("Os direitos fundamentais têm <b>aplicação imediata</b> e o rol é <b>exemplificativo</b>. Tratado de direitos humanos aprovado "
         "por 3/5, em 2 turnos, em cada Casa, vale como <b>emenda</b>; sem esse rito, é <b>supralegal</b>; os demais tratados valem como lei.")

# ---------------------------------------------------------------------
callout("pal", ["Três degraus. Tratado de <b>direitos humanos</b> aprovado com rito de emenda: <b>emenda constitucional</b> (a Convenção sobre Pessoas com Deficiência). Tratado de direitos humanos aprovado <b>sem</b> esse rito: <b>supralegal</b>, acima das leis e abaixo da Constituição (o Pacto de San José). Os <b>demais tratados</b>: <b>lei ordinária</b>. Exemplo: um tratado comercial pode ser revogado por lei posterior."])
H1("Limites e colisão de direitos", "c1-lim", kicker="Capítulo I · Ponderação e proporcionalidade")
H2("Quando dois direitos se chocam", "c1-lim-a", "media")
P("Como nenhum direito é absoluto, eles às vezes entram em conflito: a liberdade de imprensa contra a privacidade, a liberdade "
  "religiosa contra a saúde. Não há hierarquia entre eles. O juiz resolve o caso pela <b>ponderação</b>, usando o princípio da "
  "<b>proporcionalidade</b>, que tem três testes:")
N(["<b>Adequação</b>: a medida serve para atingir o objetivo?",
   "<b>Necessidade</b>: não havia outra medida menos gravosa que atingisse o mesmo objetivo?",
   "<b>Proporcionalidade em sentido estrito</b>: o ganho compensa o sacrifício imposto ao outro direito?"])
B("Toda restrição deve preservar o <b>núcleo essencial</b> do direito: limitar não pode significar esvaziar.")
B("Em situações de crise, a Constituição permite restrições temporárias e maiores no <b>estado de defesa</b> e no <b>estado de sítio</b> "
  "(arts. 136 a 139).")
callout("pal", ["<b>Proporcionalidade</b> é o teste para limitar um direito em três perguntas: a medida é <b>adequada</b> (serve para o fim)? É <b>necessária</b> (não há outra menos gravosa)? O ganho <b>compensa</b> a perda (proporcionalidade em sentido estrito)? Exemplo: proibir todas as manifestações para evitar o trânsito falha no teste da necessidade."])
H2("A eficácia das normas", "c1-lim-b", "media")
table([["Eficácia (José Afonso da Silva)", "Significado", "Exemplo"],
       ["<b>Plena</b>", "Produz todos os efeitos desde já; a lei não pode restringir", "Art. 5º, III: ninguém será submetido a tortura"],
       ["<b>Contida</b>", "Produz efeitos desde já, mas a lei pode <b>restringir</b>", "Art. 5º, XIII: liberdade profissional, \"atendidas as qualificações que a lei estabelecer\""],
       ["<b>Limitada</b>", "Precisa de lei para produzir efeitos plenos", "Art. 7º, XI: participação nos lucros, \"conforme definido em lei\""]],
      [0.2, 0.42, 0.38])
conceito("Quando dois direitos colidem, não há hierarquia: o juiz <b>pondera</b> pela proporcionalidade (adequação, necessidade e "
         "proporcionalidade em sentido estrito) e nunca pode atingir o <b>núcleo essencial</b> do direito.")

callout("pal", ["- <b>Eficácia plena</b>: a norma funciona sozinha, desde já.",
    "- <b>Eficácia contida</b>: funciona já, mas a lei <b>pode restringir</b> (a liberdade profissional, que a lei limita exigindo diploma ou exame).",
    "- <b>Eficácia limitada</b>: só funciona <b>depois da lei</b> que a regulamenta (a greve do servidor público).",
    "Exemplo: o médico precisa de diploma porque a norma da liberdade profissional é de eficácia contida."])
flashcards("fc1", [
    ("Os direitos fundamentais são absolutos?",
     "<b>Não.</b> São relativos; até a vida admite exceção (pena de morte em guerra declarada)."),
    ("O estrangeiro não residente é titular de direitos fundamentais?",
     "<b>Sim.</b> O STF lê o caput do art. 5º de forma ampla."),
    ("O que é eficácia horizontal?",
     "A aplicação dos direitos fundamentais <b>entre particulares</b> (RE 201.819)."),
    ("O rol de direitos do art. 5º é taxativo?",
     "<b>Não</b>, é exemplificativo (art. 5º, § 2º)."),
    ("Qual o rito para um tratado de direitos humanos valer como emenda?",
     "Aprovação em <b>cada Casa</b>, em <b>2 turnos</b>, por <b>3/5</b> dos votos (art. 5º, § 3º)."),
    ("Qual o status do tratado de direitos humanos aprovado pelo rito comum?",
     "<b>Supralegal</b>: abaixo da Constituição e acima das leis (RE 466.343)."),
    ("Existe prisão civil do depositário infiel?",
     "<b>Não</b> (SV 25). Só a do <b>devedor de alimentos</b>."),
    ("Qual a eficácia da liberdade profissional (art. 5º, XIII)?",
     "<b>Contida</b>: vale desde já, mas a lei pode exigir qualificações."),
])
