/**
 * Portões de qualidade do "Material direcionado por edital" (29/11/2026, depois do bloqueio do Revisor no piloto
 * PC-RJ Delegado). Valem para qualquer material: cargo e órgão certos, alertas de dispositivos afastados pelo STF
 * ou não recepcionados, revogados marcados, nada interno no texto do aluno, comentário em todas as alternativas,
 * sem duplicatas e gabarito equilibrado. Funções puras, testadas em tests/edital-material-quality.test.ts.
 */

// ── Alertas jurídicos por dispositivo ────────────────────────────────────────

export type LegalAlert = {
  lawSlug: string;
  /** Rótulo do artigo como está no acervo ("Art. 21"). */
  articleRef: string;
  /** Trecho afetado, quando não é o artigo inteiro ("§ 4º"). */
  provision: string | null;
  kind: "nao_recepcionado" | "inconstitucional" | "interpretacao_conforme" | "eficacia_suspensa";
  text: string;
  /** Como a questão cita o dispositivo (campo basis/comentário), para levar o alerta também à questão. */
  citation: RegExp;
};

export const LEGAL_ALERTS: readonly LegalAlert[] = [
  {
    lawSlug: "codigo-processo-penal",
    articleRef: "Art. 21",
    provision: null,
    kind: "nao_recepcionado",
    text: "Não recepcionado pela Constituição de 1988: a CF veda a incomunicabilidade do preso (Art. 136, § 3º, IV).",
    citation: /\bCPP\b[^.;]*\bArt\.?\s*21\b/iu,
  },
  {
    lawSlug: "codigo-processo-penal",
    articleRef: "Art. 310",
    provision: "§ 4º",
    kind: "interpretacao_conforme",
    text: "Interpretação conforme do STF (ADIs 6.298, 6.299, 6.300 e 6.305): o fim do prazo sem audiência de custódia não gera relaxamento automático; o juiz avalia se cabe prorrogação excepcional ou videoconferência, sem prejuízo da decretação imediata da preventiva.",
    citation: /\bArt\.?\s*310\b[^.;]*§\s*4/iu,
  },
  {
    lawSlug: "lei-crimes-hediondos-1990",
    articleRef: "Art. 2º",
    provision: "§ 1º",
    kind: "inconstitucional",
    text: "Inconstitucional quanto ao regime inicial fechado obrigatório (STF, HC 111.840): o regime inicial segue o Art. 33 do Código Penal.",
    citation: /(8\.072|hediond)[^.;]*Art\.?\s*2º?[^.;]*§\s*1/iu,
  },
  {
    lawSlug: "lei-drogas-2006",
    articleRef: "Art. 33",
    provision: "§ 4º",
    kind: "eficacia_suspensa",
    text: "A expressão \"vedada a conversão em penas restritivas de direitos\" teve a execução suspensa pela Resolução do Senado nº 5/2012 (STF, HC 97.256). O tráfico privilegiado não é hediondo (STF, HC 118.533; LEP, Art. 112, § 5º).",
    citation: /(11\.343|drogas)[^.;]*Art\.?\s*33[^.;]*§\s*4/iu,
  },
  {
    lawSlug: "lei-improbidade-administrativa-1992",
    articleRef: "Art. 12",
    provision: "§§ 1º e 10",
    kind: "eficacia_suspensa",
    text: "Eficácia dos §§ 1º e 10 suspensa por decisão cautelar do STF na ADI 7.236 (confira o andamento do processo).",
    citation: /(8\.429|improbidade)[^.;]*Art\.?\s*12[^.;]*§\s*(1º|10)/iu,
  },
];

export const alertsForArticle = (lawSlug: string, articleRef: string) =>
  LEGAL_ALERTS.filter((alert) => alert.lawSlug === lawSlug && alert.articleRef === articleRef);

export const alertsForText = (text: string) => LEGAL_ALERTS.filter((alert) => alert.citation.test(text));

/** Dispositivo revogado aparece no acervo só com o rótulo ("§ 2º"): sai com "(Revogado)". */
export function markRevoked(literal: string) {
  return literal
    .split("\n")
    .map((line) => (/^\s*(§\s*\d+[ºo°]?|Parágrafo único\.?|[IVXLC]+\s*[-–]|[a-z]\))\s*$/u.test(line) ? `${line.trimEnd()} (Revogado)` : line))
    .join("\n");
}

// ── Cargo e órgão do material ────────────────────────────────────────────────

export type MaterialTarget = {
  /** Cargo do material; menções a ele são permitidas. */
  role: RegExp;
  /** Órgão do material ("PC-RJ", "Polícia Civil do Estado do Rio de Janeiro"). */
  institution: RegExp;
};

const OTHER_ROLES = [
  /\bOficial\s+Investigador/iu, /\bInvestigador\s+de\s+Pol[íi]cia/iu, /\bEscriv[ãa]o\b/iu, /\bInspetor\b/iu,
  /\bPapiloscopista\b/iu, /\bAgente\s+de\s+Pol[íi]cia\b/iu, /\bAgente\s+Penitenci[áa]rio\b/iu, /\bPolicial\s+Penal\b/iu,
  /\bAnalista\s+(Judici[áa]rio|Jur[íi]dico|Legislativo)\b/iu, /\bT[ée]cnico\s+Judici[áa]rio\b/iu, /\bAuditor\b/iu,
];
const INSTITUTION = /\b(PC-?[A-Z]{2}|PJC-?[A-Z]{2}|Pol[íi]cia\s+Civil\s+d[oae]\s+(?:Estado\s+d[oae]\s+)?[A-ZÁÉÍÓÚÂÊÔÃÕ][\p{L}]+(?:\s+d[oae]\s+[A-Z][\p{L}]+)?)/gu;

/** Menções a outro cargo ou órgão (o material não pode herdar texto de outra preparação). */
export function otherContestMentions(text: string, target: MaterialTarget): string[] {
  const found: string[] = [];
  for (const pattern of OTHER_ROLES) {
    const match = pattern.exec(text);
    if (match && !target.role.test(match[0])) found.push(match[0]);
  }
  for (const match of text.matchAll(INSTITUTION)) if (!target.institution.test(match[0])) found.push(match[0]);
  return [...new Set(found)];
}

// ── Texto do aluno ───────────────────────────────────────────────────────────

const INTERNAL = [
  /\bartigo\s+\d{3,}\b/iu, /\bvers[ãa]o\s+\d+\b/iu, /\bID\s*[:#]?\s*\d+/u, /\bpacote\b/iu, /\bacervo\b/iu,
  /\bURL\s+oficial\b/iu, /\b(legal_article|question_id|source_url|publicId)\b/iu, /\buuid\b/iu,
];
export const internalLeaks = (text: string) => INTERNAL.flatMap((pattern) => (pattern.exec(text)?.[0] ? [pattern.exec(text)![0]] : []));

/** Comentário que aponta letra deixa de valer quando a ordem das alternativas muda. */
export const citesLetter = (text: string) => /\b(alternativa|letra|op[çc][ãa]o|item)\s+["“(]?[A-E]\b/iu.test(text);

export const isLiteralGap = (stem: string) => /_{3,}|\bcomplete\b|\blacuna\b/iu.test(stem);

// ── Questões ─────────────────────────────────────────────────────────────────

export type AuthoredOption = { text: string; correct: boolean; rationale: string };
export type AuthoredQuestion = {
  key: string;
  topic: string;
  purpose: "tema" | "simulado";
  stem: string;
  options: AuthoredOption[];
  basis: string;
  precedent: string | null;
};

export function questionProblems(question: AuthoredQuestion, target: MaterialTarget): string[] {
  const problems: string[] = [];
  if (question.options.length !== 5) problems.push("precisa de 5 alternativas");
  if (question.options.filter((option) => option.correct).length !== 1) problems.push("precisa de exatamente 1 correta");
  if (question.options.some((option) => option.rationale.trim().length < 25)) problems.push("toda alternativa precisa de comentário");
  const all = [question.stem, question.basis, question.precedent ?? "", ...question.options.flatMap((option) => [option.text, option.rationale])].join("\n");
  for (const mention of otherContestMentions(all, target)) problems.push(`outro cargo/órgão: ${mention}`);
  for (const leak of internalLeaks(all)) problems.push(`metadado interno: ${leak}`);
  if (question.options.some((option) => citesLetter(option.rationale))) problems.push("comentário cita letra");
  return problems;
}

const words = (text: string) =>
  new Set(text.normalize("NFD").replace(/[̀-ͯ]/gu, "").toLowerCase().split(/[^a-z0-9]+/u).filter((word) => word.length > 3));

/** Pares quase iguais (mesmo enunciado + mesma resposta), dentro do material inteiro. */
export function nearDuplicates(questions: readonly AuthoredQuestion[], threshold = 0.6): [string, string][] {
  const sets = questions.map((question) => ({ key: question.key, set: words(`${question.stem} ${question.options.find((option) => option.correct)?.text ?? ""}`) }));
  const pairs: [string, string][] = [];
  for (let i = 0; i < sets.length; i += 1) {
    for (let j = i + 1; j < sets.length; j += 1) {
      const a = sets[i].set;
      const b = sets[j].set;
      const inter = [...a].filter((word) => b.has(word)).length;
      const union = new Set([...a, ...b]).size || 1;
      if (inter / union >= threshold) pairs.push([sets[i].key, sets[j].key]);
    }
  }
  return pairs;
}

// ── Gabarito equilibrado ─────────────────────────────────────────────────────

export const LETTERS = ["A", "B", "C", "D", "E"] as const;

/**
 * Posição da correta em cada questão: blocos de 5 com as 5 letras (ordem do bloco embaralhada por semente fixa),
 * sem 3 iguais seguidas. As erradas mantêm a ordem relativa. Determinístico: o PDF sai igual a cada geração.
 */
export function balancedPositions(count: number, seed = 20261129): number[] {
  let state = seed >>> 0;
  const next = () => {
    state = (state * 1664525 + 1013904223) >>> 0;
    return state / 2 ** 32;
  };
  const positions: number[] = [];
  while (positions.length < count) {
    const block = [0, 1, 2, 3, 4];
    for (let i = block.length - 1; i > 0; i -= 1) {
      const j = Math.floor(next() * (i + 1));
      [block[i], block[j]] = [block[j], block[i]];
    }
    // Evita 3 iguais seguidas na emenda entre blocos.
    const tail = positions.slice(-2);
    if (tail.length === 2 && tail[0] === tail[1] && block[0] === tail[1]) [block[0], block[1]] = [block[1], block[0]];
    positions.push(...block);
  }
  return positions.slice(0, count);
}

export function placeCorrect<T extends { correct: boolean }>(options: readonly T[], position: number): T[] {
  const correct = options.find((option) => option.correct)!;
  const wrong = options.filter((option) => !option.correct);
  return [...wrong.slice(0, position), correct, ...wrong.slice(position)];
}

export function answerKeyProblems(letters: readonly string[]): string[] {
  const problems: string[] = [];
  const share = (letter: string) => letters.filter((item) => item === letter).length / Math.max(1, letters.length);
  for (const letter of LETTERS) if (share(letter) > 0.26) problems.push(`gabarito concentrado em ${letter} (${Math.round(share(letter) * 100)}%)`);
  for (let i = 2; i < letters.length; i += 1) if (letters[i] === letters[i - 1] && letters[i] === letters[i - 2]) problems.push(`três ${letters[i]} seguidas na posição ${i + 1}`);
  return problems;
}

// ── Formatação ───────────────────────────────────────────────────────────────

export const plural = (count: number, singular: string, pluralForm: string) => `${count} ${count === 1 ? singular : pluralForm}`;

/** "Art. 5º", "Arts. 18 a 24-A" a partir dos rótulos do acervo. */
export function articleRangeLabel(refs: readonly string[]) {
  const clean = refs.map((ref) => ref.replace(/^Art\.\s*/u, ""));
  if (!clean.length) return "";
  if (clean.length === 1) return `Art. ${clean[0]}`;
  return `Arts. ${clean[0]} a ${clean[clean.length - 1]}`;
}
