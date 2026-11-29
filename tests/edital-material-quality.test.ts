import { describe, expect, it } from "vitest";

import { PCRJ_DELEGADO_PILOT } from "@/lib/materials/pcrj-delegado-piloto";
import authored from "@/lib/materials/pcrj-delegado-questoes.json";
import {
  alertsForArticle,
  alertsForText,
  answerKeyProblems,
  articleRangeLabel,
  balancedPositions,
  citesLetter,
  internalLeaks,
  isLiteralGap,
  LETTERS,
  markRevoked,
  nearDuplicates,
  otherContestMentions,
  placeCorrect,
  plural,
  questionProblems,
  type AuthoredQuestion,
} from "@/lib/materials/quality";

const target = PCRJ_DELEGADO_PILOT.target;
const option = (text: string, correct = false) => ({ text, correct, rationale: `${correct ? "Certo" : "Errado"}: comentário do item conforme o artigo citado.` });
const base: AuthoredQuestion = {
  key: "t-1", topic: "cpp-ip", purpose: "tema",
  stem: "O Delegado de Polícia instaurou inquérito de ofício. Assinale a correta.",
  options: [option("certa", true), option("errada 1"), option("errada 2"), option("errada 3"), option("errada 4")],
  basis: "CPP, Art. 5º, I", precedent: null,
};

describe("portões do material direcionado (bloqueio do Revisor, 29/11/2026)", () => {
  it("barra outro cargo e outro órgão (Oficial Investigador, PC-MA) e aceita o próprio", () => {
    expect(otherContestMentions("Candidato a Oficial Investigador de Polícia da PC-MA", target)).toEqual(expect.arrayContaining(["Oficial Investigador", "PC-MA"]));
    expect(otherContestMentions("A Polícia Civil do Maranhão abriu inquérito", target).length).toBe(1);
    expect(otherContestMentions("O Delegado de Polícia da PC-RJ lavrou o auto; a Polícia Civil do Estado do Rio de Janeiro", target)).toEqual([]);
    expect(questionProblems({ ...base, stem: `${base.stem} (Oficial Investigador)` }, target)).toContain("outro cargo/órgão: Oficial Investigador");
  });

  it("alerta dispositivos não recepcionados ou afastados pelo STF, no artigo e na questão", () => {
    expect(alertsForArticle("codigo-processo-penal", "Art. 21")[0].kind).toBe("nao_recepcionado");
    expect(alertsForArticle("codigo-processo-penal", "Art. 310")[0].text).toMatch(/ADIs 6\.298, 6\.299, 6\.300 e 6\.305/u);
    expect(alertsForArticle("lei-crimes-hediondos-1990", "Art. 2º")[0].text).toMatch(/HC 111\.840/u);
    expect(alertsForText("CPP, Art. 310, § 4º").length).toBe(1);
    expect(alertsForText("Lei 8.072/1990, Art. 2º, § 1º").length).toBe(1);
    expect(alertsForText("CPP, Art. 21").length).toBe(1);
    expect(alertsForText("CPP, Art. 210").length).toBe(0);
  });

  it("marca revogados que o acervo traz em branco", () => {
    expect(markRevoked("Art. 2º Texto.\n§ 1º Vigente.\n§ 2º\nII -\nParágrafo único.")).toBe("Art. 2º Texto.\n§ 1º Vigente.\n§ 2º (Revogado)\nII - (Revogado)\nParágrafo único. (Revogado)");
  });

  it("nada interno no texto do aluno e comentário sem letra", () => {
    expect(internalLeaks("conforme o artigo 5977, versão 65, ID 7815 e a URL oficial indicada no pacote").length).toBeGreaterThanOrEqual(4);
    expect(internalLeaks("Art. 5º, LXII, da Constituição")).toEqual([]);
    expect(citesLetter("Por isso a alternativa B está errada")).toBe(true);
    expect(citesLetter("Errado: o prazo é de 10 dias")).toBe(false);
    expect(questionProblems({ ...base, options: [...base.options.slice(0, 4), { text: "x", correct: false, rationale: "" }] }, target)).toContain("toda alternativa precisa de comentário");
    expect(isLiteralGap("Complete a lacuna: ninguém será ______")).toBe(true);
  });

  it("acha duplicadas e equilibra o gabarito sem 3 letras iguais seguidas", () => {
    const twin = { ...base, key: "t-2" };
    expect(nearDuplicates([base, twin])).toEqual([["t-1", "t-2"]]);
    const positions = balancedPositions(82);
    const letters = positions.map((position) => LETTERS[position]);
    expect(answerKeyProblems(letters)).toEqual([]);
    expect(answerKeyProblems(["A", "A", "A", "B"])).toContain("três A seguidas na posição 3");
    const placed = placeCorrect(base.options, 3);
    expect(placed[3].correct).toBe(true);
    expect(placed.filter((item) => item.correct)).toHaveLength(1);
  });

  it("formatação: plural e faixa de artigos", () => {
    expect(plural(1, "dispositivo", "dispositivos")).toBe("1 dispositivo");
    expect(articleRangeLabel(["Art. 18", "Art. 19", "Art. 24-A"])).toBe("Arts. 18 a 24-A");
    expect(articleRangeLabel(["Art. 5º"])).toBe("Art. 5º");
  });
});

describe("piloto PC-RJ Delegado: questões do arquivo passam em todos os portões", () => {
  const questions = (authored as { questions: AuthoredQuestion[] }).questions;
  const topics = PCRJ_DELEGADO_PILOT.weeks.flatMap((week) => week.topics);

  it.skipIf(!questions.length)("cada questão: cargo/órgão, metadado, 5 alternativas, 1 correta, comentário em todas", () => {
    const failures = questions.flatMap((question) => questionProblems(question, target).map((problem) => `${question.key}: ${problem}`));
    expect(failures).toEqual([]);
  });

  it.skipIf(!questions.length)("quantidade por tema e simulado, sem duplicadas e pouca lacuna literal", () => {
    for (const topic of topics) {
      expect(questions.filter((question) => question.topic === topic.id && question.purpose === "tema").length, topic.id).toBeGreaterThanOrEqual(topic.questions);
    }
    expect(questions.filter((question) => question.purpose === "simulado").length).toBeGreaterThanOrEqual(PCRJ_DELEGADO_PILOT.simulado.questions);
    expect(nearDuplicates(questions)).toEqual([]);
    expect(questions.filter((question) => isLiteralGap(question.stem)).length).toBe(0);
  });

  it("abuso de autoridade inclui o Art. 1º (finalidade específica) no recorte", () => {
    const abuso = topics.find((topic) => topic.id === "abuso-autoridade")!;
    expect(abuso.law.ranges[0]).toEqual([1, 1]);
    expect(abuso.summary.join(" ")).toMatch(/Art\. 1º, § 1º/u);
  });
});
