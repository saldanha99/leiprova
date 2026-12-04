# -*- coding: utf-8 -*-
# CAPÍTULO II — COMPETÊNCIA
opener("II", "Capítulo II", "Competência:<br/>quem entra",
       ["Antes de qualquer acordo, a pergunta é: <b>esse caso entra no Juizado?</b> A resposta depende da pena máxima do crime e de "
        "algumas exceções que a lei e os tribunais criaram.",
        "A FGV cobra o conceito de <b>menor potencial ofensivo</b>, a conta da pena e, sobretudo, a <b>Lei Maria da Penha</b>, que tira do "
        "Juizado toda violência doméstica contra a mulher."],
       [("Infração de menor potencial ofensivo", "c2-impo"), ("Justiça Estadual, Federal e lugar", "c2-just"),
        ("Lei Maria da Penha", "c2-lmp"), ("Outros casos especiais", "c2-esp"), ("Flashcards do capítulo", "fc2")],
       "ruler", "Cap. II · Competência", "cap2")

# ---------------------------------------------------------------------
H1("Infração de menor potencial ofensivo", "c2-impo", kicker="Capítulo II · Lei 9.099/1995, art. 61")
H2("O conceito", "c2-impo-a", "alta")
P("Consideram-se infrações penais de menor potencial ofensivo as <b>contravenções penais</b> e os <b>crimes</b> a que a lei comine pena "
  "<b>máxima não superior a 2 anos</b>, cumulada ou não com multa (art. 61).")
callout("pal", [
    "Olhe sempre para a pena <b>máxima</b>, o número da <b>direita</b>. \"Detenção de 3 meses a 1 ano\": o máximo é 1 ano, então é de menor "
    "potencial ofensivo.",
    "- <b>Toda contravenção</b> entra, qualquer que seja a pena.",
    "- <b>Crime</b> entra se o máximo for <b>até 2 anos</b>. Exatamente 2 anos também entra (\"não superior\").",
    "- Não importa se o crime tem rito especial: o texto atual do art. 61 não faz essa ressalva."])
table([["Crime", "Pena", "Juizado?"],
       ["Ameaça (CP, art. 147)", "1 a 6 meses, ou multa", "<b>Sim</b>"],
       ["Lesão corporal leve (art. 129, caput)", "3 meses a 1 ano", "<b>Sim</b>"],
       ["Lesão corporal culposa (art. 129, § 6º)", "2 meses a 1 ano", "<b>Sim</b>"],
       ["Desacato (art. 331)", "6 meses a 2 anos, ou multa", "<b>Sim</b> (máximo de exatamente 2 anos)"],
       ["Furto simples (art. 155)", "1 a 4 anos", "<b>Não</b> (mas admite suspensão do processo)"],
       ["Vias de fato (contravenção)", "15 dias a 3 meses, ou multa", "<b>Sim</b>, toda contravenção entra"]],
      [0.42, 0.3, 0.28])
callout("caso", ["<b>Questão do 40º Exame, em resumo.</b> Um médico erra na cirurgia e o paciente perde a perna. Parece gravíssimo, mas o crime é "
                 "<b>lesão corporal culposa</b> (sem intenção), com pena de 2 meses a 1 ano. Lesão grave e gravíssima só existem na forma "
                 "<b>dolosa</b>. Resposta: <b>Juizado Especial Criminal</b>, com as medidas da Lei 9.099."])
ill("A régua das penas: onde cada instituto começa e termina", 120, ruler_fn,
    caption="A transação olha a pena MÁXIMA (até 2 anos); a suspensão do processo, a pena MÍNIMA (até 1 ano); o ANPP, a mínima menor que 4.")
H2("Como fazer a conta", "c2-impo-b", "alta")
B("<b>Causas de aumento</b>: para saber a pena máxima, aplica-se o <b>maior</b> aumento. <b>Causas de diminuição</b>: aplica-se a <b>menor</b> "
  "diminuição. Assim se chega ao pior cenário possível, que é o que define o Juizado.")
B("<b>Concurso de crimes</b>: somam-se as penas máximas (concurso material) ou aplica-se o aumento (concurso formal e crime continuado). "
  "Se o resultado passar de 2 anos, o caso sai do Juizado.")
callout("pal", ["<b>Concurso material</b>: o agente comete dois ou mais crimes com condutas diferentes (xinga e depois quebra o celular). "
                "<b>Concurso formal</b>: uma só conduta produz dois ou mais crimes. <b>Crime continuado</b>: crimes da mesma espécie, em "
                "sequência parecida, tratados como um só com aumento de pena."])
H2("Menor potencial ofensivo não é insignificância", "c2-impo-c", "media")
P("Na infração de menor potencial ofensivo há crime, só que de gravidade menor. Na <b>insignificância</b>, a lesão é tão pequena que "
  "<b>não há crime</b> (o fato é materialmente atípico), como o furto de uma folha de papel.")
conceito("Menor potencial ofensivo: <b>toda contravenção</b> e todo crime com pena <b>máxima até 2 anos</b> (art. 61). Na conta, usa-se o "
         "maior aumento e a menor diminuição; no concurso de crimes, somam-se as penas.")

# ---------------------------------------------------------------------
H1("Justiça Estadual, Federal e lugar", "c2-just", kicker="Capítulo II · Lei 10.259/2001; Lei 9.099/1995, arts. 63 e 90-A")
H2("Qual Justiça", "c2-just-a", "media")
B("O <b>Juizado Especial Federal</b> julga as infrações de menor potencial ofensivo de competência da Justiça Federal (Lei 10.259/2001, art. 2º), "
  "por exemplo um desacato contra servidor federal no exercício da função.")
B("<b>Contravenção</b> penal é sempre da <b>Justiça Estadual</b>, mesmo que atinja interesse da União (CF, art. 109, IV; Súmula 38 do STJ).")
B("A Lei 9.099 <b>não se aplica</b> no âmbito da <b>Justiça Militar</b> (art. 90-A).")
H2("Qual cidade", "c2-just-b", "baixa")
P("A competência do Juizado é determinada pelo <b>lugar em que foi praticada</b> a infração (art. 63).")
callout("cor", [
    "<b>\"Lugar em que foi praticada\" é o da ação ou o do resultado?</b>",
    "- <b>Teoria da atividade (prevalece)</b>: vale o lugar da ação ou omissão.",
    "- <b>Teoria mista</b> (Nucci, Mirabete): vale tanto o lugar da ação quanto o do resultado.",
    "Na prova, fique com a <b>atividade</b>."])
conceito("Crime federal pequeno vai ao <b>Juizado Federal</b>; <b>contravenção</b> é sempre estadual; a Justiça Militar não aplica a Lei 9.099. "
         "O lugar é o da <b>ação</b> (art. 63, teoria da atividade).")

# ---------------------------------------------------------------------
H1("Lei Maria da Penha", "c2-lmp", kicker="Capítulo II · Lei 11.340/2006, art. 41; Súmulas 536, 542, 588 e 589 do STJ")
H2("Nada da Lei 9.099", "c2-lmp-a", "alta")
P("Aos crimes praticados com <b>violência doméstica e familiar contra a mulher</b>, <b>independentemente da pena prevista</b>, não se aplica "
  "a Lei 9.099 (Lei 11.340/2006, art. 41). O STF declarou a regra constitucional (ADC 19 e ADI 4.424, 2012).")
callout("pal", [
    "\"Nada da Lei 9.099\" quer dizer, na prática:",
    "- Não vai ao <b>Juizado Especial Criminal</b>: vai ao Juizado de Violência Doméstica ou à Vara Criminal.",
    "- Não há <b>composição dos danos</b>, <b>transação penal</b> nem <b>suspensão condicional do processo</b> (Súmula 536 do STJ).",
    "- A <b>lesão corporal</b>, mesmo leve, não depende de representação: a ação é <b>pública incondicionada</b> (Súmula 542 do STJ).",
    "- Vale também para a <b>contravenção</b> (vias de fato) contra a mulher no ambiente doméstico."])
table([["Súmula do STJ", "O que diz"],
       ["<b>536</b>", "Suspensão condicional do processo e transação penal <b>não se aplicam</b> aos delitos da Lei Maria da Penha"],
       ["<b>542</b>", "Lesão corporal em violência doméstica contra a mulher: ação penal <b>pública incondicionada</b>"],
       ["<b>588</b>", "Crime ou contravenção com violência ou grave ameaça contra a mulher no ambiente doméstico: <b>não</b> se substitui a "
                      "prisão por pena restritiva de direitos"],
       ["<b>589</b>", "Não se aplica o <b>princípio da insignificância</b> nesses crimes e contravenções"],
       ["<b>600</b>", "Para a violência doméstica, <b>não se exige coabitação</b> entre autor e vítima"]],
      [0.2, 0.8])
callout("caso", ["<b>Questão do 43º Exame, em resumo.</b> Bernardo agride Carolina, sua <b>ex-companheira</b>, causando lesão leve, por ela ser mulher. "
                 "A Lei Maria da Penha se aplica mesmo depois do fim do relacionamento. Não cabe o ANPP, nem nenhuma outra medida consensual "
                 "em favor de Bernardo."])
callout("caso", ["<b>Questão do 44º Exame, em resumo.</b> Cauã agride Mayara, com quem mantém relação íntima de afeto; os dois são indígenas. A "
                 "ação é <b>pública incondicionada</b> e o caso vai ao <b>Juizado de Violência Doméstica</b>, da Justiça Estadual. O fato de serem "
                 "indígenas não leva o caso à Justiça Federal, e a alternativa que mandava ao Juizado Especial Criminal com representação "
                 "estava errada."])
H2("As mudanças da Lei 14.994/2024", "c2-lmp-b", "alta")
callout("upd", [
    "<b>Pacote Antifeminicídio (Lei 14.994/2024).</b> Mudou penas que tiram crimes da faixa do Juizado:",
    "- <b>Descumprir medida protetiva</b> (Lei 11.340, art. 24-A): agora <b>reclusão de 2 a 5 anos</b>, e multa. Acabou a discussão sobre "
    "aplicar a Lei 9.099 a esse crime.",
    "- <b>Lesão corporal</b> em violência doméstica (CP, art. 129, § 9º) e contra a mulher por razões da condição do sexo feminino "
    "(§ 13): <b>reclusão de 2 a 5 anos</b>.",
    "- <b>Ameaça</b> contra a mulher por razões da condição do sexo feminino: pena <b>em dobro</b> e ação <b>pública incondicionada</b> "
    "(CP, art. 147, §§ 1º e 2º).",
    "A lei é de 2024, anterior ao edital do 48º Exame: pode ser cobrada."])
callout("fgv", ["Na questão do 40º Exame, Paulo descumpriu a medida protetiva de afastamento. As alternativas falavam em contravenção e em "
                "suspensão condicional do processo. Resposta: é <b>crime</b> de ação <b>pública incondicionada</b>. Lembre: violência "
                "doméstica contra a mulher e Lei 9.099 <b>nunca</b> andam juntas."])
conceito("Violência doméstica e familiar contra a mulher: <b>nenhum</b> instituto da Lei 9.099, seja crime ou contravenção, qualquer que "
         "seja a pena (art. 41; Súmula 536). A lesão é de ação <b>incondicionada</b> (Súmula 542), e a coabitação não é exigida (Súmula 600).")

# ---------------------------------------------------------------------
H1("Outros casos especiais", "c2-esp", kicker="Capítulo II · Idoso, eleitoral, criança e adolescente, inimputável")
H2("Estatuto da Pessoa Idosa", "c2-esp-a", "media")
P("Nos crimes do Estatuto da Pessoa Idosa com pena máxima de <b>até 4 anos</b>, aplica-se o procedimento da Lei 9.099 (Lei 10.741/2003, art. 94).")
callout("stf", [
    "<b>ADI 3.096 (2010): o art. 94 dá benefícios ao agressor do idoso?</b> A dúvida era se o dispositivo ampliava a transação e a "
    "suspensão para crimes de até 4 anos contra idosos.",
    "O STF decidiu que não: nos crimes do Estatuto com pena máxima <b>entre 2 e 4 anos</b>, aplica-se só o <b>rito</b> sumaríssimo, mais "
    "rápido para a vítima idosa, <b>sem</b> as medidas despenalizadoras. Os crimes do Estatuto de até 2 anos seguem a regra geral, com "
    "todos os benefícios."])
H2("Crimes eleitorais e militares", "c2-esp-b", "baixa")
B("Crimes eleitorais são julgados pela <b>Justiça Eleitoral</b>, e não pelo Juizado. Mas os institutos da Lei 9.099 se aplicam, salvo nos "
  "crimes que preveem também a <b>cassação do registro</b> do candidato (TSE).")
B("Na <b>Justiça Militar</b>, a Lei 9.099 não se aplica (art. 90-A).")
H2("Crimes contra criança e adolescente", "c2-esp-c", "media")
P("A <b>Lei Henry Borel</b> (Lei 14.344/2022) incluiu no ECA o art. 226, § 1º: aos crimes cometidos contra a <b>criança e o adolescente</b>, "
  "independentemente da pena prevista, <b>não se aplica a Lei 9.099</b>.")
callout("cor", [
    "<b>A proibição vale para todos os crimes contra crianças ou só para os crimes do ECA?</b>",
    "- <b>Leitura ampla</b> (texto literal do § 1º; julgados do STJ que a aplicaram a ameaça, injúria e abandono de incapaz contra criança): "
    "vale para <b>qualquer</b> crime com vítima criança ou adolescente.",
    "- <b>Leitura restritiva</b> (parte da doutrina, julgados de tribunais estaduais): o § 1º está no capítulo dos crimes do ECA e o "
    "caput fala em \"crimes definidos nesta Lei\"; logo, vale só para os <b>crimes do próprio ECA</b>.",
    "Não há tese firmada pelo STJ. Na prova, prefira a letra da lei: crime contra criança ou adolescente, <b>sem</b> Lei 9.099."])
H2("O autor do fato inimputável", "c2-esp-d", "baixa")
callout("cor", [
    "<b>Quem tem doença mental pode receber transação ou suspensão do processo?</b>",
    "- <b>STJ (5ª Turma)</b>: não, porque o inimputável não consegue entender e aceitar as condições do acordo.",
    "- <b>STF (HC 145.875, 2ª Turma, 2022)</b>: sim, com a nomeação de <b>curador especial</b>, que aceita o acordo no interesse dele. O STF "
    "anulou um processo em que a audiência preliminar nem tinha sido feita."])
ill("A Lei 9.099 se aplica?", 175, grid_fn(
    ["JUIZADO", "COMPOSIÇÃO", "TRANSAÇÃO", "SUSPENSÃO"],
    [("Crime comum, máximo até 2 anos", [True, True, True, "se mín. até 1"]),
     ("Furto simples (1 a 4 anos)", [False, False, False, True]),
     ("Violência doméstica contra a mulher", [False, False, False, False]),
     ("Estatuto do Idoso, de 2 a 4 anos", ["só o rito", False, False, "se mín. até 1"]),
     ("Crime eleitoral pequeno", ["Just. Eleitoral", True, True, True]),
     ("Justiça Militar", [False, False, False, False])], head_h=26),
    caption="A suspensão do processo depende da pena mínima, e não do Juizado: por isso aparece fora dele.")
conceito("Idoso: crimes do Estatuto de 2 a 4 anos têm só o <b>rito</b>, sem benefícios (ADI 3.096). Eleitoral: Justiça Eleitoral, com os "
         "benefícios. Militar: nada. Criança e adolescente: a lei afasta a 9.099 (art. 226, § 1º, do ECA), com divergência sobre o alcance.")

flashcards("fc2", [
    ("O que é infração de menor potencial ofensivo?",
     "<b>Toda contravenção</b> e todo crime com pena <b>máxima até 2 anos</b> (art. 61)."),
    ("Desacato (6 meses a 2 anos) é de menor potencial ofensivo?",
     "<b>Sim</b>: \"não superior a 2 anos\" inclui os 2 anos."),
    ("Na conta da pena máxima, qual aumento e qual diminuição se usam?",
     "O <b>maior</b> aumento e a <b>menor</b> diminuição."),
    ("Contravenção contra interesse da União vai à Justiça Federal?",
     "<b>Não</b>. Contravenção é sempre da <b>Justiça Estadual</b> (Súmula 38 do STJ)."),
    ("Cabe transação na lesão leve contra a mulher em violência doméstica?",
     "<b>Não</b> (art. 41 da Lei 11.340; Súmula 536 do STJ)."),
    ("A lesão corporal leve em violência doméstica depende de representação?",
     "<b>Não</b>. É ação pública <b>incondicionada</b> (Súmula 542 do STJ)."),
    ("Qual a pena do descumprimento de medida protetiva desde 2024?",
     "<b>Reclusão de 2 a 5 anos</b>, e multa (art. 24-A, Lei 14.994/2024)."),
    ("Crime do Estatuto do Idoso com pena de 2 a 4 anos tem transação?",
     "<b>Não</b>. Só o rito sumaríssimo (STF, ADI 3.096)."),
])
