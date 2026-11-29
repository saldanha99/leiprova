import type { Metadata } from "next";
import { notFound } from "next/navigation";

import { isDatabaseConfigured } from "@/lib/db/client";
import { loadEditalMaterial, type RenderedQuestion } from "@/lib/db/edital-material";
import { PCRJ_DELEGADO_PILOT } from "@/lib/materials/pcrj-delegado-piloto";
import authored from "@/lib/materials/pcrj-delegado-questoes.json";
import { plural, type AuthoredQuestion } from "@/lib/materials/quality";

export const metadata: Metadata = {
  title: PCRJ_DELEGADO_PILOT.title,
  robots: { index: false, follow: false },
};

export const dynamic = "force-dynamic";

/** Piloto do material direcionado: só existe no staging até a revisão e a decisão de venda. */
const isStaging = () => process.env.LEIPROVA_QA_ENVIRONMENT === "staging";

function Alerts({ items }: { items: string[] }) {
  if (!items.length) return null;
  return (
    <div className="material-alert">
      {items.map((item) => <p key={item}><strong>Atenção:</strong> {item}</p>)}
    </div>
  );
}

function Comments({ item }: { item: RenderedQuestion }) {
  return (
    <div className="material-answer">
      <p><strong>Gabarito: {item.correctLetter}</strong> · Fundamento: {item.basis}{item.precedent ? ` · ${item.precedent}` : ""}</p>
      <ul>
        {item.options.map((option) => <li key={option.letter}><strong>{option.letter})</strong> {option.rationale}</li>)}
      </ul>
      <Alerts items={item.alerts} />
    </div>
  );
}

function Question({ item, number, showAnswer }: { item: RenderedQuestion; number: number; showAnswer: boolean }) {
  return (
    <li className="material-question">
      <p><strong>{number}.</strong> {item.stem}</p>
      <ol className="material-options">
        {item.options.map((option) => <li key={option.letter}><strong>{option.letter})</strong> {option.text}</li>)}
      </ol>
      {showAnswer ? <Comments item={item} /> : null}
    </li>
  );
}

export default async function PcrjDelegadoPilotPage() {
  if (!isStaging() || !isDatabaseConfigured()) notFound();
  const plan = PCRJ_DELEGADO_PILOT;
  const material = await loadEditalMaterial(plan, (authored as { questions: AuthoredQuestion[] }).questions);
  let questionNumber = 0;

  return (
    <main className="material">
      <style>{`
        .material{max-width:880px;margin:0 auto;padding:40px 24px;font:16px/1.65 system-ui,sans-serif;color:#14161a;background:#fff}
        .material h1{font-size:30px;line-height:1.2;margin:0 0 8px}.material h2{font-size:22px;margin:40px 0 8px;border-bottom:2px solid #e8b33a;padding-bottom:4px}
        .material h3{font-size:18px;margin:28px 0 6px}.material table{width:100%;border-collapse:collapse;font-size:14px;margin:12px 0}
        .material th,.material td{border:1px solid #d7d9de;padding:6px 8px;text-align:left;vertical-align:top}.material th{background:#f4f1e8}
        .material-note{background:#fff7e0;border:1px solid #f0d38a;padding:12px 14px;border-radius:8px;font-size:14px}
        .material-problems{background:#fdecec;border:1px solid #e0a4a4;padding:12px 14px;border-radius:8px;font-size:14px}
        .material-law{background:#f7f8fa;border-left:3px solid #8a93a3;padding:8px 12px;font-size:14px;white-space:pre-wrap;margin:6px 0}
        .material-alert{background:#fff1e6;border-left:3px solid #d9822b;padding:6px 12px;font-size:14px;margin:4px 0 10px}
        .material-alert p{margin:2px 0}
        .material-question{margin:16px 0}.material-options{list-style:none;margin:6px 0;padding-left:8px}
        .material-answer{background:#eef7ef;border-radius:6px;padding:8px 12px;font-size:14px}.material-answer ul{margin:4px 0 4px 18px;padding:0}
        .material-break{page-break-before:always}
        @media print{.material{padding:0}.material h2{page-break-after:avoid}.material-question{page-break-inside:avoid}
          aside[aria-label="Ambiente de staging"],aside[aria-label="Ambiente de homologação"]{display:none!important}}
      `}</style>

      <header>
        <p style={{ fontSize: 13, letterSpacing: ".12em", textTransform: "uppercase", color: "#6b7280" }}>Edital Lei Seca · material direcionado por edital</p>
        <h1>{plan.title}</h1>
        <p className="material-note">
          <strong>Piloto para revisão.</strong> Plano montado sobre o conteúdo programático do último edital oficial (
          <a href={plan.reference.noticeUrl}>{plan.reference.notice}</a>). O novo concurso tem banca contratada:{" "}
          <a href={plan.reference.nextBoardUrl}>{plan.reference.nextBoard}</a>; quando o edital novo sair, o plano será
          conferido e atualizado. Artigos: texto oficial vigente, com dispositivos revogados marcados e alertas de
          decisões do STF. Questões inéditas escritas para este material no estilo da banca contratada; não são da
          banca. Resumos e questões ainda sem revisão humana registrada.
        </p>
        {material.problems.length ? (
          <div className="material-problems">
            <strong>Portões de qualidade com falha ({material.problems.length}):</strong>
            <ul>{material.problems.slice(0, 40).map((problem) => <li key={problem}>{problem}</li>)}</ul>
          </div>
        ) : null}
      </header>

      <section>
        <h2>Plano de metas — 4 semanas</h2>
        <table>
          <thead><tr><th>Semana</th><th>Disciplina</th><th>Tema</th><th>Leitura de lei seca</th><th>Questões</th></tr></thead>
          <tbody>
            {material.weeks.flatMap((week) => week.topics.map((topic, index) => (
              <tr key={topic.id}>
                {index === 0 ? <td rowSpan={week.topics.length}><strong>{week.week}</strong><br />{week.goal}</td> : null}
                <td>{topic.discipline}</td>
                <td>{topic.title}</td>
                <td>{topic.law.label}, {topic.rangeLabel} ({plural(topic.articles.length, "dispositivo", "dispositivos")})</td>
                <td>{topic.items.length}</td>
              </tr>
            )))}
          </tbody>
        </table>
        <p style={{ fontSize: 14 }}>
          Rotina sugerida para cada tema: 1) ler os artigos; 2) ler o resumo; 3) responder às questões sem consultar;
          4) conferir o gabarito comentado e voltar ao artigo de cada erro. No fim da semana 4, fazer o simulado.
        </p>
      </section>

      {material.weeks.map((week) => (
        <section key={week.week} className="material-break">
          <h2>Semana {week.week}</h2>
          <p>{week.goal}</p>
          {week.topics.map((topic) => (
            <article key={topic.id}>
              <h3>{topic.discipline} · {topic.title}</h3>
              {topic.summary.map((paragraph) => <p key={paragraph.slice(0, 32)}>{paragraph}</p>)}
              <details open>
                <summary><strong>Lei seca — {topic.law.label}, {topic.rangeLabel}</strong>{topic.sourceUrl ? <> (<a href={topic.sourceUrl}>fonte oficial</a>)</> : null}</summary>
                {topic.articles.map((article) => (
                  <div key={article.ref}>
                    <div className="material-law">{article.text}</div>
                    <Alerts items={article.alerts} />
                  </div>
                ))}
              </details>
              <h4>Questões comentadas</h4>
              <ol style={{ listStyle: "none", padding: 0 }}>
                {topic.items.map((item) => <Question key={item.key} item={item} number={++questionNumber} showAnswer />)}
              </ol>
            </article>
          ))}
        </section>
      ))}

      <section className="material-break">
        <h2>Simulado — {plural(material.simulado.length, "questão", "questões")}</h2>
        <p>Responda sem consultar e confira o gabarito comentado no fim.</p>
        <ol style={{ listStyle: "none", padding: 0 }}>
          {material.simulado.map((item, index) => <Question key={item.key} item={item} number={index + 1} showAnswer={false} />)}
        </ol>
      </section>

      <section className="material-break">
        <h2>Gabarito comentado do simulado</h2>
        <ol style={{ listStyle: "none", padding: 0 }}>
          {material.simulado.map((item, index) => (
            <li key={item.key} className="material-question">
              <p><strong>{index + 1}.</strong> {item.topicTitle}</p>
              <Comments item={item} />
            </li>
          ))}
        </ol>
      </section>
    </main>
  );
}
