import type { Metadata } from "next";
import Link from "next/link";
import { ArrowRight, BellRing, CalendarClock, CheckCircle2, Circle, ExternalLink } from "lucide-react";

import { followOpportunity, unfollowOpportunity } from "@/app/actions/opportunity-follows";
import { GuideBreadcrumbs, PublicGuideShell } from "@/components/content/public-guide-shell";
import { JsonLd } from "@/components/seo/json-ld";
import { getCurrentUser } from "@/lib/auth";
import { listCalendar2027, type CalendarEntry } from "@/lib/db/calendar-2027";
import { isDatabaseConfigured } from "@/lib/db/client";
import { followedOpportunityIds } from "@/lib/db/opportunity-follows";
import { CALENDAR_STAGE_FILTERS, formatOfficialDate } from "@/lib/opportunities/calendar-2027";
import { contestCategories } from "@/lib/opportunities/categories";
import { createPublicWebPageStructuredData } from "@/lib/seo/page-structured-data";

const PAGE_PATH = "/concursos/2027";
const PAGE_TITLE = "Próximos concursos 2027: etapas, datas e fontes oficiais";
const PAGE_DESCRIPTION =
  "Concursos previstos para 2027 com a etapa de cada um (autorização, banca contratada, pré-edital, edital) e a data e o link da fonte oficial. Sem fonte oficial, sem data.";

export const metadata: Metadata = {
  title: PAGE_TITLE,
  description: PAGE_DESCRIPTION,
  alternates: { canonical: PAGE_PATH },
  openGraph: { type: "website", url: PAGE_PATH, title: PAGE_TITLE, description: PAGE_DESCRIPTION },
};

export const dynamic = "force-dynamic";

const structuredData = createPublicWebPageStructuredData({
  path: PAGE_PATH,
  name: PAGE_TITLE,
  description: PAGE_DESCRIPTION,
  breadcrumbs: [{ name: "Início", path: "/" }, { name: "Concursos", path: "/concursos" }, { name: "Próximos concursos 2027", path: PAGE_PATH }],
  about: ["Concursos públicos previstos para 2027", "Pré-edital e edital com fonte oficial"],
});

type SearchParams = Promise<{ carreira?: string; etapa?: string; aviso?: string }>;

function filterHref(carreira: string | undefined, etapa: string | undefined) {
  const params = new URLSearchParams();
  if (carreira) params.set("carreira", carreira);
  if (etapa) params.set("etapa", etapa);
  const query = params.toString();
  return query ? `${PAGE_PATH}?${query}` : PAGE_PATH;
}

function Chip({ href, active, children }: { href: string; active: boolean; children: React.ReactNode }) {
  return (
    <Link
      href={href}
      aria-current={active ? "true" : undefined}
      className={`inline-flex min-h-10 items-center rounded-full border px-4 text-sm font-bold transition ${
        active ? "border-els-amber/60 bg-els-amber/15 text-els-amber-ink" : "border-els-line text-els-fg-2 hover:border-els-amber/50"
      }`}
    >
      {children}
    </Link>
  );
}

function EntryCard({ entry, following, signedIn }: { entry: CalendarEntry; following: boolean; signedIn: boolean }) {
  const current = [...entry.timeline].reverse().find((step) => step.reached);
  return (
    <article id={entry.publicId} className="scroll-mt-24 rounded-3xl border border-els-line bg-els-surface p-6 shadow-sm">
      <header className="flex flex-wrap items-start justify-between gap-3">
        <div>
          <p className="text-xs font-extrabold uppercase tracking-[0.14em] text-els-fg-3">
            {entry.categoryName} · {entry.jurisdictionCode}
          </p>
          <h2 className="mt-2 text-xl font-semibold text-els-fg">{entry.title}</h2>
        </div>
        <span className="rounded-full border border-els-amber/40 bg-els-amber/10 px-3 py-1 text-xs font-extrabold text-els-amber-ink">
          {current?.label ?? "Em acompanhamento"}
        </span>
      </header>
      <p className="mt-3 text-sm leading-7 text-els-fg-2">{entry.summary}</p>

      <ol className="mt-5 grid gap-2 sm:grid-cols-2 lg:grid-cols-4" aria-label="Etapas do concurso">
        {entry.timeline.map((step) => (
          <li key={step.stage} className={`flex items-start gap-2 text-sm ${step.reached ? "text-els-fg" : "text-els-fg-3"}`}>
            {step.reached ? (
              <CheckCircle2 aria-hidden="true" className="mt-0.5 size-4 shrink-0 text-els-green-ink" />
            ) : (
              <Circle aria-hidden="true" className="mt-0.5 size-4 shrink-0" />
            )}
            <span>
              <strong className="font-semibold">{step.label}</strong>
              <br />
              {step.reached ? (
                step.sourceUrl ? (
                  <a href={step.sourceUrl} target="_blank" rel="noopener noreferrer" className="underline underline-offset-2">
                    {formatOfficialDate(step.occurredOn)}
                  </a>
                ) : (
                  "sem data oficial"
                )
              ) : (
                "aguardando"
              )}
            </span>
          </li>
        ))}
      </ol>

      <footer className="mt-6 flex flex-wrap items-center gap-x-6 gap-y-3 border-t border-els-line pt-5">
        {entry.preparation ? (
          <Link href={entry.preparation.href} className="inline-flex min-h-11 items-center gap-2 text-sm font-bold text-els-amber-ink">
            {entry.preparation.label} <ArrowRight aria-hidden="true" size={16} />
          </Link>
        ) : (
          <span className="text-sm text-els-fg-3">Preparação deste concurso em breve</span>
        )}
        {entry.officialUrl ? (
          <a href={entry.officialUrl} target="_blank" rel="noopener noreferrer" className="inline-flex min-h-11 items-center gap-2 text-sm font-bold text-els-fg-2">
            Fonte oficial <ExternalLink aria-hidden="true" size={15} />
          </a>
        ) : null}
        <form action={following ? unfollowOpportunity : followOpportunity} className="ml-auto">
          <input type="hidden" name="opportunity" value={entry.publicId} />
          <button
            type="submit"
            className="inline-flex min-h-11 items-center gap-2 rounded-full border border-els-line px-4 text-sm font-bold text-els-fg hover:border-els-amber/60"
          >
            <BellRing aria-hidden="true" size={16} />
            {following ? "Avisos ativos · parar" : signedIn ? "Avisar quando sair o edital" : "Entrar para receber aviso"}
          </button>
        </form>
      </footer>
    </article>
  );
}

export default async function Calendar2027Page({ searchParams }: { searchParams: SearchParams }) {
  const { carreira, etapa, aviso } = await searchParams;
  const entries = isDatabaseConfigured() ? await listCalendar2027() : [];
  const user = isDatabaseConfigured() ? await getCurrentUser() : null;
  const following = user ? await followedOpportunityIds(user.id) : new Set<number>();

  const careers = contestCategories.filter((category) => entries.some((entry) => entry.categorySlug === category.slug));
  const stages = CALENDAR_STAGE_FILTERS.filter((filter) => entries.some((entry) => entry.stageFilter === filter.slug));
  const activeCareer = careers.some((category) => category.slug === carreira) ? carreira : undefined;
  const activeStage = stages.some((filter) => filter.slug === etapa) ? etapa : undefined;
  const shown = entries.filter((entry) =>
    (!activeCareer || entry.categorySlug === activeCareer) && (!activeStage || entry.stageFilter === activeStage));

  return (
    <PublicGuideShell tone="els">
      <JsonLd data={structuredData} />
      <article>
        <header className="border-b border-els-line bg-els-bg">
          <div className="mx-auto max-w-6xl px-5 py-14 sm:py-20">
            <GuideBreadcrumbs tone="els" current="Próximos concursos 2027" parent={{ label: "Concursos", href: "/concursos" }} />
            <p className="mt-9 flex items-center gap-2 text-xs font-extrabold uppercase tracking-[0.18em] text-els-green-ink">
              <CalendarClock aria-hidden="true" size={15} /> Comece um ano antes
            </p>
            <h1 className="mt-4 max-w-4xl text-4xl font-semibold tracking-[-0.05em] text-els-fg sm:text-6xl">
              Próximos concursos 2027
            </h1>
            <p className="mt-6 max-w-3xl text-lg leading-8 text-els-fg-2">
              Cada concurso com a etapa em que está e a data e o link da fonte oficial. Quando a fonte não traz a data,
              aparece &quot;sem data oficial&quot;: nada aqui é estimado. Siga um concurso para receber o aviso por e-mail
              quando sair o pré-edital ou o edital.
            </p>
          </div>
        </header>

        <div data-theme="light" className="border-t border-els-line">
          <div className="mx-auto max-w-6xl space-y-8 px-5 py-12 sm:py-16">
            {aviso === "ativo" ? (
              <p role="status" className="rounded-2xl border border-els-green/30 bg-els-green/[0.06] p-4 text-sm font-semibold text-els-fg">
                Aviso ativado. Você recebe no máximo um e-mail por etapa (pré-edital e edital), com link para sair.
              </p>
            ) : null}

            <nav aria-label="Filtrar por carreira" className="flex flex-wrap gap-2">
              <Chip href={filterHref(undefined, activeStage)} active={!activeCareer}>Todas as carreiras</Chip>
              {careers.map((category) => (
                <Chip key={category.slug} href={filterHref(category.slug, activeStage)} active={activeCareer === category.slug}>
                  {category.name}
                </Chip>
              ))}
            </nav>
            <nav aria-label="Filtrar por etapa" className="flex flex-wrap gap-2">
              <Chip href={filterHref(activeCareer, undefined)} active={!activeStage}>Todas as etapas</Chip>
              {stages.map((filter) => (
                <Chip key={filter.slug} href={filterHref(activeCareer, filter.slug)} active={activeStage === filter.slug}>
                  {filter.label}
                </Chip>
              ))}
            </nav>

            <p className="text-sm text-els-fg-3">
              {shown.length} {shown.length === 1 ? "concurso" : "concursos"}
              {activeCareer || activeStage ? " neste filtro" : ""}.
            </p>

            {shown.length ? (
              <div className="grid gap-5">
                {shown.map((entry) => (
                  <EntryCard key={entry.publicId} entry={entry} following={following.has(entry.id)} signedIn={Boolean(user)} />
                ))}
              </div>
            ) : (
              <p className="rounded-2xl border border-els-line p-6 text-sm text-els-fg-2">
                Nenhum concurso com fonte oficial neste filtro por enquanto.
              </p>
            )}

            <aside className="rounded-3xl border border-els-green/15 bg-els-green/[0.035] p-7 text-sm leading-7 text-els-fg-2">
              <h2 className="text-xl font-semibold text-els-fg">Como montamos este calendário</h2>
              <p className="mt-3">
                Só entram concursos com ato ou página oficial: portaria, extrato de contrato com a banca, regulamento,
                diário oficial ou a página da banca. Notícia de terceiros não basta. A etapa muda quando sai um novo
                documento oficial; até o edital, a preparação usa o último edital do mesmo cargo.
              </p>
              <Link href="/concursos/calendario" className="mt-4 inline-flex min-h-11 items-center gap-2 font-bold text-els-amber-ink">
                Inscrições abertas e provas marcadas <ArrowRight aria-hidden="true" size={16} />
              </Link>
            </aside>
          </div>
        </div>
      </article>
    </PublicGuideShell>
  );
}
