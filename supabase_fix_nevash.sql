-- ══════════════════════════════════════════════════════════════════════════════
-- supabase_fix_nevash.sql
-- Run this in Supabase → SQL Editor to:
--   1. Ensure RLS is disabled (data visible without policy blocking)
--   2. Set Nevash's user_metadata (full_name, life_stage) in Supabase Auth
-- ══════════════════════════════════════════════════════════════════════════════

-- STEP 1 ─ Disable Row Level Security so all queries work during development
ALTER TABLE public.expenses DISABLE ROW LEVEL SECURITY;

-- STEP 2 ─ Set Nevash's metadata in Supabase Auth
--   This ensures the app shows "Nevash" and "College Student" even if 
--   full_name / life_stage were not set at sign-up time.
UPDATE auth.users
SET raw_user_meta_data = jsonb_build_object(
  'full_name',   'Nevash',
  'life_stage',  'College Student'
)
WHERE id = '65a3d0b3-7939-4319-98f6-ff30f913242f';

-- STEP 3 ─ Verify: confirm the update worked
SELECT id, email, raw_user_meta_data
FROM auth.users
WHERE id = '65a3d0b3-7939-4319-98f6-ff30f913242f';

-- STEP 4 ─ Verify: check how many expense rows exist for Nevash
SELECT COUNT(*) as total_rows, SUM(amount) as total_amount
FROM public.expenses
WHERE user_id = '65a3d0b3-7939-4319-98f6-ff30f913242f';
