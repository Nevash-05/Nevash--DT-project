-- ============================================================
-- Pay Tracker — Seed Data for March & April 2026
-- User ID: 65a3d0b3-7939-4319-98f6-ff30f913242f
--
-- HOW TO RUN:
--   1. Go to your Supabase project → SQL Editor
--   2. Paste this entire script and click "Run"
-- ============================================================

INSERT INTO public.expenses (user_id, amount, category, created_at) VALUES

-- ══════════ MARCH 2026 ══════════

-- Week 1: Mar 1–7
('65a3d0b3-7939-4319-98f6-ff30f913242f', 149,  'Subscriptions', '2026-03-01T10:00:00Z'),  -- Spotify monthly
('65a3d0b3-7939-4319-98f6-ff30f913242f', 499,  'Subscriptions', '2026-03-01T10:05:00Z'),  -- Netflix
('65a3d0b3-7939-4319-98f6-ff30f913242f', 320,  'Food',          '2026-03-01T13:30:00Z'),  -- Zomato lunch
('65a3d0b3-7939-4319-98f6-ff30f913242f', 85,   'Transport',     '2026-03-02T09:15:00Z'),  -- Uber auto
('65a3d0b3-7939-4319-98f6-ff30f913242f', 560,  'Groceries',     '2026-03-02T17:00:00Z'),  -- BigBasket
('65a3d0b3-7939-4319-98f6-ff30f913242f', 180,  'Food',          '2026-03-03T20:00:00Z'),  -- Swiggy dinner
('65a3d0b3-7939-4319-98f6-ff30f913242f', 120,  'Transport',     '2026-03-04T08:45:00Z'),  -- Rapido bike
('65a3d0b3-7939-4319-98f6-ff30f913242f', 2200, 'EMI',           '2026-03-05T10:00:00Z'),  -- Phone EMI
('65a3d0b3-7939-4319-98f6-ff30f913242f', 450,  'Food',          '2026-03-05T13:00:00Z'),  -- Restaurant
('65a3d0b3-7939-4319-98f6-ff30f913242f', 1299, 'Shopping',      '2026-03-06T15:00:00Z'),  -- Myntra order
('65a3d0b3-7939-4319-98f6-ff30f913242f', 340,  'Food',          '2026-03-07T19:30:00Z'),  -- Dominos pizza

-- Week 2: Mar 8–14
('65a3d0b3-7939-4319-98f6-ff30f913242f', 95,   'Transport',     '2026-03-08T09:00:00Z'),  -- Ola cab
('65a3d0b3-7939-4319-98f6-ff30f913242f', 800,  'Groceries',     '2026-03-09T11:00:00Z'),  -- DMart
('65a3d0b3-7939-4319-98f6-ff30f913242f', 250,  'Food',          '2026-03-10T13:30:00Z'),  -- Cafe lunch
('65a3d0b3-7939-4319-98f6-ff30f913242f', 1850, 'Bills',         '2026-03-10T10:00:00Z'),  -- Electricity TNEB
('65a3d0b3-7939-4319-98f6-ff30f913242f', 399,  'Bills',         '2026-03-11T11:00:00Z'),  -- Mobile recharge Jio
('65a3d0b3-7939-4319-98f6-ff30f913242f', 590,  'Shopping',      '2026-03-11T16:00:00Z'),  -- Amazon delivery
('65a3d0b3-7939-4319-98f6-ff30f913242f', 420,  'Food',          '2026-03-12T20:00:00Z'),  -- Swiggy dinner
('65a3d0b3-7939-4319-98f6-ff30f913242f', 110,  'Transport',     '2026-03-13T08:30:00Z'),  -- Uber
('65a3d0b3-7939-4319-98f6-ff30f913242f', 280,  'Entertainment', '2026-03-14T18:00:00Z'),  -- BookMyShow movie
('65a3d0b3-7939-4319-98f6-ff30f913242f', 650,  'Groceries',     '2026-03-14T12:00:00Z'),  -- Blinkit

-- Week 3: Mar 15–21
('65a3d0b3-7939-4319-98f6-ff30f913242f', 360,  'Food',          '2026-03-15T13:00:00Z'),  -- Zomato
('65a3d0b3-7939-4319-98f6-ff30f913242f', 2500, 'Shopping',      '2026-03-16T14:00:00Z'),  -- Ajio clothing
('65a3d0b3-7939-4319-98f6-ff30f913242f', 130,  'Transport',     '2026-03-17T09:00:00Z'),  -- Rapido
('65a3d0b3-7939-4319-98f6-ff30f913242f', 500,  'Bills',         '2026-03-17T11:00:00Z'),  -- Gas cylinder HP
('65a3d0b3-7939-4319-98f6-ff30f913242f', 190,  'Food',          '2026-03-18T19:30:00Z'),  -- KFC
('65a3d0b3-7939-4319-98f6-ff30f913242f', 950,  'Health',        '2026-03-19T11:00:00Z'),  -- Pharmacy medicines
('65a3d0b3-7939-4319-98f6-ff30f913242f', 450,  'Food',          '2026-03-20T13:30:00Z'),  -- Restaurant
('65a3d0b3-7939-4319-98f6-ff30f913242f', 220,  'Transport',     '2026-03-21T10:00:00Z'),  -- RedBus ticket
('65a3d0b3-7939-4319-98f6-ff30f913242f', 750,  'Groceries',     '2026-03-21T17:00:00Z'),  -- BigBasket weekly

-- Week 4: Mar 22–31
('65a3d0b3-7939-4319-98f6-ff30f913242f', 310,  'Food',          '2026-03-22T13:00:00Z'),  -- Swiggy
('65a3d0b3-7939-4319-98f6-ff30f913242f', 1499, 'Shopping',      '2026-03-23T15:00:00Z'),  -- Flipkart
('65a3d0b3-7939-4319-98f6-ff30f913242f', 160,  'Transport',     '2026-03-24T08:30:00Z'),  -- Uber
('65a3d0b3-7939-4319-98f6-ff30f913242f', 600,  'Bills',         '2026-03-25T10:00:00Z'),  -- Broadband Airtel
('65a3d0b3-7939-4319-98f6-ff30f913242f', 280,  'Food',          '2026-03-26T20:00:00Z'),  -- Zomato
('65a3d0b3-7939-4319-98f6-ff30f913242f', 3500, 'EMI',           '2026-03-27T10:00:00Z'),  -- Laptop EMI
('65a3d0b3-7939-4319-98f6-ff30f913242f', 180,  'Entertainment', '2026-03-28T17:00:00Z'),  -- PVR movie ticket
('65a3d0b3-7939-4319-98f6-ff30f913242f', 420,  'Groceries',     '2026-03-29T12:00:00Z'),  -- Zepto
('65a3d0b3-7939-4319-98f6-ff30f913242f', 240,  'Food',          '2026-03-30T13:00:00Z'),  -- Burger King
('65a3d0b3-7939-4319-98f6-ff30f913242f', 100,  'Transport',     '2026-03-31T08:30:00Z'),  -- Auto rickshaw

-- ══════════ APRIL 2026 (Apr 1–19) ══════════

('65a3d0b3-7939-4319-98f6-ff30f913242f', 149,  'Subscriptions', '2026-04-01T10:00:00Z'),  -- Spotify
('65a3d0b3-7939-4319-98f6-ff30f913242f', 499,  'Subscriptions', '2026-04-01T10:05:00Z'),  -- Netflix
('65a3d0b3-7939-4319-98f6-ff30f913242f', 380,  'Food',          '2026-04-01T13:30:00Z'),  -- Zomato
('65a3d0b3-7939-4319-98f6-ff30f913242f', 2200, 'EMI',           '2026-04-05T10:00:00Z'),  -- Phone EMI
('65a3d0b3-7939-4319-98f6-ff30f913242f', 1900, 'Bills',         '2026-04-05T11:00:00Z'),  -- Electricity TNEB April
('65a3d0b3-7939-4319-98f6-ff30f913242f', 399,  'Bills',         '2026-04-05T12:00:00Z'),  -- Jio recharge
('65a3d0b3-7939-4319-98f6-ff30f913242f', 145,  'Transport',     '2026-04-06T09:00:00Z'),  -- Uber
('65a3d0b3-7939-4319-98f6-ff30f913242f', 620,  'Groceries',     '2026-04-06T17:30:00Z'),  -- Blinkit
('65a3d0b3-7939-4319-98f6-ff30f913242f', 290,  'Food',          '2026-04-07T20:00:00Z'),  -- Swiggy
('65a3d0b3-7939-4319-98f6-ff30f913242f', 1200, 'Health',        '2026-04-08T11:00:00Z'),  -- Doctor consultation
('65a3d0b3-7939-4319-98f6-ff30f913242f', 890,  'Shopping',      '2026-04-09T15:00:00Z'),  -- Amazon
('65a3d0b3-7939-4319-98f6-ff30f913242f', 175,  'Transport',     '2026-04-10T08:30:00Z'),  -- Ola
('65a3d0b3-7939-4319-98f6-ff30f913242f', 410,  'Food',          '2026-04-10T13:00:00Z'),  -- Restaurant
('65a3d0b3-7939-4319-98f6-ff30f913242f', 500,  'Bills',         '2026-04-11T10:00:00Z'),  -- Gas cylinder
('65a3d0b3-7939-4319-98f6-ff30f913242f', 3500, 'EMI',           '2026-04-12T10:00:00Z'),  -- Laptop EMI April
('65a3d0b3-7939-4319-98f6-ff30f913242f', 330,  'Food',          '2026-04-12T19:30:00Z'),  -- Dominos
('65a3d0b3-7939-4319-98f6-ff30f913242f', 750,  'Groceries',     '2026-04-13T12:00:00Z'),  -- BigBasket
('65a3d0b3-7939-4319-98f6-ff30f913242f', 260,  'Entertainment', '2026-04-13T18:00:00Z'),  -- BookMyShow
('65a3d0b3-7939-4319-98f6-ff30f913242f', 1800, 'Shopping',      '2026-04-14T14:00:00Z'),  -- Myntra
('65a3d0b3-7939-4319-98f6-ff30f913242f', 95,   'Transport',     '2026-04-15T09:15:00Z'),  -- Rapido
('65a3d0b3-7939-4319-98f6-ff30f913242f', 360,  'Food',          '2026-04-15T13:30:00Z'),  -- Zomato
('65a3d0b3-7939-4319-98f6-ff30f913242f', 600,  'Bills',         '2026-04-16T11:00:00Z'),  -- Airtel broadband
('65a3d0b3-7939-4319-98f6-ff30f913242f', 480,  'Groceries',     '2026-04-16T17:00:00Z'),  -- Zepto
('65a3d0b3-7939-4319-98f6-ff30f913242f', 220,  'Food',          '2026-04-17T20:00:00Z'),  -- Swiggy
('65a3d0b3-7939-4319-98f6-ff30f913242f', 130,  'Transport',     '2026-04-18T08:30:00Z'),  -- Uber
('65a3d0b3-7939-4319-98f6-ff30f913242f', 450,  'Food',          '2026-04-18T13:00:00Z'),  -- Cafe
('65a3d0b3-7939-4319-98f6-ff30f913242f', 200,  'Transport',     '2026-04-19T08:00:00Z'),  -- Ola cab today
('65a3d0b3-7939-4319-98f6-ff30f913242f', 340,  'Food',          '2026-04-19T13:00:00Z');  -- Lunch today

-- ============================================================
-- VERIFY: Run this after the INSERT to check data was added
-- SELECT category, COUNT(*) as count, SUM(amount) as total
-- FROM public.expenses
-- WHERE user_id = '65a3d0b3-7939-4319-98f6-ff30f913242f'
-- GROUP BY category ORDER BY total DESC;
-- ============================================================
