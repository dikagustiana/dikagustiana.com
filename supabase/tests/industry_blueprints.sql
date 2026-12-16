-- ============================================================================
-- industry_blueprints.sql: the rules of the Industry Blueprints tables, tested
-- in one transaction that is rolled back (docs/prd/industry-blueprints §8:
-- "Publish refused server-side unless both checks are true").
--
-- Run it after supabase/migrations/20261216120000_industry_blueprints.sql, as
-- the database owner (postgres), on a local database or on production:
--
--   psql "$SUPABASE_DB_URL" -f supabase/tests/industry_blueprints.sql
--
-- One line per case, PASS or FAIL, then a count. Nothing survives the
-- ROLLBACK: not the test users, not a blueprint, not a version, not a link.
-- The codes used (PRD-97, PRD-98, OPS-97, OPS-99) are outside the 56 real
-- ones, so a production run never meets a real row.
-- ============================================================================

BEGIN;

CREATE TEMP TABLE bp_test_result (
  n         serial PRIMARY KEY,
  case_name text NOT NULL,
  passed    boolean NOT NULL,
  detail    text
) ON COMMIT DROP;
GRANT ALL ON bp_test_result TO PUBLIC;
GRANT USAGE ON SEQUENCE bp_test_result_n_seq TO PUBLIC;

-- expect_error: p_sql, run as p_role, must be refused with p_state (and, when
-- given, a message containing p_constraint, which is what the client reads).
CREATE FUNCTION pg_temp.expect_error(p_case text, p_sql text, p_state text, p_role text DEFAULT NULL, p_constraint text DEFAULT NULL)
RETURNS void LANGUAGE plpgsql AS $fn$
DECLARE
  v_state text;
  v_msg text;
BEGIN
  BEGIN
    IF p_role IS NOT NULL THEN EXECUTE format('SET LOCAL ROLE %I', p_role); END IF;
    EXECUTE p_sql;
    RAISE EXCEPTION USING ERRCODE = 'BP001', MESSAGE = 'accepted';
  EXCEPTION WHEN OTHERS THEN
    GET STACKED DIAGNOSTICS v_state = RETURNED_SQLSTATE, v_msg = MESSAGE_TEXT;
  END;
  RESET ROLE;
  INSERT INTO bp_test_result (case_name, passed, detail)
  VALUES (
    p_case,
    v_state = p_state AND (p_constraint IS NULL OR position(p_constraint IN v_msg) > 0),
    format('%s: %s', v_state, left(v_msg, 200))
  );
END
$fn$;

-- expect_value: the text p_sql returns, as p_role, must equal p_expected. Effects are kept.
CREATE FUNCTION pg_temp.expect_value(p_case text, p_sql text, p_expected text, p_role text DEFAULT NULL)
RETURNS void LANGUAGE plpgsql AS $fn$
DECLARE
  v_got text;
  v_state text;
  v_msg text;
BEGIN
  BEGIN
    IF p_role IS NOT NULL THEN EXECUTE format('SET LOCAL ROLE %I', p_role); END IF;
    EXECUTE p_sql INTO v_got;
  EXCEPTION WHEN OTHERS THEN
    GET STACKED DIAGNOSTICS v_state = RETURNED_SQLSTATE, v_msg = MESSAGE_TEXT;
    v_got := format('error %s: %s', v_state, left(v_msg, 200));
  END;
  RESET ROLE;
  INSERT INTO bp_test_result (case_name, passed, detail)
  VALUES (p_case, v_got IS NOT DISTINCT FROM p_expected, format('got %s, expected %s', coalesce(v_got, '<null>'), p_expected));
END
$fn$;

INSERT INTO auth.users (id, email) VALUES
  ('00000000-0000-4000-8000-0000000000c1', 'bp-test-admin@example.invalid'),
  ('00000000-0000-4000-8000-0000000000d2', 'bp-test-reader@example.invalid');
INSERT INTO public.user_roles (user_id, role) VALUES ('00000000-0000-4000-8000-0000000000c1', 'admin');

CREATE FUNCTION pg_temp.as_user(p_uid text) RETURNS void LANGUAGE sql AS $$
  SELECT set_config('request.jwt.claims', json_build_object('sub', p_uid, 'role', 'authenticated')::text, true)
$$;

CREATE TEMP TABLE bp_module ON COMMIT DROP AS SELECT id FROM public.finance_modules ORDER BY track_slug, sort_order LIMIT 1;
GRANT SELECT ON bp_module TO PUBLIC;

-- --- Toolkits retired ---------------------------------------------------------
-- Production held no toolkit row when this was written. If a toolkit had been
-- published by apply time the migration keeps the tables, and this case says so.

SELECT pg_temp.expect_value('the Toolkits tables are retired',
  $$SELECT (to_regclass('public.toolkits') IS NULL AND to_regclass('public.toolkit_versions') IS NULL)::text$$,
  'true');

-- --- Shape -------------------------------------------------------------------

SELECT pg_temp.expect_error('a code outside PRD-NN / OPS-NN is refused',
  $$INSERT INTO public.blueprints (code, name_id, "group", stage_count) VALUES ('PRD-6', 'X', 'Produksi', 3)$$, '23514');
SELECT pg_temp.expect_error('a blank Indonesian name is refused',
  $$INSERT INTO public.blueprints (code, name_id, "group", stage_count) VALUES ('PRD-97', '  ', 'Produksi', 3)$$, '23514');
SELECT pg_temp.expect_error('a group outside the five is refused',
  $$INSERT INTO public.blueprints (code, name_id, "group", stage_count) VALUES ('PRD-97', 'X', 'Pertanian', 3)$$, '23514');
SELECT pg_temp.expect_error('a stage count of 0 is refused',
  $$INSERT INTO public.blueprints (code, name_id, "group", stage_count) VALUES ('PRD-97', 'X', 'Produksi', 0)$$, '23514');
SELECT pg_temp.expect_error('a status outside ready|segera is refused',
  $$INSERT INTO public.blueprints (code, name_id, "group", stage_count, plan_status) VALUES ('PRD-97', 'X', 'Produksi', 3, 'done')$$, '23514');

-- --- The publish gate --------------------------------------------------------

SELECT pg_temp.expect_error('a blueprint inserted as published, with no version, is refused',
  $$INSERT INTO public.blueprints (code, name_id, "group", stage_count, published) VALUES ('PRD-97', 'Uji', 'Produksi', 5, true)$$,
  '23514', NULL, 'blueprints_publish_checks');
SELECT pg_temp.expect_value('a draft is registered, every status segera, no IDX-IC code',
  $$WITH b AS (INSERT INTO public.blueprints (code, name_id, "group", stage_count) VALUES ('PRD-97', 'Uji', 'Produksi', 5)
    RETURNING published, process_status, plan_status, contribution_status, idx_ic_codes)
    SELECT format('%s %s %s %s %s', published::text, process_status, plan_status, contribution_status, idx_ic_codes) FROM b$$,
  'false segera segera segera {}');
SELECT pg_temp.expect_error('publishing with no current_version is refused',
  $$UPDATE public.blueprints SET published = true WHERE code = 'PRD-97'$$, '23514', NULL, 'blueprints_publish_checks');
SELECT pg_temp.expect_error('a current_version that is not a version of the code is refused',
  $$UPDATE public.blueprints SET current_version = '1.0' WHERE code = 'PRD-97'$$, '23514', NULL, 'blueprints_current_version_exists');

INSERT INTO public.blueprint_versions (code, version, content_sha256, checks) VALUES
  ('PRD-97', '1.0', repeat('a', 64), '{"no_client_data": false, "verify_financial_model": true}'),
  ('PRD-97', '1.1', repeat('b', 64), '{"no_client_data": true, "verify_financial_model": false}'),
  ('PRD-97', '1.2', repeat('c', 64), '{"no_client_data": true}'),
  ('PRD-97', '1.3', repeat('d', 64), '{"no_client_data": "true", "verify_financial_model": true}');

SELECT pg_temp.expect_error('publishing at a version with no_client_data false is refused',
  $$UPDATE public.blueprints SET current_version = '1.0', published = true WHERE code = 'PRD-97'$$, '23514', NULL, 'blueprints_publish_checks');
SELECT pg_temp.expect_error('publishing at a version with verify_financial_model false is refused',
  $$UPDATE public.blueprints SET current_version = '1.1', published = true WHERE code = 'PRD-97'$$, '23514', NULL, 'blueprints_publish_checks');
SELECT pg_temp.expect_error('publishing at a version with a check missing is refused (a null cast would have passed)',
  $$UPDATE public.blueprints SET current_version = '1.2', published = true WHERE code = 'PRD-97'$$, '23514', NULL, 'blueprints_publish_checks');
SELECT pg_temp.expect_error('publishing at a version with a check written as the string "true" is refused',
  $$UPDATE public.blueprints SET current_version = '1.3', published = true WHERE code = 'PRD-97'$$, '23514', NULL, 'blueprints_publish_checks');
SELECT pg_temp.expect_value('an unattested version can still be current while the blueprint is a draft',
  $$WITH b AS (UPDATE public.blueprints SET current_version = '1.0' WHERE code = 'PRD-97' RETURNING current_version) SELECT current_version FROM b$$,
  '1.0');

SELECT pg_temp.expect_value('v2.0 with both checks true and its plan file is added',
  $$WITH v AS (INSERT INTO public.blueprint_versions (code, version, content_sha256, xlsx_r2_path, changelog, checks)
    VALUES ('PRD-97', '2.0', repeat('e', 64), 'blueprints/PRD-97/2.0/PRD-97-v2.0.xlsx', 'First plan.', '{"no_client_data": true, "verify_financial_model": true}')
    RETURNING version) SELECT version FROM v$$,
  '2.0');
SELECT pg_temp.expect_value('publishing at the attested version is accepted',
  $$WITH b AS (UPDATE public.blueprints SET current_version = '2.0', published = true WHERE code = 'PRD-97'
    RETURNING format('%s %s', published::text, current_version)) SELECT * FROM b$$,
  'true 2.0');
SELECT pg_temp.expect_error('a published blueprint cannot move to an unattested version',
  $$UPDATE public.blueprints SET current_version = '1.1' WHERE code = 'PRD-97'$$, '23514', NULL, 'blueprints_publish_checks');
SELECT pg_temp.expect_error('a published blueprint cannot drop its current_version',
  $$UPDATE public.blueprints SET current_version = NULL WHERE code = 'PRD-97'$$, '23514', NULL, 'blueprints_publish_checks');
SELECT pg_temp.expect_value('statuses change on a published blueprint',
  $$WITH b AS (UPDATE public.blueprints SET process_status = 'ready' WHERE code = 'PRD-97' RETURNING process_status) SELECT * FROM b$$,
  'ready');

-- --- Versions ----------------------------------------------------------------

SELECT pg_temp.expect_error('a second 2.0 is refused',
  $$INSERT INTO public.blueprint_versions (code, version, content_sha256, checks) VALUES ('PRD-97', '2.0', repeat('f', 64), '{}')$$, '23505');
SELECT pg_temp.expect_error('a version that is not MAJOR.MINOR[.PATCH] is refused',
  $$INSERT INTO public.blueprint_versions (code, version, content_sha256) VALUES ('PRD-97', 'v3', repeat('f', 64))$$, '23514');
SELECT pg_temp.expect_error('a content hash that is not 64 hex characters is refused',
  $$INSERT INTO public.blueprint_versions (code, version, content_sha256) VALUES ('PRD-97', '3.0', 'abc')$$, '23514');
SELECT pg_temp.expect_error('a plan file under another version''s folder is refused',
  $$INSERT INTO public.blueprint_versions (code, version, content_sha256, xlsx_r2_path)
    VALUES ('PRD-97', '2.1', repeat('f', 64), 'blueprints/PRD-97/2.0/PRD-97-v2.1.xlsx')$$, '23514', NULL, 'blueprint_versions_path_matches');
SELECT pg_temp.expect_error('a plan file under another code''s folder is refused',
  $$INSERT INTO public.blueprint_versions (code, version, content_sha256, xlsx_r2_path)
    VALUES ('PRD-97', '2.1', repeat('f', 64), 'blueprints/PRD-98/2.1/PRD-97-v2.1.xlsx')$$, '23514', NULL, 'blueprint_versions_path_matches');
SELECT pg_temp.expect_error('a plan file outside blueprints/ or not .xlsx is refused',
  $$INSERT INTO public.blueprint_versions (code, version, content_sha256, xlsx_r2_path)
    VALUES ('PRD-97', '2.1', repeat('f', 64), 'toolkits/PRD-97/2.1/PRD-97-v2.1.xlsx')$$, '23514');
SELECT pg_temp.expect_error('a version is never updated',
  $$UPDATE public.blueprint_versions SET changelog = 'edited' WHERE code = 'PRD-97' AND version = '2.0'$$, '23514', NULL, 'blueprint_versions_insert_only');
SELECT pg_temp.expect_error('a version''s checks are never changed',
  $$UPDATE public.blueprint_versions SET checks = '{"no_client_data": true, "verify_financial_model": true}' WHERE code = 'PRD-97' AND version = '1.0'$$,
  '23514', NULL, 'blueprint_versions_insert_only');
SELECT pg_temp.expect_error('a version is never deleted',
  $$DELETE FROM public.blueprint_versions WHERE code = 'PRD-97' AND version = '1.0'$$, '23514', NULL, 'blueprint_versions_insert_only');
SELECT pg_temp.expect_error('the code stays once a version exists',
  $$UPDATE public.blueprints SET code = 'PRD-96' WHERE code = 'PRD-97'$$, '23514', NULL, 'blueprints_code_fixed');
SELECT pg_temp.expect_error('a blueprint with versions is not deleted',
  $$DELETE FROM public.blueprints WHERE code = 'PRD-97'$$, '23503');
SELECT pg_temp.expect_value('v2.1 is added with no plan file',
  $$WITH v AS (INSERT INTO public.blueprint_versions (code, version, content_sha256, checks)
    VALUES ('PRD-97', '2.1', repeat('f', 64), '{"no_client_data": true, "verify_financial_model": true}') RETURNING coalesce(xlsx_r2_path, 'none'))
    SELECT * FROM v$$,
  'none');

-- --- Module links ------------------------------------------------------------

INSERT INTO public.blueprints (code, name_id, "group", stage_count) VALUES ('PRD-98', 'Draf', 'Produksi', 4);
SELECT pg_temp.expect_value('a draft without versions may still change its code',
  $$WITH b AS (UPDATE public.blueprints SET code = 'OPS-97', "group" = 'Logistik' WHERE code = 'PRD-98' RETURNING code) SELECT * FROM b$$,
  'OPS-97');
INSERT INTO public.blueprint_modules (blueprint_code, module_id)
  SELECT c, id FROM bp_module, (VALUES ('PRD-97'), ('OPS-97')) AS x(c);
SELECT pg_temp.expect_error('a link to a blueprint that does not exist is refused',
  $$INSERT INTO public.blueprint_modules (blueprint_code, module_id) SELECT 'OPS-99', id FROM bp_module$$, '23503');

-- --- Who sees and writes what ------------------------------------------------

SELECT pg_temp.expect_value('anon sees the published blueprint, not the draft',
  $$SELECT string_agg(code, ',' ORDER BY code) FROM public.blueprints WHERE code IN ('PRD-97', 'OPS-97')$$, 'PRD-97', 'anon');
SELECT pg_temp.expect_value('anon sees only the attested versions of the published blueprint',
  $$SELECT string_agg(version, ',' ORDER BY version) FROM public.blueprint_versions WHERE code IN ('PRD-97', 'OPS-97')$$, '2.0,2.1', 'anon');
SELECT pg_temp.expect_value('anon sees the module link of the published blueprint only',
  $$SELECT string_agg(blueprint_code, ',' ORDER BY blueprint_code) FROM public.blueprint_modules WHERE blueprint_code IN ('PRD-97', 'OPS-97')$$,
  'PRD-97', 'anon');
SELECT pg_temp.expect_error('anon cannot insert a blueprint',
  $$INSERT INTO public.blueprints (code, name_id, "group", stage_count) VALUES ('OPS-99', 'X', 'Logistik', 3)$$, '42501', 'anon');
SELECT pg_temp.expect_error('anon cannot add a version',
  $$INSERT INTO public.blueprint_versions (code, version, content_sha256) VALUES ('PRD-97', '9.0', repeat('a', 64))$$, '42501', 'anon');

SELECT pg_temp.as_user('00000000-0000-4000-8000-0000000000d2');
SELECT pg_temp.expect_value('a signed-in reader sees what anon sees',
  $$SELECT string_agg(code, ',' ORDER BY code) FROM public.blueprints WHERE code IN ('PRD-97', 'OPS-97')$$, 'PRD-97', 'authenticated');
SELECT pg_temp.expect_value('a signed-in reader sees the attested versions only',
  $$SELECT string_agg(version, ',' ORDER BY version) FROM public.blueprint_versions WHERE code IN ('PRD-97', 'OPS-97')$$, '2.0,2.1', 'authenticated');
SELECT pg_temp.expect_error('a signed-in reader cannot insert a blueprint',
  $$INSERT INTO public.blueprints (code, name_id, "group", stage_count) VALUES ('OPS-99', 'X', 'Logistik', 3)$$, '42501', 'authenticated');
SELECT pg_temp.expect_error('a signed-in reader cannot add a version',
  $$INSERT INTO public.blueprint_versions (code, version, content_sha256) VALUES ('PRD-97', '9.0', repeat('a', 64))$$, '42501', 'authenticated');
SELECT pg_temp.expect_error('a signed-in reader cannot link a module',
  $$INSERT INTO public.blueprint_modules (blueprint_code, module_id) SELECT 'PRD-97', id FROM public.finance_modules
    WHERE id NOT IN (SELECT id FROM bp_module) LIMIT 1$$, '42501', 'authenticated');
SELECT pg_temp.expect_value('a signed-in reader''s unpublish changes nothing',
  $$WITH b AS (UPDATE public.blueprints SET published = false WHERE code = 'PRD-97' RETURNING 1) SELECT count(*)::text FROM b$$,
  '0', 'authenticated');
SELECT pg_temp.expect_value('a signed-in reader''s unlink removes nothing',
  $$WITH d AS (DELETE FROM public.blueprint_modules WHERE blueprint_code = 'PRD-97' RETURNING 1) SELECT count(*)::text FROM d$$,
  '0', 'authenticated');

SELECT pg_temp.as_user('00000000-0000-4000-8000-0000000000c1');
SELECT pg_temp.expect_value('the admin sees the draft too',
  $$SELECT string_agg(code, ',' ORDER BY code) FROM public.blueprints WHERE code IN ('PRD-97', 'OPS-97')$$, 'OPS-97,PRD-97', 'authenticated');
SELECT pg_temp.expect_value('the admin sees every version',
  $$SELECT count(*)::text FROM public.blueprint_versions WHERE code = 'PRD-97'$$, '6', 'authenticated');
SELECT pg_temp.expect_error('the admin, too, cannot publish at an unattested version',
  $$UPDATE public.blueprints SET current_version = '1.0', published = true WHERE code = 'PRD-97'$$, '23514', 'authenticated', 'blueprints_publish_checks');
SELECT pg_temp.expect_error('the admin, too, cannot change a version',
  $$UPDATE public.blueprint_versions SET changelog = 'x' WHERE code = 'PRD-97'$$, '42501', 'authenticated');
SELECT pg_temp.expect_value('the admin unpublishes',
  $$WITH b AS (UPDATE public.blueprints SET published = false WHERE code = 'PRD-97' RETURNING format('%s %s', published::text, current_version)) SELECT * FROM b$$,
  'false 2.0', 'authenticated');
SELECT pg_temp.expect_value('the admin unlinks a module',
  $$WITH d AS (DELETE FROM public.blueprint_modules WHERE blueprint_code = 'OPS-97' RETURNING 1) SELECT count(*)::text FROM d$$,
  '1', 'authenticated');

-- --- Report ------------------------------------------------------------------

SELECT CASE WHEN passed THEN 'PASS' ELSE 'FAIL' END AS result, case_name, detail
  FROM bp_test_result ORDER BY n;
SELECT format('%s passed, %s failed', count(*) FILTER (WHERE passed), count(*) FILTER (WHERE NOT passed)) AS total
  FROM bp_test_result;

ROLLBACK;
