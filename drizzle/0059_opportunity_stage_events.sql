-- Calendário 2027 (decisão do Vinícius, 29/11/2026): histórico de etapas com data e fonte oficial,
-- concursos seguidos pelo aluno e avisos por e-mail (no máximo 1 por concurso por etapa).
CREATE TABLE "opportunity_stage_events" (
	"id" bigint PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
	"opportunity_id" bigint NOT NULL REFERENCES "contest_opportunities"("id") ON DELETE restrict,
	"stage" text NOT NULL,
	"occurred_on" date,
	"source_document_id" bigint NOT NULL REFERENCES "opportunity_source_documents"("id") ON DELETE restrict,
	"detected_by" text NOT NULL,
	"status" text DEFAULT 'pending_review' NOT NULL,
	"proposal_reference" text,
	"reviewed_at" timestamp with time zone,
	"review_reference" text,
	"created_at" timestamp with time zone DEFAULT now() NOT NULL,
	CONSTRAINT "opportunity_stage_events_stage_check" CHECK ("stage" in ('authorized', 'commission_formed', 'organizer_selected', 'pre_notice', 'notice_published', 'registration_open', 'registration_closed', 'exam_scheduled', 'exam_held', 'result_published', 'homologated', 'closed', 'suspended', 'canceled')),
	CONSTRAINT "opportunity_stage_events_status_check" CHECK ("status" in ('pending_review', 'reviewed', 'rejected')),
	CONSTRAINT "opportunity_stage_events_detected_by_check" CHECK ("detected_by" in ('official_candidate', 'guardian_discovery', 'date_rule', 'owner')),
	CONSTRAINT "opportunity_stage_events_review_check" CHECK ("status" <> 'reviewed' or ("reviewed_at" is not null and "review_reference" is not null))
);
--> statement-breakpoint
CREATE UNIQUE INDEX "opportunity_stage_events_identity_uidx" ON "opportunity_stage_events" ("opportunity_id", "stage", "source_document_id");
--> statement-breakpoint
CREATE INDEX "opportunity_stage_events_opportunity_idx" ON "opportunity_stage_events" ("opportunity_id", "status");
--> statement-breakpoint
-- Evento revisado só com documento oficial aprovado da MESMA oportunidade.
CREATE OR REPLACE FUNCTION "assert_stage_event_source"()
RETURNS trigger
LANGUAGE plpgsql
AS $$
BEGIN
  IF NEW."status" = 'reviewed' AND NOT EXISTS (
    SELECT 1 FROM "opportunity_source_documents" source
    WHERE source."id" = NEW."source_document_id"
      AND source."opportunity_id" = NEW."opportunity_id"
      AND source."status" = 'approved'
  ) THEN
    RAISE EXCEPTION 'Etapa revisada exige documento oficial aprovado da mesma oportunidade.'
      USING ERRCODE = '23514';
  END IF;
  IF TG_OP = 'UPDATE' AND OLD."status" = 'reviewed' AND (
    NEW."stage" IS DISTINCT FROM OLD."stage"
    OR NEW."occurred_on" IS DISTINCT FROM OLD."occurred_on"
    OR NEW."source_document_id" IS DISTINCT FROM OLD."source_document_id"
  ) THEN
    RAISE EXCEPTION 'Etapa revisada não muda; registre um novo evento.'
      USING ERRCODE = '23514';
  END IF;
  RETURN NEW;
END;
$$;
--> statement-breakpoint
CREATE TRIGGER "opportunity_stage_events_source_check"
  BEFORE INSERT OR UPDATE ON "opportunity_stage_events"
  FOR EACH ROW EXECUTE FUNCTION "assert_stage_event_source"();
--> statement-breakpoint
CREATE TABLE "opportunity_follows" (
	"id" bigint PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
	"user_id" bigint NOT NULL REFERENCES "users"("id") ON DELETE cascade,
	"opportunity_id" bigint NOT NULL REFERENCES "contest_opportunities"("id") ON DELETE cascade,
	"unsubscribe_token" text NOT NULL UNIQUE,
	"unsubscribed_at" timestamp with time zone,
	"created_at" timestamp with time zone DEFAULT now() NOT NULL,
	CONSTRAINT "opportunity_follows_token_check" CHECK (length("unsubscribe_token") >= 32)
);
--> statement-breakpoint
CREATE UNIQUE INDEX "opportunity_follows_user_opportunity_uidx" ON "opportunity_follows" ("user_id", "opportunity_id");
--> statement-breakpoint
CREATE TABLE "opportunity_stage_alerts" (
	"id" bigint PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
	"follow_id" bigint NOT NULL REFERENCES "opportunity_follows"("id") ON DELETE cascade,
	"stage" text NOT NULL,
	"stage_event_id" bigint NOT NULL REFERENCES "opportunity_stage_events"("id") ON DELETE restrict,
	"status" text DEFAULT 'pending' NOT NULL,
	"provider_message_id" text,
	"last_error" text,
	"sent_at" timestamp with time zone,
	"created_at" timestamp with time zone DEFAULT now() NOT NULL,
	CONSTRAINT "opportunity_stage_alerts_stage_check" CHECK ("stage" in ('pre_notice', 'notice_published')),
	CONSTRAINT "opportunity_stage_alerts_status_check" CHECK ("status" in ('pending', 'sent', 'failed', 'skipped'))
);
--> statement-breakpoint
-- No máximo 1 e-mail por concurso seguido por etapa.
CREATE UNIQUE INDEX "opportunity_stage_alerts_follow_stage_uidx" ON "opportunity_stage_alerts" ("follow_id", "stage");
