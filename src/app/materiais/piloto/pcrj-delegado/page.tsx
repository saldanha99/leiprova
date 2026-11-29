import type { Metadata } from "next";
import { notFound } from "next/navigation";

import { EditalMaterialView } from "@/components/materials/edital-material-view";
import { isDatabaseConfigured } from "@/lib/db/client";
import { loadEditalMaterial } from "@/lib/db/edital-material";
import { PCRJ_DELEGADO_PILOT } from "@/lib/materials/pcrj-delegado-piloto";
import authored from "@/lib/materials/pcrj-delegado-questoes.json";
import type { AuthoredQuestion } from "@/lib/materials/quality";

export const metadata: Metadata = { title: PCRJ_DELEGADO_PILOT.title, robots: { index: false, follow: false } };
export const dynamic = "force-dynamic";

/** Prévia do material no staging (sem controle de acesso); em produção, /materiais/pcrj-delegado. */
export default async function PcrjDelegadoPreviewPage() {
  if (process.env.LEIPROVA_QA_ENVIRONMENT !== "staging" || !isDatabaseConfigured()) notFound();
  const material = await loadEditalMaterial(PCRJ_DELEGADO_PILOT, (authored as { questions: AuthoredQuestion[] }).questions);
  return <EditalMaterialView plan={PCRJ_DELEGADO_PILOT} material={material} />;
}
