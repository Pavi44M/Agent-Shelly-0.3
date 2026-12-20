# Shelly run report 20261220-205838

- Version **2.6.2** · week ending **2026-12-20** · config `98cb77fa102db364`

## Validation checks

| Check | Result | Detail |
|---|---|---|
| Data is fresh | ✅ PASS | latest date 2026-12-20 (0 days old) |
| Data quality ≥ 80/100 | ✅ PASS | score 90 |
| Chosen forecast beats or equals seasonal-naive baseline | ✅ PASS | best WAPE 16.0% vs baseline 23.3% |
| Forecast error acceptable (WAPE < 25%) | ✅ PASS | 16.0% |
| Recalled products blocked from reorder | ✅ PASS | 1 recall(s) |
| Segments stable (Jaccard ≥ 0.6) | ⚠️ WARN | 2 of 5 clusters unstable |
| Category P&L reconciles to total sales | ✅ PASS | 21,809.62 vs 21,809.62 |

## Inputs (SHA-256, first 16)

- `inventory.csv` d18ef6a5ad94c1ff
- `products.csv` dac4db12cb89cd5d
- `recalls.csv` 3227a3e55d600df7
- `sales.csv` 1f9c0ee85743a4e2
- `waste.csv` 76172b9fec492239

## Forecast models

| Model | WAPE % | MAPE % |
|---|---:|---:|
| XGBoost | 15.98 | 24.58 |
| SARIMA-X | 16.32 | 23.29 |
| Seasonal Naive | 23.33 | 32.35 |
| Naive | 33.79 | 35.75 |
| Drift | 33.87 | 35.83 |

## Decisions: 19 proposed by this run · **26 waiting for your confirmation across all packs**

- `D-350ece5f` · Quality · Line 3: root-cause scrap at 6.7% ($16,101 in 4 weeks) (impact -4,025)
- `D-d846866c` · Markdown · Don't mark TV model 1 down 30% yet: ask the supplier for price protection or return-to-vendor, or bundle it; c (impact -1,632)
- `D-7d6a80fa` · Budget · Recovery plan for the categories furthest behind budget: Food To Go, Dairy (impact -1,392)
- `D-0697fad1` · Markdown · Mark down TV model 3 by 20% (154 days old) (impact -1,109)
- `D-d3250d37` · Markdown · Don't mark TV model 6 down 30% yet: ask the supplier for price protection or return-to-vendor, or bundle it; c (impact -1,049)
- `D-31f59b9c` · Markdown · Mark down TV model 2 by 20% (168 days old) (impact -930)
- `D-7bd78d37` · Markdown · Don't mark Tablet model 3 down 30% yet: ask the supplier for price protection or return-to-vendor, or bundle i (impact -737)
- `D-c0fc8d3b` · Slotting · Re-slot 47 A-class SKUs into the golden zone (impact +694)
- `D-4cae73e4` · Delivery channel · Check the Uber Eats tablet/app on shift start and add it to the opening checklist (impact -448)
- `D-1acfc452` · Markdown · Mark down Smartphone model 6 by 10% (105 days old) (impact -396)
- `D-d031f0d0` · Category · Investigate Sushi Pack 8pc: price, quality, range position or a new competitor (impact -392)
- `D-d4337eca` · Attach · Lift accessory attach from 11% towards 25% (bundles, till prompts, staff incentive) (impact +390)
- `D-33995d67` · Demand · Find out what drove the Energy Drink 500ml spike (local event? competitor out?) and hold extra cover if it rep (impact +294)
- `D-435f3b46` · Range & stock · Stop reordering TV model 1 and plan a sell-down (15 weeks cover) (impact -147)
- `D-53c024cb` · Customer terms · Review terms for North Grocers: minimum order or delivery fee (avg order $18) (impact +80)
- `D-12343b34` · Customer terms · Review terms for Kiwi Mart: minimum order or delivery fee (avg order $63) (impact +79)
- `D-b4f39eca` · Range & stock · Stop reordering Tablet model 6 and plan a sell-down (40 weeks cover) (impact -33)
- `D-3dee0c2d` · Customer terms · Review terms for Kiwi Foods: minimum order or delivery fee (avg order $83) (impact +33)
- `D-04db8aa5` · Range & stock · Stop reordering Soundbar model 6 and plan a sell-down (13 weeks cover) (impact -12)
- `D-6ea52a3a` · Range & stock · Stop reordering Headphones model 6 and plan a sell-down (12 weeks cover) (impact -12)
- `D-d93f2b55` · Customer terms · Review terms for Harbour Cafe: minimum order or delivery fee (avg order $219) (impact +2)
- `D-409a0e53` · Range & stock · Stop reordering Accessory model 6 and plan a sell-down (20 weeks cover) (impact -2)
- `D-dd9f2219` · Credit · Put Coast Mart on credit hold until 60+ day balance is cleared ($1,402) (impact +0)
- `D-26fd5562` · Credit · Put Harbour Superette on credit hold until 60+ day balance is cleared ($1,382) (impact +0)
- `D-eb659d36` · Credit · Put Metro Foods on credit hold until 60+ day balance is cleared ($788) (impact +0)
- `D-8ce62682` · Compliance - recall · Pull Simmer Sauce 485g (GTIN 9429004521334) from shelf and quarantine ~32 units; block the item at POS and fol (impact +0)

## What Shelly learned this run

- No threshold changes (not enough new feedback yet).
