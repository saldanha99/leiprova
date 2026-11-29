import "server-only";

export function QaEnvironmentNotice() {
  // A imagem QA é construída com esta flag; produção preserva páginas estáticas.
  // "staging" (29/11/2026): prévia de páginas novas com cópia do catálogo, sem venda nem e-mail.
  if (process.env.LEIPROVA_QA_ENVIRONMENT === "staging") {
    return (
      <aside
        aria-label="Ambiente de staging"
        className="border-b border-els-amber/40 bg-els-amber-2 px-4 py-3 text-center text-xs leading-5 text-els-on-amber"
      >
        <strong className="font-extrabold">STAGING · PRÉVIA</strong>
        {" — "}Versão de teste do Edital Lei Seca. Não é o site oficial: nada aqui é
        venda, cadastro ou matrícula.
      </aside>
    );
  }
  if (process.env.LEIPROVA_QA_ENVIRONMENT !== "synthetic") return null;

  return (
    <aside
      aria-label="Ambiente de homologação"
      className="border-b border-els-amber/40 bg-els-amber-2 px-4 py-3 text-center text-xs leading-5 text-els-on-amber"
    >
      <strong className="font-extrabold">HOMOLOGAÇÃO · DADOS FICTÍCIOS</strong>
      {" — "}Perfis e acessos de teste. Não representa matrícula, pagamento ou
      conteúdo jurídico liberado para venda. Não insira dados reais de clientes.
    </aside>
  );
}
