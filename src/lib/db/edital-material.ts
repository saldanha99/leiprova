import "server-only";

import { and, asc, eq, inArray, sql } from "drizzle-orm";

import { getDb } from "@/lib/db/client";
import { legalActs, legalArticles, legalVersions, questionOptions, questions } from "@/lib/db/schema";
import type { MaterialTopic, MaterialWeek } from "@/lib/materials/pcrj-delegado-piloto";

export type MaterialQuestion = {
  id: number;
  prompt: string;
  explanation: string;
  articleRef: string;
  options: { key: string; text: string; correct: boolean }[];
};
export type LoadedTopic = MaterialTopic & {
  sourceUrl: string | null;
  articles: { ref: string; text: string }[];
  items: MaterialQuestion[];
};
export type LoadedMaterial = { weeks: { week: number; goal: string; topics: LoadedTopic[] }[]; simulado: (MaterialQuestion & { topic: string })[] };

const articleNumber = sql<number>`(substring(${legalArticles.articleRef} from '([0-9]+)'))::int`;

/** Questões válidas para material: revisadas, com comentário e exatamente uma alternativa correta. */
async function candidateQuestions(articleIds: number[]) {
  if (!articleIds.length) return [];
  const db = getDb();
  const rows = await db
    .select({ id: questions.id, prompt: questions.prompt, explanation: questions.explanation, articleId: questions.legalArticleId })
    .from(questions)
    .where(and(inArray(questions.legalArticleId, articleIds), eq(questions.editorialStatus, "reviewed"), sql`length(coalesce(${questions.explanation}, '')) > 60`))
    .orderBy(asc(questions.id))
    .limit(400);
  if (!rows.length) return [];
  const options = await db
    .select({ questionId: questionOptions.questionId, key: questionOptions.optionKey, text: questionOptions.text, correct: questionOptions.isCorrect, order: questionOptions.sortOrder })
    .from(questionOptions)
    .where(inArray(questionOptions.questionId, rows.map((row) => row.id)))
    .orderBy(asc(questionOptions.questionId), asc(questionOptions.sortOrder));
  return rows
    .map((row) => ({ ...row, options: options.filter((option) => option.questionId === row.id) }))
    .filter((row) => row.options.length >= 4 && row.options.filter((option) => option.correct).length === 1);
}

/** Uma questão por artigo, em rodízio, até completar: o material cobre a faixa inteira, não um artigo só. */
function spread<T extends { articleId: number | null; id: number }>(rows: T[], count: number, used: Set<number>) {
  const byArticle = new Map<number, T[]>();
  for (const row of rows) if (!used.has(row.id) && row.articleId) byArticle.set(row.articleId, [...(byArticle.get(row.articleId) ?? []), row]);
  const picked: T[] = [];
  const queues = [...byArticle.values()];
  for (let round = 0; picked.length < count && queues.some((queue) => queue.length > round); round += 1) {
    for (const queue of queues) {
      if (picked.length >= count) break;
      const row = queue[round];
      if (row) picked.push(row);
    }
  }
  for (const row of picked) used.add(row.id);
  return picked;
}

export async function loadEditalMaterial(plan: { weeks: readonly MaterialWeek[]; simulado: { questions: number } }): Promise<LoadedMaterial> {
  const db = getDb();
  const used = new Set<number>();
  const leftovers: { topic: string; rows: Awaited<ReturnType<typeof candidateQuestions>>; refs: Map<number, string> }[] = [];
  const weeks = [];
  for (const week of plan.weeks) {
    const topics: LoadedTopic[] = [];
    for (const topic of week.topics) {
      const articles = await db
        .select({ id: legalArticles.id, ref: legalArticles.articleRef, text: legalArticles.literalText, sourceUrl: legalVersions.sourceUrl })
        .from(legalArticles)
        .innerJoin(legalVersions, and(eq(legalVersions.id, legalArticles.legalVersionId), eq(legalVersions.status, "current")))
        .innerJoin(legalActs, eq(legalActs.id, legalVersions.legalActId))
        .where(and(eq(legalActs.slug, topic.law.slug), sql`${articleNumber} between ${topic.law.from} and ${topic.law.to}`))
        .orderBy(asc(legalArticles.id));
      const refs = new Map(articles.map((article) => [article.id, article.ref]));
      const rows = await candidateQuestions(articles.map((article) => article.id));
      const picked = spread(rows, topic.questions, used);
      leftovers.push({ topic: topic.title, rows, refs });
      topics.push({
        ...topic,
        sourceUrl: articles[0]?.sourceUrl ?? null,
        articles: articles.map((article) => ({ ref: article.ref, text: article.text })),
        items: picked.map((row) => ({
          id: row.id, prompt: row.prompt, explanation: row.explanation ?? "", articleRef: refs.get(row.articleId ?? 0) ?? "",
          options: row.options.map((option) => ({ key: option.key, text: option.text, correct: option.correct })),
        })),
      });
    }
    weeks.push({ week: week.week, goal: week.goal, topics });
  }
  // Simulado: questões ainda não usadas, distribuídas entre os temas das quatro semanas.
  const simulado: LoadedMaterial["simulado"] = [];
  const perTopic = Math.ceil(plan.simulado.questions / Math.max(1, leftovers.length));
  for (const item of leftovers) {
    for (const row of spread(item.rows, perTopic, used)) {
      if (simulado.length >= plan.simulado.questions) break;
      simulado.push({
        id: row.id, topic: item.topic, prompt: row.prompt, explanation: row.explanation ?? "", articleRef: item.refs.get(row.articleId ?? 0) ?? "",
        options: row.options.map((option) => ({ key: option.key, text: option.text, correct: option.correct })),
      });
    }
  }
  return { weeks, simulado };
}
