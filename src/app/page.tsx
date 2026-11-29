import type { Metadata } from "next";
import Image from "next/image";
import Link from "next/link";
import {
  ArrowRight,
  BadgeCheck,
  BookOpenCheck,
  BrainCircuit,
  CalendarClock,
  Check,
  CheckCircle2,
  ChevronDown,
  Clock3,
  Crosshair,
  DatabaseZap,
  FileCheck2,
  FileText,
  Fingerprint,
  Flag,
  GraduationCap,
  Layers3,
  LibraryBig,
  LockKeyhole,
  MessagesSquare,
  RefreshCw,
  ScanSearch,
  ShieldCheck,
  Sparkles,
  Target,
  TimerReset,
} from "lucide-react";

import { BrandMark } from "@/components/brand/BrandMark";
import { howItWorksCta, primaryCtaHref } from "@/lib/funnel";
import { LandingHeader } from "@/components/landing/LandingHeader";
import { LiteralLab } from "@/components/landing/LiteralLab";
import { EditalFilter } from "@/components/landing/EditalFilter";
import { PricingPlans } from "@/components/landing/PricingPlans";
import { JsonLd } from "@/components/seo/json-ld";
import { isMasterCommerceOpen } from "@/lib/commerce/master-gate";
import { buildContestShowcase } from "@/lib/commerce/contest-showcase";
import type { PreparationMode } from "@/lib/commerce/preparation-mode";
import { listReleasedContestProducts } from "@/lib/commerce/store";
import { isDatabaseConfigured } from "@/lib/db/client";
import { listContestCalendarOpportunities } from "@/lib/db/contest-opportunities";
import { saoPauloCalendarDate } from "@/lib/opportunities/catalog-policy";
import { contestCategories } from "@/lib/opportunities/categories";
import { isContactEnabled } from "@/lib/launch";
import { getAnnualDiscountPercentage } from "@/lib/plans";
import {
  ORGANIZATION_ID,
  SOCIAL_IMAGE,
  SOCIAL_IMAGE_PATH,
  WEBSITE_ID,
  absoluteUrl,
} from "@/lib/seo";

export const metadata: Metadata = {
  title: { absolute: "Edital Lei Seca | Lei seca guiada pelo edital" },
  description:
    "Transforme a literalidade da lei em treinos de múltipla escolha, revisão espaçada e um roteiro de estudos que mostra o que revisar agora.",
  alternates: { canonical: "/" },
  openGraph: {
    type: "website",
    url: "/",
    title: "Edital Lei Seca | Lei seca guiada pelo edital",
    description:
      "Treine a literalidade da lei com questões originais, fonte oficial e revisão distribuída para concursos públicos.",
    images: [SOCIAL_IMAGE],
  },
  twitter: {
    card: "summary_large_image",
    title: "Edital Lei Seca | Lei seca guiada pelo edital",
    description:
      "Treine a literalidade da lei com questões originais, fonte oficial e revisão distribuída para concursos públicos.",
    images: [SOCIAL_IMAGE_PATH],
  },
};

export const viewport = { themeColor: "#08101d" };

export const dynamic = "force-dynamic";

const FEATURE_STRIP = [
  { icon: BookOpenCheck, label: "Lei por artigo" },
  { icon: BrainCircuit, label: "Revisão espaçada" },
  { icon: TimerReset, label: "Prazos e exceções" },
  { icon: Crosshair, label: "Foco por banca" },
  { icon: Layers3, label: "Cadernos e simulados" },
  { icon: ScanSearch, label: "Mutação literal" },
] as const;

const METHOD_STEPS = [
  {
    number: "01",
    icon: Target,
    eyebrow: "Direção",
    title: "Comece pelo que importa hoje.",
    description:
      "Escolha carreira, banca e tempo disponível. O roteiro organiza artigos, prazos e pontos sensíveis em uma sessão possível de cumprir.",
    detail: "Menos indecisão antes de estudar",
  },
  {
    number: "02",
    icon: ScanSearch,
    eyebrow: "Atenção",
    title: "Encontre a palavra que mudou.",
    description:
      "Alternativas próximas obrigam seu cérebro a recuperar a redação, em vez de apenas reconhecer um texto que parece familiar.",
    detail: "Treino ativo da literalidade",
  },
  {
    number: "03",
    icon: RefreshCw,
    eyebrow: "Retenção",
    title: "Revise antes de esquecer.",
    description:
      "Seus acertos, erros e tempo de resposta alimentam uma fila de revisão para cada artigo voltar no momento certo.",
    detail: "Memória construída por recorrência",
  },
] as const;

/** "Escolha seu ponto de partida": a fase do concurso decide o caminho (estrutura de 29/11/2026). */
const START_PATHS = [
  {
    icon: FileCheck2,
    title: "O edital já saiu",
    description: "Treine a lei seca do programa publicado, no recorte do seu cargo e da sua banca.",
    href: "/concursos#catalogo-planejado",
    cta: "Achar minha preparação",
  },
  {
    icon: CalendarClock,
    title: "O edital ainda não saiu",
    description: "Comece um ano antes: treino pelo último edital do mesmo cargo e aviso quando sair o pré-edital.",
    href: "/concursos/2027",
    cta: "Ver próximos concursos",
  },
  {
    icon: Flag,
    title: "Estou na reta final",
    description: "Simulados e revisão dos artigos que você mais erra, até o dia da prova.",
    href: "/demo",
    cta: "Ver como funciona",
  },
  {
    icon: GraduationCap,
    title: "Vou fazer a OAB",
    description: "Treino de literalidade para o Exame de Ordem, com as edições anteriores da FGV como referência.",
    href: "/concursos#catalogo-planejado",
    cta: "Ver a preparação OAB",
  },
] as const;

/** "O que você encontra aqui": produtos atuais e os que estão em preparação (sem link). */
const PRODUCTS = [
  { icon: BookOpenCheck, title: "Questões por edital", description: "Múltipla escolha sobre a literalidade, no programa do seu edital, com fonte e artigo em cada item.", href: "/demo", status: "Disponível" },
  { icon: ScanSearch, title: "Raio-X da banca", description: "Onde cada banca concentra as cobranças e onde estão os seus erros, lado a lado.", href: "#raio-x", status: "Disponível" },
  { icon: LibraryBig, title: "Lei por artigo", description: "Leitura da lei seca com fonte oficial, versão identificada e o treino logo depois.", href: "/leis", status: "Disponível" },
  { icon: Layers3, title: "Mapas e simulados", description: "Mapas por intervalo de artigos e simulados montados pelo programa da edição.", href: "/demo", status: "Disponível" },
  { icon: CalendarClock, title: "Próximos concursos 2027", description: "Etapas de cada concurso com data e fonte oficial: autorização, banca, pré-edital, edital e prova.", href: "/concursos/2027", status: "Novo" },
  { icon: FileText, title: "Material direcionado por edital", description: "Metas semanais, lei seca vigente com alertas do STF, questões comentadas e simulado. Já disponível para PC-RJ Delegado na Assinatura Master; demais concursos em preparação.", href: "/materiais/pcrj-delegado", status: "No Master · PC-RJ Delegado" },
  { icon: Flag, title: "Retas finais por edital", description: "Revisão concentrada nas semanas antes da prova, com o que mais pesa no seu edital. Vai fazer parte da Assinatura Master.", href: null, status: "Em preparação" },
  { icon: BadgeCheck, title: "Assinatura Master", description: "Todas as preparações liberadas durante a assinatura, para quem mira mais de um concurso.", href: "#planos", status: "Disponível" },
] as const;

const TRUST_ITEMS = [
  {
    icon: Fingerprint,
    title: "Origem sempre visível",
    description:
      "Cada treino pode mostrar norma, artigo e acesso à fonte utilizada. Você sabe exatamente de onde veio o conteúdo.",
  },
  {
    icon: DatabaseZap,
    title: "Versão identificada",
    description:
      "O acervo organiza vigência e histórico editorial para que uma atualização não passe despercebida na sua preparação.",
  },
  {
    icon: FileCheck2,
    title: "Questões originais rastreáveis",
    description:
      "As inéditas são assistidas por IA, vinculadas a fontes oficiais e liberadas por aprovação automática autorizada pelo proprietário, com conferência posterior. Isso não equivale a revisão humana independente de cada item.",
  },
] as const;

const FAQS = [
  {
    question: "A Edital Lei Seca substitui a leitura da lei seca?",
    answer:
      "Não. A plataforma organiza a leitura e cria recuperação ativa logo depois dela. A proposta é fazer você voltar ao texto legal com direção e testar se a redação realmente permaneceu na memória.",
  },
  {
    question: "As alternativas são questões oficiais de concurso?",
    answer:
      "O treino usa questões originais assistidas por IA, com perfil próprio de banca e cargo. Elas não são questões oficiais da organizadora. Cadernos e gabaritos anteriores têm links para as fontes oficiais quando conferidos; incorporar suas questões ao treino exige autorização ou licença documentada.",
  },
  {
    question: "Como acompanho atualizações na legislação?",
    answer:
      "Consulte a fonte, a versão e a data de verificação do item. Alterações legislativas entram no fluxo editorial e podem exigir suspensão temporária de questões. A plataforma não substitui a conferência do Diário Oficial e do edital.",
  },
  {
    question: "Serve para concursos de nível médio e superior?",
    answer:
      "Sim, desde que as leis da sua carreira estejam disponíveis no acervo. Você personaliza disciplinas, banca e intensidade do roteiro em vez de receber uma trilha genérica.",
  },
  {
    question: "Como sei quando sai o edital do meu concurso?",
    answer:
      "O calendário de próximos concursos mostra a etapa de cada concurso (autorização, banca contratada, pré-edital, edital, inscrições e prova) com a data e o link da fonte oficial. Sem fonte oficial, a data aparece como \"sem data oficial\": nada é estimado.",
  },
  {
    question: "Posso começar antes do edital?",
    answer:
      "Sim. Enquanto o edital novo não sai, a preparação usa o programa oficial do último concurso do mesmo órgão e cargo, informado na página. Quando o novo edital é publicado, o programa é conferido e atualizado.",
  },
  {
    question: "Consigo estudar pelo celular?",
    answer:
      "Sim. A proposta é manter o mesmo progresso entre notebook, tablet e celular, com sessões curtas para aproveitar intervalos e revisões mais longas quando houver tempo.",
  },
] as const;

const homeStructuredData = {
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "WebPage",
      "@id": `${absoluteUrl()}#webpage`,
      url: absoluteUrl(),
      name: "Edital Lei Seca | Lei seca guiada pelo edital",
      description:
        "Plataforma de treino ativo da literalidade da lei com questões originais, fonte oficial e revisão distribuída.",
      inLanguage: "pt-BR",
      isPartOf: { "@id": WEBSITE_ID },
      about: { "@id": ORGANIZATION_ID },
      dateModified: "2026-11-29",
    },
    {
      "@type": "FAQPage",
      "@id": `${absoluteUrl()}#perguntas-frequentes`,
      mainEntity: FAQS.map((item) => ({
        "@type": "Question",
        name: item.question,
        acceptedAnswer: { "@type": "Answer", text: item.answer },
      })),
    },
  ],
};

function ArrowCta() {
  return (
    <span className="button__icon" aria-hidden="true">
      <ArrowRight size={18} />
    </span>
  );
}

const XRAY_ROWS = [
  ["Direitos e garantias fundamentais", "Prioridade alta", 88],
  ["Administração pública", "Prioridade alta", 76],
  ["Organização do Estado", "Prioridade média", 58],
  ["Controle de constitucionalidade", "Reforçar", 43],
] as const;

export default async function Home() {
  // O funil da home leva ao Master; com ele fechado, a home segue no modo prévio.
  const commerceOpen = await isMasterCommerceOpen();
  const contactOpen = isContactEnabled();
  const annualDiscountPercentage = getAnnualDiscountPercentage();
  const primaryHref = primaryCtaHref(commerceOpen, true);
  // Mesmos cards do catálogo (/concursos), para o filtro "uma preparação para cada edital".
  const referenceDate = new Date();
  const [opportunities, released] = isDatabaseConfigured()
    ? await Promise.all([listContestCalendarOpportunities(referenceDate), listReleasedContestProducts()])
    : [[], []];
  const editalCards = buildContestShowcase(opportunities, released.map((item) => item.slug), saoPauloCalendarDate(referenceDate),
    Object.fromEntries(released.map((item) => [item.slug, item.preparationMode as PreparationMode])));
  const categories = contestCategories.map((category) => ({ slug: category.slug, name: category.name }));

  return (
    <div className="els-ui" id="inicio" lang="pt-BR">
      <JsonLd data={homeStructuredData} />
      <a className="skip-link" href="#conteudo">
        Pular para o conteúdo
      </a>

      <LandingHeader commerceOpen={commerceOpen} />

      <main id="conteudo">
        <section className="els-hero" aria-labelledby="hero-title">
          <div className="els-container els-hero__grid">
            <div>
              <span className="els-eyebrow">
                <Sparkles aria-hidden="true" size={15} />
                Preparação pela lei seca do seu edital
              </span>
              <h1 className="els-h1" id="hero-title">
                <span>O seu edital decide.</span>
                <span>
                  A lei seca <mark className="els-mark">fica na memória.</mark>
                </span>
              </h1>
              <p className="els-lead">
                Escolha o concurso e treine os artigos que o programa cobra, do jeito que a banca pergunta. Para os
                concursos de 2027, comece antes do edital e receba o aviso quando ele sair.
              </p>

              <div className="els-actions">
                <Link className="button button--amber button--large" href="/concursos#catalogo-planejado">
                  Encontrar minha preparação
                  <ArrowCta />
                </Link>
                <Link className="button button--glass button--large" href="/concursos/2027">
                  Próximos concursos 2027
                </Link>
              </div>

              <ul className="els-assure" aria-label="Diferenciais do produto">
                <li>
                  <ShieldCheck aria-hidden="true" size={17} />
                  Fonte identificada
                </li>
                <li>
                  <Clock3 aria-hidden="true" size={17} />
                  Sessões que cabem na rotina
                </li>
                <li>
                  <BadgeCheck aria-hidden="true" size={17} />
                  Feito para concursos públicos
                </li>
              </ul>
            </div>

            <figure className="els-hero-media">
              <Image
                src="/assets/leiprova-ecosystem.png"
                alt="Edital Lei Seca em notebook, celular e tablet com questões, texto legal e painel de desempenho"
                width={1586}
                height={992}
                preload
                quality={75}
                sizes="(max-width: 960px) 94vw, 620px"
              />
              <figcaption>Interface ilustrativa</figcaption>
            </figure>
          </div>

          <div className="els-container els-features" aria-label="Recursos em destaque">
            {FEATURE_STRIP.map((feature) => {
              const Icon = feature.icon;
              return (
                <div key={feature.label}>
                  <Icon aria-hidden="true" size={18} />
                  <span>{feature.label}</span>
                </div>
              );
            })}
          </div>
        </section>

        <section className="els-section" data-theme="light" id="caminhos" aria-labelledby="paths-title">
          <div className="els-container">
            <div className="els-head--center">
              <span className="els-kicker">Escolha seu ponto de partida</span>
              <h2 className="els-h2" id="paths-title">
                Cada fase do concurso <em>pede um caminho.</em>
              </h2>
              <p className="els-sub">
                Edital publicado, edital por vir, reta final ou OAB: comece pelo que corresponde ao seu momento.
              </p>
            </div>
            <div className="els-grid els-grid--4">
              {START_PATHS.map((path) => {
                const Icon = path.icon;
                return (
                  <Link className="els-card els-card--link" href={path.href} key={path.title}>
                    <span className="els-icon-box">
                      <Icon aria-hidden="true" size={20} />
                    </span>
                    <h3>{path.title}</h3>
                    <p>{path.description}</p>
                    <span className="els-card__cta">
                      {path.cta} <ArrowRight aria-hidden="true" size={16} />
                    </span>
                  </Link>
                );
              })}
            </div>
          </div>
        </section>

        <section className="els-section" id="laboratorio" aria-labelledby="lab-title">
          <div className="els-container">
            <span className="els-kicker">A lei seca como a banca pergunta</span>
            <h2 className="els-h2" id="lab-title">
              A pegadinha aparece. <em>Você enxerga.</em>
            </h2>
            <p className="els-sub">
              Teste uma demonstração real da interação: escolha a palavra que completa a redação e veja por
              que o distrator parecia correto.
            </p>
            <LiteralLab />
          </div>
        </section>

        <section className="els-section" data-theme="light" id="produtos" aria-labelledby="products-title">
          <div className="els-container">
            <div className="els-head--center">
              <span className="els-kicker">O que você encontra aqui</span>
              <h2 className="els-h2" id="products-title">
                Tudo o que a preparação pede, <em>ligado ao edital.</em>
              </h2>
              <p className="els-sub">
                Os recursos conversam entre si: o que você erra no treino volta na revisão, no mapa e no simulado.
              </p>
            </div>
            <div className="els-grid els-grid--4">
              {PRODUCTS.map((product) => {
                const Icon = product.icon;
                const body = (
                  <>
                    <span className="els-product__top">
                      <span className="els-icon-box">
                        <Icon aria-hidden="true" size={20} />
                      </span>
                      <span className={product.href ? "els-pill" : "els-pill els-pill--muted"}>{product.status}</span>
                    </span>
                    <h3>{product.title}</h3>
                    <p>{product.description}</p>
                    {product.href ? (
                      <span className="els-card__cta">
                        Ver por dentro <ArrowRight aria-hidden="true" size={16} />
                      </span>
                    ) : null}
                  </>
                );
                return product.href ? (
                  <Link className="els-card els-card--link" href={product.href} key={product.title}>
                    {body}
                  </Link>
                ) : (
                  <article className="els-card" key={product.title}>
                    {body}
                  </article>
                );
              })}
            </div>
          </div>
        </section>

        <section className="els-section" id="editais" aria-labelledby="editais-title">
          <div className="els-container">
            <span className="els-kicker">Uma preparação para cada edital</span>
            <h2 className="els-h2" id="editais-title">
              O programa do seu concurso, <em>não uma trilha genérica.</em>
            </h2>
            <p className="els-sub">
              Filtre pela sua carreira. Onde o edital novo ainda não saiu, o treino usa o último edital do mesmo cargo
              e é atualizado quando o novo for publicado.
            </p>
            <EditalFilter cards={editalCards} categories={categories} />
          </div>
        </section>

        <section className="els-section" data-theme="light" id="metodo" aria-labelledby="method-title">
          <div className="els-container">
            <div className="els-head--center">
              <span className="els-kicker">Um ciclo de três passos, todo dia</span>
              <h2 className="els-h2" id="method-title">
                Ler é o começo. <em>Recuperar é o que fixa.</em>
              </h2>
              <p className="els-sub">
                O método coloca direção, prática e revisão na mesma sequência. Cada sessão termina com uma
                próxima ação clara.
              </p>
            </div>

            <div className="els-grid els-grid--3">
              {METHOD_STEPS.map((step) => (
                <article className="els-card" key={step.number}>
                  <span className="els-step__num" aria-hidden="true">
                    {step.number}
                  </span>
                  <span className="els-step__eyebrow">{step.eyebrow}</span>
                  <h3>{step.title}</h3>
                  <p>{step.description}</p>
                  <div className="els-step__detail">
                    <CheckCircle2 aria-hidden="true" size={16} />
                    {step.detail}
                  </div>
                </article>
              ))}
            </div>
            <div className="els-more">
              <Link className="button button--outline" href="/como-memorizar-lei-seca">
                Entender recuperação e revisão espaçada
                <ArrowCta />
              </Link>
            </div>
          </div>
        </section>

        <section className="els-section" data-theme="light" id="recursos" aria-labelledby="showcase-title">
          <div className="els-container">
            <span className="els-kicker">Veja por dentro</span>
            <h2 className="els-h2" id="showcase-title">
              Um só progresso. <em>Três telas.</em>
            </h2>
            <p className="els-sub">
              Planeje no notebook, revise no tablet e resolva uma rodada curta no celular. A experiência se
              adapta sem perder contexto.
            </p>

            <div className="els-showcase">
              <div className="els-visual">
              <figure className="els-browser">
                <div className="els-browser__bar" aria-hidden="true">
                  <i />
                  <i />
                  <i />
                  <span>editaleiseca.com.br/app/treinar</span>
                </div>
                <Image
                  src="/assets/app/rodada-desktop.webp"
                  alt="Tela real do app: rodada de questões com a alternativa correta e a errada destacadas"
                  width={1920}
                  height={1200}
                  loading="lazy"
                  quality={80}
                  sizes="(max-width: 960px) 92vw, 720px"
                />
              </figure>
              <figure className="els-phone">
                <Image
                  src="/assets/app/rodada-celular.webp"
                  alt="A mesma rodada no celular, com a escolha de confiança antes das alternativas"
                  width={780}
                  height={1560}
                  quality={80}
                  sizes="(max-width: 640px) 34vw, 190px"
                />
              </figure>
              <p className="els-visual__caption">Telas reais do app, com uma conta de demonstração.</p>
              </div>

              <div className="els-benefits">
                <article className="els-benefit">
                  <span className="els-icon-box">
                    <Target aria-hidden="true" size={19} />
                  </span>
                  <div>
                    <h3>Roteiro de hoje</h3>
                    <p>Abra a plataforma sabendo qual é a próxima tarefa.</p>
                  </div>
                </article>
                <article className="els-benefit">
                  <span className="els-icon-box">
                    <BrainCircuit aria-hidden="true" size={19} />
                  </span>
                  <div>
                    <h3>Fila adaptativa</h3>
                    <p>Artigos retornam conforme dificuldade e histórico de resposta.</p>
                  </div>
                </article>
                <article className="els-benefit">
                  <span className="els-icon-box">
                    <LibraryBig aria-hidden="true" size={19} />
                  </span>
                  <div>
                    <h3>Acervo organizado</h3>
                    <p>Leis, cadernos e simulados reunidos por disciplina e carreira.</p>
                  </div>
                </article>
              </div>
            </div>
          </div>
        </section>

        <section className="els-section" id="raio-x" aria-labelledby="xray-title">
          <div className="els-container els-split">
            <div>
              <span className="els-kicker">Raio-X de estudo</span>
              <h2 className="els-h2" id="xray-title">
                Nem todo artigo pede a <em>mesma energia.</em>
              </h2>
              <p className="els-sub">
                Cruze o perfil da banca, os tópicos do seu edital e o seu histórico de erros para decidir onde
                insistir primeiro.
              </p>
              <ul className="els-checks">
                <li>
                  <Check aria-hidden="true" size={17} />
                  Filtre por carreira, banca e disciplina
                </li>
                <li>
                  <Check aria-hidden="true" size={17} />
                  Veja artigos que merecem prioridade editorial
                </li>
                <li>
                  <Check aria-hidden="true" size={17} />
                  Combine incidência com o seu desempenho
                </li>
              </ul>
              <Link className="button button--amber" href="/demo">
                Ver uma demonstração
                <ArrowCta />
              </Link>
            </div>

            <div className="els-panel" aria-label="Exemplo ilustrativo do Raio-X">
              <div className="els-panel__top">
                <div>
                  <small>Visão ilustrativa</small>
                  <h3>Prioridade por banca</h3>
                </div>
                <span className="els-pill">Acervo conectado</span>
              </div>
              <div className="els-chips" aria-label="Exemplos de bancas">
                <span className="is-active">CEBRASPE</span>
                <span>FGV</span>
                <span>FCC</span>
                <span>VUNESP</span>
              </div>
              <div className="els-bars">
                {XRAY_ROWS.map(([label, status, width]) => (
                  <div key={label}>
                    <div>
                      <strong>{label}</strong>
                      <span>{status}</span>
                    </div>
                    <span className="els-bar">
                      <i style={{ width: `${width}%` }} />
                    </span>
                  </div>
                ))}
              </div>
              <p className="els-panel__note">
                Exemplo de interface. A disponibilidade varia conforme o acervo da carreira.
              </p>
            </div>
          </div>
        </section>

        <section className="els-section els-section--alt" aria-labelledby="trust-title">
          <div className="els-container">
            <div className="els-split">
              <div>
                <span className="els-kicker">Confiança antes da decoreba</span>
                <h2 className="els-h2" id="trust-title">
                  Estude a redação sabendo <em>de onde ela veio.</em>
                </h2>
                <p className="els-sub">
                  Literalidade exige cuidado editorial. Por isso, a interface foi pensada para deixar fonte,
                  versão e contexto ao alcance — sem transformar a plataforma em parecer jurídico.
                </p>
              </div>

              <div className="els-source">
                <div className="els-source__head">
                  <span>
                    <LockKeyhole aria-hidden="true" size={16} />
                    Registro de fonte
                  </span>
                  <span className="els-pill">Identificada</span>
                </div>
                <div className="els-source__doc">
                  <span className="els-icon-box">
                    <FileCheck2 aria-hidden="true" size={20} />
                  </span>
                  <div>
                    <small>Norma</small>
                    <strong>Constituição da República Federativa do Brasil</strong>
                    <p>Artigo, referência editorial e acesso à publicação utilizada.</p>
                  </div>
                </div>
                <ol className="els-timeline">
                  <li className="is-complete">Fonte vinculada</li>
                  <li className="is-complete">Revisão editorial</li>
                  <li>Disponível para treino</li>
                </ol>
              </div>
            </div>

            <div className="els-grid els-grid--3">
              {TRUST_ITEMS.map((item) => {
                const Icon = item.icon;
                return (
                  <article className="els-card" key={item.title}>
                    <span className="els-icon-box">
                      <Icon aria-hidden="true" size={20} />
                    </span>
                    <h3>{item.title}</h3>
                    <p>{item.description}</p>
                  </article>
                );
              })}
            </div>
            <div className="els-more els-more--left">
              <Link className="button button--outline" href="/fontes-e-atualizacao">
                Ver o acervo atual e a política de fontes
                <ArrowCta />
              </Link>
            </div>
          </div>
        </section>

        <section className="els-section els-pricing" data-theme="light" id="planos" aria-labelledby="pricing-title">
          <div className="els-container">
            <div className="els-head--center">
              <span className="els-kicker">{annualDiscountPercentage}% de desconto no anual</span>
              <h2 className="els-h2" id="pricing-title">
                Doze meses de método. <em>Um valor que cabe no mês.</em>
              </h2>
              <p className="els-sub">
                {commerceOpen
                  ? "Comece pelo anual para ter o ciclo completo de estudo por um valor equivalente a R$ 74,75 por mês. Se preferir, o plano mensal continua disponível."
                  : "Conheça primeiro o plano anual, equivalente a R$ 74,75 por mês. Esta é uma prévia: o checkout ainda não está aberto e nenhuma cobrança pode ser feita agora."}
              </p>
            </div>

            <PricingPlans commerceOpen={commerceOpen} contactOpen={contactOpen} />

            <p className="els-note">
              <LockKeyhole aria-hidden="true" size={17} />
              <span>
                {commerceOpen
                  ? "Checkout seguro. Você revisa plano, preço e condições antes de confirmar qualquer pagamento."
                  : "Valores de referência para validação. A abertura comercial depende da revisão final dos planos e documentos."}
              </span>
            </p>
          </div>
        </section>

        <section className="els-section els-section--tight" data-theme="light" aria-labelledby="guarantee-title">
          <div className="els-container els-guarantee">
            <div className="els-seal" aria-hidden="true">
              <div>
                <strong>7</strong>
                <small>dias</small>
              </div>
            </div>
            <div>
              <span className="els-kicker">
                {commerceOpen ? "Conheça sem pressa" : "Política prevista para o lançamento"}
              </span>
              <h2 id="guarantee-title">
                Sete dias para sentir se o método cabe na sua rotina.
              </h2>
              <p>
                Use o laboratório, monte seu roteiro e acompanhe as primeiras revisões. Se a experiência não
                fizer sentido para você, solicite o cancelamento e eventual reembolso dentro do prazo, conforme
                as condições apresentadas na oferta.
              </p>
            </div>
            <Link className="button button--amber" href={primaryHref}>
              {commerceOpen ? "Começar com o plano Foco" : "Ver planos e preço"}
              <ArrowCta />
            </Link>
          </div>
        </section>

        <section className="els-section els-section--alt" data-theme="light" aria-labelledby="faq-title">
          <div className="els-container els-faq">
            <div>
              <span className="els-kicker">Perguntas frequentes</span>
              <h2 className="els-h2" id="faq-title">
                Antes de começar, <em>vale saber.</em>
              </h2>
              <p className="els-sub">Respostas diretas sobre conteúdo, dispositivos e formas de acesso.</p>
              <div className="els-support">
                <span className="els-icon-box">
                  <MessagesSquare aria-hidden="true" size={19} />
                </span>
                <div>
                  <strong>Ainda ficou com dúvida?</strong>
                  <p>Converse com o suporte antes de escolher um plano.</p>
                </div>
                <Link href="/contato">Falar com suporte</Link>
              </div>
            </div>

            <div className="els-faq__list">
              {FAQS.map((item, index) => (
                <details key={item.question} open={index === 0}>
                  <summary>
                    {item.question}
                    <ChevronDown aria-hidden="true" size={18} />
                  </summary>
                  <p>{item.answer}</p>
                </details>
              ))}
            </div>
          </div>
        </section>

        <section className="els-final" aria-labelledby="final-cta-title">
          <div className="els-container">
            <span className="els-kicker">Seu próximo artigo pode virar memória hoje</span>
            <h2 id="final-cta-title">
              Leia. Escolha. Erre melhor. <span>Acerte quando valer ponto.</span>
            </h2>
            <p>
              {commerceOpen
                ? "Escolha o plano e monte seu primeiro roteiro de literalidade na Edital Lei Seca."
                : "Veja o plano, o preço e a mecânica do treino antes da abertura do checkout."}
            </p>
            <div className="els-actions">
              <Link className="button button--amber button--large" href={primaryHref}>
                {commerceOpen ? "Criar meu roteiro" : "Ver planos e preço"}
                <ArrowCta />
              </Link>
              <Link className="button button--glass button--large" href={howItWorksCta.href}>
                {howItWorksCta.label}
              </Link>
            </div>
          </div>
        </section>
      </main>

      <footer className="els-footer">
        <div className="els-container els-footer__top">
          <div className="els-footer__brand">
            <BrandMark />
            <p>
              Uma plataforma de treino ativo para quem precisa lembrar da redação legal quando a prova
              apertar.
            </p>
          </div>

          <div className="els-footer__links">
            <div>
              <strong>Produto</strong>
              <Link href="/como-memorizar-lei-seca">Como memorizar lei seca</Link>
              <Link href="/leis">Leis e artigos</Link>
              <Link href="/fontes-e-atualizacao">Fontes e atualização</Link>
              <a href="#laboratorio">Laboratório</a>
              <a href="#recursos">Recursos</a>
              <a href="#planos">Planos</a>
            </div>
            <div>
              <strong>Conta</strong>
              <Link href="/entrar">Entrar</Link>
              <Link href="/demo">Demonstração</Link>
              <Link href="/contato">Suporte</Link>
            </div>
            <div>
              <strong>Legal</strong>
              <Link href="/termos">Termos de uso</Link>
              <Link href="/privacidade">Privacidade</Link>
              <Link href="/reembolso">Política de reembolso</Link>
            </div>
          </div>
        </div>

        <div className="els-container els-footer__bottom">
          <p>© {new Date().getFullYear()} Edital Lei Seca. Todos os direitos reservados.</p>
          <p>
            Conteúdo meramente informativo e não oficial. A plataforma não presta consultoria jurídica nem
            substitui a publicação vigente no diário oficial.
          </p>
        </div>
      </footer>
    </div>
  );
}
