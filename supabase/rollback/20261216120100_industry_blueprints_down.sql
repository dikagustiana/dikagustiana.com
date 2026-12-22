-- =============================================================================
-- Rollback of supabase/migrations/20261216120000_industry_blueprints.sql.
--
-- Kept OUT of supabase/migrations/ so `supabase db push` never applies it. Run
-- by hand, only on request, and only after the app no longer reads blueprints
-- (revert the code first: /admin/blueprints, the module pages' "Blueprint:"
-- line and the landing's card 06 query them). The plan files stay in R2 under
-- blueprints/; list them before dropping if they are to be kept or removed:
--   select xlsx_r2_path from public.blueprint_versions
--    where xlsx_r2_path is not null order by published_at;
--
-- The Toolkits tables that the migration retired are NOT recreated here. If
-- they are wanted back, apply supabase/migrations/20261024170000_toolkits.sql
-- again (it creates them empty) after this rollback.
-- =============================================================================
BEGIN;
DROP TABLE IF EXISTS public.blueprint_modules;
DROP TABLE IF EXISTS public.blueprint_versions;
DROP TABLE IF EXISTS public.blueprints;
DROP FUNCTION IF EXISTS public.blueprint_versions_guard();
DROP FUNCTION IF EXISTS public.blueprints_publish_gate();
DROP FUNCTION IF EXISTS public.blueprints_code_guard();
COMMIT;
