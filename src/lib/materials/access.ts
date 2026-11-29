import "server-only";

import { getCurrentUser } from "@/lib/auth";
import { isDatabaseConfigured } from "@/lib/db/client";
import { validMasterSubscription } from "@/lib/study/entitlement";

/**
 * Material direcionado faz parte da Assinatura Master (decisão do Vinícius, 29/11/2026): sem venda avulsa.
 * Acesso = assinatura Master válida (a mesma regra do acesso integral às questões, validMasterSubscription).
 */
export async function editalMaterialAccess() {
  if (!isDatabaseConfigured()) return { user: null, allowed: false } as const;
  const user = await getCurrentUser();
  if (!user) return { user: null, allowed: false } as const;
  // Só a assinatura: o cálculo das questões avulsas (getStudyEntitlement) é pesado e não importa aqui.
  return { user, allowed: Boolean(await validMasterSubscription(user.id)) } as const;
}
