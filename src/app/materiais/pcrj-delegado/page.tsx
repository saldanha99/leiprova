import type { Metadata } from "next";
import Link from "next/link";

import { EditalMaterialView } from "@/components/materials/edital-material-view";
import { loadEditalMaterial } from "@/lib/db/edital-material";
import { editalMaterialAccess } from "@/lib/materials/access";
import { PCRJ_DELEGADO_PILOT } from "@/lib/materials/pcrj-delegado-piloto";
import authored from "@/lib/materials/pcrj-delegado-questoes.json";
import type { AuthoredQuestion } from "@/lib/materials/quality";

const PATH = "/materiais/pcrj-delegado";

export const metadata: Metadata = {
  title: "Material direcionado PC-RJ Delegado — Assinatura Master",
  description: "Metas de 4 semanas, lei seca vigente com alertas do STF, questões comentadas e simulado para Delegado da PC-RJ. Incluído na Assinatura Master.",
  alternates: { canonical: PATH },
  robots: { index: false, follow: true },
};
export const dynamic = "force-dynamic";

function Invite({ signedIn }: { signedIn: boolean }) {
  const plan = PCRJ_DELEGADO_PILOT;
  return (
    <main className="mx-auto max-w-3xl px-5 py-16 text-els-fg">
      <p className="text-xs font-extrabold uppercase tracking-[0.16em] text-els-green-ink">Material direcionado por edital</p>
      <h1 className="mt-3 text-3xl font-semibold sm:text-4xl">PC-RJ Delegado de Polícia — 4 semanas</h1>
      <p className="mt-5 text-lg leading-8 text-els-fg-2">
        Metas semanais, lei seca vigente com alertas de decisões do STF, resumos por tema, 52 questões comentadas e um
        simulado de 30 questões com gabarito comentado, sobre o programa do último edital oficial. O material está
        incluído na <strong>Assinatura Master</strong>, sem custo adicional.
      </p>
      <div className="mt-8 flex flex-wrap gap-3">
        <Link className="button button--amber" href="/#planos">Conhecer a Assinatura Master</Link>
        {signedIn ? null : <Link className="button button--outline" href={`/entrar?next=${encodeURIComponent(PATH)}`}>Já sou assinante: entrar</Link>}
      </div>
      {signedIn ? <p className="mt-4 text-sm text-els-fg-3">Sua conta não tem a Assinatura Master ativa. Assine para abrir o material e baixar o PDF.</p> : null}
      <h2 className="mt-12 text-xl font-semibold">O que tem em cada semana</h2>
      <ul className="mt-4 space-y-3">
        {plan.weeks.map((week) => (
          <li key={week.week} className="rounded-2xl border border-els-line p-4">
            <strong>Semana {week.week}.</strong> {week.goal}
            <span className="mt-1 block text-sm text-els-fg-3">{week.topics.map((topic) => topic.title).join(" · ")}</span>
          </li>
        ))}
      </ul>
    </main>
  );
}

export default async function PcrjDelegadoMaterialPage() {
  const access = await editalMaterialAccess();
  if (!access.allowed) return <Invite signedIn={Boolean(access.user)} />;
  const material = await loadEditalMaterial(PCRJ_DELEGADO_PILOT, (authored as { questions: AuthoredQuestion[] }).questions);
  return (
    <EditalMaterialView
      plan={PCRJ_DELEGADO_PILOT}
      material={material}
      actions={<p style={{ margin: "16px 0" }}><a href={`${PATH}/pdf`} style={{ fontWeight: 700 }}>Baixar o PDF do material</a></p>}
    />
  );
}
