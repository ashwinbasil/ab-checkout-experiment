# Checkout Nudge Experiment: design, simulate, evaluate

**Status: in progress.** No results yet. This README describes what I'm building and will be rewritten to lead with the decision and headline number once the analysis runs.

## What this is

An end-to-end A/B testing project on real e-commerce event data. I design an experiment for a cart-abandonment nudge, simulate it on top of real behaviour, and evaluate it the way an analyst would on a live test, including checks that the method itself can be trusted.

**The experiment is simulated.** The public dataset has no randomized test in it, so the treatment effect is injected on top of real data. Because I know the true effect, I can check whether my pipeline recovers it. The project validates the method, not the nudge itself.

## Data

[REES46 eCommerce Behavior Data from Multi Category Store](https://www.kaggle.com/datasets/mkechinov/ecommerce-behavior-data-from-multi-category-store) (Kaggle, Oct to Nov 2019). Events: view, cart, remove_from_cart, purchase.

- October 2019: pre-period, used for baselines and variance reduction
- 1 to 21 November 2019: experiment window (Black Friday excluded)

## Approach

1. **Funnel analysis** in SQL (DuckDB): view, cart, purchase drop-off by category, price band and hour, with revenue attached
2. **Pre-registration**: primary metric, alpha, decision rule and win condition committed before any analysis code
3. **Power analysis** by simulation on real user-level data
4. **Randomization** at user level with a seeded MD5 hash, with SRM and balance checks
5. **Effect injection** with heterogeneous lift across cart-value bands, calibrated to target user-level lifts of 0.5, 1 and 2 percentage points
6. **Analysis**: intention-to-treat comparison, confidence intervals, effect size, CUPED variance reduction, bootstrap on revenue per user
7. **Validation**: A/A tests across 1,000 reseeds, and a recovery check of estimated against true effect
8. **Decision memo**: one page, with incremental revenue, uncertainty and stated assumptions

## Known limits

- The treatment effect is simulated, so there is no real-world behavioural messiness in the treatment arm
- Injected purchases are assumed to be incremental. Real nudges may only pull purchases forward, so the memo will show how the conclusion changes at lower incrementality
- Sessions in the dataset are inferred and can be messy, so cleaning rules are documented in the SQL

## Stack

Python, DuckDB, SQL, Parquet, pytest, Docker, Make.

## Roadmap

- [x] Repo structure and Docker setup
- [ ] Pre-registration
- [ ] Event cleaning and funnel SQL
- [ ] October baselines and power analysis
- [ ] Assignment, trigger definition and effect injection
- [ ] Primary analysis with CUPED
- [ ] A/A validation and recovery check
- [ ] Decision memo

Later extensions (sequential testing, subgroup effects, harm modelling) are parked in `stretch.md`.

## Author

Ashwin Basil. MSc Data Analytics, De Montfort University. [GitHub](https://github.com/ashwinbasil) | [LinkedIn](https://www.linkedin.com/in/ashwin176)