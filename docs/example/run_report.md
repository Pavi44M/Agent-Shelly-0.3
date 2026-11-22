# Shelly run report 20261122-230420

- Version **2.6.2** · week ending **2026-11-22** · config `98cb77fa102db364`

## Validation checks

| Check | Result | Detail |
|---|---|---|
| Data is fresh | ✅ PASS | latest date 2026-11-22 (0 days old) |
| Data quality ≥ 80/100 | ✅ PASS | score 90 |
| Chosen forecast beats or equals seasonal-naive baseline | ✅ PASS | best WAPE 15.8% vs baseline 21.0% |
| Forecast error acceptable (WAPE < 25%) | ✅ PASS | 15.8% |
| Recalled products blocked from reorder | ✅ PASS | 1 recall(s) |
| Segments stable (Jaccard ≥ 0.6) | ⚠️ WARN | 1 of 5 clusters unstable |
| Category P&L reconciles to total sales | ✅ PASS | 20,601.73 vs 20,601.73 |

## Inputs (SHA-256, first 16)

- `inventory.csv` 08a7c05522b442c7
- `products.csv` dac4db12cb89cd5d
- `recalls.csv` 934478aea0ebb7b7
- `sales.csv` 914d81de4b4b5e9a
- `waste.csv` e2816efe5a9574a7

## Forecast models

| Model | WAPE % | MAPE % |
|---|---:|---:|
| SARIMA-X | 15.84 | 21.98 |
| XGBoost | 16.13 | 23.3 |
| Seasonal Naive | 21.02 | 30.23 |
| Naive | 31.2 | 34.34 |
| Drift | 31.25 | 34.38 |

## Decisions: 24 proposed by this run · **25 waiting for your confirmation across all packs**

- `D-948cf215` · Quality · Line 3: root-cause scrap at 6.7% ($16,101 in 4 weeks) (impact -4,025)
- `D-37eea552` · Markdown · Don't mark TV model 1 down 30% yet: ask the supplier for price protection or return-to-vendor, or bundle it; c (impact -1,632)
- `D-b6e5e9c8` · Markdown · Mark down TV model 3 by 20% (154 days old) (impact -1,109)
- `D-dd6ef4f3` · Markdown · Don't mark TV model 6 down 30% yet: ask the supplier for price protection or return-to-vendor, or bundle it; c (impact -1,049)
- `D-835bf830` · Markdown · Mark down TV model 2 by 20% (168 days old) (impact -930)
- `D-2013fdd7` · Markdown · Don't mark Tablet model 3 down 30% yet: ask the supplier for price protection or return-to-vendor, or bundle i (impact -737)
- `D-ab70c69c` · Slotting · Re-slot 47 A-class SKUs into the golden zone (impact +694)
- `D-ef5640b7` · Delivery channel · Check the Uber Eats tablet/app on shift start and add it to the opening checklist (impact -463)
- `D-d638ef09` · Markdown · Mark down Smartphone model 6 by 10% (105 days old) (impact -396)
- `D-5f2b4d81` · Attach · Lift accessory attach from 11% towards 25% (bundles, till prompts, staff incentive) (impact +390)
- `D-f5172cef` · Category · Investigate Sushi Pack 8pc: price, quality, range position or a new competitor (impact -365)
- `D-32edf951` · Demand · Find out what drove the Energy Drink 500ml spike (local event? competitor out?) and hold extra cover if it rep (impact +328)
- `D-589cef30` · Range & stock · Stop reordering TV model 1 and plan a sell-down (15 weeks cover) (impact -147)
- `D-dedff5c2` · Customer terms · Review terms for North Grocers: minimum order or delivery fee (avg order $18) (impact +80)
- `D-1f127655` · Customer terms · Review terms for Kiwi Mart: minimum order or delivery fee (avg order $63) (impact +79)
- `D-b27de00d` · Customer terms · Review terms for Kiwi Foods: minimum order or delivery fee (avg order $83) (impact +33)
- `D-43cf879f` · Range & stock · Stop reordering Tablet model 6 and plan a sell-down (40 weeks cover) (impact -33)
- `D-7ac23f09` · Range & stock · Stop reordering Headphones model 6 and plan a sell-down (12 weeks cover) (impact -12)
- `D-1de11d89` · Range & stock · Stop reordering Soundbar model 6 and plan a sell-down (13 weeks cover) (impact -12)
- `D-dd49fadc` · Customer terms · Review terms for Harbour Cafe: minimum order or delivery fee (avg order $219) (impact +2)
- `D-e0f508f8` · Range & stock · Stop reordering Accessory model 6 and plan a sell-down (20 weeks cover) (impact -2)
- `D-c699b918` · Credit · Put Harbour Superette on credit hold until 60+ day balance is cleared ($1,382) (impact +0)
- `D-6b4e0e34` · Credit · Put Coast Mart on credit hold until 60+ day balance is cleared ($1,402) (impact +0)
- `D-efe1d9e0` · Credit · Put Metro Foods on credit hold until 60+ day balance is cleared ($788) (impact +0)
- `D-df4ab4bf` · Compliance - recall · Pull Simmer Sauce 485g (GTIN 9429004521334) from shelf and quarantine ~35 units; block the item at POS and fol (impact +0)

## What Shelly learned this run

- No threshold changes (not enough new feedback yet).
