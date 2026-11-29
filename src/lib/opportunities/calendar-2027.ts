/**
 * "Próximos concursos 2027" (29/11/2026): regras puras de seleção, etapas e filtros.
 * Uma data só aparece quando a fonte oficial a traz; sem ela, "sem data oficial".
 */
import { OPPORTUNITY_STAGE_LABELS } from "@/lib/opportunities/domain";

export const CALENDAR_YEAR = 2027;

/** Etapas antes do edital: o concurso entra no calendário enquanto estiver nelas. */
export const CALENDAR_PRE_NOTICE_STAGES = ["authorized", "commission_formed", "organizer_selected", "pre_notice"] as const;
/** Com edital publicado, entra só se a prova for em 2027 ou ainda não tiver data oficial. */
export const CALENDAR_NOTICE_STAGES = ["notice_published", "registration_open", "registration_closed", "exam_scheduled"] as const;

/** Linha do tempo exibida na página, na ordem do concurso. */
export const CALENDAR_TIMELINE = [
  "authorized",
  "commission_formed",
  "organizer_selected",
  "pre_notice",
  "notice_published",
  "registration_open",
  "exam_scheduled",
] as const;
export type CalendarStage = (typeof CALENDAR_TIMELINE)[number];

export const CALENDAR_STAGE_LABELS: Record<CalendarStage, string> = {
  ...OPPORTUNITY_STAGE_LABELS,
  organizer_selected: "Banca contratada",
  pre_notice: "Pré-edital",
};

/** Filtro de etapa da página: agrupa as etapas do banco em quatro escolhas simples. */
export const CALENDAR_STAGE_FILTERS = [
  { slug: "previsto", label: "Previsto ou autorizado", stages: ["authorized", "commission_formed"] },
  { slug: "banca", label: "Banca contratada", stages: ["organizer_selected"] },
  { slug: "pre-edital", label: "Pré-edital", stages: ["pre_notice"] },
  { slug: "edital", label: "Edital publicado", stages: ["notice_published", "registration_open", "registration_closed", "exam_scheduled"] },
] as const;
export type CalendarStageFilter = (typeof CALENDAR_STAGE_FILTERS)[number]["slug"];

export type CalendarSelectionInput = { lifecycleStatus: string; examDate: string | null };

export function belongsToCalendar(item: CalendarSelectionInput, year = CALENDAR_YEAR) {
  if ((CALENDAR_PRE_NOTICE_STAGES as readonly string[]).includes(item.lifecycleStatus)) return true;
  if (!(CALENDAR_NOTICE_STAGES as readonly string[]).includes(item.lifecycleStatus)) return false;
  return !item.examDate || item.examDate >= `${year}-01-01`;
}

export function stageFilterOf(lifecycleStatus: string): CalendarStageFilter | null {
  return CALENDAR_STAGE_FILTERS.find((filter) => (filter.stages as readonly string[]).includes(lifecycleStatus))?.slug ?? null;
}

export type StageEventInput = { stage: string; occurredOn: string | null; sourceUrl: string };
export type TimelineStep = { stage: CalendarStage; label: string; reached: boolean; occurredOn: string | null; sourceUrl: string | null };

/**
 * Linha do tempo: cada etapa com a data da fonte (a mais antiga, se houver duas) e o link.
 * Etapas anteriores à atual contam como alcançadas, mesmo sem evento próprio ("sem data oficial").
 */
export function buildTimeline(lifecycleStatus: string, events: readonly StageEventInput[]): TimelineStep[] {
  const current = CALENDAR_TIMELINE.indexOf(
    (lifecycleStatus === "registration_closed" ? "registration_open" : lifecycleStatus) as CalendarStage,
  );
  return CALENDAR_TIMELINE.map((stage, index) => {
    const own = events
      .filter((event) => event.stage === stage)
      .sort((a, b) => (a.occurredOn ?? "9999").localeCompare(b.occurredOn ?? "9999"))[0];
    return {
      stage,
      label: CALENDAR_STAGE_LABELS[stage],
      reached: Boolean(own) || (current >= 0 && index <= current),
      occurredOn: own?.occurredOn ?? null,
      sourceUrl: own?.sourceUrl ?? null,
    };
  });
}

export function formatOfficialDate(iso: string | null) {
  if (!iso) return "sem data oficial";
  const [year, month, day] = iso.split("-");
  return `${day}/${month}/${year}`;
}

/** Acrônimo comparável: "PC-RJ" = "PCRJ". */
export const acronymKey = (value: string) => value.normalize("NFD").replace(/[^A-Za-z0-9]/gu, "").toUpperCase();
