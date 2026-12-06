# Shelly run report 20261206-234826

- Version **2.6.2** · week ending **2026-12-06** · config `98cb77fa102db364`

## Validation checks

| Check | Result | Detail |
|---|---|---|
| Data is fresh | ✅ PASS | latest date 2026-12-06 (0 days old) |
| Data quality ≥ 80/100 | ✅ PASS | score 90 |
| Chosen forecast beats or equals seasonal-naive baseline | ✅ PASS | best WAPE 16.0% vs baseline 21.9% |
| Forecast error acceptable (WAPE < 25%) | ✅ PASS | 16.0% |
| Recalled products blocked from reorder | ✅ PASS | 1 recall(s) |
| Segments stable (Jaccard ≥ 0.6) | ⚠️ WARN | 1 of 3 clusters unstable |
| Category P&L reconciles to total sales | ✅ PASS | 21,818.42 vs 21,818.42 |

## Inputs (SHA-256, first 16)

- `inventory.csv` e70909043c0e7bab
- `products.csv` dac4db12cb89cd5d
- `recalls.csv` 458ac65077363693
- `sales.csv` 6b13f95e60ffcfd6
- `waste.csv` 8e7bc46752adedc0

## Forecast models

| Model | WAPE % | MAPE % |
|---|---:|---:|
| SARIMA-X | 16.02 | 23.02 |
| XGBoost | 17.05 | 26.0 |
| Seasonal Naive | 21.94 | 29.73 |
| Naive | 31.7 | 34.25 |
| Drift | 31.76 | 34.3 |

## Decisions: 17 proposed by this run · **26 waiting for your confirmation across all packs**

- `D-3c37f267` · Quality · Line 3: root-cause scrap at 6.7% ($16,101 in 4 weeks) (impact -4,025)
- `D-1b0ce990` · Markdown · Don't mark TV model 1 down 30% yet: ask the supplier for price protection or return-to-vendor, or bundle it; c (impact -1,632)
- `D-c270a3f8` · Budget · Recovery plan for the categories furthest behind budget: Food To Go, Frozen (impact -1,177)
- `D-e404344c` · Markdown · Mark down TV model 3 by 20% (154 days old) (impact -1,109)
- `D-3a54fcb4` · Markdown · Don't mark TV model 6 down 30% yet: ask the supplier for price protection or return-to-vendor, or bundle it; c (impact -1,049)
- `D-b842da81` · Markdown · Mark down TV model 2 by 20% (168 days old) (impact -930)
- `D-f7b4dc4f` · Markdown · Don't mark Tablet model 3 down 30% yet: ask the supplier for price protection or return-to-vendor, or bundle i (impact -737)
- `D-f97d85db` · Slotting · Re-slot 47 A-class SKUs into the golden zone (impact +694)
- `D-59d194a0` · Delivery channel · Check the Uber Eats tablet/app on shift start and add it to the opening checklist (impact -519)
- `D-e17899e1` · Markdown · Mark down Smartphone model 6 by 10% (105 days old) (impact -396)
- `D-46b00217` · Attach · Lift accessory attach from 11% towards 25% (bundles, till prompts, staff incentive) (impact +390)
- `D-37329c1c` · Demand · Find out what drove the Energy Drink 500ml spike (local event? competitor out?) and hold extra cover if it rep (impact +365)
- `D-6015a94d` · Delivery channel · Check the In Store tablet/app on shift start and add it to the opening checklist (impact -288)
- `D-1c344b13` · Range & stock · Stop reordering TV model 1 and plan a sell-down (15 weeks cover) (impact -147)
- `D-4bdb5621` · Customer terms · Review terms for North Grocers: minimum order or delivery fee (avg order $18) (impact +80)
- `D-d9560ead` · Customer terms · Review terms for Kiwi Mart: minimum order or delivery fee (avg order $63) (impact +79)
- `D-dc867533` · Range & stock · Stop reordering Tablet model 6 and plan a sell-down (40 weeks cover) (impact -33)
- `D-5925fee6` · Customer terms · Review terms for Kiwi Foods: minimum order or delivery fee (avg order $83) (impact +33)
- `D-be92bca9` · Range & stock · Stop reordering Soundbar model 6 and plan a sell-down (13 weeks cover) (impact -12)
- `D-4cd14bd3` · Range & stock · Stop reordering Headphones model 6 and plan a sell-down (12 weeks cover) (impact -12)
- `D-20c30bfa` · Customer terms · Review terms for Harbour Cafe: minimum order or delivery fee (avg order $219) (impact +2)
- `D-101b3603` · Range & stock · Stop reordering Accessory model 6 and plan a sell-down (20 weeks cover) (impact -2)
- `D-cd19b3db` · Credit · Put Coast Mart on credit hold until 60+ day balance is cleared ($1,402) (impact +0)
- `D-980e82aa` · Credit · Put Harbour Superette on credit hold until 60+ day balance is cleared ($1,382) (impact +0)
- `D-0103863e` · Credit · Put Metro Foods on credit hold until 60+ day balance is cleared ($788) (impact +0)
- `D-dbdc2787` · Compliance - recall · Pull Simmer Sauce 485g (GTIN 9429004521334) from shelf and quarantine ~40 units; block the item at POS and fol (impact +0)

## What Shelly learned this run

- No threshold changes (not enough new feedback yet).
