# Shelly run report 20261115-222221

- Version **2.6.2** · week ending **2026-11-15** · config `98cb77fa102db364`

## Validation checks

| Check | Result | Detail |
|---|---|---|
| Data is fresh | ✅ PASS | latest date 2026-11-15 (0 days old) |
| Data quality ≥ 80/100 | ✅ PASS | score 90 |
| Chosen forecast beats or equals seasonal-naive baseline | ✅ PASS | best WAPE 16.8% vs baseline 20.9% |
| Forecast error acceptable (WAPE < 25%) | ✅ PASS | 16.8% |
| Recalled products blocked from reorder | ✅ PASS | 1 recall(s) |
| Segments stable (Jaccard ≥ 0.6) | ✅ PASS | 0 of 2 clusters unstable |
| Category P&L reconciles to total sales | ✅ PASS | 19,864.69 vs 19,864.69 |

## Inputs (SHA-256, first 16)

- `inventory.csv` e851945a245821ea
- `products.csv` dac4db12cb89cd5d
- `recalls.csv` 01792597b88a733c
- `sales.csv` 69c4237037bb24c4
- `waste.csv` 3e960777711ed434

## Forecast models

| Model | WAPE % | MAPE % |
|---|---:|---:|
| SARIMA-X | 16.78 | 24.11 |
| XGBoost | 17.17 | 24.8 |
| Seasonal Naive | 20.88 | 29.92 |
| Naive | 28.31 | 33.6 |
| Drift | 28.33 | 33.66 |

## Decisions: 18 proposed by this run · **26 waiting for your confirmation across all packs**

- `D-a3baf900` · Quality · Line 3: root-cause scrap at 6.7% ($16,101 in 4 weeks) (impact -4,025)
- `D-191d45ce` · Markdown · Don't mark TV model 1 down 30% yet: ask the supplier for price protection or return-to-vendor, or bundle it; c (impact -1,632)
- `D-c374152a` · Budget · Recovery plan for the categories furthest behind budget: Dairy, Beer & Wine (impact -1,214)
- `D-fda72fdf` · Markdown · Mark down TV model 3 by 20% (154 days old) (impact -1,109)
- `D-b055a77b` · Markdown · Don't mark TV model 6 down 30% yet: ask the supplier for price protection or return-to-vendor, or bundle it; c (impact -1,049)
- `D-306b24bb` · Markdown · Mark down TV model 2 by 20% (168 days old) (impact -930)
- `D-f3ee8cf2` · Markdown · Don't mark Tablet model 3 down 30% yet: ask the supplier for price protection or return-to-vendor, or bundle i (impact -737)
- `D-a4b2165c` · Slotting · Re-slot 47 A-class SKUs into the golden zone (impact +694)
- `D-7cfc34c8` · Delivery channel · Check the Uber Eats tablet/app on shift start and add it to the opening checklist (impact -472)
- `D-d48db187` · Markdown · Mark down Smartphone model 6 by 10% (105 days old) (impact -396)
- `D-90fed620` · Attach · Lift accessory attach from 11% towards 25% (bundles, till prompts, staff incentive) (impact +390)
- `D-d5a54a4e` · Category · Investigate Sushi Pack 8pc: price, quality, range position or a new competitor (impact -365)
- `D-72b1ee60` · Demand · Find out what drove the Energy Drink 500ml spike (local event? competitor out?) and hold extra cover if it rep (impact +266)
- `D-47ac3ea9` · Range & stock · Stop reordering TV model 1 and plan a sell-down (15 weeks cover) (impact -147)
- `D-47cc5410` · Customer terms · Review terms for North Grocers: minimum order or delivery fee (avg order $18) (impact +80)
- `D-8f51fb45` · Customer terms · Review terms for Kiwi Mart: minimum order or delivery fee (avg order $63) (impact +79)
- `D-f093d417` · Range & stock · Stop reordering Tablet model 6 and plan a sell-down (40 weeks cover) (impact -33)
- `D-77aa4995` · Customer terms · Review terms for Kiwi Foods: minimum order or delivery fee (avg order $83) (impact +33)
- `D-cfa7983f` · Range & stock · Stop reordering Soundbar model 6 and plan a sell-down (13 weeks cover) (impact -12)
- `D-a889b2de` · Range & stock · Stop reordering Headphones model 6 and plan a sell-down (12 weeks cover) (impact -12)
- `D-2c5e5199` · Customer terms · Review terms for Harbour Cafe: minimum order or delivery fee (avg order $219) (impact +2)
- `D-c610ba1a` · Range & stock · Stop reordering Accessory model 6 and plan a sell-down (20 weeks cover) (impact -2)
- `D-d34e0f54` · Credit · Put Coast Mart on credit hold until 60+ day balance is cleared ($1,402) (impact +0)
- `D-ec47993d` · Credit · Put Harbour Superette on credit hold until 60+ day balance is cleared ($1,382) (impact +0)
- `D-eb8369d0` · Credit · Put Metro Foods on credit hold until 60+ day balance is cleared ($788) (impact +0)
- `D-e5569cfd` · Compliance - recall · Pull Simmer Sauce 485g (GTIN 9429004521334) from shelf and quarantine ~38 units; block the item at POS and fol (impact +0)

## What Shelly learned this run

- No threshold changes (not enough new feedback yet).
