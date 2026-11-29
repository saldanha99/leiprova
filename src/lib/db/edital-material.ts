import "server-only";

import { and, asc, eq, or, sql } from "drizzle-orm";

import { getDb } from "@/lib/db/client";
import { legalActs, legalArticles, legalVersions } from "@/lib/db/schema";
import type { MaterialTopic, MaterialWeek } from "@/lib/materials/pcrj-delegado-piloto";
import {
  alertsForArticle,
  alertsForText,
  answerKeyProblems,
  articleRangeLabel,
  balancedPositions,
  LETTERS,
  markRevoked,
  nearDuplicates,
  placeCorrect,
  questionProblems,
  type AuthoredQuestion,
  type MaterialTarget,
} from "@/lib/materials/quality";

export type RenderedQuestion = {
  key: string;
  stem: string;
  options: { letter: string; text: string; correct: boolean; rationale: string }[];
  correctLetter: string;
  basis: string;
  precedent: string | null;
  alerts: string[];
  topicTitle: string;
};
export type LoadedTopic = MaterialTopic & {
  sourceUrl: string | null;
  rangeLabel: string;
  articles: { ref: string; text: string; alerts: string[] }[];
  items: RenderedQuestion[];
};
export type LoadedMaterial = {
  weeks: { week: number; goal: string; topics: LoadedTopic[] }[];
  simulado: RenderedQuestion[];
  /** Portões de qualidade que falharam (o material não deve ser liberado com algum). */
  problems: string[];
};

type Plan = { target: MaterialTarget; weeks: readonly MaterialWeek[]; simulado: { questions: number } };

const articleNumber = sql<number>`(substring(${legalArticles.articleRef} from '([0-9]+)'))::int`;

export async function loadEditalMaterial(plan: Plan, authored: readonly AuthoredQuestion[]): Promise<LoadedMaterial> {
  const db = getDb();
  const problems: string[] = [];
  const topicTitle = new Map(plan.weeks.flatMap((week) => week.topics.map((topic) => [topic.id, topic.title] as const)));

  // Portões por questão (cargo/órgão, metadado interno, comentário em todas, letra no comentário).
  const valid = authored.filter((question) => {
    const found = questionProblems(question, plan.target);
    for (const problem of found) problems.push(`${question.key}: ${problem}`);
    if (!topicTitle.has(question.topic)) problems.push(`${question.key}: tema desconhecido ${question.topic}`);
    return !found.length && topicTitle.has(question.topic);
  });
  for (const [a, b] of nearDuplicates(valid)) problems.push(`duplicadas: ${a} x ${b}`);

  // Ordem do material: temas na ordem das semanas e, depois, o simulado. O gabarito é distribuído nessa ordem.
  const ordered = [
    ...plan.weeks.flatMap((week) => week.topics.flatMap((topic) => valid.filter((q) => q.topic === topic.id && q.purpose === "tema").slice(0, topic.questions))),
    ...valid.filter((q) => q.purpose === "simulado").slice(0, plan.simulado.questions),
  ];
  const positions = balancedPositions(ordered.length);
  const rendered = new Map<string, RenderedQuestion>();
  ordered.forEach((question, index) => {
    const options = placeCorrect(question.options, positions[index]).map((option, i) => ({ letter: LETTERS[i], ...option }));
    const alertText = [question.basis, ...question.options.map((option) => option.rationale)].join(" ");
    rendered.set(question.key, {
      key: question.key,
      stem: question.stem,
      options,
      correctLetter: options.find((option) => option.correct)!.letter,
      basis: question.basis,
      precedent: question.precedent,
      alerts: alertsForText(alertText).map((alert) => alert.text),
      topicTitle: topicTitle.get(question.topic)!,
    });
  });
  for (const problem of answerKeyProblems(ordered.map((question) => rendered.get(question.key)!.correctLetter))) problems.push(problem);

  const weeks = [];
  for (const week of plan.weeks) {
    const topics: LoadedTopic[] = [];
    for (const topic of week.topics) {
      const articles = await db
        .select({ ref: legalArticles.articleRef, text: legalArticles.literalText, sourceUrl: legalVersions.sourceUrl })
        .from(legalArticles)
        .innerJoin(legalVersions, and(eq(legalVersions.id, legalArticles.legalVersionId), eq(legalVersions.status, "current")))
        .innerJoin(legalActs, eq(legalActs.id, legalVersions.legalActId))
        .where(and(
          eq(legalActs.slug, topic.law.slug),
          or(...topic.law.ranges.map(([from, to]) => sql`${articleNumber} between ${from} and ${to}`)),
        ))
        .orderBy(asc(legalArticles.id));
      const items = ordered.filter((q) => q.topic === topic.id && q.purpose === "tema").map((q) => rendered.get(q.key)!);
      if (items.length < topic.questions) problems.push(`${topic.id}: ${items.length} de ${topic.questions} questões válidas`);
      topics.push({
        ...topic,
        sourceUrl: articles[0]?.sourceUrl ?? null,
        rangeLabel: articleRangeLabel(articles.map((article) => article.ref)),
        articles: articles.map((article) => ({
          ref: article.ref,
          text: markRevoked(article.text),
          alerts: alertsForArticle(topic.law.slug, article.ref).map((alert) => `${alert.provision ? `${alert.provision}: ` : ""}${alert.text}`),
        })),
        items,
      });
    }
    weeks.push({ week: week.week, goal: week.goal, topics });
  }
  const simulado = ordered.filter((q) => q.purpose === "simulado").map((q) => rendered.get(q.key)!);
  if (simulado.length < plan.simulado.questions) problems.push(`simulado: ${simulado.length} de ${plan.simulado.questions} questões válidas`);
  return { weeks, simulado, problems };
}
