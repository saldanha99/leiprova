"use server";

import { randomBytes } from "node:crypto";

import { and, eq } from "drizzle-orm";
import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";
import { z } from "zod";

import { getCurrentUser } from "@/lib/auth";
import { getDb, isDatabaseConfigured } from "@/lib/db/client";
import { contestOpportunities, opportunityFollows } from "@/lib/db/schema";
import { unsubscribeByToken } from "@/lib/db/opportunity-follows";

const CALENDAR_PATH = "/concursos/2027";
const publicIdSchema = z.string().trim().min(8).max(80).regex(/^[A-Za-z0-9-]+$/u);

/**
 * "Avise-me": só para quem tem conta. Segue o concurso para receber, por e-mail, o aviso de
 * pré-edital e de edital (no máximo 1 por etapa), com link de descadastro em cada e-mail.
 */
export async function followOpportunity(formData: FormData) {
  const parsed = publicIdSchema.safeParse(formData.get("opportunity"));
  if (!parsed.success || !isDatabaseConfigured()) redirect(CALENDAR_PATH);
  const user = await getCurrentUser();
  if (!user) redirect(`/entrar?next=${encodeURIComponent(`${CALENDAR_PATH}#${parsed.data}`)}`);

  const db = getDb();
  const [opportunity] = await db
    .select({ id: contestOpportunities.id })
    .from(contestOpportunities)
    .where(and(eq(contestOpportunities.publicId, parsed.data), eq(contestOpportunities.editorialStatus, "reviewed")))
    .limit(1);
  if (!opportunity) redirect(CALENDAR_PATH);

  await db
    .insert(opportunityFollows)
    .values({ userId: user.id, opportunityId: opportunity.id, unsubscribeToken: randomBytes(24).toString("hex") })
    .onConflictDoUpdate({
      target: [opportunityFollows.userId, opportunityFollows.opportunityId],
      set: { unsubscribedAt: null },
    });
  revalidatePath(CALENDAR_PATH);
  redirect(`${CALENDAR_PATH}?aviso=ativo#${parsed.data}`);
}

/** Parar de seguir pela própria página (com sessão). O e-mail usa o token, sem login. */
export async function unfollowOpportunity(formData: FormData) {
  const parsed = publicIdSchema.safeParse(formData.get("opportunity"));
  const user = await getCurrentUser();
  if (!parsed.success || !user || !isDatabaseConfigured()) redirect(CALENDAR_PATH);
  const db = getDb();
  const [opportunity] = await db
    .select({ id: contestOpportunities.id })
    .from(contestOpportunities)
    .where(eq(contestOpportunities.publicId, parsed.data))
    .limit(1);
  if (opportunity) {
    await db
      .update(opportunityFollows)
      .set({ unsubscribedAt: new Date() })
      .where(and(eq(opportunityFollows.userId, user.id), eq(opportunityFollows.opportunityId, opportunity.id)));
  }
  revalidatePath(CALENDAR_PATH);
  redirect(`${CALENDAR_PATH}#${parsed.data}`);
}

/** Descadastro pelo link do e-mail (sem login), confirmado por botão para que robôs de e-mail não o disparem. */
export async function unsubscribeWithToken(formData: FormData) {
  const token = String(formData.get("t") ?? "");
  const done = await unsubscribeByToken(token);
  redirect(`/concursos/avisos/sair?${done ? "ok=1" : "erro=1"}`);
}
