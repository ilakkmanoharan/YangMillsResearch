# Exact historical Lean audit recovery — 2026-12-28

46 previously weakly linked restricted declarations across six existing manuscript batches now have independently recovered exact source bytes, original successful job output, original timestamp and per-declaration axiom status. The six checked source files matched the immutable archived Git blobs; SHA-256 was independently computed. Forty declarations' SHA-256 hashes were also printed in the original hosted job; six midpoint declarations were linked via the checked commit, explicit compiler invocation, named output and matching archived manifest. All 46 have no unapproved axiom dependencies; 10 are axiom-free. This is a read-back of historical Lean 4.33.1 runs, **not a new kernel replay**, not a proof of the 90 open physical/analytic targets. Public archive omits private repository URLs and raw job logs. Existing six paper PRs have updated receipts, not replacement/duplicate PRs.

[Machine-readable 46 declaration audit](HISTORICAL_EXACT_AUDIT.json).

## interaction-rotation-curvature (20 exact declarations)

[Existing canonical review PR](https://github.com/ilakkmanoharan/YangMillsResearch/pull/39) · [public mirror PR](https://github.com/ilakkmanoharan/YangMillsMassGapLab/pull/26) · [updated verification matrix](https://github.com/ilakkmanoharan/YangMillsResearch/blob/c01ed243d52362df7305da69dc781de49bbe9635/theory/EYM-THEORY-01/research-areas/01-classical-curvature/lemmas/IRC/VERIFICATION_MATRIX.md).

- Checked commit `60af91177f54fd6ad68f3de74dfcdf877b348637`; run 52176553349, job 161343843593.
- SHA-256 `a7a2fcc052c91039a9b0e4959534403eb4954ac6f17461702e83f8c81f3d55da`.

- `R90.H101` — `IRC.energy_proxy_monotone`: none; 2026-12-27T21:49:38.8468331Z.
- `R90.H102` — `IRC.torque_balance`: propext, Quot.sound; 2026-12-27T21:49:38.8485525Z.
- `R90.H103` — `IRC.internal_torque_cancels`: propext, Quot.sound; 2026-12-27T21:49:38.8486256Z.
- `R90.H104` — `IRC.transfer_conserves`: propext, Quot.sound; 2026-12-27T21:49:38.8487007Z.
- `R90.H105` — `IRC.height_monotone`: propext, Quot.sound; 2026-12-27T21:49:38.8515663Z.
- `R90.H106` — `IRC.two_cell_budget`: propext, Classical.choice, Quot.sound; 2026-12-27T21:49:38.8518452Z.
- `R90.H107` — `IRC.source_sum_bound`: propext, Classical.choice, Quot.sound; 2026-12-27T21:49:38.8521098Z.
- `R90.H108` — `IRC.compactness_perturbation`: propext, Quot.sound; 2026-12-27T21:49:38.8522047Z.
- `R90.H109` — `IRC.sonic_outward_nonpositive`: propext, Quot.sound; 2026-12-27T21:49:38.8522772Z.
- `R90.H110` — `IRC.sonic_strict_inward`: propext, Quot.sound; 2026-12-27T21:49:38.8523465Z.
- `R90.H111` — `IRC.enclosed_mass_split`: propext, Quot.sound; 2026-12-27T21:49:38.8524163Z.
- `R90.H112` — `IRC.closed_region`: none; 2026-12-27T21:49:38.8525288Z.
- `R90.H113` — `IRC.inaccessible`: none; 2026-12-27T21:49:38.8525937Z.
- `R90.H114` — `IRC.archive_transfer`: propext, Quot.sound; 2026-12-27T21:49:38.8526589Z.
- `R90.H115` — `IRC.decoder_implies_injective`: none; 2026-12-27T21:49:38.8545292Z.
- `R90.H116` — `IRC.identical_observation`: none; 2026-12-27T21:49:38.8548068Z.
- `R90.H117` — `IRC.spin_flux`: propext, Quot.sound; 2026-12-27T21:49:38.8549823Z.
- `R90.H118` — `IRC.two_step_loss`: propext, Quot.sound; 2026-12-27T21:49:38.8550500Z.
- `R90.H119` — `IRC.gap_survives_error`: propext, Quot.sound; 2026-12-27T21:49:38.8551138Z.
- `R90.H120` — `IRC.compact_without_spin`: none; 2026-12-27T21:49:38.8551773Z.

## ym-gr-01 (5 exact declarations)

[Existing canonical review PR](https://github.com/ilakkmanoharan/YangMillsResearch/pull/40) · [public mirror PR](https://github.com/ilakkmanoharan/YangMillsMassGapLab/pull/30) · [updated verification matrix](https://github.com/ilakkmanoharan/YangMillsResearch/blob/17dbc7a535b37b7728bf314b57354962a945ad0c/theory/EYM-THEORY-01/research-areas/01-classical-curvature/lemmas/ym-gr-01/VERIFICATION_MATRIX.md).

- Checked commit `f9b820bb4f2b968ca6c8da57df3ea6dbde873c83`; run 52180244714, job 161355707537.
- SHA-256 `3a4636d89362461e1e47ef83a759eb3d7ead8f0b733d19f95c3d7a8741b13eb1`.

- `R90.H101` — `YMGR01.prefix_nonnegative`: propext, Quot.sound; 2026-12-27T22:20:20.5994347Z.
- `R90.H102` — `YMGR01.prefix_comparison`: propext, Quot.sound; 2026-12-27T22:20:20.6007008Z.
- `R90.H103` — `YMGR01.prefix_add`: propext, Quot.sound; 2026-12-27T22:20:20.6008233Z.
- `R90.H104` — `YMGR01.two_sided_stress_budget`: propext, Classical.choice, Quot.sound; 2026-12-27T22:20:20.6015646Z.
- `R90.H105` — `YMGR01.integrated_error`: propext, Classical.choice, Quot.sound; 2026-12-27T22:20:20.6017285Z.

## ym-gr-04 (5 exact declarations)

[Existing canonical review PR](https://github.com/ilakkmanoharan/YangMillsResearch/pull/42) · [public mirror PR](https://github.com/ilakkmanoharan/YangMillsMassGapLab/pull/28) · [updated verification matrix](https://github.com/ilakkmanoharan/YangMillsResearch/blob/67c453520d9285e8fde1e329e015825c5280ec81/theory/EYM-THEORY-01/research-areas/02-feedback-and-gap/lemmas/ym-gr-04/VERIFICATION_MATRIX.md).

- Checked commit `f9b820bb4f2b968ca6c8da57df3ea6dbde873c83`; run 52180244714, job 161355707537.
- SHA-256 `a7ce0fabac84c24885e4dd82aa9010d77209a0e53210574f38c114906c45e150`.

- `R90.H101` — `YMGR04.weighted_step`: propext, Quot.sound; 2026-12-27T22:20:21.5768175Z.
- `R90.H102` — `YMGR04.dissipative_step`: propext, Quot.sound; 2026-12-27T22:20:21.5777091Z.
- `R90.H103` — `YMGR04.telescoping_energy`: propext, Quot.sound; 2026-12-27T22:20:21.5780275Z.
- `R90.H104` — `YMGR04.invariant_barrier`: none; 2026-12-27T22:20:21.5781492Z.
- `R90.H105` — `YMGR04.absorption_bound`: propext, Quot.sound; 2026-12-27T22:20:21.5782430Z.

## ym-gr-05 (5 exact declarations)

[Existing canonical review PR](https://github.com/ilakkmanoharan/YangMillsResearch/pull/41) · [public mirror PR](https://github.com/ilakkmanoharan/YangMillsMassGapLab/pull/29) · [updated verification matrix](https://github.com/ilakkmanoharan/YangMillsResearch/blob/9bcd907baef84d710f8928043afb4cdf61e2aee0/theory/EYM-THEORY-01/research-areas/02-feedback-and-gap/lemmas/ym-gr-05/VERIFICATION_MATRIX.md).

- Checked commit `f9b820bb4f2b968ca6c8da57df3ea6dbde873c83`; run 52180244714, job 161355707537.
- SHA-256 `11346e31fd51bcbcc230e6aba38c712076a043b9d306cff951dc16102729e993`.

- `R90.H101` — `YMGR05.scaled_gap`: propext, Quot.sound; 2026-12-27T22:20:22.4974603Z.
- `R90.H102` — `YMGR05.lower_gap_obstruction`: propext, Quot.sound; 2026-12-27T22:20:22.4977292Z.
- `R90.H103` — `YMGR05.positive_gap_from_coercivity`: propext, Quot.sound; 2026-12-27T22:20:22.4978401Z.
- `R90.H104` — `YMGR05.trial_budget`: propext, Quot.sound; 2026-12-27T22:20:22.4979347Z.
- `R90.H105` — `YMGR05.nonzero_trial_denominator`: none; 2026-12-27T22:20:22.4980124Z.

## ym-gr-06 (5 exact declarations)

[Existing canonical review PR](https://github.com/ilakkmanoharan/YangMillsResearch/pull/43) · [public mirror PR](https://github.com/ilakkmanoharan/YangMillsMassGapLab/pull/33) · [updated verification matrix](https://github.com/ilakkmanoharan/YangMillsResearch/blob/18d14b2711ec993fc33b696ecbbf085fd27749da/theory/EYM-THEORY-01/research-areas/03-null-focusing/lemmas/ym-gr-06/VERIFICATION_MATRIX.md).

- Checked commit `f9b820bb4f2b968ca6c8da57df3ea6dbde873c83`; run 52180244714, job 161355707537.
- SHA-256 `1bed1c8c2de92ef0caff19907715560a2985e4466e43f2a53302fe733108a252`.

- `R90.H101` — `YMGR06.integrated_focusing`: propext, Quot.sound; 2026-12-27T22:20:23.4327186Z.
- `R90.H102` — `YMGR06.flux_threshold`: propext, Quot.sound; 2026-12-27T22:20:23.4336933Z.
- `R90.H103` — `YMGR06.trapped_proxy`: propext, Quot.sound; 2026-12-27T22:20:23.4337838Z.
- `R90.H104` — `YMGR06.compactness_error_margin`: propext, Quot.sound; 2026-12-27T22:20:23.4338877Z.
- `R90.H105` — `YMGR06.threshold_sharp_example`: propext, Quot.sound; 2026-12-27T22:20:23.4340031Z.

## YM-MIDPOINT-OBSTRUCTION (6 exact declarations)

[Existing canonical review PR](https://github.com/ilakkmanoharan/YangMillsResearch/pull/45) · [public mirror PR](https://github.com/ilakkmanoharan/YangMillsMassGapLab/pull/45) · [updated verification matrix](https://github.com/ilakkmanoharan/YangMillsResearch/blob/db3c2dfcef8a8c8053042edbd251d1dfdb9140b0/theory/YM-THEORY-01/research-areas/01-labels-and-affinity/lemmas/YM-MIDPOINT-OBSTRUCTION/VERIFICATION_MATRIX.md).

- Checked commit `809850717c4bf3eb94f87c9b0181539bb765b850`; run 51870516023, job 160366351709.
- SHA-256 `32c257cdca364be128a5bad08d044997db8c09fe86ce7f06033d8e970f657406`.

- `R90.H101` — `LemmaPilot.MidpointObstruction.positive_integer_budget`: propext, Quot.sound; 2026-12-26T00:29:41.2452783Z.
- `R90.H102` — `LemmaPilot.MidpointObstruction.threshold_budget`: none; 2026-12-26T00:29:41.2454164Z.
- `R90.H103` — `LemmaPilot.MidpointObstruction.finite_covariance_budget`: none; 2026-12-26T00:29:41.2455270Z.
- `R90.H104` — `LemmaPilot.MidpointObstruction.double_tail_budget`: propext, Quot.sound; 2026-12-26T00:29:41.2456438Z.
- `R90.H105` — `LemmaPilot.MidpointObstruction.conditional_mass_budget`: propext, Quot.sound; 2026-12-26T00:29:41.2457828Z.
- `R90.H106` — `LemmaPilot.MidpointObstruction.nested_cost_budget`: propext, Quot.sound; 2026-12-26T00:29:41.2459218Z.
