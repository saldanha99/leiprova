import { describe, expect, it } from "vitest";

import {
  getOfficialOpportunityCandidate,
  OFFICIAL_OPPORTUNITY_CANDIDATES,
} from "@/lib/opportunities/official-candidates";
import { parseOfficialOpportunitySourceUrl } from "@/lib/opportunities/source-monitor-policy";
import { isOpportunityFreshForPublicCatalog } from "@/lib/opportunities/catalog-policy";

describe("candidatos oficiais internos de oportunidades", () => {
  it("mantém todos os candidatos pendentes, metadata-only e fora de indexação", () => {
    expect(OFFICIAL_OPPORTUNITY_CANDIDATES.length).toBeGreaterThanOrEqual(6);

    for (const candidate of OFFICIAL_OPPORTUNITY_CANDIDATES) {
      expect(candidate.editorialStatus).toBe("pending_review");
      expect(candidate.indexable).toBe(false);
      expect(candidate.sourcePolicy).toBe("metadata_only");
      expect(candidate.sourceContentStored).toBe(false);
      expect(candidate.statusAsOf).toMatch(/^2026-\d{2}-\d{2}$/);
      expect(candidate.officialSources.length).toBeGreaterThan(0);
      // Os candidatos do calendário 2027 (29/11/2026) valem na data da conferência deles.
      expect(isOpportunityFreshForPublicCatalog(candidate, candidate.statusAsOf === "2026-11-29" ? "2026-11-29" : "2026-09-01")).toBe(true);
      expect(Object.isFrozen(candidate)).toBe(true);
      expect(Object.isFrozen(candidate.officialSources)).toBe(true);

      for (const source of candidate.officialSources) {
        expect(source.status).toBe("pending_review");
        expect(source.sourcePolicy).toBe("metadata_only");
        expect(source.sourceContentStored).toBe(false);
        expect(() => parseOfficialOpportunitySourceUrl(source.url, source.sourceId)).not.toThrow();
      }

      for (const signal of candidate.organizerSignals) {
        expect(signal.status).toBe("pending_review");
        expect(candidate.officialSources.some((source) => source.url === signal.sourceUrl)).toBe(true);
      }

      if (
        ["notice_published", "registration_open", "registration_closed"].includes(
          candidate.lifecycleStatus,
        )
      ) {
        expect(
          candidate.organizerSignals.filter(
            (signal) => signal.role === "primary_responsible",
          ),
        ).toHaveLength(1);
      }
    }
  });

  it("inclui os recortes nacionais, policiais e municipal pesquisados", () => {
    expect(OFFICIAL_OPPORTUNITY_CANDIDATES.map((candidate) => candidate.slug)).toEqual([
      "enam-2026-2",
      "enac-2026-2",
      "pc-ba-2026",
      "pc-ma-2026",
      "pc-pr-2026",
      "pgm-manaus-2026",
      "trf-5-juiz-federal-2026",
      "tj-rs-juiz-2026",
      "pc-al-2026",
      "pc-ma-delegado-2026",
      "pc-ma-investigador-2026",
      "seap-ma-inspetor-2026",
      "sefaz-al-auditor-fiscal-2026",
      "tce-ma-2026",
      "tc-df-analista-2026",
      "camara-analista-legislativo-2026",
      "receita-federal-auditor-analista-2026",
      "agu-carreiras-juridicas-2026",
      "trt3-servidores-2027",
      "pcrj-delegado-2026",
      "pcrj-perito-2026",
      "pcpa-area-fim-2026",
      "mprj-promotor-xl",
      "dpern-defensor-2026",
      "pcpe-agente-escrivao-delegado-2026",
      "trt4-servidores-2026",
      "trt8-servidores-2026",
      "tjpb-analista-2026",
    ]);
    expect(getOfficialOpportunityCandidate("enam-2026-2")?.lifecycleStatus).toBe(
      "registration_open",
    );
    expect(getOfficialOpportunityCandidate("pc-ma-2026")?.lifecycleStatus).toBe(
      "pre_notice",
    );
    expect(getOfficialOpportunityCandidate("inexistente")).toBeNull();
  });

  it("não herda banca para os pré-editais sem organizadora confirmada", () => {
    expect(getOfficialOpportunityCandidate("pc-ba-2026")?.organizerSignals).toEqual([]);
    expect(getOfficialOpportunityCandidate("pc-ma-2026")?.organizerSignals).toEqual([]);
    expect(getOfficialOpportunityCandidate("pc-pr-2026")?.organizerSignals).toMatchObject([
      {
        role: "primary_responsible",
        quizBankSlug: "fgv",
        status: "pending_review",
      },
    ]);
  });

  it("mantém somente fontes cujo HEAD comprova disponibilidade", () => {
    const urls = OFFICIAL_OPPORTUNITY_CANDIDATES.flatMap((candidate) =>
      candidate.officialSources.map((source) => source.url),
    );

    expect(urls).toHaveLength(31);
    expect(new Set(urls).size).toBe(urls.length);
    expect(urls).not.toContain(
      "https://www.ba.gov.br/policiacivil/noticias/2026-03/24530/governo-da-bahia-alcanca-marca-de-9000-policiais-peritos-e-bombeiros",
    );
    expect(urls).not.toContain(
      "https://www.policiacivil.pr.gov.br/Noticia/PCPR-divulga-assinatura-de-contrato-com-banca-examinadora-para-realizacao-de-concurso",
    );
    expect(getOfficialOpportunityCandidate("pc-ba-2026")?.officialUrl).toBe(
      "https://www.ba.gov.br/ssp/sites/site-ssp/files/2026-05/Relatorio_de_Gestao_2025___rev.final___consolidado___2026.04.23.pdf",
    );
  });

  it("registra os editais ativos com a banca como fonte e responsável primário", () => {
    for (const slug of ["pc-al-2026", "sefaz-al-auditor-fiscal-2026", "tc-df-analista-2026"]) {
      const candidate = getOfficialOpportunityCandidate(slug);
      expect(candidate?.officialSources).toMatchObject([{ sourceId: "cebraspe", documentType: "notice" }]);
      expect(candidate?.organizerSignals).toMatchObject([
        { role: "primary_responsible", quizBankSlug: "cebraspe", sourceUrl: candidate?.officialUrl },
      ]);
    }
    expect(getOfficialOpportunityCandidate("trf-5-juiz-federal-2026")).toMatchObject({
      institutionAcronym: "TRF-5",
      jurisdictionCode: "PE",
      examDate: "2026-12-20",
      organizerSignals: [{ quizBankSlug: "fgv" }],
    });
  });
});
