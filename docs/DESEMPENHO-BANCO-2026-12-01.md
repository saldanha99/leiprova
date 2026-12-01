# Desempenho do banco na VPS (01/12/2026)

Pedido do Vinícius: otimizar CPU e memória da VPS (Lei Prova + Wise Wolf + Everglades, 4 vCPU).

## Causas achadas
1. **Preparação editorial refazia o corpus todo dia.** `verify-cp-correction-source.sh` (cron :47) regrava
   `legal_versions.verified_at` da versão 112 do CP com o mesmo checksum. Como `verified_at::date` entrava no
   fingerprint (`AGENT_PREPARATION_CORPUS_HASH_SQL`), a virada do dia invalidava o cache dos ~7,6 mil requisitos:
   ~7,6 mil buscas full-text no corpus inteiro (5–6 h de banco por dia), quase sempre com `mappings:0`.
2. **Proposta de vínculos lia a `audit_logs` inteira por produto.** `editorial-release-chain.sh` roda
   `editorial:bindings:propose` para os 85 produtos a cada ciclo; cada execução fazia seq scan de ~190 MB.

## O que mudou
- Fingerprint sem `verified_at` (texto, checksum, URL, status, vigência e direitos continuam). Teste novo em
  `tests/editorial-agent-postgres.test.ts`. Efeito colateral aceito: o `verifiedOn` do pacote de mapeamento não é
  renovado só por nova conferência da mesma fonte.
- `scripts/propose-product-bindings.ts`: autoria buscada só para os requisitos do produto, pelo índice parcial
  `audit_logs_agent_prepared_requirement_idx` (migration 0060; em produção criado antes com `CONCURRENTLY`).
  Mesmo resultado conferido em 3 produtos; ~1,0 s → ~0,22 s por produto.
- Postgres sem reinício (`ALTER SYSTEM` + reload): `work_mem=16MB`. `random_page_cost=1.1` foi testado e revertido
  no mesmo dia: a seleção do lote de preparação (`product_content`) piorou e a página passou dos 300 s.

Como a fórmula do fingerprint mudou, 01/12 ainda tem uma última passada completa; o ganho da preparação aparece a
partir da virada de 02/12 (00:47 UTC).

## Como desfazer
- Código: `git revert <commit>` e rebuild de `editorial-automation` e `opportunity-approver` (alvo `migrator`);
  imagens anteriores marcadas como `leiprova-<serviço>:pre-perf-20261201`.
- Índice: `DROP INDEX CONCURRENTLY audit_logs_agent_prepared_requirement_idx;` (inofensivo manter).
- Parâmetro: `ALTER SYSTEM RESET work_mem; SELECT pg_reload_conf();`

## Propostas (não aplicadas)
- **Reinício do leiprova-db** (derruba conexões por alguns segundos, inclusive venda e entrega): no `command:` do
  serviço `db`, `shared_buffers=768MB`, `effective_cache_size=2GB`, `shared_preload_libraries=pg_stat_statements`
  e depois `CREATE EXTENSION pg_stat_statements;`. Fazer de madrugada, com backup antes.

## Aplicado depois (autorizado pelo Chefe de Gabinete, 01/12/2026)
- Cadeia de liberação: cron de `*/10` para `*/30` (`deploy/editorial-release-chain.cron` e `/etc/cron.d/leiprova-release-chain`).
  O worker de tempo real continua disparando a cadeia na hora quando há liberação. Desfazer: voltar a `*/10` nos dois.
- Monitor do CP: a verificação bem-sucedida (texto idêntico à captura) não regrava mais `legal_versions.verified_at`;
  a checagem fica em `last_seen_at` dos snapshots e na auditoria `editorial.legal_cp.source_verified`.
  Desfazer: `git revert` do commit e rebuild de `opportunity-approver`.
