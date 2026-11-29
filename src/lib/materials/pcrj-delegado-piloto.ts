/**
 * Piloto do "Material direcionado por edital" — PC-RJ Delegado de Polícia de 3ª Classe (29/11/2026).
 *
 * Base: conteúdo programático do último edital oficial (XIII Concurso, Edital nº 1/Delegado, de 10/9/2021,
 * Cebraspe; objetiva: Penal 20, Processual Penal 20, Administrativo 20, Constitucional 20, Civil 10,
 * Medicina Legal 10). O novo concurso tem a Cesgranrio contratada (PNCP, Contrato 39/2026); quando o edital
 * novo sair, o plano é conferido e atualizado.
 *
 * Fontes: lei seca oficial versionada do acervo (artigos literais), questões inéditas revisadas do próprio
 * acervo (com comentário) e resumos escritos para este material. Nenhum conteúdo de terceiros.
 * Resumos sem revisão humana registrada: passam pelo Revisor antes de qualquer venda.
 */

export type MaterialTopic = {
  id: string;
  discipline: string;
  title: string;
  /** Lei (legal_acts.slug) e faixas de artigos pelo número (inclui sufixos -A/-B). */
  law: { slug: string; label: string; ranges: readonly (readonly [number, number])[] };
  summary: string[];
  questions: number;
};

export type MaterialWeek = { week: number; goal: string; topics: MaterialTopic[] };

export const PCRJ_DELEGADO_PILOT = {
  slug: "pcrj-delegado-piloto",
  /** Cargo e órgão: questões e textos que citem outro cargo ou órgão são barrados (quality.ts). */
  target: { role: /Delegad[oa]/iu, institution: /PC-?RJ|PCERJ|Rio\s+de\s+Janeiro/iu },
  title: "PC-RJ Delegado de Polícia — material direcionado por edital (4 semanas)",
  /** Data da conferência do texto legal e das questões (nota neutra na capa). */
  updatedAt: "2026-11-29",
  reference: {
    notice: "Edital nº 1/Delegado, de 10/9/2021 (XIII Concurso, Cebraspe)",
    noticeUrl: "https://cdn.cebraspe.org.br/concursos/PC_RJ_21_DELEGADO/arquivos/ED_1_PCRJ_ABT.PDF",
    nextBoard: "Fundação Cesgranrio (Contrato nº 39/2026, PNCP)",
    nextBoardUrl: "https://pncp.gov.br/api/pncp/v1/orgaos/42498600000171/contratos/2026/2751",
  },
  simulado: { questions: 30 },
  weeks: [
    {
      week: 1,
      goal: "Bases: garantias do Art. 5º, aplicação da lei penal e inquérito policial.",
      topics: [
        {
          id: "cf-art5",
          discipline: "Direito Constitucional",
          title: "Direitos e garantias fundamentais (Art. 5º)",
          law: { slug: "constituicao-federal-1988", label: "Constituição Federal", ranges: [[5, 5]] },
          summary: [
            "O Art. 5º concentra as garantias que o delegado aplica todos os dias: inviolabilidade do domicílio, sigilo das comunicações, vedação de provas ilícitas, presunção de inocência e as regras de prisão.",
            "Na prova, a cobrança costuma ser literal nos incisos sobre prisão: só em flagrante delito ou por ordem escrita e fundamentada da autoridade judiciária competente; comunicação imediata da prisão ao juiz e à família ou pessoa indicada; informação ao preso dos seus direitos, entre eles o de permanecer calado; identificação dos responsáveis pela prisão e pelo interrogatório.",
            "Leia com atenção as exceções expressas (por exemplo, a casa como asilo inviolável e as hipóteses em que se pode nela entrar) e os crimes inafiançáveis e imprescritíveis listados no próprio artigo.",
          ],
          questions: 4,
        },
        {
          id: "cp-1-12",
          discipline: "Direito Penal",
          title: "Aplicação da lei penal (CP, Arts. 1º a 12)",
          law: { slug: "codigo-penal", label: "Código Penal", ranges: [[1, 12]] },
          summary: [
            "Anterioridade e legalidade abrem o Código: não há crime sem lei anterior que o defina nem pena sem prévia cominação legal.",
            "A lei posterior que deixa de considerar o fato crime faz cessar a execução e os efeitos penais da sentença; a lei posterior que de qualquer modo favorece o agente retroage, mesmo depois do trânsito em julgado.",
            "Tempo do crime: momento da ação ou omissão, ainda que outro seja o do resultado (atividade). Lugar do crime: onde ocorreu a ação ou omissão, bem como onde se produziu ou deveria produzir-se o resultado (ubiquidade).",
            "Treine a diferença entre territorialidade (Art. 5º) e as hipóteses de extraterritorialidade incondicionada e condicionada do Art. 7º: é o ponto que mais gera troca de palavras nas alternativas.",
          ],
          questions: 4,
        },
        {
          id: "cpp-ip",
          discipline: "Direito Processual Penal",
          title: "Inquérito policial (CPP, Arts. 4º a 23)",
          law: { slug: "codigo-processo-penal", label: "Código de Processo Penal", ranges: [[4, 23]] },
          summary: [
            "A polícia judiciária é exercida pelas autoridades policiais e tem por fim a apuração das infrações penais e da sua autoria.",
            "Grave as formas de início do inquérito (de ofício, por requisição, a requerimento do ofendido) e a regra dos crimes de ação pública condicionada e de ação privada, que dependem de representação ou requerimento.",
            "O Art. 6º lista as providências da autoridade policial logo que tiver conhecimento da infração; o Art. 10 traz os prazos de conclusão com indiciado preso e solto; o Art. 17 proíbe a autoridade policial de mandar arquivar autos de inquérito.",
            "Atenção: a incomunicabilidade do indiciado do Art. 21 não foi recepcionada pela Constituição de 1988, que a veda no Art. 136, § 3º, IV. Está no Código, mas não se aplica.",
            "Nas alternativas, a banca troca quem pode o quê (autoridade policial, Ministério Público, juiz): confira sempre o sujeito do verbo no texto da lei.",
          ],
          questions: 4,
        },
      ],
    },
    {
      week: 2,
      goal: "Teoria do crime, prisões e segurança pública.",
      topics: [
        {
          id: "cp-13-25",
          discipline: "Direito Penal",
          title: "Do crime: nexo causal, tentativa, erro e excludentes (CP, Arts. 13 a 25)",
          law: { slug: "codigo-penal", label: "Código Penal", ranges: [[13, 25]] },
          summary: [
            "O Art. 13 adota a equivalência dos antecedentes, com a ressalva da causa superveniente relativamente independente que, por si só, produziu o resultado; o § 2º define quando a omissão é penalmente relevante (dever de agir).",
            "Crime consumado e tentado (Art. 14), desistência voluntária e arrependimento eficaz (Art. 15), arrependimento posterior (Art. 16) e crime impossível (Art. 17) caem muito em sequência: compare o momento e o efeito de cada um.",
            "Dolo e culpa (Art. 18), erro sobre elementos do tipo e descriminantes putativas (Art. 20), erro sobre a ilicitude do fato (Art. 21), coação irresistível e obediência hierárquica (Art. 22).",
            "Excludentes de ilicitude (Art. 23): estado de necessidade (Art. 24), legítima defesa (Art. 25, incluindo o parágrafo único sobre o agente de segurança pública) e estrito cumprimento do dever legal ou exercício regular de direito, com punição do excesso.",
          ],
          questions: 4,
        },
        {
          id: "cpp-prisoes",
          discipline: "Direito Processual Penal",
          title: "Prisão em flagrante e preventiva (CPP, Arts. 301 a 316)",
          law: { slug: "codigo-processo-penal", label: "Código de Processo Penal", ranges: [[301, 316]] },
          summary: [
            "Qualquer do povo pode e as autoridades policiais e seus agentes devem prender quem for encontrado em flagrante delito (Art. 301). O Art. 302 define as hipóteses de flagrante: está cometendo, acabou de cometer, é perseguido logo após ou é encontrado logo depois com instrumentos que façam presumir a autoria.",
            "Lavratura do auto, nota de culpa e comunicação ao juiz seguem os Arts. 304 a 306. Ao receber o auto, o juiz relaxa a prisão ilegal, converte em preventiva quando presentes os requisitos e inadequadas as cautelares diversas, ou concede liberdade provisória (Art. 310).",
            "Preventiva (Arts. 311 a 316): cabe a requerimento do MP, do querelante ou do assistente, ou por representação da autoridade policial — não de ofício — e exige fundamentação concreta e revisão periódica.",
            "No Art. 310, § 4º, vale a interpretação conforme do STF (ADIs 6.298, 6.299, 6.300 e 6.305): o fim do prazo sem audiência de custódia não leva ao relaxamento automático da prisão; o juiz avalia o caso.",
          ],
          questions: 4,
        },
        {
          id: "cf-144",
          discipline: "Direito Constitucional",
          title: "Segurança pública (CF, Art. 144)",
          law: { slug: "constituicao-federal-1988", label: "Constituição Federal", ranges: [[144, 144]] },
          summary: [
            "O Art. 144 lista os órgãos da segurança pública e reparte as atribuições. Às polícias civis, dirigidas por delegados de polícia de carreira, incumbem, ressalvada a competência da União, as funções de polícia judiciária e a apuração de infrações penais, exceto as militares.",
            "Distinga polícia judiciária e apuração de infrações (polícias civis e Polícia Federal) de polícia ostensiva e preservação da ordem pública (polícias militares).",
            "Releia os parágrafos sobre a Polícia Federal, a vinculação das polícias estaduais aos Governadores e as guardas municipais: são os trechos mais trocados nas alternativas.",
          ],
          questions: 4,
        },
      ],
    },
    {
      week: 3,
      goal: "Legislação penal especial e improbidade.",
      topics: [
        {
          id: "drogas-crimes",
          discipline: "Legislação Penal Especial",
          title: "Lei de Drogas: crimes (Lei nº 11.343/2006, Arts. 33 a 40)",
          law: { slug: "lei-drogas-2006", label: "Lei nº 11.343/2006", ranges: [[33, 40]] },
          summary: [
            "O Art. 33 é o tráfico, com dezoito verbos nucleares; o § 4º prevê a redução de pena para o agente primário, de bons antecedentes, que não se dedique às atividades criminosas nem integre organização criminosa.",
            "Atenção: a vedação de conversão em penas restritivas de direitos do § 4º teve a execução suspensa pela Resolução do Senado nº 5/2012, e o tráfico privilegiado não é crime hediondo (STF, HC 118.533; LEP, Art. 112, § 5º).",
            "Os Arts. 34 a 39 tipificam condutas autônomas: maquinário, associação para o tráfico (Art. 35), financiamento (Art. 36), colaboração como informante (Art. 37), prescrição culposa (Art. 38) e condução de embarcação ou aeronave após o consumo (Art. 39).",
            "O Art. 40 traz as causas de aumento de pena (transnacionalidade, interestadualidade, proximidade de escolas e presídios, envolvimento de criança ou adolescente, entre outras). Compare-as com cuidado: é ponto clássico de troca de palavras.",
          ],
          questions: 4,
        },
        {
          id: "abuso-autoridade",
          discipline: "Legislação Penal Especial",
          title: "Abuso de autoridade: finalidade específica e crimes (Lei nº 13.869/2019, Art. 1º e Arts. 9º a 38)",
          law: { slug: "lei-abuso-autoridade-2019", label: "Lei nº 13.869/2019", ranges: [[1, 1], [9, 38]] },
          summary: [
            "Todo crime desta lei exige a finalidade específica do Art. 1º, § 1º: prejudicar outrem, beneficiar a si mesmo ou a terceiro, ou agir por mero capricho ou satisfação pessoal. Pelo § 2º, a divergência na interpretação de lei ou na avaliação de fatos e provas não configura, por si só, abuso de autoridade. Sem essa finalidade, não há crime, ainda que a conduta descrita no tipo tenha ocorrido.",
            "Para o delegado, os tipos mais próximos da rotina envolvem decretação ou execução de prisão fora das hipóteses legais, constrangimento do preso, interrogatório e identificação, invasão de domicílio e obtenção de prova por meio ilícito.",
            "Leia cada tipo com o seu verbo e o seu objeto: a banca costuma trocar a conduta de um artigo pela de outro com a mesma pena.",
          ],
          questions: 4,
        },
        {
          id: "improbidade",
          discipline: "Direito Administrativo",
          title: "Improbidade administrativa: atos (Lei nº 8.429/1992, Arts. 9º a 12)",
          law: { slug: "lei-improbidade-administrativa-1992", label: "Lei nº 8.429/1992", ranges: [[9, 12]] },
          summary: [
            "Três grupos de atos: enriquecimento ilícito (Art. 9º), lesão ao erário (Art. 10) e violação dos princípios da administração pública (Art. 11). Desde a Lei nº 14.230/2021, todos exigem dolo.",
            "No Art. 11, o rol de condutas passou a ser taxativo: decore os incisos vigentes e não os revogados.",
            "O Art. 12 gradua as sanções para cada grupo (perda de bens, ressarcimento, perda da função, suspensão de direitos políticos, multa e proibição de contratar com o poder público). Confira os prazos e valores diretamente no texto atualizado.",
            "Os §§ 1º e 10 do Art. 12 estão com a eficácia suspensa por decisão cautelar do STF na ADI 7.236.",
          ],
          questions: 4,
        },
      ],
    },
    {
      week: 4,
      goal: "Investigação de crime organizado, violência doméstica e crimes hediondos.",
      topics: [
        {
          id: "orcrim",
          discipline: "Legislação Penal Especial",
          title: "Organizações criminosas e colaboração premiada (Lei nº 12.850/2013, Arts. 1º a 7º)",
          law: { slug: "lei-organizacoes-criminosas-2013", label: "Lei nº 12.850/2013", ranges: [[1, 7]] },
          summary: [
            "Organização criminosa: associação de quatro ou mais pessoas, estruturalmente ordenada e com divisão de tarefas, ainda que informalmente, para obter vantagem mediante infrações penais com penas máximas superiores a quatro anos ou de caráter transnacional (Art. 1º, § 1º).",
            "O Art. 3º lista os meios de obtenção de prova, entre eles a colaboração premiada, a ação controlada e a infiltração de agentes.",
            "Colaboração premiada (Arts. 3º-A a 7º): negócio jurídico processual e meio de obtenção de prova. Veja quem pode celebrar o acordo (inclusive o delegado, nos autos do inquérito), os resultados exigidos, a homologação judicial e o sigilo até o recebimento da denúncia.",
          ],
          questions: 4,
        },
        {
          id: "maria-da-penha",
          discipline: "Legislação Penal Especial",
          title: "Medidas protetivas de urgência (Lei nº 11.340/2006, Arts. 18 a 24-A)",
          law: { slug: "lei-maria-da-penha-2006", label: "Lei nº 11.340/2006", ranges: [[18, 24]] },
          summary: [
            "Recebido o pedido da ofendida, o juiz decide sobre as medidas protetivas em 48 horas (Art. 18). As medidas podem ser concedidas de imediato, independentemente de audiência das partes e de manifestação do Ministério Público.",
            "O Art. 22 lista as medidas que obrigam o agressor (suspensão da posse de arma, afastamento do lar, proibição de aproximação e de contato, entre outras); os Arts. 23 e 24 tratam das medidas em favor da ofendida e do seu patrimônio.",
            "O Art. 24-A tipifica o descumprimento de decisão judicial que defere medida protetiva. Confira a pena e a regra da fiança no texto atualizado do acervo, porque a lei foi alterada em anos recentes.",
          ],
          questions: 4,
        },
        {
          id: "interceptacao",
          discipline: "Direito Processual Penal",
          title: "Interceptação telefônica (Lei nº 9.296/1996, Arts. 1º a 10)",
          law: { slug: "lei-interceptacao-telefonica-1996", label: "Lei nº 9.296/1996", ranges: [[1, 10]] },
          summary: [
            "A interceptação depende de ordem do juiz competente da ação principal, sob segredo de justiça, e serve à prova em investigação criminal e em instrução processual penal (Art. 1º).",
            "Não se admite quando não houver indícios razoáveis de autoria ou participação, quando a prova puder ser feita por outros meios disponíveis ou quando o fato for punido, no máximo, com detenção (Art. 2º).",
            "Pode ser determinada de ofício ou a requerimento da autoridade policial, na investigação, ou do MP (Art. 3º). O prazo de execução e a renovação estão no Art. 5º; o Art. 10 tipifica a interceptação sem autorização judicial ou com objetivos não autorizados em lei.",
          ],
          questions: 4,
        },
        {
          id: "hediondos",
          discipline: "Legislação Penal Especial",
          title: "Crimes hediondos (Lei nº 8.072/1990, Arts. 1º e 2º)",
          law: { slug: "lei-crimes-hediondos-1990", label: "Lei nº 8.072/1990", ranges: [[1, 2]] },
          summary: [
            "O Art. 1º traz o rol taxativo dos crimes hediondos, consumados ou tentados, sempre por referência ao Código Penal e a leis especiais. Releia o rol atualizado: ele mudou várias vezes nos últimos anos.",
            "O Art. 2º equipara a tortura, o tráfico de drogas e o terrorismo e os declara insuscetíveis de anistia, graça, indulto e fiança.",
            "O § 1º do Art. 2º (regime inicial fechado obrigatório) foi declarado inconstitucional pelo STF no HC 111.840: o regime inicial segue o Art. 33 do Código Penal. Os parágrafos revogados aparecem marcados no texto.",
            "Na prova, a banca costuma inserir no rol um crime que não está nele ou trocar a modalidade (simples, qualificada, majorada). Confira sempre a forma exata descrita na lei.",
          ],
          questions: 4,
        },
      ],
    },
  ] satisfies MaterialWeek[],
} as const;
