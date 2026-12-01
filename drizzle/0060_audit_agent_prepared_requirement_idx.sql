-- Proposta de vínculos por produto (scripts/propose-product-bindings.ts): busca a autoria
-- "automation.agent.prepared" pelo requisito sem ler a audit_logs inteira.
-- Em produção o índice foi criado antes com CREATE INDEX CONCURRENTLY (01/12/2026); aqui é no-op.
CREATE INDEX IF NOT EXISTS "audit_logs_agent_prepared_requirement_idx" ON "audit_logs" (split_part("entity_id", ':', 2)) WHERE "action" = 'automation.agent.prepared';
