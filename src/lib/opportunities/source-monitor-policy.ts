export const OFFICIAL_OPPORTUNITY_SOURCE_POLICIES = [
  {
    id: "enfam",
    publisher: "Escola Nacional de Formação e Aperfeiçoamento de Magistrados",
    allowedHosts: ["enfam.jus.br", "www.enfam.jus.br"],
    allowedPathPrefixes: ["/enam/", "/publicado-o-edital-"],
  },
  {
    id: "cnj",
    publisher: "Conselho Nacional de Justiça",
    allowedHosts: ["cnj.jus.br", "www.cnj.jus.br"],
    allowedPathPrefixes: ["/programas-e-acoes/enac/", "/4o-exame-nacional-dos-cartorios-"],
  },
  {
    id: "fgv-conhecimento",
    publisher: "FGV Conhecimento",
    allowedHosts: ["conhecimento.fgv.br"],
    allowedPathPrefixes: ["/concursos/", "/exames/"],
    allowedExactPaths: [
      // Approved MPMT notice (admission6877): source itself is this exact PDF.
      "/sites/default/files/concursos/edital_n_01_2026_compilado_ate_a_1_a_retificacao_de_20_07_2026-1.pdf",
      "/sites/default/files/concursos/comunicado_n_05_2026_resultado_definitivo_p_objetiva_04_08_2026_assinado.pdf",
      // PGE-AC approved original notice: exact source path for its VIII/2026 contract.
      "/sites/default/files/concursos/pge-ac-edital-26.02.v.final_.pdf",
      // MPRJ notice25 / approved snapshot1254: exact source for XXXIX/2026.
      "/sites/default/files/concursos/edital-xxxix-concurso.pdf",
      // Composite MPRJ/PGEAC admissions: metadata only, no candidate lists stored/extracted.
      "/sites/default/files/concursos/05.10-aviso-relacao-de-habilitados-a-inscricao-definitiva-republicacao.pdf",
      "/sites/default/files/concursos/529_pge-ac-resultado-definitivo-prova-objetiva-2026-07-06.pdf",
      "/sites/default/files/concursos/529_pge-ac_resultado-preliminar-discursiva-2026-09-29_0.pdf",
      // Lote FGV histórico (TJPR, TJBA, TJPE, MPGO): editais exatos e marcos de fase,
      // estes somente como metadados; listas de candidatos não são armazenadas nem extraídas.
      "/sites/default/files/concursos/tjpr-minuta-edital-de-abertura-cnper-ccicm-fgv-12.12.pdf",
      "/sites/default/files/concursos/resultado-definitivo-da-prova-objetiva.pdf",
      "/sites/default/files/concursos/edital-concurso-juiz-substituto-tjba-retificado-2.pdf",
      "/sites/default/files/concursos/01_tjba-convocacao-prova-escrita.pdf",
      "/sites/default/files/concursos/tjpe_edital-31.07.2026-retificado.pdf",
      "/sites/default/files/concursos/tjpe-gabaritos-para-publicacao_dda5sa3.pdf",
      "/sites/default/files/concursos/edital-retificado-publicado.pdf",
      "/sites/default/files/concursos/comissaodeconcurso_comunicado-n-10.pdf",
      // Lote 2 FGV histórico (TJGO, TRF-2): editais exatos e resultado definitivo da objetiva (metadados).
      "/sites/default/files/concursos/59_juiz_edital_abertura_consolidado_13-01-2026.pdf",
      "/sites/default/files/concursos/476_tjgo-resultado-objetiva-definitivo-2026-05-11.pdf",
      "/sites/default/files/concursos/sei_1438979_edital_154_retificado.pdf",
      "/sites/default/files/concursos/477-trf2-resultado-definitivo-prova-objetiva-2026-05-15.pdf",
      "/sites/default/files/concursos/edital-com-2a-retificacao-tjms-servidores-1_0.pdf",
      "/sites/default/files/concursos/448-tjms-resultado-final-de-aprovados-2026-06-17.pdf",
      "/sites/default/files/concursos/edital-de-abertura-retificado-05-tjrj-analista-judiciario-06.03.26.pdf",
      "/sites/default/files/concursos/397-tjrj-analista-resultado-definitivo-prova-discursiva-2026-06-08_0.pdf",
      "/sites/default/files/concursos/edital-tjms-notarial-2025-com-2a-retificacao.pdf",
      "/sites/default/files/concursos/427_tjms-resultado-definitivo-prova-escrita-e-pratica-2026-08-25.pdf",
      "/sites/default/files/concursos/copia-1-de-edital-01-2026-pcpr-publicacao.docx.pdf",
      "/sites/default/files/concursos/pcpr2026-resultado-prova-objetiva_reprocessamento-v2.pdf",
      // TST pré-edital: edital do II CNU da Magistratura do Trabalho (CSJT 2023) e resultado definitivo dos títulos (metadados).
      "/sites/default/files/concursos/csjt_edital-05-01-2023-integra-apos-a-setima-retificacao-em-17-1-2024_0_0.pdf",
      "/sites/default/files/concursos/374_csjt-resultado-definitivo-avaliacao-de-titulos-2024-06-26.pdf",
    ],
  },
  {
    id: "governo-bahia",
    publisher: "Governo do Estado da Bahia",
    allowedHosts: ["ba.gov.br", "www.ba.gov.br"],
    allowedPathPrefixes: ["/policiacivil/", "/ssp/"],
  },
  {
    id: "policia-civil-maranhao",
    publisher: "Polícia Civil do Estado do Maranhão",
    allowedHosts: ["policiacivil.ma.gov.br", "www.policiacivil.ma.gov.br"],
    allowedPathPrefixes: ["/"],
  },
  {
    id: "ssp-maranhao",
    publisher: "Secretaria de Estado da Segurança Pública do Maranhão",
    allowedHosts: ["ssp.ma.gov.br", "www.ssp.ma.gov.br"],
    allowedPathPrefixes: ["/editais-seletivos-concursos/policia-civil/"],
  },
  {
    id: "policia-civil-parana",
    publisher: "Polícia Civil do Estado do Paraná",
    allowedHosts: ["policiacivil.pr.gov.br", "www.policiacivil.pr.gov.br"],
    allowedPathPrefixes: ["/Noticia/", "/Pagina/"],
  },
  {
    id: "prefeitura-manaus",
    publisher: "Prefeitura de Manaus",
    allowedHosts: ["manaus.am.gov.br", "www.manaus.am.gov.br"],
    allowedPathPrefixes: ["/noticia/", "/pgm/"],
  },
  // DOM de Manaus: o WAF recusa downloads automatizados do servidor; o PDF entra só como arquivo
  // baixado pelo navegador, com a URL oficial e o SHA-256 conferidos (PGM-Manaus 01/2026, 23/11/2026).
  {
    id: "dom-manaus",
    publisher: "Diário Oficial do Município de Manaus",
    allowedHosts: ["dom.manaus.am.gov.br"],
    allowedPathPrefixes: ["/pdf/"],
  },
  // TCE-SP Auditor DIPE, Edital 001/2026 (Vunesp). Exceção do proprietário de 25/11/2026: o edital vem do
  // site do TCE-SP (captura normal); a 1ª rerratificação (DOE-TCESP 06/08/2026) só existe em texto no
  // espelhamento da Vunesp (a cópia do TCE-SP é imagem escaneada). O WAF da Vunesp recusa o servidor:
  // esse PDF entra só como arquivo baixado no navegador, com URL e SHA-256 fixados na receita.
  {
    id: "tcesp-vunesp",
    publisher: "Tribunal de Contas do Estado de São Paulo",
    allowedHosts: ["www.tce.sp.gov.br", "documento.vunesp.com.br"],
    allowedPathPrefixes: ["/concursos/"],
    allowedExactPaths: [
      "/sites/default/files/concursos/TCESP%20-%20Edital%20de%20Abertura%20de%20Inscri%C3%A7%C3%B5es_0.pdf",
      "/documento/stream/Nzc4NjgwOA%3d%3d",
    ],
  },
  {
    id: "fcc-concursos",
    publisher: "Fundação Carlos Chagas",
    allowedHosts: ["concursosfcc.com.br", "www.concursosfcc.com.br"],
    allowedPathPrefixes: ["/concursos/"],
  },
  // Páginas e editais da Cebraspe (robots.txt sem restrições, conferido em 27/09/2026).
  // O CDN hospeda os PDFs; cadernos e gabaritos seguem barrados pela política de documentos.
  // A API lista os editais que a página monta por JavaScript (apis e cdn sem
  // robots.txt, conferido em 01/10/2026). Fora de /concursos/, não vira fonte.
  {
    id: "cebraspe",
    publisher: "Cebraspe",
    allowedHosts: ["cebraspe.org.br", "www.cebraspe.org.br", "cdn.cebraspe.org.br", "apis.cebraspe.org.br"],
    allowedPathPrefixes: ["/concursos/"],
  },
  // Calendário 2027 (29/11/2026): atos e notícias oficiais de órgãos e diários, só o caminho exato
  // de cada publicação. Conferidos no texto da própria fonte antes da carga.
  {
    id: "ministerio-fazenda",
    publisher: "Ministério da Fazenda",
    allowedHosts: ["www.gov.br"],
    allowedPathPrefixes: ["/fazenda/pt-br/assuntos/noticias/"],
    // gov.br responde 403 a HEAD e 200 a GET (conferido em 29/11/2026): exceção declarada, só status.
    headRestrictedGetFallback: true,
  },
  {
    id: "agu",
    publisher: "Advocacia-Geral da União",
    allowedHosts: ["www.gov.br"],
    allowedPathPrefixes: ["/agu/pt-br/comunicacao/noticias/"],
    headRestrictedGetFallback: true,
  },
  {
    id: "trt3",
    publisher: "Tribunal Regional do Trabalho da 3ª Região",
    allowedHosts: ["portal.trt3.jus.br"],
    allowedPathPrefixes: ["/internet/conheca-o-trt/comunicacao/noticias-institucionais/"],
  },
  {
    id: "pncp",
    publisher: "Portal Nacional de Contratações Públicas",
    allowedHosts: ["pncp.gov.br"],
    // O front (/app/) derrubava conexões em 29/11/2026; o registro oficial do contrato vem da API pública.
    allowedPathPrefixes: ["/app/contratos/", "/api/pncp/v1/orgaos/"],
  },
  {
    id: "doe-para",
    publisher: "Diário Oficial do Estado do Pará",
    allowedHosts: ["www.ioepa.com.br"],
    allowedPathPrefixes: ["/arquivos/"],
  },
  {
    id: "mprj",
    publisher: "Ministério Público do Estado do Rio de Janeiro",
    allowedHosts: ["www.mprj.mp.br"],
    allowedPathPrefixes: ["/documents/"],
  },
  {
    id: "dpe-rn",
    publisher: "Defensoria Pública do Estado do Rio Grande do Norte",
    allowedHosts: ["www.defensoria.rn.def.br"],
    allowedPathPrefixes: ["/media/dpe_doe/"],
  },
] as const;

export type OfficialOpportunitySourcePolicy =
  (typeof OFFICIAL_OPPORTUNITY_SOURCE_POLICIES)[number];
export type OfficialOpportunitySourceId = OfficialOpportunitySourcePolicy["id"];

export type ValidatedOfficialOpportunityUrl = Readonly<{
  sourceId: OfficialOpportunitySourceId;
  publisher: string;
  hostname: string;
  url: string;
}>;

export const OFFICIAL_DOCUMENT_AUTHORIZATION_SCOPE = "owner-approval-2026-09-01" as const;

export type OpportunitySourceMetadata = Readonly<{
  sourceId: OfficialOpportunitySourceId;
  publisher: string;
  url: string;
  hostname: string;
  /** GET só para fonte com exceção declarada (HEAD recusado); o conteúdo nunca é guardado. */
  requestMethod: "HEAD" | "GET";
  httpStatus: number;
  observedAt: string;
  contentType: string | null;
  contentLength: number | null;
  etag: string | null;
  lastModified: string | null;
  sourcePolicy: "metadata_only";
  sourceContentStored: false;
}>;

const METADATA_INPUT_KEYS = new Set([
  "sourceId",
  "url",
  "httpStatus",
  "observedAt",
  "contentType",
  "contentLength",
  "etag",
  "lastModified",
  "requestMethod",
]);

const ISO_INSTANT_PATTERN =
  /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,9})?(?:Z|[+-]\d{2}:\d{2})$/;

function isRecord(input: unknown): input is Record<string, unknown> {
  return typeof input === "object" && input !== null && !Array.isArray(input);
}

function normalizeOptionalMetadataText(value: unknown, field: string) {
  if (value === undefined || value === null || value === "") return null;
  if (typeof value !== "string") throw new Error(`${field} precisa ser texto.`);

  const normalized = value.trim();
  if (!normalized || normalized.length > 1_000) {
    throw new Error(`${field} possui tamanho inválido.`);
  }
  return normalized;
}

function normalizeObservedAt(value: unknown) {
  if (typeof value !== "string" || !ISO_INSTANT_PATTERN.test(value)) {
    throw new Error("observedAt precisa ser um instante ISO válido com fuso horário.");
  }

  const timestamp = Date.parse(value);
  if (!Number.isFinite(timestamp)) throw new Error("observedAt precisa ser um instante ISO válido.");
  if (timestamp > Date.now() + 5 * 60 * 1_000) {
    throw new Error("observedAt não pode estar no futuro.");
  }

  return new Date(timestamp).toISOString();
}

export function getOfficialOpportunitySourcePolicy(sourceId: string) {
  return (
    OFFICIAL_OPPORTUNITY_SOURCE_POLICIES.find((policy) => policy.id === sourceId) ?? null
  );
}

function urlMatchesPolicy(url: URL, policy: OfficialOpportunitySourcePolicy) {
  const hostname = url.hostname.toLowerCase();
  return (
    (policy.allowedHosts as readonly string[]).includes(hostname) &&
    (policy.allowedPathPrefixes.some((prefix) => url.pathname.startsWith(prefix)) ||
      ("allowedExactPaths" in policy && (policy.allowedExactPaths as readonly string[]).includes(url.pathname)))
  );
}

/**
 * Pure allowlist validation. It does not perform network access and intentionally
 * returns no page body or document bytes.
 */
export function parseOfficialOpportunitySourceUrl(
  input: string,
  expectedSourceId?: OfficialOpportunitySourceId,
): ValidatedOfficialOpportunityUrl {
  if (typeof input !== "string") throw new Error("Informe uma URL oficial válida.");

  let url: URL;
  try {
    url = new URL(input.trim());
  } catch {
    throw new Error("Informe uma URL oficial válida.");
  }

  if (
    url.protocol !== "https:" ||
    url.username ||
    url.password ||
    url.port ||
    !url.hostname
  ) {
    throw new Error(
      "A fonte precisa usar HTTPS público, porta padrão e não pode conter credenciais.",
    );
  }

  const policy = expectedSourceId
    ? getOfficialOpportunitySourcePolicy(expectedSourceId)
    : OFFICIAL_OPPORTUNITY_SOURCE_POLICIES.find((candidate) =>
        urlMatchesPolicy(url, candidate),
      );

  if (!policy || !urlMatchesPolicy(url, policy)) {
    throw new Error("A URL não pertence a uma origem oficial permitida para oportunidades.");
  }

  url.hash = "";
  return Object.freeze({
    sourceId: policy.id,
    publisher: policy.publisher,
    hostname: url.hostname.toLowerCase(),
    url: url.toString(),
  });
}

/**
 * Document assets may live outside the landing-page prefix (for example under
 * /sites/default/files), but they must stay on an exact host in the source registry.
 */
export function parseOfficialOpportunityDocumentUrl(
  input: string,
  expectedSourceId: OfficialOpportunitySourceId,
): ValidatedOfficialOpportunityUrl {
  if (typeof input !== "string") throw new Error("Informe uma URL de documento válida.");

  let url: URL;
  try {
    url = new URL(input.trim());
  } catch {
    throw new Error("Informe uma URL de documento válida.");
  }

  const policy = getOfficialOpportunitySourcePolicy(expectedSourceId);
  if (
    !policy ||
    url.protocol !== "https:" ||
    url.username ||
    url.password ||
    url.port ||
    !(policy.allowedHosts as readonly string[]).includes(url.hostname.toLowerCase())
  ) {
    throw new Error("O documento precisa permanecer na mesma origem oficial permitida.");
  }

  url.hash = "";
  return Object.freeze({
    sourceId: policy.id,
    publisher: policy.publisher,
    hostname: url.hostname.toLowerCase(),
    url: url.toString(),
  });
}

export function resolveOfficialOpportunityDocumentRedirect(
  currentUrl: string,
  location: string,
  expectedSourceId: OfficialOpportunitySourceId,
) {
  const current = parseOfficialOpportunityDocumentUrl(currentUrl, expectedSourceId);
  const redirected = new URL(location, current.url);
  return parseOfficialOpportunityDocumentUrl(redirected.toString(), expectedSourceId);
}

export function isOfficialOpportunitySourceUrl(
  input: string,
  expectedSourceId?: OfficialOpportunitySourceId,
) {
  try {
    parseOfficialOpportunitySourceUrl(input, expectedSourceId);
    return true;
  } catch {
    return false;
  }
}

export function resolveOfficialOpportunityRedirect(
  currentUrl: string,
  location: string,
  expectedSourceId: OfficialOpportunitySourceId,
) {
  const current = parseOfficialOpportunitySourceUrl(currentUrl, expectedSourceId);
  const redirected = new URL(location, current.url);
  return parseOfficialOpportunitySourceUrl(redirected.toString(), expectedSourceId);
}

/**
 * Accepts only response metadata from a HEAD check. Unknown keys are rejected so
 * callers cannot accidentally pass HTML, PDF bytes or any other source content.
 */
export function normalizeOpportunitySourceMetadata(input: unknown): OpportunitySourceMetadata {
  if (!isRecord(input)) throw new Error("Metadados da fonte inválidos.");

  const unknownKey = Object.keys(input).find((key) => !METADATA_INPUT_KEYS.has(key));
  if (unknownKey) {
    throw new Error(`O campo ${unknownKey} não é permitido em uma observação metadata-only.`);
  }

  if (typeof input.sourceId !== "string") throw new Error("sourceId é obrigatório.");
  const policy = getOfficialOpportunitySourcePolicy(input.sourceId);
  if (!policy) throw new Error("sourceId não pertence ao registro oficial.");
  if (typeof input.url !== "string") throw new Error("url é obrigatória.");

  const officialUrl = parseOfficialOpportunitySourceUrl(input.url, policy.id);
  if (!Number.isInteger(input.httpStatus) || Number(input.httpStatus) < 100 || Number(input.httpStatus) > 599) {
    throw new Error("httpStatus precisa estar entre 100 e 599.");
  }

  const contentLength = input.contentLength ?? null;
  if (
    contentLength !== null &&
    (!Number.isSafeInteger(contentLength) || Number(contentLength) < 0)
  ) {
    throw new Error("contentLength precisa ser um inteiro não negativo.");
  }

  return Object.freeze({
    ...officialUrl,
    requestMethod: input.requestMethod === "GET" && "headRestrictedGetFallback" in policy ? "GET" : "HEAD",
    httpStatus: Number(input.httpStatus),
    observedAt: normalizeObservedAt(input.observedAt),
    contentType: normalizeOptionalMetadataText(input.contentType, "contentType"),
    contentLength: contentLength === null ? null : Number(contentLength),
    etag: normalizeOptionalMetadataText(input.etag, "etag"),
    lastModified: normalizeOptionalMetadataText(input.lastModified, "lastModified"),
    sourcePolicy: "metadata_only",
    sourceContentStored: false,
  });
}
