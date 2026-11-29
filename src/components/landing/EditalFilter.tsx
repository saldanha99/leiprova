"use client";

import Link from "next/link";
import { useMemo, useState } from "react";
import { ArrowRight } from "lucide-react";

import type { ShowcaseCard } from "@/lib/commerce/contest-showcase";

export type EditalFilterCategory = { slug: string; name: string };

const LATEST = "recentes";
const MAX_CARDS = 9;

/**
 * "Uma preparação para cada edital": filtro por carreira sobre os mesmos cards do catálogo
 * (/concursos). As categorias são as do catálogo (lib/opportunities/categories.ts).
 */
export function EditalFilter({ cards, categories }: { cards: ShowcaseCard[]; categories: EditalFilterCategory[] }) {
  const [active, setActive] = useState(LATEST);
  const withCards = useMemo(
    () => categories.filter((category) => cards.some((card) => card.categorySlug === category.slug)),
    [cards, categories],
  );
  const shown = useMemo(() => {
    const pool = active === LATEST ? cards : cards.filter((card) => card.categorySlug === active);
    // Disponíveis primeiro; dentro de cada grupo, a ordem do catálogo (já por fase e data).
    return [...pool.filter((card) => card.available), ...pool.filter((card) => !card.available)].slice(0, MAX_CARDS);
  }, [active, cards]);
  const activeName = withCards.find((category) => category.slug === active)?.name;

  return (
    <div className="els-filter">
      <div className="els-filter__chips" role="group" aria-label="Filtrar preparações por carreira">
        <button type="button" aria-pressed={active === LATEST} onClick={() => setActive(LATEST)}>
          Mais recentes
        </button>
        {withCards.map((category) => (
          <button key={category.slug} type="button" aria-pressed={active === category.slug} onClick={() => setActive(category.slug)}>
            {category.name}
          </button>
        ))}
      </div>

      {shown.length ? (
        <ul className="els-filter__grid">
          {shown.map((card) => (
            <li key={card.slug}>
              <Link className="els-edital" href={card.href}>
                <span className="els-edital__top">
                  <strong>{card.acronym}</strong>
                  <span className={card.available ? "els-pill" : "els-pill els-pill--muted"}>
                    {card.available ? card.preparationLabel || "Disponível" : card.phaseLabel}
                  </span>
                </span>
                <span className="els-edital__role">{card.role}</span>
                <span className="els-edital__meta">
                  {[card.bankName, card.edition].filter(Boolean).join(" · ")}
                </span>
              </Link>
            </li>
          ))}
        </ul>
      ) : (
        <p className="els-filter__empty">Nenhuma preparação nesta carreira por enquanto.</p>
      )}

      <div className="els-more">
        <Link className="button button--outline" href="/concursos#catalogo-planejado">
          {activeName ? `Ver o catálogo completo (${activeName} e outras)` : "Ver todas as preparações"}
          <span className="button__icon" aria-hidden="true">
            <ArrowRight size={18} />
          </span>
        </Link>
      </div>
    </div>
  );
}
