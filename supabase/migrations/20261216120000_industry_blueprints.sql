-- =============================================================================
-- Industry Blueprints (docs/prd/industry-blueprints/README.md §2 step 2, §8).
--
-- Blueprints replace Toolkits. The plumbing is the Toolkits plumbing
-- (20261024170000_toolkits.sql), renamed: files in R2 under a key that names
-- the version, signed by an edge function (blueprint-file, was toolkit-file),
-- versions that are never changed or deleted, and a publish gate on two
-- attestations that the server checks whatever the form did.
--
--   public.blueprints          one row per sub-industry code (PRD-06, OPS-40):
--                              names, group and stage count copied from the
--                              build's index (src/content/blueprints/
--                              index.json) when the admin registers it, the
--                              three tab statuses (ready|segera), published,
--                              and current_version, the version readers get.
--   public.blueprint_versions  one row per published version: the SHA-256 of
--                              the committed content JSON it was published
--                              at, the business plan .xlsx in R2 (optional),
--                              changelog, and the two attestations in checks.
--                              Insert-only. The file is in dg-books-public at
--                              blueprints/<code>/<version>/<code>-v<version>.xlsx,
--                              so a key once published is never overwritten
--                              and a v1 link still opens v1 after v2.
--   public.blueprint_modules   many-to-many to public.finance_modules: the
--                              module pages' "Blueprint:" line.
--
-- The content itself (flowcharts, steps, plan specs) is NOT here: it is JSON
-- the build script commits (npm run build:blueprints). The database holds
-- what the admin decides: statuses, versions, publish, module links.
--
-- The publish gate. Toolkits held the attestations on the toolkit row and
-- checked them with a CHECK. Here they belong to a version, so the gate is a
-- trigger on blueprints (blueprints_publish_gate): published = true only when
-- current_version names a version of this code whose
--   checks @> '{"no_client_data": true, "verify_financial_model": true}'
-- Containment as in Toolkits, never `(checks->>'k')::boolean`: with a key
-- missing that is null, and the string "true" is not true
-- (supabase/tests/industry_blueprints.sql has both cases). The same trigger
-- refuses a current_version that is not a version of the code. A version is
-- never changed or deleted, so a blueprint that passed the gate keeps
-- passing it. Readers see only attested versions of published blueprints
-- (RLS below), so every file a reader can reach carries both attestations.
--
-- The guards RAISE with ERRCODE check_violation and a CONSTRAINT name, and
-- start their MESSAGE with that same name: PostgREST passes the message on but
-- not the constraint field, and the admin page (src/hooks/queries/
-- useBlueprints.ts) recognises the refusal by it. The names are stable:
--   blueprints_publish_checks          published without an attested version
--   blueprints_current_version_exists  current_version is not a version of it
--   blueprints_code_fixed              code changed after a version exists
--   blueprint_versions_insert_only     a version updated or deleted
--   blueprint_versions_path_matches    xlsx_r2_path outside blueprints/<code>/<version>/
--
-- idx_ic_codes is kept for the IDX-IC mapping (§8), which the owner deferred:
-- it is not seeded here and nothing reads it yet.
--
-- Toolkits retire in this migration (§8: "if production has no published
-- toolkit rows, drop them in the same migration; otherwise keep them and
-- write nothing destructive"). On 2026-12-16 production held 0 rows in both
-- toolkit tables (read-only check). The DO block at the end drops the two
-- tables and their guard functions only when public.toolkits has no
-- published row at apply time; otherwise it raises a NOTICE and leaves them.
-- It uses to_regclass, so it is a no-op where they are already gone.
--
-- Admin checks are inlined EXISTS over public.user_roles, never has_role(), as
-- in 20261024100000_books_shelves.sql and the Toolkits migration.
--
-- Apply on its own through the Supabase MCP apply_migration (never
-- `supabase db push`), after the app code that reads blueprints is merged and
-- before blueprint-file is deployed. Test: supabase/tests/
-- industry_blueprints.sql (one transaction, rolled back). Rollback:
-- supabase/rollback/20261216120100_industry_blueprints_down.sql.
-- =============================================================================

CREATE TABLE public.blueprints (
  code                 text        PRIMARY KEY CONSTRAINT blueprints_code_shape CHECK (code ~ '^(PRD|OPS)-[0-9]{2}$'),
  name_id              text        NOT NULL CONSTRAINT blueprints_name_id_present CHECK (length(btrim(name_id)) > 0),
  name_en              text        NOT NULL DEFAULT '',
  "group"              text        NOT NULL CONSTRAINT blueprints_group_known CHECK (
                                     "group" IN ('Produksi', 'Dagang & distribusi', 'Logistik', 'Jasa & properti', 'Tambang & konstruksi')
                                   ),
  stage_count          integer     NOT NULL CONSTRAINT blueprints_stage_count_positive CHECK (stage_count > 0),
  idx_ic_codes         text[]      NOT NULL DEFAULT '{}',
  process_status       text        NOT NULL DEFAULT 'segera' CONSTRAINT blueprints_process_status_known CHECK (process_status IN ('ready', 'segera')),
  plan_status          text        NOT NULL DEFAULT 'segera' CONSTRAINT blueprints_plan_status_known CHECK (plan_status IN ('ready', 'segera')),
  contribution_status  text        NOT NULL DEFAULT 'segera' CONSTRAINT blueprints_contribution_status_known CHECK (contribution_status IN ('ready', 'segera')),
  published            boolean     NOT NULL DEFAULT false,
  current_version      text,
  created_at           timestamptz NOT NULL DEFAULT now(),
  updated_at           timestamptz NOT NULL DEFAULT now()
);
COMMENT ON TABLE public.blueprints IS
  'Industry Blueprints (/finance/blueprints): one row per sub-industry code. Published only at a current_version whose checks are both true.';
COMMENT ON COLUMN public.blueprints.idx_ic_codes IS
  'IDX-IC sub-industry codes this blueprint covers. Reserved: the mapping is deferred and nothing seeds or reads it yet.';
COMMENT ON COLUMN public.blueprints.current_version IS
  'The version readers get; a version of this code (blueprints_current_version_exists).';

CREATE TRIGGER update_blueprints_updated_at
  BEFORE UPDATE ON public.blueprints
  FOR EACH ROW EXECUTE FUNCTION public.update_updated_at_column();

CREATE TABLE public.blueprint_versions (
  id              uuid        PRIMARY KEY DEFAULT gen_random_uuid(),
  code            text        NOT NULL REFERENCES public.blueprints(code) ON DELETE RESTRICT,
  version         text        NOT NULL CONSTRAINT blueprint_versions_version_shape CHECK (version ~ '^[0-9]+\.[0-9]+(\.[0-9]+)?$'),
  content_sha256  text        NOT NULL CONSTRAINT blueprint_versions_sha256_shape CHECK (content_sha256 ~ '^[0-9a-f]{64}$'),
  xlsx_r2_path    text        UNIQUE CONSTRAINT blueprint_versions_path_shape CHECK (
                                xlsx_r2_path ~ '^blueprints/(PRD|OPS)-[0-9]{2}/[0-9]+\.[0-9]+(\.[0-9]+)?/[A-Za-z0-9_.-]{1,120}\.xlsx$'
                              ),
  changelog       text,
  checks          jsonb       NOT NULL DEFAULT '{}'::jsonb,
  published_at    timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT blueprint_versions_code_version_key UNIQUE (code, version)
);
COMMENT ON TABLE public.blueprint_versions IS
  'One row per blueprint version. Insert-only: a new version is a new row and, with a plan file, a new R2 key.';
COMMENT ON COLUMN public.blueprint_versions.content_sha256 IS
  'SHA-256 (hex) of src/content/blueprints/<code>.json as committed when the version was added.';
COMMENT ON COLUMN public.blueprint_versions.checks IS
  '{"no_client_data": true, "verify_financial_model": true}: the two attestations the admin form asks for.';

CREATE INDEX idx_blueprint_versions_latest ON public.blueprint_versions (code, published_at DESC);

CREATE TABLE public.blueprint_modules (
  blueprint_code  text NOT NULL REFERENCES public.blueprints(code) ON DELETE CASCADE ON UPDATE CASCADE,
  module_id       uuid NOT NULL REFERENCES public.finance_modules(id) ON DELETE CASCADE,
  PRIMARY KEY (blueprint_code, module_id)
);
COMMENT ON TABLE public.blueprint_modules IS
  'Which Finance modules show a "Blueprint:" line for which blueprint (published blueprints only).';

CREATE INDEX idx_blueprint_modules_module ON public.blueprint_modules (module_id);

-- -----------------------------------------------------------------------------
-- Guards
-- -----------------------------------------------------------------------------

-- A version is written once, at the key its code and version name.
CREATE FUNCTION public.blueprint_versions_guard()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = ''
AS $fn$
BEGIN
  IF TG_OP <> 'INSERT' THEN
    RAISE EXCEPTION USING
      ERRCODE = 'check_violation',
      CONSTRAINT = 'blueprint_versions_insert_only',
      MESSAGE = 'blueprint_versions_insert_only: a blueprint version is never changed or deleted; add a new version instead';
  END IF;
  IF new.xlsx_r2_path IS NOT NULL
     AND left(new.xlsx_r2_path, length('blueprints/' || new.code || '/' || new.version || '/'))
         IS DISTINCT FROM 'blueprints/' || new.code || '/' || new.version || '/' THEN
    RAISE EXCEPTION USING
      ERRCODE = 'check_violation',
      CONSTRAINT = 'blueprint_versions_path_matches',
      MESSAGE = format('blueprint_versions_path_matches: xlsx_r2_path must start with blueprints/%s/%s/', new.code, new.version);
  END IF;
  RETURN new;
END
$fn$;

CREATE TRIGGER blueprint_versions_guard
  BEFORE INSERT OR UPDATE OR DELETE ON public.blueprint_versions
  FOR EACH ROW EXECUTE FUNCTION public.blueprint_versions_guard();

-- current_version is a version of this code; published needs it attested.
CREATE FUNCTION public.blueprints_publish_gate()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = ''
AS $fn$
DECLARE
  v_checks jsonb;
BEGIN
  IF new.current_version IS NOT NULL THEN
    SELECT v.checks INTO v_checks
      FROM public.blueprint_versions v
     WHERE v.code = new.code AND v.version = new.current_version;
    IF NOT FOUND THEN
      RAISE EXCEPTION USING
        ERRCODE = 'check_violation',
        CONSTRAINT = 'blueprints_current_version_exists',
        MESSAGE = format('blueprints_current_version_exists: %s has no version %s', new.code, new.current_version);
    END IF;
  END IF;
  IF new.published AND (
       new.current_version IS NULL
       OR NOT (v_checks @> '{"no_client_data": true, "verify_financial_model": true}'::jsonb)
     ) THEN
    RAISE EXCEPTION USING
      ERRCODE = 'check_violation',
      CONSTRAINT = 'blueprints_publish_checks',
      MESSAGE = 'blueprints_publish_checks: a blueprint is published only at a version whose no_client_data and verify_financial_model checks are both true';
  END IF;
  RETURN new;
END
$fn$;

CREATE TRIGGER blueprints_publish_gate
  BEFORE INSERT OR UPDATE ON public.blueprints
  FOR EACH ROW EXECUTE FUNCTION public.blueprints_publish_gate();

-- A blueprint's code names its keys; it cannot move once a version exists.
CREATE FUNCTION public.blueprints_code_guard()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = ''
AS $fn$
BEGIN
  IF new.code IS DISTINCT FROM old.code
     AND EXISTS (SELECT 1 FROM public.blueprint_versions v WHERE v.code = old.code) THEN
    RAISE EXCEPTION USING
      ERRCODE = 'check_violation',
      CONSTRAINT = 'blueprints_code_fixed',
      MESSAGE = 'blueprints_code_fixed: a blueprint with a version keeps its code';
  END IF;
  RETURN new;
END
$fn$;

CREATE TRIGGER blueprints_code_guard
  BEFORE UPDATE OF code ON public.blueprints
  FOR EACH ROW EXECUTE FUNCTION public.blueprints_code_guard();

ALTER TABLE public.blueprint_versions ENABLE ALWAYS TRIGGER blueprint_versions_guard;
ALTER TABLE public.blueprints ENABLE ALWAYS TRIGGER blueprints_publish_gate;
ALTER TABLE public.blueprints ENABLE ALWAYS TRIGGER blueprints_code_guard;

REVOKE ALL ON FUNCTION public.blueprint_versions_guard() FROM PUBLIC, anon, authenticated;
REVOKE ALL ON FUNCTION public.blueprints_publish_gate() FROM PUBLIC, anon, authenticated;
REVOKE ALL ON FUNCTION public.blueprints_code_guard() FROM PUBLIC, anon, authenticated;

-- -----------------------------------------------------------------------------
-- Row security: anon reads published only; the admin reads and writes all
-- -----------------------------------------------------------------------------

ALTER TABLE public.blueprints ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.blueprint_versions ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.blueprint_modules ENABLE ROW LEVEL SECURITY;

REVOKE ALL ON public.blueprints, public.blueprint_versions, public.blueprint_modules FROM anon, authenticated;
GRANT SELECT ON public.blueprints, public.blueprint_versions, public.blueprint_modules TO anon;
GRANT SELECT, INSERT, UPDATE, DELETE ON public.blueprints TO authenticated;
GRANT SELECT, INSERT ON public.blueprint_versions TO authenticated;
GRANT SELECT, INSERT, UPDATE, DELETE ON public.blueprint_modules TO authenticated;

-- blueprints

CREATE POLICY blueprints_select_anon
  ON public.blueprints FOR SELECT TO anon
  USING (published);

CREATE POLICY blueprints_select_authenticated
  ON public.blueprints FOR SELECT TO authenticated
  USING (
    published
    OR EXISTS (
      SELECT 1 FROM public.user_roles ur
      WHERE ur.user_id = (SELECT auth.uid()) AND ur.role = 'admin'::public.app_role
    )
  );

CREATE POLICY blueprints_write_admin
  ON public.blueprints FOR ALL TO authenticated
  USING (EXISTS (
    SELECT 1 FROM public.user_roles ur
    WHERE ur.user_id = (SELECT auth.uid()) AND ur.role = 'admin'::public.app_role
  ))
  WITH CHECK (EXISTS (
    SELECT 1 FROM public.user_roles ur
    WHERE ur.user_id = (SELECT auth.uid()) AND ur.role = 'admin'::public.app_role
  ));

-- blueprint_versions: a reader sees the attested versions of a published
-- blueprint, so no unattested file is reachable through blueprint-file.

CREATE POLICY blueprint_versions_select_anon
  ON public.blueprint_versions FOR SELECT TO anon
  USING (
    checks @> '{"no_client_data": true, "verify_financial_model": true}'::jsonb
    AND EXISTS (SELECT 1 FROM public.blueprints b WHERE b.code = blueprint_versions.code AND b.published)
  );

CREATE POLICY blueprint_versions_select_authenticated
  ON public.blueprint_versions FOR SELECT TO authenticated
  USING (
    (
      checks @> '{"no_client_data": true, "verify_financial_model": true}'::jsonb
      AND EXISTS (SELECT 1 FROM public.blueprints b WHERE b.code = blueprint_versions.code AND b.published)
    )
    OR EXISTS (
      SELECT 1 FROM public.user_roles ur
      WHERE ur.user_id = (SELECT auth.uid()) AND ur.role = 'admin'::public.app_role
    )
  );

CREATE POLICY blueprint_versions_insert_admin
  ON public.blueprint_versions FOR INSERT TO authenticated
  WITH CHECK (EXISTS (
    SELECT 1 FROM public.user_roles ur
    WHERE ur.user_id = (SELECT auth.uid()) AND ur.role = 'admin'::public.app_role
  ));

-- blueprint_modules

CREATE POLICY blueprint_modules_select_anon
  ON public.blueprint_modules FOR SELECT TO anon
  USING (EXISTS (SELECT 1 FROM public.blueprints b WHERE b.code = blueprint_code AND b.published));

CREATE POLICY blueprint_modules_select_authenticated
  ON public.blueprint_modules FOR SELECT TO authenticated
  USING (
    EXISTS (SELECT 1 FROM public.blueprints b WHERE b.code = blueprint_code AND b.published)
    OR EXISTS (
      SELECT 1 FROM public.user_roles ur
      WHERE ur.user_id = (SELECT auth.uid()) AND ur.role = 'admin'::public.app_role
    )
  );

CREATE POLICY blueprint_modules_write_admin
  ON public.blueprint_modules FOR ALL TO authenticated
  USING (EXISTS (
    SELECT 1 FROM public.user_roles ur
    WHERE ur.user_id = (SELECT auth.uid()) AND ur.role = 'admin'::public.app_role
  ))
  WITH CHECK (EXISTS (
    SELECT 1 FROM public.user_roles ur
    WHERE ur.user_id = (SELECT auth.uid()) AND ur.role = 'admin'::public.app_role
  ));

-- -----------------------------------------------------------------------------
-- Retire Toolkits: drop its tables only when no toolkit was ever published
-- -----------------------------------------------------------------------------
-- The queries on public.toolkits run through EXECUTE so that this block
-- parses where the table is already gone. No CASCADE: anything else that
-- came to depend on the tables makes the whole migration fail, loudly.

DO $retire$
DECLARE
  v_published boolean;
BEGIN
  IF to_regclass('public.toolkits') IS NULL THEN
    IF to_regclass('public.toolkit_versions') IS NOT NULL THEN
      EXECUTE 'DROP TABLE public.toolkit_versions';
    END IF;
    DROP FUNCTION IF EXISTS public.toolkit_versions_guard();
    DROP FUNCTION IF EXISTS public.toolkits_slug_guard();
    RAISE NOTICE 'Toolkits: public.toolkits is already gone; nothing to retire.';
    RETURN;
  END IF;

  EXECUTE $q$SELECT EXISTS (SELECT 1 FROM public.toolkits WHERE status = 'published')$q$ INTO v_published;
  IF v_published THEN
    RAISE NOTICE 'Toolkits: public.toolkits has a published row; the toolkit tables are KEPT. Migrate or retire them by hand.';
    RETURN;
  END IF;

  IF to_regclass('public.toolkit_versions') IS NOT NULL THEN
    EXECUTE 'DROP TABLE public.toolkit_versions';
  END IF;
  EXECUTE 'DROP TABLE public.toolkits';
  DROP FUNCTION IF EXISTS public.toolkit_versions_guard();
  DROP FUNCTION IF EXISTS public.toolkits_slug_guard();
  RAISE NOTICE 'Toolkits: no published toolkit; public.toolkits, public.toolkit_versions and their guards are dropped.';
END
$retire$;
