import type {
  BrazilianJurisdictionCode,
  QuizBankSlug,
  ResponsibleRole,
  ResponsibleType,
} from "@/lib/opportunities/domain";
import type { OfficialOpportunitySourceId } from "@/lib/opportunities/source-monitor-policy";

type IsoDate = `${number}-${number}-${number}`;

export type InternalOpportunitySourceCandidate = Readonly<{
  sourceId: OfficialOpportunitySourceId;
  publisher: string;
  url: string;
  documentType:
    | "authorization"
    | "organizer_contract"
    | "official_announcement"
    | "notice";
  status: "pending_review";
  sourcePolicy: "metadata_only";
  sourceContentStored: false;
  /** Etapas que ESTE documento comprova, com a data dita nele (null = sem data oficial). */
  stages?: readonly CandidateStageEvidence[];
}>;

export type CandidateStageEvidence = Readonly<{
  stage:
    | "authorized"
    | "commission_formed"
    | "organizer_selected"
    | "pre_notice"
    | "notice_published"
    | "registration_open"
    | "registration_closed";
  occurredOn: IsoDate | null;
}>;

export type InternalOrganizerSignal = Readonly<{
  organizationName: string;
  responsibleType: ResponsibleType;
  role: ResponsibleRole;
  quizBankSlug: QuizBankSlug | null;
  status: "pending_review";
  sourceUrl: string;
}>;

export type InternalOpportunityCandidate = Readonly<{
  slug: string;
  title: string;
  categorySlug: string;
  careerSlug: string;
  jurisdictionCode: BrazilianJurisdictionCode;
  scope: "national" | "federal" | "state" | "regional" | "municipal";
  cycleYear: number;
  institutionAcronym: string;
  institutionName: string;
  roleName: string;
  officialNoticeNumber: string | null;
  lifecycleStatus:
    | "authorized"
    | "commission_formed"
    | "organizer_selected"
    | "pre_notice"
    | "notice_published"
    | "registration_open"
    | "registration_closed";
  statusAsOf: IsoDate;
  noticePublishedAt: IsoDate | null;
  registrationStartsAt: IsoDate | null;
  registrationEndsAt: IsoDate | null;
  examDate: IsoDate | null;
  summary: string;
  officialUrl: string;
  officialSources: readonly InternalOpportunitySourceCandidate[];
  organizerSignals: readonly InternalOrganizerSignal[];
  editorialStatus: "pending_review";
  indexable: false;
  sourcePolicy: "metadata_only";
  sourceContentStored: false;
}>;

function defineCandidate(candidate: InternalOpportunityCandidate): InternalOpportunityCandidate {
  return Object.freeze({
    ...candidate,
    officialSources: Object.freeze(candidate.officialSources.map((source) => Object.freeze(source))),
    organizerSignals: Object.freeze(
      candidate.organizerSignals.map((organizer) => Object.freeze(organizer)),
    ),
  });
}

const PENDING_SOURCE_POLICY = {
  status: "pending_review",
  sourcePolicy: "metadata_only",
  sourceContentStored: false,
} as const;

const INTERNAL_REVIEW_GATE = {
  editorialStatus: "pending_review",
  indexable: false,
  sourcePolicy: "metadata_only",
  sourceContentStored: false,
} as const;

const BANK_NOTICE_PAGES = {
  cebraspe: { sourceId: "cebraspe", publisher: "Cebraspe", organizationName: "Cebraspe" },
  fgv: {
    sourceId: "fgv-conhecimento",
    publisher: "FGV Conhecimento",
    organizationName: "Fundação Getulio Vargas",
  },
} as const;

/** Edital publicado na página da própria banca, que também executa o concurso. */
function bankNoticeCandidate(
  bank: keyof typeof BANK_NOTICE_PAGES,
  candidate: Omit<
    InternalOpportunityCandidate,
    "officialSources" | "organizerSignals" | keyof typeof INTERNAL_REVIEW_GATE
  >,
) {
  const page = BANK_NOTICE_PAGES[bank];
  return defineCandidate({
    ...candidate,
    officialSources: [
      {
        sourceId: page.sourceId,
        publisher: page.publisher,
        url: candidate.officialUrl,
        documentType: "notice",
        ...PENDING_SOURCE_POLICY,
      },
    ],
    organizerSignals: [
      {
        organizationName: page.organizationName,
        responsibleType: "external_organizer",
        role: "primary_responsible",
        quizBankSlug: bank,
        status: "pending_review",
        sourceUrl: candidate.officialUrl,
      },
    ],
    ...INTERNAL_REVIEW_GATE,
  });
}

/** Edital na página da banca (calendário 2027), com as etapas que a página comprova. */
const CALENDAR_BANK_PAGES = {
  ...BANK_NOTICE_PAGES,
  fcc: { sourceId: "fcc-concursos", publisher: "Fundação Carlos Chagas", organizationName: "Fundação Carlos Chagas" },
} as const;

function calendarNoticeCandidate(
  bank: keyof typeof CALENDAR_BANK_PAGES,
  candidate: Omit<
    InternalOpportunityCandidate,
    "officialSources" | "organizerSignals" | keyof typeof INTERNAL_REVIEW_GATE
  >,
  stages: readonly CandidateStageEvidence[],
) {
  const page = CALENDAR_BANK_PAGES[bank];
  return defineCandidate({
    ...candidate,
    officialSources: [
      { sourceId: page.sourceId, publisher: page.publisher, url: candidate.officialUrl, documentType: "notice", stages, ...PENDING_SOURCE_POLICY },
    ],
    organizerSignals: [
      {
        organizationName: page.organizationName,
        responsibleType: "external_organizer",
        role: "primary_responsible",
        quizBankSlug: bank,
        status: "pending_review",
        sourceUrl: candidate.officialUrl,
      },
    ],
    ...INTERNAL_REVIEW_GATE,
  });
}

/**
 * Discovery seeds verified against institutional pages on 2026-08-31. They are
 * deliberately not public content: every record and signal still requires an
 * independent human review before it can be copied to the editorial catalog.
 */
export const OFFICIAL_OPPORTUNITY_CANDIDATES = Object.freeze([
  defineCandidate({
    slug: "enam-2026-2",
    title: "6º Exame Nacional da Magistratura — ENAM 2026.2",
    categorySlug: "carreiras-juridicas",
    careerSlug: "magistratura",
    jurisdictionCode: "BR",
    scope: "national",
    cycleYear: 2026,
    institutionAcronym: "ENFAM",
    institutionName: "Escola Nacional de Formação e Aperfeiçoamento de Magistrados",
    roleName: "Habilitação nacional para concursos da magistratura",
    officialNoticeNumber: "02/2026",
    lifecycleStatus: "registration_open",
    statusAsOf: "2026-08-31",
    noticePublishedAt: "2026-08-24",
    registrationStartsAt: "2026-08-25",
    registrationEndsAt: "2026-09-24",
    examDate: "2026-11-29",
    summary:
      "Inscrições abertas até 24 de setembro de 2026, com prova objetiva prevista para 29 de novembro, segundo ENFAM e FGV.",
    officialUrl:
      "https://www.enfam.jus.br/publicado-o-edital-da-sexta-edicao-do-exame-nacional-da-magistratura/",
    officialSources: [
      {
        sourceId: "enfam",
        publisher: "Escola Nacional de Formação e Aperfeiçoamento de Magistrados",
        url: "https://www.enfam.jus.br/publicado-o-edital-da-sexta-edicao-do-exame-nacional-da-magistratura/",
        documentType: "official_announcement",
        ...PENDING_SOURCE_POLICY,
      },
      {
        sourceId: "fgv-conhecimento",
        publisher: "FGV Conhecimento",
        url: "https://conhecimento.fgv.br/exames/enam/6exame",
        documentType: "notice",
        ...PENDING_SOURCE_POLICY,
      },
    ],
    organizerSignals: [
      {
        organizationName: "Escola Nacional de Formação e Aperfeiçoamento de Magistrados",
        responsibleType: "institutional_commission",
        role: "primary_responsible",
        quizBankSlug: null,
        status: "pending_review",
        sourceUrl:
          "https://www.enfam.jus.br/publicado-o-edital-da-sexta-edicao-do-exame-nacional-da-magistratura/",
      },
      {
        organizationName: "Fundação Getulio Vargas",
        responsibleType: "external_organizer",
        role: "examination_provider",
        quizBankSlug: "fgv",
        status: "pending_review",
        sourceUrl: "https://conhecimento.fgv.br/exames/enam/6exame",
      },
    ],
    ...INTERNAL_REVIEW_GATE,
  }),
  defineCandidate({
    slug: "enac-2026-2",
    title: "4º Exame Nacional dos Cartórios — ENAC 2026.2",
    categorySlug: "cartorios",
    careerSlug: "cartorios",
    jurisdictionCode: "BR",
    scope: "national",
    cycleYear: 2026,
    institutionAcronym: "CNJ",
    institutionName: "Conselho Nacional de Justiça",
    roleName: "Habilitação nacional para concursos de cartórios",
    officialNoticeNumber: "02/2026",
    lifecycleStatus: "registration_open",
    statusAsOf: "2026-08-31",
    noticePublishedAt: "2026-08-28",
    registrationStartsAt: "2026-08-31",
    registrationEndsAt: "2026-09-29",
    examDate: "2026-11-22",
    summary:
      "Inscrições abertas até 29 de setembro de 2026, com prova objetiva prevista para 22 de novembro, segundo CNJ e FGV.",
    officialUrl:
      "https://www.cnj.jus.br/4o-exame-nacional-dos-cartorios-abre-inscricoes-nesta-segunda-feira-31-8/",
    officialSources: [
      {
        sourceId: "cnj",
        publisher: "Conselho Nacional de Justiça",
        url: "https://www.cnj.jus.br/4o-exame-nacional-dos-cartorios-abre-inscricoes-nesta-segunda-feira-31-8/",
        documentType: "official_announcement",
        ...PENDING_SOURCE_POLICY,
      },
      {
        sourceId: "fgv-conhecimento",
        publisher: "FGV Conhecimento",
        url: "https://conhecimento.fgv.br/exames/enac/4exame",
        documentType: "notice",
        ...PENDING_SOURCE_POLICY,
      },
    ],
    organizerSignals: [
      {
        organizationName: "Conselho Nacional de Justiça",
        responsibleType: "institutional_commission",
        role: "primary_responsible",
        quizBankSlug: null,
        status: "pending_review",
        sourceUrl:
          "https://www.cnj.jus.br/4o-exame-nacional-dos-cartorios-abre-inscricoes-nesta-segunda-feira-31-8/",
      },
      {
        organizationName: "Fundação Getulio Vargas",
        responsibleType: "external_organizer",
        role: "examination_provider",
        quizBankSlug: "fgv",
        status: "pending_review",
        sourceUrl: "https://conhecimento.fgv.br/exames/enac/4exame",
      },
    ],
    ...INTERNAL_REVIEW_GATE,
  }),
  defineCandidate({
    slug: "pc-ba-2026",
    title: "Polícia Civil da Bahia — concurso autorizado em 2026",
    categorySlug: "carreiras-policiais",
    careerSlug: "policia-civil",
    jurisdictionCode: "BA",
    scope: "state",
    cycleYear: 2026,
    institutionAcronym: "PC-BA",
    institutionName: "Polícia Civil do Estado da Bahia",
    roleName: "Delegado, escrivão e investigador",
    officialNoticeNumber: null,
    lifecycleStatus: "authorized",
    statusAsOf: "2026-08-31",
    noticePublishedAt: null,
    registrationStartsAt: null,
    registrationEndsAt: null,
    examDate: null,
    summary:
      "O certame está autorizado para 750 vagas — 100 para delegado, 150 para escrivão e 500 para investigador —; edital, cronograma e organizadora ainda aguardam publicação oficial.",
    officialUrl:
      "https://www.ba.gov.br/ssp/sites/site-ssp/files/2026-05/Relatorio_de_Gestao_2025___rev.final___consolidado___2026.04.23.pdf",
    officialSources: [
      {
        sourceId: "governo-bahia",
        publisher: "Secretaria da Segurança Pública da Bahia",
        url: "https://www.ba.gov.br/ssp/sites/site-ssp/files/2026-05/Relatorio_de_Gestao_2025___rev.final___consolidado___2026.04.23.pdf",
        documentType: "authorization",
        ...PENDING_SOURCE_POLICY,
      },
    ],
    organizerSignals: [],
    ...INTERNAL_REVIEW_GATE,
  }),
  defineCandidate({
    slug: "pc-ma-2026",
    title: "Polícia Civil do Maranhão — concurso anunciado em 2026",
    categorySlug: "carreiras-policiais",
    careerSlug: "policia-civil",
    jurisdictionCode: "MA",
    scope: "state",
    cycleYear: 2026,
    institutionAcronym: "PC-MA",
    institutionName: "Polícia Civil do Estado do Maranhão",
    roleName: "Cargos policiais a confirmar em edital",
    officialNoticeNumber: null,
    lifecycleStatus: "pre_notice",
    statusAsOf: "2026-08-31",
    noticePublishedAt: null,
    registrationStartsAt: null,
    registrationEndsAt: null,
    examDate: null,
    summary:
      "O Governo do Maranhão anunciou novo concurso com 415 vagas; edital, distribuição por cargo, cronograma e organizadora ainda aguardam publicação oficial.",
    officialUrl:
      "https://www.policiacivil.ma.gov.br/policia-civil-participa-de-solenidade-de-promocao-de-integrantes-da-policia-militar-e-do-corpo-de-bombeiros-do-maranhao/",
    officialSources: [
      {
        sourceId: "policia-civil-maranhao",
        publisher: "Polícia Civil do Estado do Maranhão",
        url: "https://www.policiacivil.ma.gov.br/policia-civil-participa-de-solenidade-de-promocao-de-integrantes-da-policia-militar-e-do-corpo-de-bombeiros-do-maranhao/",
        documentType: "official_announcement",
        ...PENDING_SOURCE_POLICY,
      },
    ],
    organizerSignals: [],
    ...INTERNAL_REVIEW_GATE,
  }),
  defineCandidate({
    slug: "pc-pr-2026",
    title: "Polícia Civil do Paraná — concurso 2026",
    categorySlug: "carreiras-policiais",
    careerSlug: "policia-civil",
    jurisdictionCode: "PR",
    scope: "state",
    cycleYear: 2026,
    institutionAcronym: "PC-PR",
    institutionName: "Polícia Civil do Estado do Paraná",
    roleName: "Delegado, agente de polícia judiciária e papiloscopista",
    officialNoticeNumber: "01/2026",
    lifecycleStatus: "registration_closed",
    statusAsOf: "2026-08-31",
    noticePublishedAt: "2026-07-06",
    registrationStartsAt: "2026-07-14",
    registrationEndsAt: "2026-08-12",
    examDate: "2026-10-11",
    summary:
      "O Edital nº 01/2026, executado pela FGV, prevê cadastro de reserva para delegado, agente de polícia judiciária e papiloscopista, com prova objetiva em 11 de outubro.",
    officialUrl: "https://conhecimento.fgv.br/concursos/pcpr26",
    officialSources: [
      {
        sourceId: "fgv-conhecimento",
        publisher: "FGV Conhecimento",
        url: "https://conhecimento.fgv.br/concursos/pcpr26",
        documentType: "notice",
        ...PENDING_SOURCE_POLICY,
      },
    ],
    organizerSignals: [
      {
        organizationName: "Fundação Getulio Vargas",
        responsibleType: "external_organizer",
        role: "primary_responsible",
        quizBankSlug: "fgv",
        status: "pending_review",
        sourceUrl: "https://conhecimento.fgv.br/concursos/pcpr26",
      },
    ],
    ...INTERNAL_REVIEW_GATE,
  }),
  defineCandidate({
    slug: "pgm-manaus-2026",
    title: "PGM Manaus 2026 — Procurador do Município",
    categorySlug: "procuradorias",
    careerSlug: "procurador",
    jurisdictionCode: "AM",
    scope: "municipal",
    cycleYear: 2026,
    institutionAcronym: "PGM-MANAUS",
    institutionName: "Procuradoria-Geral do Município de Manaus",
    roleName: "Procurador do Município de 3ª Classe",
    officialNoticeNumber: "01/2026",
    lifecycleStatus: "registration_closed",
    statusAsOf: "2026-08-31",
    noticePublishedAt: "2026-07-02",
    registrationStartsAt: "2026-07-06",
    registrationEndsAt: "2026-08-04",
    examDate: "2026-09-20",
    summary:
      "O Edital nº 01/2026 oferece seis vagas para Procurador do Município de 3ª Classe, com execução da FCC e prova objetiva em 20 de setembro.",
    officialUrl:
      "https://www.manaus.am.gov.br/noticia/edital/concurso-publico-com-vagas-para-procurador-do-municipio/",
    officialSources: [
      {
        sourceId: "prefeitura-manaus",
        publisher: "Prefeitura de Manaus",
        url: "https://www.manaus.am.gov.br/noticia/edital/concurso-publico-com-vagas-para-procurador-do-municipio/",
        documentType: "official_announcement",
        ...PENDING_SOURCE_POLICY,
      },
      {
        sourceId: "fcc-concursos",
        publisher: "Fundação Carlos Chagas",
        url: "https://www.concursosfcc.com.br/concursos/pgmam126/index.html",
        documentType: "notice",
        ...PENDING_SOURCE_POLICY,
      },
    ],
    organizerSignals: [
      {
        organizationName: "Fundação Carlos Chagas",
        responsibleType: "external_organizer",
        role: "primary_responsible",
        quizBankSlug: "fcc",
        status: "pending_review",
        sourceUrl: "https://www.concursosfcc.com.br/concursos/pgmam126/index.html",
      },
    ],
    ...INTERNAL_REVIEW_GATE,
  }),
  // Editais ativos conferidos em 28/09/2026 nas páginas oficiais da FGV e da
  // Cebraspe (cabeçalho, cronograma e data de assinatura de cada edital).
  bankNoticeCandidate("fgv", {
    slug: "trf-5-juiz-federal-2026",
    title: "TRF-5 — XVI Concurso para Juiz Federal Substituto",
    categorySlug: "carreiras-juridicas",
    careerSlug: "magistratura",
    // Sede em Pernambuco; mesma convenção da prova anterior registrada.
    jurisdictionCode: "PE",
    scope: "regional",
    cycleYear: 2026,
    institutionAcronym: "TRF-5",
    institutionName: "Tribunal Regional Federal da 5ª Região",
    roleName: "Juiz Federal Substituto",
    officialNoticeNumber: "01/2026",
    lifecycleStatus: "registration_open",
    statusAsOf: "2026-09-28",
    noticePublishedAt: "2026-08-17",
    registrationStartsAt: "2026-08-28",
    registrationEndsAt: "2026-09-28",
    examDate: "2026-12-20",
    summary:
      "O XVI Concurso, executado pela FGV pelo Edital nº 01/2026 (retificado em 17/09/2026), recebe inscrições até 28 de setembro e prevê a prova objetiva seletiva em 20 de dezembro de 2026.",
    officialUrl: "https://conhecimento.fgv.br/concursos/trf5juiz26",
  }),
  bankNoticeCandidate("fgv", {
    slug: "tj-rs-juiz-2026",
    title: "TJ-RS — Concurso para Juiz de Direito Substituto 2026",
    categorySlug: "carreiras-juridicas",
    careerSlug: "magistratura",
    jurisdictionCode: "RS",
    scope: "state",
    cycleYear: 2026,
    institutionAcronym: "TJ-RS",
    institutionName: "Tribunal de Justiça do Estado do Rio Grande do Sul",
    roleName: "Juiz de Direito Substituto",
    officialNoticeNumber: "0031/2026-DMAG",
    lifecycleStatus: "registration_open",
    statusAsOf: "2026-09-28",
    noticePublishedAt: "2026-08-27",
    registrationStartsAt: "2026-09-15",
    registrationEndsAt: "2026-10-14",
    examDate: "2026-12-13",
    summary:
      "O Edital nº 0031/2026-DMAG, executado pela FGV, recebe inscrições de 15 de setembro a 14 de outubro e prevê a prova objetiva seletiva em 13 de dezembro de 2026.",
    officialUrl: "https://conhecimento.fgv.br/concursos/tjrsjuiz26",
  }),
  bankNoticeCandidate("cebraspe", {
    slug: "pc-al-2026",
    title: "Polícia Civil de Alagoas — Agente e Escrivão 2026",
    categorySlug: "carreiras-policiais",
    careerSlug: "policia-civil",
    jurisdictionCode: "AL",
    scope: "state",
    cycleYear: 2026,
    institutionAcronym: "PC-AL",
    institutionName: "Polícia Civil do Estado de Alagoas",
    roleName: "Agente de Polícia Civil e Escrivão de Polícia Civil",
    officialNoticeNumber: "1/2026",
    lifecycleStatus: "registration_closed",
    statusAsOf: "2026-09-28",
    noticePublishedAt: "2026-07-02",
    registrationStartsAt: "2026-08-03",
    registrationEndsAt: "2026-09-11",
    examDate: "2026-12-06",
    summary:
      "O Edital nº 1 – PC/AL, de 2 de julho de 2026, executado pelo Cebraspe, prevê as provas objetivas e a discursiva em 6 de dezembro de 2026 para agente e escrivão.",
    officialUrl: "https://www.cebraspe.org.br/concursos/PC_AL_26",
  }),
  bankNoticeCandidate("cebraspe", {
    slug: "pc-ma-delegado-2026",
    title: "Polícia Civil do Maranhão — Delegado 2026",
    categorySlug: "carreiras-policiais",
    careerSlug: "delegado",
    jurisdictionCode: "MA",
    scope: "state",
    cycleYear: 2026,
    institutionAcronym: "PC-MA",
    institutionName: "Polícia Civil do Estado do Maranhão",
    roleName: "Delegado de Polícia Civil – 3ª Classe",
    officialNoticeNumber: "1/2026",
    lifecycleStatus: "registration_closed",
    statusAsOf: "2026-09-28",
    noticePublishedAt: "2026-07-13",
    registrationStartsAt: "2026-07-20",
    registrationEndsAt: "2026-08-13",
    examDate: "2026-11-01",
    summary:
      "O Edital nº 1 – PCMA – Delegado, de 13 de julho de 2026, executado pelo Cebraspe, prevê a prova objetiva em 1º de novembro de 2026.",
    officialUrl: "https://www.cebraspe.org.br/concursos/PC_MA_26_DELEGADO",
  }),
  bankNoticeCandidate("cebraspe", {
    slug: "pc-ma-investigador-2026",
    title: "Polícia Civil do Maranhão — Investigador 2026",
    categorySlug: "carreiras-policiais",
    careerSlug: "policia-civil",
    jurisdictionCode: "MA",
    scope: "state",
    cycleYear: 2026,
    institutionAcronym: "PC-MA",
    institutionName: "Polícia Civil do Estado do Maranhão",
    roleName: "Investigador de Polícia",
    officialNoticeNumber: "1/2026",
    lifecycleStatus: "registration_closed",
    statusAsOf: "2026-09-28",
    noticePublishedAt: "2026-07-13",
    registrationStartsAt: "2026-07-24",
    registrationEndsAt: "2026-08-24",
    examDate: "2026-12-06",
    summary:
      "O Edital nº 1 – PCMA – Investigador, de 13 de julho de 2026, executado pelo Cebraspe, prevê as provas objetiva e discursiva em 6 de dezembro de 2026.",
    officialUrl: "https://www.cebraspe.org.br/concursos/PC_MA_26_INVESTIGADOR",
  }),
  bankNoticeCandidate("cebraspe", {
    slug: "seap-ma-inspetor-2026",
    title: "SEAP-MA — Inspetor de Polícia Penal 2026",
    categorySlug: "carreiras-policiais",
    careerSlug: "policia-penal",
    jurisdictionCode: "MA",
    scope: "state",
    cycleYear: 2026,
    institutionAcronym: "SEAP-MA",
    institutionName: "Secretaria de Estado de Administração Penitenciária do Maranhão",
    roleName: "Inspetor de Polícia Penal",
    officialNoticeNumber: "1/2026",
    lifecycleStatus: "registration_closed",
    statusAsOf: "2026-09-28",
    noticePublishedAt: "2026-07-21",
    registrationStartsAt: "2026-07-30",
    registrationEndsAt: "2026-08-31",
    examDate: "2026-12-13",
    summary:
      "O Edital nº 1 – SEAP/MA – Inspetor e Monitor, de 21 de julho de 2026, executado pelo Cebraspe, prevê as provas objetivas e a discursiva em 13 de dezembro de 2026.",
    officialUrl: "https://www.cebraspe.org.br/concursos/SEAP_MA_26_INSPETOR_MONITOR",
  }),
  bankNoticeCandidate("cebraspe", {
    slug: "sefaz-al-auditor-fiscal-2026",
    title: "SEFAZ-AL — Auditor Fiscal 2026",
    categorySlug: "fiscal-e-controle",
    careerSlug: "auditor-fiscal",
    jurisdictionCode: "AL",
    scope: "state",
    cycleYear: 2026,
    institutionAcronym: "SEFAZ-AL",
    institutionName: "Secretaria de Estado da Fazenda de Alagoas",
    roleName: "Auditor Fiscal da Administração Tributária Estadual",
    officialNoticeNumber: "1/2026",
    lifecycleStatus: "registration_open",
    statusAsOf: "2026-09-28",
    noticePublishedAt: "2026-08-24",
    registrationStartsAt: "2026-09-17",
    registrationEndsAt: "2026-10-21",
    examDate: "2026-12-20",
    summary:
      "O Edital nº 1 – SEFAZ/AL, de 24 de agosto de 2026, executado pelo Cebraspe, recebe inscrições de 17 de setembro a 21 de outubro e prevê as provas objetivas em 20 de dezembro de 2026.",
    officialUrl: "https://www.cebraspe.org.br/concursos/SEFAZ_AL_26",
  }),
  bankNoticeCandidate("cebraspe", {
    slug: "tce-ma-2026",
    title: "TCE-MA — Controle Externo 2026",
    categorySlug: "fiscal-e-controle",
    careerSlug: "controle-externo",
    jurisdictionCode: "MA",
    scope: "state",
    cycleYear: 2026,
    institutionAcronym: "TCE-MA",
    institutionName: "Tribunal de Contas do Estado do Maranhão",
    roleName: "Analista Estadual de Apoio ao Controle Externo e Técnico Estadual de Controle Externo",
    officialNoticeNumber: "1/2026",
    lifecycleStatus: "registration_closed",
    statusAsOf: "2026-09-28",
    noticePublishedAt: "2026-07-06",
    registrationStartsAt: "2026-07-17",
    registrationEndsAt: "2026-08-21",
    examDate: "2026-11-22",
    summary:
      "O Edital nº 1 – TCE/MA, de 6 de julho de 2026, executado pelo Cebraspe, prevê as provas em 22 de novembro (analista) e 29 de novembro de 2026 (auditor e técnico).",
    officialUrl: "https://www.cebraspe.org.br/concursos/TCE_MA_26",
  }),
  bankNoticeCandidate("cebraspe", {
    slug: "tc-df-analista-2026",
    title: "TC-DF — Analista Administrativo de Controle Externo 2026",
    categorySlug: "fiscal-e-controle",
    careerSlug: "controle-externo",
    jurisdictionCode: "DF",
    scope: "state",
    cycleYear: 2026,
    institutionAcronym: "TC-DF",
    institutionName: "Tribunal de Contas do Distrito Federal",
    roleName: "Analista Administrativo de Controle Externo",
    officialNoticeNumber: "1/2026",
    lifecycleStatus: "registration_closed",
    statusAsOf: "2026-09-28",
    noticePublishedAt: "2026-07-08",
    registrationStartsAt: "2026-08-26",
    registrationEndsAt: "2026-09-17",
    examDate: "2026-11-22",
    summary:
      "O Edital nº 1 – TCDF/ANACE, de 8 de julho de 2026, executado pelo Cebraspe, prevê as provas objetivas e a discursiva em 22 de novembro de 2026.",
    officialUrl: "https://www.cebraspe.org.br/concursos/TC_DF_26_ANALISTA",
  }),
  // Câmara dos Deputados — Analista Legislativo (decisão de 25/11/2026): um produto pela P1 de Conhecimentos
  // Básicos, comum aos 11 cargos. Edital nº 1 – Câmara dos Deputados, de 2 de outubro de 2026 (Cebraspe).
  bankNoticeCandidate("cebraspe", {
    slug: "camara-analista-legislativo-2026",
    title: "Câmara dos Deputados — Analista Legislativo 2026",
    categorySlug: "area-legislativa",
    careerSlug: "area-legislativa",
    jurisdictionCode: "BR",
    scope: "federal",
    cycleYear: 2026,
    institutionAcronym: "CD",
    institutionName: "Câmara dos Deputados",
    roleName: "Analista Legislativo",
    officialNoticeNumber: "1/2026",
    lifecycleStatus: "registration_closed",
    statusAsOf: "2026-11-25",
    noticePublishedAt: "2026-10-02",
    registrationStartsAt: "2026-10-15",
    registrationEndsAt: "2026-11-17",
    examDate: "2027-01-17",
    summary:
      "O Edital nº 1 – Câmara dos Deputados, de 2 de outubro de 2026, executado pelo Cebraspe, prevê as provas objetivas e a discursiva em 17 de janeiro de 2027. O produto treina a P1 de Conhecimentos Básicos, comum aos cargos de Analista Legislativo.",
    officialUrl: "https://www.cebraspe.org.br/concursos/CD_26_ANALISTA",
  }),
  // ── Calendário 2027 (29/11/2026). Datas e etapas conferidas no texto de cada fonte oficial; o que a
  // fonte não diz fica nulo ("sem data oficial"). Ver docs/PLANO-2027-TRES-FRENTES.md, seção 4.
  defineCandidate({
    slug: "receita-federal-auditor-analista-2026",
    title: "Receita Federal — Auditor-Fiscal e Analista-Tributário",
    categorySlug: "fiscal-e-controle",
    careerSlug: "auditor-fiscal",
    jurisdictionCode: "BR",
    scope: "federal",
    cycleYear: 2026,
    institutionAcronym: "RFB",
    institutionName: "Secretaria Especial da Receita Federal do Brasil",
    roleName: "Auditor-Fiscal e Analista-Tributário",
    officialNoticeNumber: null,
    lifecycleStatus: "authorized",
    statusAsOf: "2026-11-29",
    noticePublishedAt: null,
    registrationStartsAt: null,
    registrationEndsAt: null,
    examDate: null,
    summary:
      "Concurso autorizado pela Portaria MGI nº 5.505, de 3/7/2026: 30 vagas de Auditor-Fiscal e 116 de Analista-Tributário. A Receita contrata a FGV; segundo o Ministério da Fazenda, o edital deve sair até o início de janeiro de 2027.",
    officialUrl:
      "https://www.gov.br/fazenda/pt-br/assuntos/noticias/2026/novembro/receita-federal-avanca-na-contratacao-da-fgv-para-organizacao-do-concurso-da-carreira-tributaria-e-aduaneira",
    officialSources: [
      {
        sourceId: "ministerio-fazenda",
        publisher: "Ministério da Fazenda",
        url: "https://www.gov.br/fazenda/pt-br/assuntos/noticias/2026/novembro/receita-federal-avanca-na-contratacao-da-fgv-para-organizacao-do-concurso-da-carreira-tributaria-e-aduaneira",
        documentType: "official_announcement",
        stages: [{ stage: "authorized", occurredOn: "2026-07-03" }],
        ...PENDING_SOURCE_POLICY,
      },
    ],
    organizerSignals: [],
    ...INTERNAL_REVIEW_GATE,
  }),
  defineCandidate({
    slug: "agu-carreiras-juridicas-2026",
    title: "AGU — Advogado da União, Procurador da Fazenda Nacional, Procurador Federal e Procurador do Banco Central",
    categorySlug: "procuradorias",
    careerSlug: "procurador",
    jurisdictionCode: "BR",
    scope: "federal",
    cycleYear: 2026,
    institutionAcronym: "AGU",
    institutionName: "Advocacia-Geral da União",
    roleName: "Carreiras jurídicas da AGU",
    officialNoticeNumber: null,
    lifecycleStatus: "authorized",
    statusAsOf: "2026-11-29",
    noticePublishedAt: null,
    registrationStartsAt: null,
    registrationEndsAt: null,
    examDate: null,
    summary:
      "O MGI liberou o concurso da AGU para 170 cargos das carreiras jurídicas (notícia oficial de 2/7/2026). Banca ainda não definida; sem data oficial de edital.",
    officialUrl:
      "https://www.gov.br/agu/pt-br/comunicacao/noticias/mgi-libera-concurso-da-agu-para-170-cargos-em-carreiras-juridicas",
    officialSources: [
      {
        sourceId: "agu",
        publisher: "Advocacia-Geral da União",
        url: "https://www.gov.br/agu/pt-br/comunicacao/noticias/mgi-libera-concurso-da-agu-para-170-cargos-em-carreiras-juridicas",
        documentType: "authorization",
        stages: [{ stage: "authorized", occurredOn: "2026-07-02" }],
        ...PENDING_SOURCE_POLICY,
      },
    ],
    organizerSignals: [],
    ...INTERNAL_REVIEW_GATE,
  }),
  defineCandidate({
    slug: "trt3-servidores-2027",
    title: "TRT-3 (MG) — concurso de servidores para 2027",
    categorySlug: "trabalhistas",
    careerSlug: "analista",
    jurisdictionCode: "MG",
    scope: "regional",
    cycleYear: 2027,
    institutionAcronym: "TRT-3",
    institutionName: "Tribunal Regional do Trabalho da 3ª Região",
    roleName: "Servidores (cargos a definir no edital)",
    officialNoticeNumber: null,
    lifecycleStatus: "authorized",
    statusAsOf: "2026-11-29",
    noticePublishedAt: null,
    registrationStartsAt: null,
    registrationEndsAt: null,
    examDate: null,
    summary:
      "O Órgão Especial do TRT-MG autorizou concurso público para 2027 (notícia oficial de 15/10/2026). Cargos e banca ainda não definidos.",
    officialUrl:
      "https://portal.trt3.jus.br/internet/conheca-o-trt/comunicacao/noticias-institucionais/orgao-especial-autoriza-concurso-publico-do-trt-mg-para-2027",
    officialSources: [
      {
        sourceId: "trt3",
        publisher: "Tribunal Regional do Trabalho da 3ª Região",
        url: "https://portal.trt3.jus.br/internet/conheca-o-trt/comunicacao/noticias-institucionais/orgao-especial-autoriza-concurso-publico-do-trt-mg-para-2027",
        documentType: "authorization",
        stages: [{ stage: "authorized", occurredOn: "2026-10-15" }],
        ...PENDING_SOURCE_POLICY,
      },
    ],
    organizerSignals: [],
    ...INTERNAL_REVIEW_GATE,
  }),
  defineCandidate({
    slug: "pcrj-delegado-2026",
    title: "Polícia Civil do RJ — Delegado de Polícia de 3ª Classe",
    categorySlug: "carreiras-policiais",
    careerSlug: "delegado",
    jurisdictionCode: "RJ",
    scope: "state",
    cycleYear: 2026,
    institutionAcronym: "PC-RJ",
    institutionName: "Secretaria de Estado de Polícia Civil do Rio de Janeiro",
    roleName: "Delegado de Polícia de 3ª Classe",
    officialNoticeNumber: null,
    lifecycleStatus: "organizer_selected",
    statusAsOf: "2026-11-29",
    noticePublishedAt: null,
    registrationStartsAt: null,
    registrationEndsAt: null,
    examDate: null,
    summary:
      "Banca contratada: Contrato nº 39/2026 com a Fundação Cesgranrio, assinado em 8/6/2026 e vigente até 26/6/2027 (PNCP), para a 1ª fase do concurso de Delegado. Sem data oficial de edital.",
    officialUrl: "https://pncp.gov.br/api/pncp/v1/orgaos/42498600000171/contratos/2026/2751",
    officialSources: [
      {
        sourceId: "pncp",
        publisher: "Portal Nacional de Contratações Públicas",
        url: "https://pncp.gov.br/api/pncp/v1/orgaos/42498600000171/contratos/2026/2751",
        documentType: "organizer_contract",
        stages: [{ stage: "organizer_selected", occurredOn: "2026-06-08" }],
        ...PENDING_SOURCE_POLICY,
      },
    ],
    organizerSignals: [
      {
        organizationName: "Fundação Cesgranrio",
        responsibleType: "external_organizer",
        role: "primary_responsible",
        quizBankSlug: null,
        status: "pending_review",
        sourceUrl: "https://pncp.gov.br/api/pncp/v1/orgaos/42498600000171/contratos/2026/2751",
      },
    ],
    ...INTERNAL_REVIEW_GATE,
  }),
  defineCandidate({
    slug: "pcrj-perito-2026",
    title: "Polícia Civil do RJ — Perito Criminal, Perito Legista e Piloto Policial",
    categorySlug: "carreiras-policiais",
    careerSlug: "policia-civil",
    jurisdictionCode: "RJ",
    scope: "state",
    cycleYear: 2026,
    institutionAcronym: "PC-RJ",
    institutionName: "Secretaria de Estado de Polícia Civil do Rio de Janeiro",
    roleName: "Perito Criminal, Perito Legista e Piloto Policial",
    officialNoticeNumber: null,
    lifecycleStatus: "organizer_selected",
    statusAsOf: "2026-11-29",
    noticePublishedAt: null,
    registrationStartsAt: null,
    registrationEndsAt: null,
    examDate: null,
    summary:
      "Banca contratada: Contrato nº 92/2026 com a FGV, assinado em 19/10/2026 (PNCP), para a 1ª fase do concurso. Sem data oficial de edital.",
    officialUrl: "https://pncp.gov.br/api/pncp/v1/orgaos/42498600000171/contratos/2026/5025",
    officialSources: [
      {
        sourceId: "pncp",
        publisher: "Portal Nacional de Contratações Públicas",
        url: "https://pncp.gov.br/api/pncp/v1/orgaos/42498600000171/contratos/2026/5025",
        documentType: "organizer_contract",
        stages: [{ stage: "organizer_selected", occurredOn: "2026-10-19" }],
        ...PENDING_SOURCE_POLICY,
      },
    ],
    organizerSignals: [
      {
        organizationName: "Fundação Getulio Vargas",
        responsibleType: "external_organizer",
        role: "primary_responsible",
        quizBankSlug: "fgv",
        status: "pending_review",
        sourceUrl: "https://pncp.gov.br/api/pncp/v1/orgaos/42498600000171/contratos/2026/5025",
      },
    ],
    ...INTERNAL_REVIEW_GATE,
  }),
  defineCandidate({
    slug: "pcpa-area-fim-2026",
    title: "Polícia Civil do Pará — cargos da área-fim",
    categorySlug: "carreiras-policiais",
    careerSlug: "policia-civil",
    jurisdictionCode: "PA",
    scope: "state",
    cycleYear: 2026,
    institutionAcronym: "PC-PA",
    institutionName: "Polícia Civil do Estado do Pará",
    roleName: "Cargos efetivos da área-fim",
    officialNoticeNumber: null,
    lifecycleStatus: "commission_formed",
    statusAsOf: "2026-11-29",
    noticePublishedAt: null,
    registrationStartsAt: null,
    registrationEndsAt: null,
    examDate: null,
    summary:
      "Comissão organizadora do concurso instituída por portaria publicada no Diário Oficial do Pará nº 36.720, de 5/8/2026. Banca e número de vagas sem fonte oficial ainda.",
    officialUrl: "https://www.ioepa.com.br/arquivos/2026/2026.08.05.DOE.pdf",
    officialSources: [
      {
        sourceId: "doe-para",
        publisher: "Diário Oficial do Estado do Pará",
        url: "https://www.ioepa.com.br/arquivos/2026/2026.08.05.DOE.pdf",
        documentType: "official_announcement",
        stages: [{ stage: "commission_formed", occurredOn: "2026-08-05" }],
        ...PENDING_SOURCE_POLICY,
      },
    ],
    organizerSignals: [],
    ...INTERNAL_REVIEW_GATE,
  }),
  defineCandidate({
    slug: "mprj-promotor-xl",
    title: "MPRJ — XL Concurso para Promotor de Justiça Substituto",
    categorySlug: "carreiras-juridicas",
    careerSlug: "promotor-justica",
    jurisdictionCode: "RJ",
    scope: "state",
    cycleYear: 2026,
    institutionAcronym: "MPRJ",
    institutionName: "Ministério Público do Estado do Rio de Janeiro",
    roleName: "Promotor de Justiça Substituto (XL concurso)",
    officialNoticeNumber: null,
    lifecycleStatus: "pre_notice",
    statusAsOf: "2026-11-29",
    noticePublishedAt: null,
    registrationStartsAt: null,
    registrationEndsAt: null,
    examDate: null,
    summary:
      "Regulamento do XL Concurso aprovado pela Deliberação CSMP nº 87, de 22/10/2026. Edital a ser publicado; banca e datas sem fonte oficial.",
    officialUrl:
      "https://www.mprj.mp.br/documents/20184/1616250/deliberacaocsmpn87_regulamentodoxlconcursodacarreiradomprj.pdf",
    officialSources: [
      {
        sourceId: "mprj",
        publisher: "Ministério Público do Estado do Rio de Janeiro",
        url: "https://www.mprj.mp.br/documents/20184/1616250/deliberacaocsmpn87_regulamentodoxlconcursodacarreiradomprj.pdf",
        documentType: "official_announcement",
        stages: [{ stage: "pre_notice", occurredOn: "2026-10-22" }],
        ...PENDING_SOURCE_POLICY,
      },
    ],
    organizerSignals: [],
    ...INTERNAL_REVIEW_GATE,
  }),
  defineCandidate({
    slug: "dpern-defensor-2026",
    title: "DPE-RN — Defensor Público Substituto",
    categorySlug: "carreiras-juridicas",
    careerSlug: "defensor-publico",
    jurisdictionCode: "RN",
    scope: "state",
    cycleYear: 2026,
    institutionAcronym: "DPE-RN",
    institutionName: "Defensoria Pública do Estado do Rio Grande do Norte",
    roleName: "Defensor Público Substituto",
    officialNoticeNumber: null,
    lifecycleStatus: "organizer_selected",
    statusAsOf: "2026-11-29",
    noticePublishedAt: null,
    registrationStartsAt: null,
    registrationEndsAt: null,
    examDate: null,
    summary:
      "Banca contratada: dispensa de licitação com o Cebraspe para o concurso de Defensor Público Substituto, publicada no DOE da DPE-RN nº 16.216, de 15/8/2026. Sem data oficial de edital.",
    officialUrl:
      "https://www.defensoria.rn.def.br/media/dpe_doe/DOE_16.216_-_15_DE_AGOSTO_DE_2026_-_S%C3%81BADO.pdf",
    officialSources: [
      {
        sourceId: "dpe-rn",
        publisher: "Defensoria Pública do Estado do Rio Grande do Norte",
        url: "https://www.defensoria.rn.def.br/media/dpe_doe/DOE_16.216_-_15_DE_AGOSTO_DE_2026_-_S%C3%81BADO.pdf",
        documentType: "organizer_contract",
        stages: [{ stage: "organizer_selected", occurredOn: "2026-08-15" }],
        ...PENDING_SOURCE_POLICY,
      },
    ],
    organizerSignals: [
      {
        organizationName: "Cebraspe",
        responsibleType: "external_organizer",
        role: "primary_responsible",
        quizBankSlug: "cebraspe",
        status: "pending_review",
        sourceUrl:
          "https://www.defensoria.rn.def.br/media/dpe_doe/DOE_16.216_-_15_DE_AGOSTO_DE_2026_-_S%C3%81BADO.pdf",
      },
    ],
    ...INTERNAL_REVIEW_GATE,
  }),
  calendarNoticeCandidate("cebraspe", {
    slug: "pcpe-agente-escrivao-delegado-2026",
    title: "Polícia Civil de Pernambuco — Agente, Escrivão e Delegado",
    categorySlug: "carreiras-policiais",
    careerSlug: "policia-civil",
    jurisdictionCode: "PE",
    scope: "state",
    cycleYear: 2026,
    institutionAcronym: "PC-PE",
    institutionName: "Polícia Civil de Pernambuco",
    roleName: "Agente, Escrivão e Delegado de Polícia",
    officialNoticeNumber: "1/2026",
    lifecycleStatus: "registration_open",
    statusAsOf: "2026-11-29",
    noticePublishedAt: "2026-10-02",
    registrationStartsAt: "2026-10-15",
    registrationEndsAt: "2026-12-16",
    examDate: null,
    summary: "1.315 vagas. Edital nº 1 de 2/10/2026; inscrições de 15/10 a 16/12/2026 no Cebraspe.",
    officialUrl: "https://www.cebraspe.org.br/concursos/PC_PE_26",
  }, [{ stage: "notice_published", occurredOn: "2026-10-02" }, { stage: "registration_open", occurredOn: "2026-10-15" }]),
  calendarNoticeCandidate("fcc", {
    slug: "trt4-servidores-2026",
    title: "TRT-4 (RS) — Analista e Técnico Judiciário",
    categorySlug: "trabalhistas",
    careerSlug: "analista",
    jurisdictionCode: "RS",
    scope: "regional",
    cycleYear: 2026,
    institutionAcronym: "TRT-4",
    institutionName: "Tribunal Regional do Trabalho da 4ª Região",
    roleName: "Analista Judiciário e Técnico Judiciário",
    officialNoticeNumber: "01/2026",
    lifecycleStatus: "notice_published",
    statusAsOf: "2026-11-29",
    noticePublishedAt: "2026-10-22",
    registrationStartsAt: null,
    registrationEndsAt: null,
    examDate: null,
    summary: "Edital nº 01/2026 de abertura publicado no DOU de 22/10/2026, com a FCC.",
    officialUrl: "https://www.concursosfcc.com.br/concursos/trt4r125/index.html",
  }, [{ stage: "notice_published", occurredOn: "2026-10-22" }]),
  calendarNoticeCandidate("fcc", {
    slug: "trt8-servidores-2026",
    title: "TRT-8 (PA/AP) — Analista e Técnico Judiciário",
    categorySlug: "trabalhistas",
    careerSlug: "analista",
    jurisdictionCode: "PA",
    scope: "regional",
    cycleYear: 2026,
    institutionAcronym: "TRT-8",
    institutionName: "Tribunal Regional do Trabalho da 8ª Região",
    roleName: "Analista Judiciário e Técnico Judiciário",
    officialNoticeNumber: "01/2026",
    lifecycleStatus: "notice_published",
    statusAsOf: "2026-11-29",
    noticePublishedAt: "2026-10-02",
    registrationStartsAt: null,
    registrationEndsAt: null,
    examDate: null,
    summary: "Edital nº 01/2026 de abertura publicado no DOU de 2/10/2026, com a FCC.",
    officialUrl: "https://www.concursosfcc.com.br/concursos/trt8r126/index.html",
  }, [{ stage: "notice_published", occurredOn: "2026-10-02" }]),
  calendarNoticeCandidate("fgv", {
    slug: "tjpb-analista-2026",
    title: "TJPB — Analista Judiciário",
    categorySlug: "tribunais",
    careerSlug: "analista",
    jurisdictionCode: "PB",
    scope: "state",
    cycleYear: 2026,
    institutionAcronym: "TJPB",
    institutionName: "Tribunal de Justiça do Estado da Paraíba",
    roleName: "Analista Judiciário",
    officialNoticeNumber: "01/2026",
    lifecycleStatus: "notice_published",
    statusAsOf: "2026-11-29",
    noticePublishedAt: "2026-10-20",
    registrationStartsAt: null,
    registrationEndsAt: null,
    examDate: null,
    summary: "Edital de 20/10/2026 (retificado em 12/11/2026), com a FGV.",
    officialUrl: "https://conhecimento.fgv.br/concursos/tjpb26",
  }, [{ stage: "notice_published", occurredOn: "2026-10-20" }]),
] satisfies readonly InternalOpportunityCandidate[]);

export function getOfficialOpportunityCandidate(slug: string) {
  return OFFICIAL_OPPORTUNITY_CANDIDATES.find((candidate) => candidate.slug === slug) ?? null;
}
