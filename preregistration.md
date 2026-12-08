# Pre-registration

Committed before any analysis code. The git commit timestamp is the record.
Anything changed after this commit is logged in "Deviations" at the bottom, with date and reason.

## Scope
Simulated experiment on real REES46 events. The treatment effect is injected, so this validates
the analysis method, not the nudge. Injected purchases are incremental by assumption.

## Population and windows
- Pre-period: 2019-10-01 to 2019-10-31 (baselines, CUPED covariate, bot threshold)
- Test window: 2019-11-01 to 2019-11-21 (Black Friday excluded)
- Analysis population: users with at least one event in the test window
- Bot rule: exclude users above the 99.9th percentile of October events per user, in both arms.
  Threshold computed from October only. Sensitivity runs at the 99.5th percentile and with no exclusion.

## Randomization
- Unit: user. Split 50/50. MD5 of user_id + salt, first 8 hex digits mod 2. Salt in config/experiment.yaml.
- Checks before any outcome analysis. If any fails, stop and investigate:
  1. SRM: chi-square on arm counts, flag at p < 0.001
  2. Trigger-rate balance between arms
  3. Balance on October activity (purchase indicator and event count)

## Trigger (nudge exposure)
A session triggers the nudge if, 30 minutes after its last cart event, net cart value is above zero
(adds minus removals) and no purchase has occurred. Uses only information available at trigger time.
Computed on the original data before any injection, with the same rule in both arms.

## Metrics
- Primary: user-level conversion, at least one purchase in the test window. Intention-to-treat,
  all randomized users in the analysis population.
- Secondary: purchases per user, revenue per user.
- Net cart value, used for injected revenue: carted item prices net of removals. Zero or missing prices excluded.

## Primary test
- Two-sided, alpha = 0.05
- Two-proportion z-test on conversion, with confidence interval on the difference in percentage points
- Effect sizes: absolute lift (pp), relative lift, Cohen's h
- Secondary metrics: bootstrap CIs resampling users, not sessions

## Variance reduction
- CUPED with an October covariate matched to the metric: October purchase indicator for conversion,
  October revenue for revenue per user. Users with no October history are zero-filled with a flag.
  Report the achieved variance reduction and a sensitivity check on the zero-fill rule.

## Power
- Simulation-based, using real October user-level data. Target power 0.80 at alpha 0.05.
- Target effect sizes: 0.5, 1.0 and 2.0 pp at the user level.
- If the test window cannot reach 0.80 power at 1.0 pp, report that and the achievable minimum
  detectable effect. Do not lengthen the window.

## Effect injection
- Treatment sessions that triggered are flipped to a purchase with a session-level probability
  that varies by cart-value tercile (edges from October) with relative intensities in the config.
- A single scale multiplier is calibrated by bisection so the realized user-level lift matches
  each target. The mapping from target to multiplier is published.

## Decision rule
Ship if all hold:
1. Primary test significant and positive (two-sided alpha 0.05)
2. Lower bound of the 95% CI on annualized incremental revenue exceeds the break-even cost
   (assumed implementation cost: $15,000, annualized by linear extrapolation from the window,
   stated as an assumption)
3. No cart-value band shows a significantly negative effect after Benjamini-Hochberg correction at q = 0.05

If the overall result and a band conflict, do not ship, and report the conflict.
If the result is not significant, do not ship. No extensions.

## Validation
- A/A: 1,000 reseeds through the full pipeline. Report false positive rate for the primary test
  and, separately, for the band tests. Target about 5% each.
- Recovery: inject 0.5, 1.0 and 2.0 pp, compare estimated to true with CIs, report coverage.

## Assumptions stated up front
- Injected purchases are incremental (not pulled forward from later purchases)
- The nudge does not change cart-adding behavior, so trigger status is unaffected by assignment
- Sessions as recorded in the data are usable after the documented cleaning rules
- Annualization from a 21-day window is a rough linear extrapolation

## Deviations
- 2026-11-28: The data contains no remove_from_cart events (event types are view, cart, purchase only).
  Net cart value is defined as the sum of carted item prices in the session. All references to
  netting removals no longer apply. Found on schema inspection, before any analysis code existed.
- 2026-12-08: Cart logging coverage varies by date. Share of purchase sessions that also contain
  a cart event is about 33 to 36 percent on Oct 2, Oct 8 and Nov 5, about 55 percent on Oct 16
  and Oct 22, and about 99 percent on Nov 10, Nov 20 and Nov 25, while purchases per day stay flat.
  Cart events appear under-logged before Nov 8 (cause unknown). Nov 14 to 17 show a broad traffic
  surge and broken purchase logging (zero purchases on Nov 15), not driven by heavy users.
  Changes, superseding the Population and windows, Trigger and Variance reduction sections:
  (1) Test window is 2019-11-18 to 2019-11-28 (full cart logging, stable purchases, before Black Friday).
  (2) Trigger rates and cart-based baselines are computed from the test window, not October.
  (3) CUPED covariates are purchase-based only (October 1 to November 13 history).
  Decided on data quality before any analysis code existed and before any effect was simulated.
