\set ON_ERROR_STOP on

begin;

grant execute on function public.lock_editorial_approval_context(bigint[]) to :app_user;
grant execute on function public.lock_product_binding_review_product(text) to :app_user;
grant execute on function public.lock_editorial_agent_context(bigint,bigint[]) to :app_user;
grant execute on function public.lock_exam_document_review_edition(bigint) to :app_user;

alter default privileges in schema public revoke all privileges on tables from :app_user;
alter default privileges in schema public revoke all privileges on sequences from :app_user;
revoke all privileges on all tables in schema public from :app_user;
revoke all privileges on all sequences in schema public from :app_user;

grant select on
  plans,
  legal_acts,
  legal_source_snapshots,
  legal_text_snapshots,
  legal_cp_correction_evidence,
  legal_versions,
  legal_articles,
  questions,
  question_options,
  question_style_profiles,
  opportunity_question_contracts,
  question_contract_certifications,
  quiz_banks,
  quiz_career_tracks,
  quiz_career_specializations,
  quiz_subjects,
  quiz_topics,
  quiz_career_subjects,
  exam_editions,
  exam_edition_documents,
  exam_license_requests,
  contest_product_exam_references,
  contest_product_previous_exam_waivers,
  exam_source_portals,
  contest_categories,
  contest_category_careers,
  contest_opportunities,
  contest_opportunity_plans,
  contest_store_products,
  opportunity_source_documents,
  opportunity_organizer_assignments,
  opportunity_requirements,
  opportunity_analysis_snapshots,
  question_opportunities,
  stripe_connect_partners,
  stripe_connect_split_rules,
  stripe_connect_split_allocations,
  stripe_connect_transfer_batches,
  stripe_connect_transfers
to :app_user;

-- Pedidos avulsos só são atendidos por rotas autenticadas e webhook assinado.
grant select, insert, update on contest_orders, contest_purchases, contest_billing_invoices to :app_user;

-- Confirmações de compra: fila mutável, histórico append-only e sem DELETE.
grant select, insert, update on purchase_delivery_outbox to :app_user;
grant select, insert on purchase_delivery_events to :app_user;

-- Calendário 2027 (29/11/2026): etapas só são lidas pelo app; o Guardião (editorial-automation)
-- propõe etapas pendentes. A revisão (reviewed) roda com o papel dono, pelo caminho auditado.
grant select on opportunity_stage_events to :app_user;
grant insert (opportunity_id, stage, occurred_on, source_document_id, detected_by, proposal_reference)
  on opportunity_stage_events to :app_user;
-- Revisão automática autorizada (owner_standing_authorization, 12/10/2026) da etapa proposta.
grant update (status, reviewed_at, review_reference) on opportunity_stage_events to :app_user;
-- Concursos seguidos e avisos por e-mail (1 por concurso por etapa; descadastro por token).
grant select, insert, update on opportunity_follows, opportunity_stage_alerts to :app_user;

-- O formulário administrativo registra apenas a decisão humana da proposta exata.
-- Evidências e identidade do vínculo continuam imutáveis pelo papel do aplicativo.
grant select on contest_product_question_bindings to :app_user;
grant insert (
  id, product_slug, opportunity_id, requirement_id, question_id,
  source_document_id, source_snapshot_id, source_snapshot_checksum,
  legal_article_id, legal_version_id, legal_version_checksum, question_updated_at,
  requirement_text, source_locator, requirement_quote, legal_quote, scope_notes,
  evidence, proposed_by_user_id
) on contest_product_question_bindings to :app_user;
grant update (
  status, reviewed_by_user_id, reviewed_at, review_notes, updated_at
) on contest_product_question_bindings to :app_user;

grant select (
  id,
  public_id,
  source_document_id,
  document_url,
  source_host,
  file_name,
  mime_type,
  checksum_sha256,
  byte_length,
  page_count,
  page_texts,
  text_length,
  extraction_method,
  parser_version,
  source_policy,
  authorization_scope,
  authorized_at,
  authorized_by_user_id,
  initiated_by_user_id,
  status,
  approval_basis,
  reviewed_by_user_id,
  reviewed_at,
  review_notes,
  created_at,
  updated_at
) on opportunity_document_snapshots to :app_user;

grant insert (
  id,
  public_id,
  legal_article_id,
  question_contract_id,
  subject_id,
  topic_id,
  quiz_mode,
  style_bank_id,
  exam_edition_id,
  exam_edition_document_id,
  exam_edition_answer_key_document_id,
  exam_edition_answer_key_document_type,
  type,
  prompt,
  explanation,
  learning_objective,
  topic,
  difficulty,
  mutation_kind,
  exam_board_style,
  editorial_status,
  source_rights,
  source_title,
  source_url,
  source_rights_holder,
  license_basis,
  license_reference,
  licensed_at,
  license_expires_at,
  original_question_number,
  original_question_order,
  original_booklet,
  authorship_method,
  generator_model,
  prompt_version,
  created_by_user_id,
  reviewed_by_user_id,
  clean_room_attested_at,
  submitted_at,
  review_notes,
  similarity_max_bps,
  similarity_reference_public_id,
  originality_checked_at,
  verified_at,
  created_at,
  updated_at
) on questions to :app_user;

grant insert (binding_id,contract_id,question_content_hash,status,approval_reference,human_review,reviewed_by_user_id,reviewed_at)
  on question_contract_certifications to :app_user;
grant execute on function public.lock_question_contract_context(text[]) to :app_user;

grant update (
  editorial_status,
  created_by_user_id,
  reviewed_by_user_id,
  clean_room_attested_at,
  submitted_at,
  review_notes,
  similarity_max_bps,
  similarity_reference_public_id,
  originality_checked_at,
  verified_at,
  updated_at
) on questions to :app_user;

grant insert (
  id,
  question_id,
  option_key,
  text,
  is_correct,
  mutation_kind,
  rationale,
  sort_order
) on question_options to :app_user;

grant insert (
  id,
  public_id,
  legal_act_id,
  source_url,
  checksum_sha256,
  normalized_content,
  content_length,
  article_marker_count,
  http_status,
  status,
  initiated_by_user_id,
  reviewed_by_user_id,
  review_notes,
  fetched_at,
  last_seen_at,
  reviewed_at,
  created_at
) on legal_source_snapshots to :app_user;

grant insert (
  id,
  public_id,
  legal_act_id,
  monitor_snapshot_id,
  source_url,
  checksum_sha256,
  normalized_content,
  content_length,
  article_count,
  parser_version,
  status,
  initiated_by_user_id,
  reviewed_by_user_id,
  review_notes,
  fetched_at,
  last_seen_at,
  reviewed_at,
  created_at,
  updated_at
) on legal_text_snapshots to :app_user;

grant update (
  status,
  reviewed_by_user_id,
  review_notes,
  last_seen_at,
  reviewed_at,
  updated_at
) on legal_text_snapshots to :app_user;

grant insert (
  id,
  legal_act_id,
  source_url,
  checksum_sha256,
  published_at,
  valid_from,
  valid_until,
  verified_at,
  status,
  created_at
) on legal_versions to :app_user;

grant update (
  source_url,
  verified_at,
  status
) on legal_versions to :app_user;

grant insert (
  id,
  legal_version_id,
  article_ref,
  article_order,
  heading,
  path,
  literal_text,
  editorial_status,
  source_rights,
  created_at,
  updated_at
) on legal_articles to :app_user;

grant update (
  article_ref,
  article_order,
  heading,
  literal_text,
  editorial_status,
  source_rights,
  updated_at
) on legal_articles to :app_user;

grant update (
  http_status,
  status,
  reviewed_by_user_id,
  review_notes,
  last_seen_at,
  reviewed_at
) on legal_source_snapshots to :app_user;

grant update (
  last_http_status,
  last_page_title,
  last_final_url,
  last_error,
  last_checked_at,
  updated_at
) on exam_source_portals to :app_user;

grant insert (
  id,
  public_id,
  career_track_id,
  specialization_id,
  bank_id,
  institution_acronym,
  jurisdiction_code,
  source_external_id,
  title,
  organizer,
  jurisdiction,
  official_url,
  exam_date,
  duration_minutes,
  source_policy,
  source_content_stored,
  source_page_title,
  source_http_status,
  source_checked_at,
  created_by_user_id,
  updated_by_user_id,
  created_at,
  updated_at
) on exam_editions to :app_user;

grant update (
  title,
  organizer,
  jurisdiction,
  official_url,
  exam_date,
  duration_minutes,
  published_at,
  status,
  source_policy,
  source_content_stored,
  source_checked_at,
  updated_by_user_id,
  updated_at
) on exam_editions to :app_user;

-- Provas anteriores: a descoberta só insere uma proposta imutável. A decisão
-- jurídica/editorial posterior altera exclusivamente o estado e sua auditoria.
grant insert (
  public_id,
  exam_edition_id,
  document_type,
  title,
  source_url,
  source_host,
  published_at,
  source_checked_at,
  http_status,
  content_type,
  file_name,
  expected_question_count,
  distribution_mode,
  source_policy,
  checksum_sha256,
  storage_key,
  byte_length,
  rights_holder,
  license_basis,
  license_reference,
  license_evidence_checksum_sha256,
  license_evidence_checked_at,
  licensed_at,
  license_expires_at,
  initiated_by_user_id
) on exam_edition_documents to :app_user;

-- A automação pode preparar e acompanhar pedidos, mas não registrar concessão.
-- Evidência, decisão e aprovação continuam no fluxo humano dos documentos.
grant insert (
  public_id,
  exam_edition_id,
  bank_id,
  status,
  recipient_emails,
  subject,
  request_body,
  scope_fingerprint,
  initiated_by_user_id
) on exam_license_requests to :app_user;

grant update (
  status,
  recipient_emails,
  subject,
  request_body,
  scope_fingerprint,
  requested_at,
  last_follow_up_at,
  next_follow_up_at,
  follow_up_count,
  last_provider_message_id,
  response_reference,
  response_checksum_sha256,
  response_received_at,
  granted_at,
  expires_at,
  reviewed_by_user_id,
  reviewed_at,
  review_notes,
  updated_at
) on exam_license_requests to :app_user;

-- link_verified_at: reconferência semanal do worker; não altera a revisão.
grant update (
  http_status,
  source_checked_at,
  link_verified_at,
  status,
  reviewed_by_user_id,
  reviewed_at,
  review_notes,
  updated_at
) on exam_edition_documents to :app_user;

grant insert (
  public_id,
  product_slug,
  exam_edition_id,
  primary_document_id,
  primary_document_type,
  answer_key_document_id,
  answer_key_document_type,
  answer_key_decision_document_id,
  answer_key_decision_document_type,
  relationship,
  selection_verified_at,
  initiated_by_user_id
) on contest_product_exam_references to :app_user;

grant update (
  selection_verified_at,
  status,
  reviewed_by_user_id,
  reviewed_at,
  review_notes,
  updated_at
) on contest_product_exam_references to :app_user;

grant insert (
  public_id,
  slug,
  category_id,
  career_track_id,
  specialization_id,
  jurisdiction_code,
  scope,
  cycle_year,
  institution_acronym,
  institution_name,
  role_name,
  official_notice_number,
  title,
  summary,
  lifecycle_status,
  status_as_of,
  official_url,
  announced_at,
  notice_published_at,
  registration_starts_at,
  registration_ends_at,
  exam_date,
  source_checked_at,
  created_by_user_id,
  updated_by_user_id,
  is_featured
) on contest_opportunities to :app_user;

grant update (
  title,
  summary,
  exam_edition_id,
  lifecycle_status,
  status_as_of,
  official_url,
  announced_at,
  notice_published_at,
  registration_starts_at,
  registration_ends_at,
  exam_date,
  source_checked_at,
  editorial_status,
  published_at,
  updated_by_user_id,
  reviewed_by_user_id,
  reviewed_at,
  review_notes,
  is_featured,
  updated_at
) on contest_opportunities to :app_user;

grant insert (
  public_id,
  opportunity_id,
  document_type,
  source_external_id,
  title,
  source_url,
  source_host,
  published_at,
  observed_at,
  last_seen_at,
  checksum_sha256,
  http_status,
  content_type,
  source_policy,
  source_content_stored,
  supersedes_public_id,
  initiated_by_user_id
) on opportunity_source_documents to :app_user;

grant insert (
  public_id,
  source_document_id,
  document_url,
  source_host,
  file_name,
  mime_type,
  document_bytes,
  checksum_sha256,
  byte_length,
  page_count,
  extracted_text,
  page_texts,
  text_length,
  extraction_method,
  parser_version,
  source_policy,
  authorization_scope,
  authorized_at,
  initiated_by_user_id
) on opportunity_document_snapshots to :app_user;

grant update (
  status,
  approval_basis,
  authorized_by_user_id,
  reviewed_by_user_id,
  reviewed_at,
  review_notes,
  updated_at
) on opportunity_document_snapshots to :app_user;

grant update (
  document_type,
  source_external_id,
  title,
  published_at,
  observed_at,
  last_seen_at,
  checksum_sha256,
  http_status,
  content_type,
  supersedes_public_id,
  status,
  initiated_by_user_id,
  reviewed_by_user_id,
  reviewed_at,
  review_notes
) on opportunity_source_documents to :app_user;

grant insert (
  opportunity_id,
  quiz_bank_id,
  source_document_id,
  responsible_type,
  role,
  organizer_slug,
  organizer_name,
  valid_from,
  valid_until
) on opportunity_organizer_assignments to :app_user;

grant update (
  valid_until,
  status,
  reviewed_by_user_id,
  reviewed_at,
  review_notes,
  updated_at
) on opportunity_organizer_assignments to :app_user;

grant insert (
  opportunity_id,
  source_document_id,
  source_snapshot_id,
  subject_id,
  topic_id,
  legal_act_id,
  legal_article_id,
  requirement_text,
  source_locator,
  created_by_user_id
) on opportunity_requirements to :app_user;

grant update (
  subject_id,
  topic_id,
  legal_act_id,
  legal_article_id,
  requirement_text,
  source_locator,
  created_by_user_id,
  editorial_status,
  reviewed_by_user_id,
  reviewed_at,
  review_notes,
  updated_at
) on opportunity_requirements to :app_user;

-- Artigos adicionais de cada item do programa, gravados só na revisão do requisito.
grant select, insert on opportunity_requirement_articles to :app_user;

-- Estado de indexação das páginas de SEO (migration 0057): o app só lê; o job
-- scripts/seo/refresh-page-state.ts grava hash e data de mudança do conteúdo.
grant select, insert, update on seo_page_state to :app_user;

grant insert (
  public_id,
  opportunity_id,
  organizer_assignment_id,
  analysis_kind,
  methodology_version,
  lookback_years,
  window_start_year,
  window_end_year,
  sample_size,
  corpus_basis,
  corpus_rights_reference,
  methodology,
  scores,
  confidence_bps,
  limitations,
  created_by_user_id
) on opportunity_analysis_snapshots to :app_user;

grant update (
  methodology_version,
  lookback_years,
  window_start_year,
  window_end_year,
  sample_size,
  corpus_basis,
  corpus_rights_reference,
  methodology,
  scores,
  confidence_bps,
  limitations,
  status,
  reviewed_by_user_id,
  reviewed_at,
  updated_at
) on opportunity_analysis_snapshots to :app_user;

grant insert, delete on question_opportunities to :app_user;

grant select, insert, update on
  subscriptions,
  review_queue,
  study_days,
  user_daily_study_progress,
  checkout_attempts,
  stripe_events,
  rate_limit_counters,
  quiz_sessions
to :app_user;

grant select on users to :app_user;
grant insert (
  public_id,
  email,
  name,
  password_hash,
  terms_accepted_at,
  terms_version,
  privacy_version
) on users to :app_user;
grant update (
  password_hash,
  email_verified_at,
  stripe_customer_id,
  last_seen_at,
  updated_at
) on users to :app_user;

grant select, insert, update on account_access_tokens to :app_user;

grant insert (
  public_id,
  display_name,
  legal_name,
  email,
  country,
  currency,
  account_type,
  status,
  created_by_user_id,
  updated_by_user_id,
  created_at,
  updated_at
) on stripe_connect_partners to :app_user;
grant update (
  stripe_account_id,
  status,
  details_submitted,
  charges_enabled,
  payouts_enabled,
  requirements_currently_due,
  requirements_past_due,
  updated_by_user_id,
  updated_at
) on stripe_connect_partners to :app_user;

grant select, insert on
  user_attempts,
  question_reports,
  audit_logs,
  contact_messages
to :app_user;
-- /admin/relatos: muda só o status do relato e a data de fechamento.
grant update (status, resolved_at) on question_reports to :app_user;

grant select, insert, update on editorial_automation_jobs to :app_user;
grant select, insert, update on editorial_agent_work to :app_user;
grant select, insert on editorial_agent_runs to :app_user;

grant select, insert on quiz_session_questions to :app_user;
grant select, insert, update on quiz_session_answers to :app_user;

grant select, insert, delete on saved_study_filters to :app_user;
grant select, insert, update, delete on question_notebooks to :app_user;
grant select, insert, delete on question_notebook_items to :app_user;

grant delete on rate_limit_counters to :app_user;

grant delete on auth_sessions to :app_user;
grant select, insert, update on auth_sessions to :app_user;
grant usage on
  users_id_seq,
  subscriptions_id_seq,
  user_attempts_id_seq,
  question_reports_id_seq,
  audit_logs_id_seq,
  contact_messages_id_seq,
  stripe_connect_partners_id_seq,
  saved_study_filters_id_seq,
  question_notebooks_id_seq,
  questions_id_seq,
  question_options_id_seq,
  legal_source_snapshots_id_seq,
  legal_text_snapshots_id_seq,
  legal_versions_id_seq,
  legal_articles_id_seq,
  exam_editions_id_seq,
  exam_edition_documents_id_seq,
  exam_license_requests_id_seq,
  contest_product_exam_references_id_seq,
  contest_opportunities_id_seq,
  opportunity_source_documents_id_seq,
  opportunity_document_snapshots_id_seq,
  opportunity_organizer_assignments_id_seq,
  opportunity_requirements_id_seq,
  opportunity_analysis_snapshots_id_seq,
  opportunity_stage_events_id_seq,
  opportunity_follows_id_seq,
  opportunity_stage_alerts_id_seq
to :app_user;

-- Fontes complementares: somente leitura aprovada e fresca pela RLS.
grant select on legal_complementary_sources to :app_user;

commit;
