import { describe, expect, it } from "vitest";

import { belongsToCalendar, buildTimeline, formatOfficialDate, stageFilterOf } from "@/lib/opportunities/calendar-2027";
import { matchDiscovery, stageAlertEmail, stageOfDiscovery, type CalendarTarget } from "@/lib/opportunities/stage-automation";

describe("calendário 2027", () => {
  it("entra antes do edital; com edital, só prova em 2027 ou sem data oficial", () => {
    expect(belongsToCalendar({ lifecycleStatus: "authorized", examDate: null })).toBe(true);
    expect(belongsToCalendar({ lifecycleStatus: "organizer_selected", examDate: null })).toBe(true);
    expect(belongsToCalendar({ lifecycleStatus: "registration_closed", examDate: "2027-01-17" })).toBe(true);
    expect(belongsToCalendar({ lifecycleStatus: "notice_published", examDate: null })).toBe(true);
    expect(belongsToCalendar({ lifecycleStatus: "registration_closed", examDate: "2026-12-06" })).toBe(false);
    expect(belongsToCalendar({ lifecycleStatus: "exam_held", examDate: null })).toBe(false);
  });

  it("linha do tempo usa a data da fonte e diz 'sem data oficial' quando não há", () => {
    const timeline = buildTimeline("organizer_selected", [
      { stage: "organizer_selected", occurredOn: "2026-06-08", sourceUrl: "https://pncp.gov.br/app/contratos/1/2026/2" },
    ]);
    expect(timeline.find((step) => step.stage === "authorized")).toMatchObject({ reached: true, occurredOn: null, sourceUrl: null });
    expect(timeline.find((step) => step.stage === "organizer_selected")).toMatchObject({ reached: true, occurredOn: "2026-06-08", label: "Banca contratada" });
    expect(timeline.find((step) => step.stage === "notice_published")?.reached).toBe(false);
    expect(formatOfficialDate(null)).toBe("sem data oficial");
    expect(formatOfficialDate("2026-10-22")).toBe("22/10/2026");
  });

  it("agrupa etapas nos filtros da página", () => {
    expect(stageFilterOf("commission_formed")).toBe("previsto");
    expect(stageFilterOf("organizer_selected")).toBe("banca");
    expect(stageFilterOf("pre_notice")).toBe("pre-edital");
    expect(stageFilterOf("registration_open")).toBe("edital");
  });
});

describe("Guardião move a etapa", () => {
  const targets: CalendarTarget[] = [
    { id: 1, institutionAcronym: "MPRJ", jurisdictionCode: "RJ", lifecycleStatus: "pre_notice", knownUrls: ["https://www.mprj.mp.br/documents/1/regulamento.pdf"] },
    { id: 2, institutionAcronym: "DPE-RN", jurisdictionCode: "RN", lifecycleStatus: "organizer_selected", knownUrls: [] },
  ];

  it("edital na página da banca vira etapa 'edital publicado' do concurso certo", () => {
    const match = matchDiscovery({ kind: "notice", title: "Concurso DPE RN Defensor 2026", url: "https://www.cebraspe.org.br/concursos/DPE_RN_26", jurisdiction: "RN" }, targets);
    expect(match).toMatchObject({ stage: "notice_published", target: { id: 2 } });
  });

  it("ignora fonte não oficial, URL já conhecida, outra UF e etapa que não avança", () => {
    expect(matchDiscovery({ kind: "notice", title: "MPRJ edital", url: "https://blog.exemplo.com/mprj" }, targets)).toBeNull();
    expect(matchDiscovery({ kind: "announcement", title: "MPRJ", url: "https://www.mprj.mp.br/documents/1/regulamento.pdf" }, targets)).toBeNull();
    expect(matchDiscovery({ kind: "notice", title: "DPE RN", url: "https://www.cebraspe.org.br/concursos/DPE_RN_26", jurisdiction: "SP" }, targets)).toBeNull();
    expect(matchDiscovery({ kind: "announcement", title: "MPRJ aviso", url: "https://www.mprj.mp.br/documents/2/aviso.pdf" }, targets)).toBeNull();
    expect(stageOfDiscovery("correction")).toBeNull();
    // Edital já cadastrado como fonte de outra edição (ex.: PC-MA Delegado) não move o registro genérico.
    const known = new Set(["https://www.cebraspe.org.br/concursos/dpe_rn_26"]);
    expect(matchDiscovery({ kind: "notice", title: "DPE RN", url: "https://www.cebraspe.org.br/concursos/DPE_RN_26", jurisdiction: "RN" }, targets, known)).toBeNull();
  });

  it("o e-mail do aviso traz a fonte e o link de descadastro", () => {
    const email = stageAlertEmail({
      stage: "notice_published", title: "DPE-RN — Defensor", occurredOn: null,
      sourceUrl: "https://www.cebraspe.org.br/concursos/DPE_RN_26", calendarUrl: "https://editaleiseca.com.br/concursos/2027#x",
      unsubscribeUrl: "https://editaleiseca.com.br/concursos/avisos/sair?t=abc",
    });
    expect(email.subject).toBe("DPE-RN — Defensor: saiu o edital");
    expect(email.text).toContain("/concursos/avisos/sair?t=abc");
    expect(email.html).toContain("Não quero mais receber avisos deste concurso");
    expect(email.text).not.toMatch(/\d{2}\/\d{2}\/\d{4}/u);
  });
});
