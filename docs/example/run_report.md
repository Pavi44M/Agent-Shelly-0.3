# Shelly run report 20261129-233628

- Version **2.6.2** · week ending **2026-11-29** · config `98cb77fa102db364`

## Validation checks

| Check | Result | Detail |
|---|---|---|
| Data is fresh | ✅ PASS | latest date 2026-11-29 (0 days old) |
| Data quality ≥ 80/100 | ✅ PASS | score 90 |
| Chosen forecast beats or equals seasonal-naive baseline | ✅ PASS | best WAPE 16.8% vs baseline 22.2% |
| Forecast error acceptable (WAPE < 25%) | ✅ PASS | 16.8% |
| Recalled products blocked from reorder | ✅ PASS | 1 recall(s) |
| Segments stable (Jaccard ≥ 0.6) | ⚠️ WARN | 2 of 5 clusters unstable |
| Category P&L reconciles to total sales | ✅ PASS | 20,998.63 vs 20,998.63 |

## Inputs (SHA-256, first 16)

- `inventory.csv` 92051e048e5c33a5
- `products.csv` dac4db12cb89cd5d
- `recalls.csv` f3fb9b473375f0b8
- `sales.csv` eb2b38f5523cc477
- `waste.csv` fa435dbe37ade1d7

## Forecast models

| Model | WAPE % | MAPE % |
|---|---:|---:|
| SARIMA-X | 16.82 | 21.75 |
| XGBoost | 17.21 | 22.67 |
| Seasonal Naive | 22.24 | 29.1 |
| Naive | 32.63 | 33.33 |
| Drift | 32.72 | 33.4 |

## Decisions: 18 proposed by this run · **26 waiting for your confirmation across all packs**

- `D-502c5917` · Quality · Line 3: root-cause scrap at 6.7% ($16,101 in 4 weeks) (impact -4,025)
- `D-88997c11` · Markdown · Don't mark TV model 1 down 30% yet: ask the supplier for price protection or return-to-vendor, or bundle it; c (impact -1,632)
- `D-6f43cd77` · Markdown · Mark down TV model 3 by 20% (154 days old) (impact -1,109)
- `D-42986340` · Markdown · Don't mark TV model 6 down 30% yet: ask the supplier for price protection or return-to-vendor, or bundle it; c (impact -1,049)
- `D-25ab5c88` · Markdown · Mark down TV model 2 by 20% (168 days old) (impact -930)
- `D-38418229` · Markdown · Don't mark Tablet model 3 down 30% yet: ask the supplier for price protection or return-to-vendor, or bundle i (impact -737)
- `D-52a59cad` · Slotting · Re-slot 47 A-class SKUs into the golden zone (impact +694)
- `D-b597ee6e` · Delivery channel · Check the Uber Eats tablet/app on shift start and add it to the opening checklist (impact -432)
- `D-ee05b8b9` · Demand · Find out what drove the Energy Drink 500ml spike (local event? competitor out?) and hold extra cover if it rep (impact +397)
- `D-3d13dd16` · Markdown · Mark down Smartphone model 6 by 10% (105 days old) (impact -396)
- `D-3af2ea28` · Attach · Lift accessory attach from 11% towards 25% (bundles, till prompts, staff incentive) (impact +390)
- `D-d4396fcb` · Category · Investigate Sushi Pack 8pc: price, quality, range position or a new competitor (impact -262)
- `D-998decee` · Range & stock · Stop reordering TV model 1 and plan a sell-down (15 weeks cover) (impact -147)
- `D-b8927caa` · Customer terms · Review terms for North Grocers: minimum order or delivery fee (avg order $18) (impact +80)
- `D-16edd44d` · Customer terms · Review terms for Kiwi Mart: minimum order or delivery fee (avg order $63) (impact +79)
- `D-cf0ac518` · Customer terms · Review terms for Kiwi Foods: minimum order or delivery fee (avg order $83) (impact +33)
- `D-d8961872` · Range & stock · Stop reordering Tablet model 6 and plan a sell-down (40 weeks cover) (impact -33)
- `D-5b377630` · Range & stock · Stop reordering Headphones model 6 and plan a sell-down (12 weeks cover) (impact -12)
- `D-31eedf22` · Range & stock · Stop reordering Soundbar model 6 and plan a sell-down (13 weeks cover) (impact -12)
- `D-5a573a32` · Customer terms · Review terms for Harbour Cafe: minimum order or delivery fee (avg order $219) (impact +2)
- `D-626506cf` · Range & stock · Stop reordering Accessory model 6 and plan a sell-down (20 weeks cover) (impact -2)
- `D-80b69f6a` · Credit · Put Metro Foods on credit hold until 60+ day balance is cleared ($788) (impact +0)
- `D-1a7fc3ff` · Credit · Put Coast Mart on credit hold until 60+ day balance is cleared ($1,402) (impact +0)
- `D-841ab1e9` · Credit · Put Harbour Superette on credit hold until 60+ day balance is cleared ($1,382) (impact +0)
- `D-d35a889f` · Compliance - recall · Pull Simmer Sauce 485g (GTIN 9429004521334) from shelf and quarantine ~33 units; block the item at POS and fol (impact +0)
- `D-7a65c560` · Range · Range review candidates (C-class and high waste): Avocado (impact +0)

## What Shelly learned this run

- No threshold changes (not enough new feedback yet).
