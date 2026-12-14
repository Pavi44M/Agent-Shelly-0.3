# Shelly run report 20261214-071941

- Version **2.6.2** · week ending **2026-12-13** · config `98cb77fa102db364`

## Validation checks

| Check | Result | Detail |
|---|---|---|
| Data is fresh | ✅ PASS | latest date 2026-12-13 (1 days old) |
| Data quality ≥ 80/100 | ✅ PASS | score 90 |
| Chosen forecast beats or equals seasonal-naive baseline | ✅ PASS | best WAPE 15.7% vs baseline 21.5% |
| Forecast error acceptable (WAPE < 25%) | ✅ PASS | 15.7% |
| Recalled products blocked from reorder | ✅ PASS | 1 recall(s) |
| Segments stable (Jaccard ≥ 0.6) | ⚠️ WARN | 2 of 5 clusters unstable |
| Category P&L reconciles to total sales | ✅ PASS | 22,213.97 vs 22,213.97 |

## Inputs (SHA-256, first 16)

- `inventory.csv` 21e967fd14e6e315
- `products.csv` dac4db12cb89cd5d
- `recalls.csv` 3fa1107a4b3331b1
- `sales.csv` 23ddf8e4d62c1be4
- `waste.csv` a378135c7150eb22

## Forecast models

| Model | WAPE % | MAPE % |
|---|---:|---:|
| XGBoost | 15.72 | 24.61 |
| SARIMA-X | 16.21 | 23.28 |
| Seasonal Naive | 21.53 | 31.06 |
| Naive | 35.3 | 38.59 |
| Drift | 35.36 | 38.68 |

## Decisions: 18 proposed by this run · **24 waiting for your confirmation across all packs**

- `D-9b832957` · Quality · Line 3: root-cause scrap at 6.7% ($16,101 in 4 weeks) (impact -4,025)
- `D-871f2ce4` · Markdown · Don't mark TV model 1 down 30% yet: ask the supplier for price protection or return-to-vendor, or bundle it; c (impact -1,632)
- `D-9912324b` · Markdown · Mark down TV model 3 by 20% (154 days old) (impact -1,109)
- `D-9088a3e5` · Markdown · Don't mark TV model 6 down 30% yet: ask the supplier for price protection or return-to-vendor, or bundle it; c (impact -1,049)
- `D-08f1a5e3` · Markdown · Mark down TV model 2 by 20% (168 days old) (impact -930)
- `D-7bccd3be` · Markdown · Don't mark Tablet model 3 down 30% yet: ask the supplier for price protection or return-to-vendor, or bundle i (impact -737)
- `D-cef12652` · Slotting · Re-slot 47 A-class SKUs into the golden zone (impact +694)
- `D-7ed846d2` · Delivery channel · Check the Uber Eats tablet/app on shift start and add it to the opening checklist (impact -477)
- `D-9289a8d2` · Demand · Find out what drove the Energy Drink 500ml spike (local event? competitor out?) and hold extra cover if it rep (impact +408)
- `D-bdbf74e7` · Markdown · Mark down Smartphone model 6 by 10% (105 days old) (impact -396)
- `D-3de7abd4` · Attach · Lift accessory attach from 11% towards 25% (bundles, till prompts, staff incentive) (impact +390)
- `D-cc0deeb0` · Range & stock · Stop reordering TV model 1 and plan a sell-down (15 weeks cover) (impact -147)
- `D-369261b4` · Customer terms · Review terms for North Grocers: minimum order or delivery fee (avg order $18) (impact +80)
- `D-2f77885c` · Customer terms · Review terms for Kiwi Mart: minimum order or delivery fee (avg order $63) (impact +79)
- `D-ec3bcd12` · Range & stock · Stop reordering Tablet model 6 and plan a sell-down (40 weeks cover) (impact -33)
- `D-2abe37fd` · Customer terms · Review terms for Kiwi Foods: minimum order or delivery fee (avg order $83) (impact +33)
- `D-9b2280f5` · Range & stock · Stop reordering Headphones model 6 and plan a sell-down (12 weeks cover) (impact -12)
- `D-10526537` · Range & stock · Stop reordering Soundbar model 6 and plan a sell-down (13 weeks cover) (impact -12)
- `D-559405a0` · Customer terms · Review terms for Harbour Cafe: minimum order or delivery fee (avg order $219) (impact +2)
- `D-a0984af9` · Range & stock · Stop reordering Accessory model 6 and plan a sell-down (20 weeks cover) (impact -2)
- `D-7ca28855` · Credit · Put Coast Mart on credit hold until 60+ day balance is cleared ($1,402) (impact +0)
- `D-d4a12ba1` · Credit · Put Harbour Superette on credit hold until 60+ day balance is cleared ($1,382) (impact +0)
- `D-519eb0a0` · Credit · Put Metro Foods on credit hold until 60+ day balance is cleared ($788) (impact +0)
- `D-fcc0f715` · Compliance - recall · Pull Simmer Sauce 485g (GTIN 9429004521334) from shelf and quarantine ~34 units; block the item at POS and fol (impact +0)

## What Shelly learned this run

- No threshold changes (not enough new feedback yet).
