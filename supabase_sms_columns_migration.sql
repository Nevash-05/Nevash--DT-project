-- ─── Migration: Add SMS auto-detection columns to expenses ─────────────────────
-- Run this in the Supabase SQL Editor:
-- https://app.supabase.com → SQL Editor → New Query

-- 1. Add the `note` column (merchant name extracted from SMS, or manual description)
ALTER TABLE expenses
  ADD COLUMN IF NOT EXISTS note TEXT;

-- 2. Add the `sms_source_id` column (hash of SMS sender address + timestamp)
--    Used for reliable deduplication – the same SMS is never imported twice.
ALTER TABLE expenses
  ADD COLUMN IF NOT EXISTS sms_source_id TEXT;

-- 3. Create a partial unique index: one sms_source_id per user
--    (NULL values are excluded so manual entries don't conflict)
CREATE UNIQUE INDEX IF NOT EXISTS idx_expenses_sms_source_id
  ON expenses (user_id, sms_source_id)
  WHERE sms_source_id IS NOT NULL;

-- 4. Optional: index on user_id + created_at for fast pagination queries
CREATE INDEX IF NOT EXISTS idx_expenses_user_created
  ON expenses (user_id, created_at DESC);

-- Verify the columns were added:
-- SELECT column_name, data_type FROM information_schema.columns
-- WHERE table_name = 'expenses' ORDER BY ordinal_position;
