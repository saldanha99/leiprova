import { readFile } from "node:fs/promises";
import path from "node:path";

import { editalMaterialAccess } from "@/lib/materials/access";

export const dynamic = "force-dynamic";

/** PDF do material direcionado PC-RJ Delegado: só para assinante Master; o arquivo fica fora de /public. */
export async function GET() {
  const access = await editalMaterialAccess();
  if (!access.allowed) {
    return new Response(null, { status: 303, headers: { Location: "/materiais/pcrj-delegado?pdf=assinatura", "Cache-Control": "no-store" } });
  }
  const file = await readFile(path.join(process.cwd(), "private/materiais/pcrj-delegado-4-semanas.pdf"));
  return new Response(new Uint8Array(file), {
    headers: {
      "Content-Type": "application/pdf",
      "Content-Disposition": 'attachment; filename="Edital-Lei-Seca-PC-RJ-Delegado-4-semanas.pdf"',
      "Cache-Control": "private, no-store",
      "X-Robots-Tag": "noindex, nofollow",
    },
  });
}
