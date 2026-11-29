/**
 * Calendário 2027 (29/11/2026): o Guardião move o concurso de etapa e o aluno recebe o aviso.
 * 1) propor: descoberta oficial que casa com um concurso do calendário vira documento + etapa pendentes;
 * 2) revisar: fonte em host oficial e no ar → aprovada pela autorização permanente (owner_standing_authorization);
 *    pré-edital também avança a etapa do concurso; edital fica para completar as datas (a vigia avisa);
 * 3) avisar: 1 e-mail por concurso seguido por etapa (pré-edital, edital), com link de descadastro.
 * Nunca há data inventada: etapa vinda de descoberta entra sem data ("sem data oficial").
 */
import { randomUUID } from "node:crypto";

import { and, eq, gte, inArray, isNull, sql } from "drizzle-orm";
import type { PostgresJsDatabase } from "drizzle-orm/postgres-js";

import type * as schema from "@/lib/db/schema";
import {
  contestOpportunities,
  editorialAgentWork,
  opportunityFollows,
  opportunitySourceDocuments,
  opportunityStageAlerts,
  opportunityStageEvents,
  users,
} from "@/lib/db/schema";
import { CALENDAR_PRE_NOTICE_STAGES, CALENDAR_TIMELINE } from "@/lib/opportunities/calendar-2027";
import { parseOfficialOpportunitySourceUrl } from "@/lib/opportunities/source-monitor-policy";

type Db = PostgresJsDatabase<typeof schema>;

export const STAGE_REVIEW_REFERENCE = "owner-standing-authorization:2026-10-12:calendar-2027";
export type AlertStage = "pre_notice" | "notice_published";

// ── Regras puras ──────────────────────────────────────────────────────────────

export type DiscoveryItem = { url?: string; kind?: string; title?: string; role?: string; jurisdiction?: string; observedAt?: string };
export type CalendarTarget = { id: number; institutionAcronym: string; jurisdictionCode: string; lifecycleStatus: string; knownUrls: readonly string[] };

const compact = (value: string) => value.normalize("NFD").replace(/[^A-Za-z0-9]/gu, "").toLowerCase();

/** Etapa que a descoberta comprova: edital → edital publicado; aviso/autorização → pré-edital. */
export function stageOfDiscovery(kind: string | undefined): AlertStage | null {
  if (kind === "notice") return "notice_published";
  if (kind === "announcement" || kind === "authorization") return "pre_notice";
  return null;
}

const stageIndex = (stage: string) =>
  CALENDAR_TIMELINE.indexOf((stage === "registration_closed" ? "registration_open" : stage) as (typeof CALENDAR_TIMELINE)[number]);

/**
 * Casa a descoberta com UM concurso do calendário: sigla do órgão no título/URL, mesma UF,
 * URL nova, fonte oficial pela política e etapa à frente da atual. Ambíguo (2+) = nenhum.
 */
export function matchDiscovery(
  item: DiscoveryItem,
  targets: readonly CalendarTarget[],
  /** URLs que já são fonte de QUALQUER concurso: edital já cadastrado em outra edição não é etapa nova. */
  globallyKnown: ReadonlySet<string> = new Set(),
): { target: CalendarTarget; stage: AlertStage; url: string } | null {
  const stage = stageOfDiscovery(item.kind);
  if (!stage || !item.url) return null;
  let url: string;
  try {
    url = parseOfficialOpportunitySourceUrl(item.url).url;
  } catch {
    return null;
  }
  const urlKey = (value: string) => value.replace(/\/$/u, "").toLowerCase();
  if (globallyKnown.has(urlKey(url))) return null;
  const text = compact(`${item.title ?? ""} ${item.role ?? ""} ${url}`);
  const hits = targets.filter((target) => {
    const acronym = compact(target.institutionAcronym);
    if (acronym.length < 3 || !text.includes(acronym)) return false;
    if (item.jurisdiction && target.jurisdictionCode !== "BR" && item.jurisdiction.toUpperCase() !== target.jurisdictionCode) return false;
    if (target.knownUrls.some((known) => known.replace(/\/$/u, "").toLowerCase() === url.replace(/\/$/u, "").toLowerCase())) return false;
    return stageIndex(stage) > stageIndex(target.lifecycleStatus);
  });
  return hits.length === 1 ? { target: hits[0], stage, url } : null;
}

/** E-mail do aviso (texto e HTML simples), sempre com o link de descadastro. */
export function stageAlertEmail(input: { stage: AlertStage; title: string; occurredOn: string | null; sourceUrl: string; calendarUrl: string; unsubscribeUrl: string }) {
  const what = input.stage === "notice_published" ? "saiu o edital" : "saiu o pré-edital";
  const when = input.occurredOn ? ` (${input.occurredOn.split("-").reverse().join("/")})` : "";
  const subject = `${input.title}: ${what}`;
  const text = [
    `Olá! ${capitalize(what)} de ${input.title}${when}.`,
    `Fonte oficial: ${input.sourceUrl}`,
    `Etapas e preparação: ${input.calendarUrl}`,
    "",
    `Você recebe este aviso porque segue este concurso no Edital Lei Seca. Para não receber mais: ${input.unsubscribeUrl}`,
  ].join("\n");
  const html = `<p>Olá! <strong>${escapeHtml(capitalize(what))}</strong> de ${escapeHtml(input.title)}${escapeHtml(when)}.</p>`
    + `<p><a href="${escapeHtml(input.sourceUrl)}">Fonte oficial</a> · <a href="${escapeHtml(input.calendarUrl)}">Etapas e preparação</a></p>`
    + `<p style="font-size:12px;color:#666">Você recebe este aviso porque segue este concurso no Edital Lei Seca. `
    + `<a href="${escapeHtml(input.unsubscribeUrl)}">Não quero mais receber avisos deste concurso</a>.</p>`;
  return { subject, text, html };
}

const capitalize = (value: string) => value.charAt(0).toUpperCase() + value.slice(1);
const escapeHtml = (value: string) => value.replace(/[&<>"']/gu, (char) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[char]!);

// ── Passos com banco (rodam na automação editorial, papel do aplicativo) ─────

/** 1) Propostas a partir das descobertas do Guardião dos últimos `days` dias. */
export async function proposeStagesFromDiscoveries(db: Db, checkSource: (url: string) => Promise<number>, now = new Date(), days = 14) {
  const targets = await db
    .select({
      id: contestOpportunities.id,
      institutionAcronym: contestOpportunities.institutionAcronym,
      jurisdictionCode: contestOpportunities.jurisdictionCode,
      lifecycleStatus: contestOpportunities.lifecycleStatus,
      title: contestOpportunities.title,
    })
    .from(contestOpportunities)
    .where(and(eq(contestOpportunities.editorialStatus, "reviewed"), inArray(contestOpportunities.lifecycleStatus, [...CALENDAR_PRE_NOTICE_STAGES])));
  if (!targets.length) return { discoveries: 0, proposed: 0 };
  const known = await db
    .select({ opportunityId: opportunitySourceDocuments.opportunityId, url: opportunitySourceDocuments.sourceUrl })
    .from(opportunitySourceDocuments);
  const globallyKnown = new Set(known.map((row) => row.url.replace(/\/$/u, "").toLowerCase()));
  const calendar: CalendarTarget[] = targets.map((target) => ({
    ...target,
    knownUrls: known.filter((row) => row.opportunityId === target.id).map((row) => row.url),
  }));
  const work = await db
    .select({ jobKey: editorialAgentWork.jobKey, result: editorialAgentWork.result })
    .from(editorialAgentWork)
    .where(and(eq(editorialAgentWork.kind, "discovery"), gte(editorialAgentWork.updatedAt, new Date(now.getTime() - days * 86_400_000))));

  let discoveries = 0;
  let proposed = 0;
  for (const row of work) {
    const items = (row.result as { discoveries?: unknown } | null)?.discoveries;
    if (!Array.isArray(items)) continue;
    for (const raw of items) {
      discoveries += 1;
      const match = matchDiscovery(raw as DiscoveryItem, calendar, globallyKnown);
      if (!match) continue;
      const httpStatus = await checkSource(match.url).catch(() => 0);
      if (httpStatus < 200 || httpStatus >= 400) continue;
      const host = new URL(match.url).hostname;
      const target = targets.find((item) => item.id === match.target.id)!;
      const [document] = await db
        .insert(opportunitySourceDocuments)
        .values({
          publicId: randomUUID(),
          opportunityId: match.target.id,
          documentType: match.stage === "notice_published" ? "notice" : "official_announcement",
          title: `${target.title} — ${match.stage === "notice_published" ? "edital" : "pré-edital"} (Guardião)`,
          sourceUrl: match.url,
          sourceHost: host,
          httpStatus,
          observedAt: now,
          lastSeenAt: now,
        })
        .onConflictDoNothing()
        .returning({ id: opportunitySourceDocuments.id });
      if (!document) continue;
      const inserted = await db
        .insert(opportunityStageEvents)
        .values({
          opportunityId: match.target.id,
          stage: match.stage,
          occurredOn: null,
          sourceDocumentId: document.id,
          detectedBy: "guardian_discovery",
          proposalReference: row.jobKey.slice(0, 160),
        })
        .onConflictDoNothing()
        .returning({ id: opportunityStageEvents.id });
      proposed += inserted.length;
      match.target.knownUrls = [...match.target.knownUrls, match.url];
      globallyKnown.add(match.url.replace(/\/$/u, "").toLowerCase());
    }
  }
  return { discoveries, proposed };
}

/** 2) Revisão automática autorizada: fonte oficial no ar → documento e etapa aprovados. */
export async function reviewProposedStages(
  db: Db,
  ownerUserId: number,
  checkSource: (url: string) => Promise<number>,
  now = new Date(),
) {
  const pending = await db
    .select({
      id: opportunityStageEvents.id,
      opportunityId: opportunityStageEvents.opportunityId,
      stage: opportunityStageEvents.stage,
      sourceDocumentId: opportunityStageEvents.sourceDocumentId,
      sourceUrl: opportunitySourceDocuments.sourceUrl,
      sourceStatus: opportunitySourceDocuments.status,
      lifecycleStatus: contestOpportunities.lifecycleStatus,
    })
    .from(opportunityStageEvents)
    .innerJoin(opportunitySourceDocuments, eq(opportunitySourceDocuments.id, opportunityStageEvents.sourceDocumentId))
    .innerJoin(contestOpportunities, eq(contestOpportunities.id, opportunityStageEvents.opportunityId))
    .where(eq(opportunityStageEvents.status, "pending_review"));

  let reviewed = 0;
  let advanced = 0;
  let blocked = 0;
  for (const event of pending) {
    let status = 0;
    try {
      parseOfficialOpportunitySourceUrl(event.sourceUrl);
      status = await checkSource(event.sourceUrl);
    } catch {
      status = 0;
    }
    if (status < 200 || status >= 400) {
      blocked += 1;
      continue;
    }
    await db.transaction(async (tx) => {
      if (event.sourceStatus !== "approved") {
        await tx
          .update(opportunitySourceDocuments)
          .set({ status: "approved", httpStatus: status, reviewedByUserId: ownerUserId, reviewedAt: now, reviewNotes: STAGE_REVIEW_REFERENCE })
          .where(eq(opportunitySourceDocuments.id, event.sourceDocumentId));
      }
      await tx
        .update(opportunityStageEvents)
        .set({ status: "reviewed", reviewedAt: now, reviewReference: STAGE_REVIEW_REFERENCE })
        .where(and(eq(opportunityStageEvents.id, event.id), eq(opportunityStageEvents.status, "pending_review")));
      // Pré-edital não exige datas nem banca: a etapa do concurso avança pelo caminho de revisão.
      if (event.stage === "pre_notice" && stageIndex(event.lifecycleStatus) < stageIndex("pre_notice")) {
        const today = now.toISOString().slice(0, 10);
        await tx.update(contestOpportunities).set({ editorialStatus: "pending_review", updatedAt: now }).where(eq(contestOpportunities.id, event.opportunityId));
        await tx
          .update(contestOpportunities)
          .set({ lifecycleStatus: "pre_notice", statusAsOf: today, editorialStatus: "reviewed", reviewedByUserId: ownerUserId, reviewedAt: now, reviewNotes: STAGE_REVIEW_REFERENCE, updatedAt: now })
          .where(eq(contestOpportunities.id, event.opportunityId));
        advanced += 1;
      }
    });
    reviewed += 1;
  }
  return { pending: pending.length, reviewed, advanced, blocked };
}

/** 3) Avisos: etapa revisada depois de o aluno seguir; 1 por concurso por etapa (índice único). */
export async function sendStageAlerts(
  db: Db,
  input: { appUrl: string; send: (message: { to: string; subject: string; html: string; text: string; idempotencyKey: string }) => Promise<string | null> },
) {
  const candidates = await db
    .select({
      followId: opportunityFollows.id,
      token: opportunityFollows.unsubscribeToken,
      email: users.email,
      eventId: opportunityStageEvents.id,
      stage: opportunityStageEvents.stage,
      occurredOn: opportunityStageEvents.occurredOn,
      sourceUrl: opportunitySourceDocuments.sourceUrl,
      title: contestOpportunities.title,
      publicId: contestOpportunities.publicId,
    })
    .from(opportunityFollows)
    .innerJoin(users, eq(users.id, opportunityFollows.userId))
    .innerJoin(contestOpportunities, eq(contestOpportunities.id, opportunityFollows.opportunityId))
    .innerJoin(opportunityStageEvents, and(
      eq(opportunityStageEvents.opportunityId, opportunityFollows.opportunityId),
      eq(opportunityStageEvents.status, "reviewed"),
      inArray(opportunityStageEvents.stage, ["pre_notice", "notice_published"]),
      sql`${opportunityStageEvents.reviewedAt} > ${opportunityFollows.createdAt}`,
    ))
    .innerJoin(opportunitySourceDocuments, eq(opportunitySourceDocuments.id, opportunityStageEvents.sourceDocumentId))
    .where(isNull(opportunityFollows.unsubscribedAt));

  let sent = 0;
  let failed = 0;
  for (const item of candidates) {
    const [alert] = await db
      .insert(opportunityStageAlerts)
      .values({ followId: item.followId, stage: item.stage, stageEventId: item.eventId })
      .onConflictDoNothing()
      .returning({ id: opportunityStageAlerts.id });
    if (!alert) continue; // já avisado nesta etapa
    const base = input.appUrl.replace(/\/$/u, "");
    const email = stageAlertEmail({
      stage: item.stage as AlertStage,
      title: item.title,
      occurredOn: item.occurredOn,
      sourceUrl: item.sourceUrl,
      calendarUrl: `${base}/concursos/2027#${item.publicId}`,
      unsubscribeUrl: `${base}/concursos/avisos/sair?t=${item.token}`,
    });
    try {
      const providerId = await input.send({ to: item.email, ...email, idempotencyKey: `stage-alert:${alert.id}` });
      await db.update(opportunityStageAlerts).set({ status: "sent", sentAt: new Date(), providerMessageId: providerId }).where(eq(opportunityStageAlerts.id, alert.id));
      sent += 1;
    } catch (error) {
      await db.update(opportunityStageAlerts)
        .set({ status: "failed", lastError: (error instanceof Error ? error.message : "falha").slice(0, 300) })
        .where(eq(opportunityStageAlerts.id, alert.id));
      failed += 1;
    }
  }
  return { candidates: candidates.length, sent, failed };
}
