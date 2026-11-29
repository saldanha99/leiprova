import "server-only";

import { eq } from "drizzle-orm";

import { getDb, isDatabaseConfigured } from "@/lib/db/client";
import { opportunityFollows } from "@/lib/db/schema";

/** Concursos que o usuário segue (para marcar o botão na página). */
export async function followedOpportunityIds(userId: number) {
  const rows = await getDb()
    .select({ opportunityId: opportunityFollows.opportunityId, unsubscribedAt: opportunityFollows.unsubscribedAt })
    .from(opportunityFollows)
    .where(eq(opportunityFollows.userId, userId));
  return new Set(rows.filter((row) => !row.unsubscribedAt).map((row) => row.opportunityId));
}

/** Descadastro pelo link do e-mail: token de 48 caracteres hexadecimais, sem login. */
export async function unsubscribeByToken(token: string) {
  if (!/^[a-f0-9]{48}$/u.test(token) || !isDatabaseConfigured()) return false;
  const rows = await getDb()
    .update(opportunityFollows)
    .set({ unsubscribedAt: new Date() })
    .where(eq(opportunityFollows.unsubscribeToken, token))
    .returning({ id: opportunityFollows.id });
  return rows.length > 0;
}
