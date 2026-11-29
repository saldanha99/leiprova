# Plano 2027 — três frentes (pedido do Vinícius, 29/11/2026)

Foco: concursos de 2027. O concurseiro começa um ano antes, então o produto precisa saber **o que vai abrir**,
**em que etapa está** e **o que estudar enquanto o edital não sai**. Esta rodada entrega o plano, a lista de
concursos de 2027 confirmados em fonte oficial e a home nova **só no staging**. Nada vai para produção sem o OK
do Vinícius.

Decisões que dependem do Vinícius estão no fim (seção 6).

---

## 1. Frente 1 — Calendário de concursos 2027 ligado ao quiz

### 1.1 O que já existe (não refazer)
- `contest_opportunities`: um concurso/edição por linha, com `lifecycle_status` e as etapas de
  `src/lib/opportunities/domain.ts` (`authorized → commission_formed → organizer_selected → pre_notice →
  notice_published → registration_open → registration_closed → exam_scheduled → exam_held → result_published →
  homologated`, mais `suspended/canceled`) e as transições permitidas (`OPPORTUNITY_STAGE_TRANSITIONS`).
- Datas oficiais já modeladas: `announced_at`, `notice_published_at`, `registration_starts_at/ends_at`, `exam_date`,
  `status_as_of`, `official_url`, `source_checked_at`.
- `opportunity_source_documents`: cada documento oficial (tipo, título, URL, host, data de publicação, SHA-256,
  status de revisão). `opportunity_organizer_assignments`: banca/responsável revisado.
- Calendário público em `/concursos/calendario` e fases da vitrine (`src/lib/opportunities/calendar.ts`).
- Avanço automático só por data oficial revisada (`lifecycle-advance.ts`: inscrições encerradas, prova realizada).
- Preparação antes do edital: `preparation_mode=pre_notice` (edital anterior do mesmo órgão/cargo, decisão de
  19/11/2026) e `historical_training` (prova já aplicada; treino para o próximo).
- Guardião/descobertas: `editorial_agent_work kind=discovery`. Vigia `leiprova-editais-novos.sh` (só leitura):
  cruza produtos em treino histórico com as descobertas e lista possível edital novo.

### 1.2 O que falta
1. **Histórico de etapas com data e fonte.** Hoje só existe a etapa atual. Proposta: tabela nova
   `opportunity_stage_events`:

   | coluna | tipo | regra |
   |---|---|---|
   | `id` | bigint | |
   | `opportunity_id` | FK `contest_opportunities` | |
   | `stage` | text | um de `OPPORTUNITY_STAGES` |
   | `occurred_on` | date **nulo** | data **da fonte oficial**; nula = "sem data oficial" |
   | `source_document_id` | FK `opportunity_source_documents` **obrigatória** | sem documento oficial não há evento |
   | `detected_by` | text | `guardian_discovery`, `owner`, `date_rule` |
   | `status` | text | `pending_review` → `reviewed` (mesmo caminho auditado de 12/10/2026) ou `rejected` |
   | `reviewed_at`, `review_reference` | | `owner_standing_authorization`, `humanReview:false` |

   Índice único `(opportunity_id, stage, source_document_id)`. CHECK: `reviewed` exige documento com host oficial
   (lista de `official-document-policy.ts`). O `lifecycle_status` da oportunidade passa a ser o evento revisado mais
   avançado permitido por `OPPORTUNITY_STAGE_TRANSITIONS` — nunca um evento pendente.
2. **Concurso previsto sem edição definida.** `contest_opportunities` exige `cycle_year`, carreira e categoria; isso
   basta para "previsto 2027". `official_notice_number` fica nulo até o edital. Sem fonte oficial, o concurso **não
   entra** no calendário (pista não oficial fica só na fila do Guardião).
3. **Atualização automática.** Novo passo na linha do Guardião: quando uma descoberta casa com um concurso do
   calendário (mesmo casamento por órgão/cargo/UF da vigia), grava o documento em `opportunity_source_documents`
   (`pending_review`) e propõe um `opportunity_stage_events` (`pending_review`). A revisão automática autorizada
   promove o evento; a vigia passa a avisar também **pré-edital** e **edital** dos concursos 2027 (hoje avisa só os
   produtos em treino histórico). Aviso ao Vinícius pelo relatório do Maestro; ao aluno, só depois (e-mail fechado).
4. **Ligação calendário → preparação.** Cada concurso do calendário aponta para o produto dele
   (`contest_store_products.opportunity_id`). Até o edital: `pre_notice`/`historical_training` com o último edital.
   Quando o evento `notice_published` é revisado: o produto entra na fila de reconferência do programa (fluxo
   existente) e a página troca para o edital novo.
5. **Página pública "Próximos concursos 2027".** Reaproveitar `/concursos/calendario` com: filtro por carreira
   (as 8 categorias de `lib/opportunities/categories.ts`) e por etapa; linha do tempo de etapas por concurso com
   data e link oficial; "sem data oficial" quando `occurred_on` é nulo; link "começar a preparação".
   URL proposta: `/concursos/2027` (canônica) + link no menu "Concursos 2027".

### 1.3 Critérios de aceite
- Nenhuma data exibida sem `source_document_id` revisado. Teste: evento sem documento é recusado pelo banco.
- Etapa não retrocede (transições de `domain.ts`), exceto `suspended`.
- Vigia: saída nova `PRE_EDITAL`/`EDITAL` para concurso 2027, com link oficial, sem duplicar aviso.
- Página: filtros por carreira e etapa funcionam sem JavaScript (links com query) e com JavaScript.

### 1.4 Ordem de entrega
1. Migration `opportunity_stage_events` + testes de regra (staging). 2. Carga dos concursos 2027 confirmados
(seção 4) como `pending_review` → revisão automática. 3. Página `/concursos/2027`. 4. Guardião + vigia.

---

## 2. Frente 2 — "Material direcionado por edital"

### 2.1 Referência de formato (só estrutura)
A pasta `Shared/edital-lei-seca/materiais/mpsp-analista-bruto/` (material pago de terceiros) foi usada **apenas pelos
nomes de pastas e arquivos**: 16 semanas, cada uma com "metas da semana" e resumos por tema ("Matéria – Tema"), um
simulado com enunciado e gabarito comentado separados e um plano de estudo. Nenhum PDF foi aberto, nenhum texto ou
questão foi extraído, nada disso vai ao Git, ao site ou a provedores. Vídeos não foram processados.

### 2.2 Produto nosso
Por edital (cargo + banca + edição):
1. **Plano de metas semanais** (N semanas até a prova): matéria, tema, artigos de lei seca para ler, quantidade de
   questões do nosso treino e revisão.
2. **Resumo por tema**: texto próprio + **os artigos que mais caem naquela banca** (Raio-X histórico licenciado e
   classificação de disciplinas do programa) com a literalidade oficial (Planalto/fonte oficial versionada).
3. **Questões comentadas**: inéditas da fábrica, já com fonte e artigo, comentário próprio. Prova anterior pública
   só como referência de perfil (nunca copiada sem licença — `LICENCIAMENTO-PROVAS-ANTERIORES.md`).
4. **Simulado** com gabarito comentado, montado pelo programa da edição (motor de simulados existente).
5. Entrega: **PDF** (gerado do mesmo conteúdo) + **área do aluno** (`/app`, liberada pela compra).

### 2.3 Pipeline
```
programa oficial (edital ou edital anterior) ──► classificação de disciplinas/temas (existente)
        │                                              │
        ▼                                              ▼
peso por banca (Raio-X histórico licenciado) ──► plano de N semanas (determinístico: peso × tamanho do tema)
        │
        ▼
por tema: artigos da lei seca (fonte oficial versionada) + resumo autoral (motor editorial, fila do Maestri)
        + questões inéditas aprovadas (linha de liberação) + comentário
        │
        ▼
montagem: JSON do material (versão + hash das fontes) ──► área do aluno + PDF (render do servidor)
        │
        ▼
gates: fonte oficial, identidade edição/cargo/banca, vigência da lei, originalidade (comparação com a referência
privada fica FORA do pipeline do autor), auditoria `owner_standing_authorization`
```
- Tabela nova `edital_materials` (produto, versão, semanas, status, hash) e `edital_material_items` (semana, tema,
  artigos, resumo, questões). PDF gerado sob demanda e guardado por versão.
- Checkout: o fluxo por concurso que já existe (`contest_store_products` + Stripe) com um item novo "material".
  Entrega pela `purchase_delivery_outbox` existente. Canal comercial só abre com OK do Vinícius.

### 2.4 Piloto
- **MPSP Analista**: só se houver previsão oficial para 2027 (ver seção 4). Se não houver, o piloto é o primeiro
  concurso 2027 da lista com pré-edital ou banca contratada em fonte oficial e com produto/edital anterior no acervo.
- Escopo do piloto: 4 semanas de metas + resumos dos temas dessas semanas + 1 simulado; PDF e área do aluno no
  staging. Venda só depois do OK (preço e nome).

---

## 3. Frente 3 — Home com a mesma arquitetura de informação do Decorando

Referência: estrutura da home de decorandoaleiseca.com.br (e `BENCHMARK-FUNCIONAL-DECORANDO-2026-09-13.md`).
Copiamos a **ordem e a função** das seções. Textos, nomes de produto, visual e marca são nossos; nenhum texto,
imagem ou layout foi copiado.

| Seção da referência | Nossa seção (staging) | Conteúdo |
|---|---|---|
| Menu (Home · Assinaturas · Retas Finais · OAB · Mapas · Blog) | Menu: Preparações · Concursos 2027 · Produtos · Assinatura · Método | Só rotas que existem |
| Hero com a oferta principal | "O seu edital decide. A lei seca fica na memória." | CTA: encontrar preparação; Próximos concursos 2027 |
| "Escolha o caminho da sua aprovação" | **Escolha seu ponto de partida** | Edital publicado · Edital ainda não saiu · Reta final · OAB |
| "A lei seca do jeito que a banca cobra" | **A lei seca como a banca pergunta** | Laboratório de literalidade (demo real) + Raio-X da banca |
| "O que só o Decorando tem" (cards + ver por dentro) | **O que você encontra aqui** | Questões por edital (= o "Vade Mecum de Questões"), Raio-X da banca, Lei por artigo, Mapas e simulados, Próximos concursos 2027 (novo), Material direcionado por edital (em preparação), Retas finais por edital (em preparação), Assinatura Master |
| "Um curso direcionado para cada edital" + filtros | **Uma preparação para cada edital** | Filtro: Mais recentes + as 8 carreiras do catálogo (Jurídicas, Policiais, Cartórios, Fiscal e Controle, Procuradorias, Trabalhistas, Tribunais, Legislativa), com os cards reais de `/concursos` |
| "Um ciclo de três passos, todo dia" | **Um ciclo de três passos, todo dia** | Direção → literalidade → revisão (método existente) |
| Telas do produto | Um só progresso, três telas | Telas reais do app |
| Depoimentos | **não entra** | Sem depoimento real registrado. Entra quando houver, com autorização |
| Vídeo explicativo | **não entra** | Sem vídeo nosso. Sugestão: gravar 60–90 s do app |
| Planos | Planos (preços atuais já aprovados) | Nenhum preço novo |
| FAQ | FAQ + 2 perguntas (edital por vir, calendário) | |

Arquivos: `src/app/page.tsx`, `src/components/landing/EditalFilter.tsx` (filtro por carreira, client),
`src/components/landing/LandingHeader.tsx` (menu), `src/app/els-ui.css` (blocos novos),
`src/components/qa-environment-notice.tsx` (faixa "STAGING · PRÉVIA").

---

## 4. Concursos de 2027 confirmados em fonte oficial

Pesquisa de 29/11/2026, só em fonte oficial: site do órgão, Diário Oficial, PNCP ou site da banca. Notícia de cursinho
serviu só de pista. "Sem data oficial" quer dizer que a fonte não traz a data; nada foi estimado. Antes de entrar no
calendário, cada item passa pelo caminho auditado: documento em `opportunity_source_documents` e evento revisado.

### 4.1 Confirmados (edital novo ou fase em 2027)

| Órgão | Cargo(s) | Carreira | Etapa | Data (fonte) | Banca | Fonte oficial |
|---|---|---|---|---|---|---|
| Receita Federal | Auditor-Fiscal (30), Analista-Tributário (116) | Fiscal e Controle | autorizado → comissão → contratação da banca | Portaria MGI 5.505 de 03/07/2026; comissão em 09/11/2026; notícia de 24/11/2026: edital "até o início de janeiro de 2027" | FGV (dispensa no PNCP, contrato não assinado) | [Fazenda, 24/11/2026](https://www.gov.br/fazenda/pt-br/assuntos/noticias/2026/novembro/receita-federal-avanca-na-contratacao-da-fgv-para-organizacao-do-concurso-da-carreira-tributaria-e-aduaneira) |
| AGU | Advogado da União, Procurador da Fazenda Nacional, Procurador Federal (50 cada), Procurador do Bacen (20) | Procuradorias | autorizado (grupo de trabalho) | ofício MGI noticiado em 02/07/2026; Exame Nacional da Advocacia Pública criado em 12/11/2026 | sem banca | [AGU](https://www.gov.br/agu/pt-br/comunicacao/noticias/mgi-libera-concurso-da-agu-para-170-cargos-em-carreiras-juridicas) · [Exame](https://www.gov.br/agu/pt-br/comunicacao/noticias/agu-lanca-exame-nacional-da-advocacia-publica) |
| TRT-3 (MG) | Servidores (cadastro de reserva) | Trabalhistas | autorizado "para 2027" | 15/10/2026 | sem banca | [TRT-3](https://portal.trt3.jus.br/internet/conheca-o-trt/comunicacao/noticias-institucionais/orgao-especial-autoriza-concurso-publico-do-trt-mg-para-2027) |
| PC-RJ | Delegado de 3ª Classe | Carreiras Policiais | banca contratada (pré-edital) | contrato 39/2026 de 08/06/2026, vigente até 26/06/2027 | Cesgranrio | [PNCP](https://pncp.gov.br/app/contratos?q=concurso%20delegado%20cesgranrio) |
| PC-RJ | Perito Criminal, Perito Legista, Piloto | Carreiras Policiais | banca contratada (pré-edital) | contrato 92/2026 de 19/10/2026 | FGV | [PNCP](https://pncp.gov.br/app/contratos?q=concurso%20perito%20policia%20civil) |
| PC-PA | Cargos da área-fim | Carreiras Policiais | comissão formada | DOE/PA 36.720 de 05/08/2026, p. 9 | sem banca | [DOE/PA](https://www.ioepa.com.br/arquivos/2026/2026.08.05.DOE.pdf) |
| MPRJ | Promotor de Justiça Substituto (XL) | Carreiras Jurídicas | pré-edital (regulamento aprovado) | Deliberação CSMP 87 de 22/10/2026 | não definida | [MPRJ](https://www.mprj.mp.br/documents/20184/1616250/deliberacaocsmpn87_regulamentodoxlconcursodacarreiradomprj.pdf) |
| DPE-RN | Defensor Público Substituto | Carreiras Jurídicas | banca contratada (pré-edital) | DOE/RN 16.216 de 15/08/2026, p. 3 | Cebraspe | [DOE/RN](https://www.defensoria.rn.def.br/media/dpe_doe/DOE_16.216_-_15_DE_AGOSTO_DE_2026_-_S%C3%81BADO.pdf) |
| TJMG | Cartórios (Edital 1/2024) | Cartórios | suspenso, com nova comissão | DJe de 31/03 e 04/05/2026; ENAC exigido (Res. CNJ 696, de 26/08/2026) | Consulplan | [Consulplan](https://www.consulplan.net/concurso/index/1767) · [CNJ](https://atos.cnj.jus.br/atos/detalhar/7011) |
| DPE-PB | Técnico e Analista (Assistente Jurídico) | Carreiras Jurídicas | inscrições reabertas | 02/12/2026 a 04/01/2027; provas em 28/02/2027 | FCC | [FCC](https://www.concursosfcc.com.br/concursos/dpepb126/index.html) |
| DPE-AM | Servidores (VI concurso) | Carreiras Jurídicas | edital publicado | inscrições de 30/11/2026 a 04/01/2027; objetivas em 07/03/2027 | FCC | [FCC](https://www.concursosfcc.com.br/concursos/dpeam124/index.html) |
| PC-PE | Agente, Escrivão, Delegado (1.315) | Carreiras Policiais | inscrições abertas | até 16/12/2026; provas em 07/03/2027 (Agente/Escrivão) e 14/03/2027 (Delegado) | Cebraspe | [Cebraspe](https://www.cebraspe.org.br/concursos/PC_PE_26) |
| TRF-3 | Analista (Judiciária, Oficial de Justiça, TI), Técnico | Tribunais | inscrições encerradas | prova em 31/01/2027 | Vunesp | [TRF-3](https://web.trf3.jus.br/noticias/Noticiar/ExibirNoticia/447699-inscricoes-abertas-para-concurso-de-servidores-da) |
| TRT-4 | Analista (com Oficial de Justiça), Técnico (com Polícia Judicial) | Trabalhistas | inscrições encerradas | provas em 31/01/2027; TAF em 08 e 09/05/2027 | FCC | [FCC](https://www.concursosfcc.com.br/concursos/trt4r125/index.html) |
| TRT-8 | Analista, Técnico | Trabalhistas | inscrições encerradas | prova prevista em 17/01/2027 (conferir a retificação de 29/10/2026) | FCC | [FCC](https://www.concursosfcc.com.br/concursos/trt8r126/index.html) |
| TJPB | Analista (Judiciária, TI, Contabilidade) | Tribunais | inscrições encerradas | provas em 24/01/2027 | FGV | [FGV](https://conhecimento.fgv.br/concursos/tjpb26) |
| Câmara dos Deputados | Analista Legislativo (66) | Área Legislativa | inscrições encerradas | sem data oficial da prova (edital não lido) | Cebraspe | [Cebraspe](https://www.cebraspe.org.br/concursos/CD_26_ANALISTA) |
| CGU | Auditor Federal de Finanças e Controle (60) | Fiscal e Controle | inscrições encerradas | sem data oficial da prova (edital não lido) | Cebraspe | [Cebraspe](https://www.cebraspe.org.br/concursos/CGU_26_AFFC) |
| TRF-5 | Juiz Federal Substituto | Carreiras Jurídicas | em andamento | discursiva e sentença em 04 e 05/04/2027 (datas prováveis) | FGV | [FGV](https://conhecimento.fgv.br/concursos/trf5juiz26) |

Concursos de 2026 com fase final em 2027, sem valor para o calendário de aberturas: PC-MA (Cebraspe), DPE-RJ (FGV),
PGE-RJ, PGE-AL (Cebraspe) e Sefaz-AL (Cebraspe). As fontes estão no relatório da pesquisa.

### 4.2 Sem fonte oficial (fora do calendário até aparecer o ato)
- **MPSP (Analista Jurídico, Analista de Promotoria, Oficial de Promotoria):** blogs citam os Avisos PGJ 840, 842 e
  850/2026 (DO de 20/10/2026), mas esse DO não está no site do MPSP. **Não há previsão oficial confirmada para 2027.**
- **TJSP Escrevente:** blogs citam editais de 19/10/2026 (Vunesp, prova em 14/03/2027); nem a Vunesp nem o TJSP
  mostram esses editais. Tratar como duvidoso.
- PC-SP (banca Vunesp?), PC-MG (Cofin, 3 mil vagas?), PC-BA (AOCP?), PRF, INSS, PF, TCU, MPU, DPU, TRT-23, TRF-1/6,
  TCE-RJ, TJMG servidores, TJ-GO e TJ-AM (plano de contratações), Sefaz-BA, TCE-PB, DPE-AL/RO/GO: só notícia, ato
  oficial não localizado. Ficam na fila do Guardião.

### 4.3 Piloto do material (frente 2)
MPSP Analista **não tem previsão oficial confirmada**, então não serve de piloto agora. Candidatos com ato oficial e
lei seca forte: **MPRJ Promotor (pré-edital, regulamento de 22/10/2026)**, **PC-RJ Delegado (Cesgranrio contratada)**
ou **DPE-RN Defensor (Cebraspe contratada)**. Recomendação: PC-RJ Delegado (banca definida; o perfil Cesgranrio
permite o plano de metas). Decisão do Vinícius.

---

## 5. Staging

- Endereço: https://staging-editaleiseca.179-236-255-4.sslip.io (nome técnico sem DNS próprio; o antigo
  `homolog.leiprova.2b.app.br` saiu do DNS e a VPS antiga não é mais usada).
- Contêiner `leiprova-staging` na VPS de produção, imagem `leiprova-staging:<commit>` com o build feito fora da VPS
  (só o `standalone` vai para a VPS; nenhum build pesado ao lado da produção).
- Banco `leiprova_staging`: cópia da produção com usuários anonimizados e sessões, tokens, contatos e fila de
  entrega apagados; papel próprio `leiprova_staging` sem acesso ao banco de produção.
- Sem Stripe, sem e-mail, sem workers, flags comerciais fechadas, `X-Robots-Tag: noindex` e faixa
  "STAGING · PRÉVIA" em todas as páginas.
- Desligar: `docker rm -f leiprova-staging`, remover o bloco do Caddyfile, `drop database leiprova_staging`,
  `drop role leiprova_staging`.

---

## 6. Decisões do Vinícius

1. **Nomes dos produtos** (hoje provisórios na home): "Questões por edital", "Raio-X da banca", "Lei por artigo",
   "Mapas e simulados", "Próximos concursos 2027", "Material direcionado por edital", "Retas finais por edital",
   "Assinatura Master".
2. **Preço** do Material direcionado por edital e das Retas finais (e se entram na Assinatura Master).
3. **Piloto do material**: MPSP Analista não tem previsão oficial confirmada; escolher entre PC-RJ Delegado (recomendado), MPRJ Promotor e DPE-RN Defensor (seção 4.3).
4. **Publicar a home nova** em produção (depois de ver o staging).
5. **Depoimentos e vídeo**: só com depoimento real autorizado e vídeo nosso.
6. **Aviso ao aluno** quando sair pré-edital/edital: e-mail continua fechado; abrir só com OK.

## 7. Pendência encontrada nesta rodada
- `tests/fgv-historical-lote2.test.ts` (PCPR Delegado, "título numerado com dois-pontos") já falhava na `main` antes
  desta branch: 1 falha em 2.626 testes. Não é desta mudança; fica para correção própria.

## 8. Status em 29/11/2026 (decisões do Vinícius: "faça tudo com sua recomendação")

**Produção (commit e89035b, deploy às ~04:30 UTC):**
- Home nova + menu (Preparações · Concursos 2027 · Produtos · Assinatura · Método). Todos os 41 links da home
  respondem 200. Itens "em preparação" (Material direcionado, Retas finais) sem botão de compra, com a nota
  "vai fazer parte da Assinatura Master". Nenhum preço novo.
- Migration 0059 (`opportunity_stage_events`, `opportunity_follows`, `opportunity_stage_alerts`) e grants.
- `/concursos/2027` com filtros por carreira e etapa: **15 concursos**, dos quais **12 carregados nesta rodada
  com etapa e data oficiais** (13 etapas com data e link: Receita, AGU, TRT-3, PC-RJ Delegado, PC-RJ Perito,
  PC-PA, MPRJ XL, DPE-RN, PC-PE (edital e inscrições), TRT-4, TRT-8, TJPB); mais Câmara, PC-BA e PC-MA que já
  existiam (sem evento de etapa: "sem data oficial").
- Fora da carga: TRF-3 (a fonte não traz a data de publicação do edital), CGU (sem data oficial da prova, exigida
  na etapa "inscrições encerradas"), DPE-PB e DPE-AM servidores (sem par categoria/carreira adequado), TJMG cartórios
  (suspenso). MPSP e TJSP Escrevente seguem sem fonte oficial.
- Aviso por e-mail: "Avisar quando sair o edital" (só com conta), 1 e-mail por concurso por etapa, descadastro por
  token com confirmação. Roda na automação editorial a cada 6 h: descoberta oficial do Guardião → etapa proposta →
  revisão autorizada (pré-edital avança a etapa; edital fica para completar datas) → aviso.
- Vigia `leiprova-editais-novos.sh`: linhas `CALENDARIO_PRE_EDITAL` / `CALENDARIO_EDITAL`.
- Volta: `/opt/leiprova/backups/release-calendario-20261129/rollback.sh` (imagens `:pre-calendario-20261129`,
  commit anterior fe42287). Backup do banco: `/opt/leiprova/backups/leiprova-20261129T041842Z.dump`
  (sha256 e8cb8cae…d9b937). As tabelas novas são aditivas.

**Staging (só staging):** piloto do Material direcionado PC-RJ Delegado em
`/materiais/piloto/pcrj-delegado` (4 semanas, 13 temas, 52 questões comentadas, simulado de 30 com gabarito
comentado). PDF para revisão: `OpenBot/Shared/edital-lei-seca/piloto-pcrj-delegado/piloto-pcrj-delegado-4-semanas.pdf`.
Resumos sem revisão humana: aguardam o Revisor. Venda avulsa só depois do piloto aprovado e da proposta de preço.

**Testes:** e2e no staging com descoberta sintética (proposta → revisão → 1 aviso; 2ª rodada 0 envios);
0 falsos positivos em 212 descobertas reais de 30 dias depois da correção do caso PC-MA.
Pendência de fonte: o front do PNCP (`/app/`) derrubava conexões em 29/11; os contratos da PC-RJ usam o registro
da API pública do PNCP. O site do MPRJ não responde ao IP da VPS (a aprovação rodou de fora, pelo túnel).

## 9. Material direcionado PC-RJ Delegado na Assinatura Master (29/11/2026, e545a62)
- Revisor: v1 bloqueada (8 pontos), v2 aprovada com 0 bloqueios; ajustes finais de capa, ligaduras e Q51 (STF HC 104.339).
- Produção: `https://editaleiseca.com.br/materiais/pcrj-delegado`. Assinante Master (`validMasterSubscription`) abre o
  material e baixa o PDF (`/materiais/pcrj-delegado/pdf`, arquivo em `private/`, fora de `/public`); quem não assina vê
  o convite, sem conteúdo nem download. Sem venda avulsa e sem preço novo. Card da home: "No Master · PC-RJ Delegado".
- Teste em produção com usuário e assinatura sintéticos (apagados ao fim): Master 200 + PDF 200; sem assinatura e
  anônimo: convite e PDF 303.
- Volta: `sh /opt/leiprova/backups/release-material-20261129/rollback.sh` (imagens `:pre-material-20261129`, commit
  e89035b). Backup: `leiprova-20261129T050801Z.dump` (sha256 5d24fa0d…91b7fad6). Sem migration nesta release.
- Pipeline do material (para os próximos concursos): `src/lib/materials/quality.ts` + `tests/edital-material-quality.test.ts`.
