import "server-only";

import { and, eq, inArray } from "drizzle-orm";

import { catalogContestPath, getCatalogContest } from "@/lib/commerce/catalog";
import { getDb } from "@/lib/db/client";
import {
  contestCategories,
  contestOpportunities,
  contestStoreProducts,
  opportunitySourceDocuments,
  opportunityStageEvents,
  quizCareerTracks,
} from "@/lib/db/schema";
import { isOpportunityFreshForPublicCatalog, saoPauloCalendarDate } from "@/lib/opportunities/catalog-policy";
import {
  acronymKey,
  belongsToCalendar,
  buildTimeline,
  CALENDAR_NOTICE_STAGES,
  CALENDAR_PRE_NOTICE_STAGES,
  stageFilterOf,
  type TimelineStep,
} from "@/lib/opportunities/calendar-2027";

export type CalendarEntry = {
  id: number;
  publicId: string;
  title: string;
  summary: string;
  institutionAcronym: string;
  roleName: string;
  jurisdictionCode: string;
  categorySlug: string;
  categoryName: string;
  careerName: string;
  lifecycleStatus: string;
  stageFilter: string | null;
  officialUrl: string | null;
  statusAsOf: string;
  examDate: string | null;
  timeline: TimelineStep[];
  preparation: { href: string; label: string } | null;
};

/** Concursos de 2027: revisados, frescos para o catálogo e com etapa antes da prova. */
export async function listCalendar2027(referenceDate = new Date()): Promise<CalendarEntry[]> {
  const db = getDb();
  const today = saoPauloCalendarDate(referenceDate);
  const rows = await db
    .select({
      id: contestOpportunities.id,
      publicId: contestOpportunities.publicId,
      title: contestOpportunities.title,
      summary: contestOpportunities.summary,
      institutionAcronym: contestOpportunities.institutionAcronym,
      roleName: contestOpportunities.roleName,
      jurisdictionCode: contestOpportunities.jurisdictionCode,
      careerTrackId: contestOpportunities.careerTrackId,
      lifecycleStatus: contestOpportunities.lifecycleStatus,
      statusAsOf: contestOpportunities.statusAsOf,
      registrationEndsAt: contestOpportunities.registrationEndsAt,
      examDate: contestOpportunities.examDate,
      officialUrl: contestOpportunities.officialUrl,
      categorySlug: contestCategories.slug,
      categoryName: contestCategories.name,
      careerName: quizCareerTracks.name,
    })
    .from(contestOpportunities)
    .innerJoin(contestCategories, eq(contestCategories.id, contestOpportunities.categoryId))
    .innerJoin(quizCareerTracks, eq(quizCareerTracks.id, contestOpportunities.careerTrackId))
    .where(and(
      eq(contestOpportunities.editorialStatus, "reviewed"),
      inArray(contestOpportunities.lifecycleStatus, [...CALENDAR_PRE_NOTICE_STAGES, ...CALENDAR_NOTICE_STAGES]),
    ));
  const selected = rows.filter((row) => belongsToCalendar(row) && isOpportunityFreshForPublicCatalog(row, today));
  if (!selected.length) return [];

  const ids = selected.map((row) => row.id);
  const events = await db
    .select({
      opportunityId: opportunityStageEvents.opportunityId,
      stage: opportunityStageEvents.stage,
      occurredOn: opportunityStageEvents.occurredOn,
      sourceUrl: opportunitySourceDocuments.sourceUrl,
    })
    .from(opportunityStageEvents)
    .innerJoin(opportunitySourceDocuments, eq(opportunitySourceDocuments.id, opportunityStageEvents.sourceDocumentId))
    .where(and(inArray(opportunityStageEvents.opportunityId, ids), eq(opportunityStageEvents.status, "reviewed")));

  // Preparação: o produto liberado do próprio concurso; senão, o treino histórico do mesmo órgão e carreira.
  const products = await db
    .select({
      slug: contestStoreProducts.slug,
      opportunityId: contestStoreProducts.opportunityId,
      preparationMode: contestStoreProducts.preparationMode,
      institutionAcronym: contestOpportunities.institutionAcronym,
      careerTrackId: contestOpportunities.careerTrackId,
    })
    .from(contestStoreProducts)
    .innerJoin(contestOpportunities, eq(contestOpportunities.id, contestStoreProducts.opportunityId))
    .where(eq(contestStoreProducts.status, "released"));
  const pathOf = (slug: string) => {
    const catalog = getCatalogContest(slug);
    return catalog ? catalogContestPath(catalog) : null;
  };

  return selected
    .map((row) => {
      const own = products.filter((product) => product.opportunityId === row.id);
      const related = products.filter((product) => product.opportunityId !== row.id &&
        acronymKey(product.institutionAcronym) === acronymKey(row.institutionAcronym) && product.careerTrackId === row.careerTrackId);
      const pick = own.length === 1 ? own[0] : !own.length && related.length === 1 ? related[0] : null;
      const href = pick ? pathOf(pick.slug) : null;
      return {
        id: row.id,
        publicId: row.publicId,
        title: row.title,
        summary: row.summary,
        institutionAcronym: row.institutionAcronym,
        roleName: row.roleName,
        jurisdictionCode: row.jurisdictionCode,
        categorySlug: row.categorySlug,
        categoryName: row.categoryName,
        careerName: row.careerName,
        lifecycleStatus: row.lifecycleStatus,
        stageFilter: stageFilterOf(row.lifecycleStatus),
        officialUrl: row.officialUrl,
        statusAsOf: row.statusAsOf,
        examDate: row.examDate,
        timeline: buildTimeline(row.lifecycleStatus, events.filter((event) => event.opportunityId === row.id)),
        preparation: href && pick
          ? { href, label: pick.opportunityId === row.id ? "Começar a preparação" : "Treinar pelo último edital" }
          : null,
      };
    })
    .sort((a, b) => a.categoryName.localeCompare(b.categoryName, "pt-BR") || a.institutionAcronym.localeCompare(b.institutionAcronym, "pt-BR"));
}
