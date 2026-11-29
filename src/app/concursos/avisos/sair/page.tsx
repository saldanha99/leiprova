import type { Metadata } from "next";
import Link from "next/link";

import { unsubscribeWithToken } from "@/app/actions/opportunity-follows";
import { PublicGuideShell } from "@/components/content/public-guide-shell";

export const metadata: Metadata = {
  title: "Parar avisos de concurso",
  robots: { index: false, follow: false },
};

type SearchParams = Promise<{ t?: string; ok?: string; erro?: string }>;

export default async function UnsubscribePage({ searchParams }: { searchParams: SearchParams }) {
  const { t, ok, erro } = await searchParams;
  return (
    <PublicGuideShell tone="els">
      <div className="mx-auto max-w-xl px-5 py-20">
        <h1 className="text-3xl font-semibold text-els-fg">Avisos de concurso</h1>
        {ok ? (
          <p className="mt-6 text-els-fg-2">Pronto: você não recebe mais avisos deste concurso.</p>
        ) : erro ? (
          <p className="mt-6 text-els-fg-2">Link inválido ou já usado. Você pode gerenciar os avisos em Próximos concursos 2027.</p>
        ) : t ? (
          <form action={unsubscribeWithToken} className="mt-6 space-y-4">
            <input type="hidden" name="t" value={t} />
            <p className="text-els-fg-2">Confirme para parar de receber avisos de pré-edital e edital deste concurso.</p>
            <button type="submit" className="button button--amber">Parar os avisos</button>
          </form>
        ) : (
          <p className="mt-6 text-els-fg-2">Abra o link que veio no e-mail do aviso.</p>
        )}
        <Link href="/concursos/2027" className="mt-8 inline-block font-bold text-els-amber-ink underline underline-offset-4">
          Ver próximos concursos 2027
        </Link>
      </div>
    </PublicGuideShell>
  );
}
