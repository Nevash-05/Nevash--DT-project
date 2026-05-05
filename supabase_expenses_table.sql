-- ============================================================
-- Pay Tracker – Expenses Table
-- Run this in your Supabase SQL Editor
-- ============================================================

-- 1. Create the expenses table
CREATE TABLE IF NOT EXISTS public.expenses (
  id          uuid          DEFAULT gen_random_uuid() PRIMARY KEY,
  user_id     uuid          NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
  amount      numeric(12,2) NOT NULL CHECK (amount > 0),
  category    text          NOT NULL DEFAULT 'Other',
  note        text,
  source      text          NOT NULL DEFAULT 'manual',  -- 'manual' | 'sms'
  sms_id      text,         -- unique identifier from SMS (for dedup)
  created_at  timestamptz   NOT NULL DEFAULT now()
);

-- 2. Index for fast per-user queries
CREATE INDEX IF NOT EXISTS idx_expenses_user_created
  ON public.expenses (user_id, created_at DESC);

-- 3. Index on sms_id to speed up deduplication checks
CREATE INDEX IF NOT EXISTS idx_expenses_sms_id
  ON public.expenses (user_id, sms_id)
  WHERE sms_id IS NOT NULL;

-- 4. Enable Row-Level Security
ALTER TABLE public.expenses ENABLE ROW LEVEL SECURITY;

-- 5. RLS Policy: users can only see and modify their own rows
CREATE POLICY "Users manage own expenses"
  ON public.expenses
  FOR ALL
  USING  (auth.uid() = user_id)
  WITH CHECK (auth.uid() = user_id);

-- ============================================================
-- Optional: verify the table was created
-- SELECT column_name, data_type FROM information_schema.columns
-- WHERE table_name = 'expenses';
-- ============================================================
