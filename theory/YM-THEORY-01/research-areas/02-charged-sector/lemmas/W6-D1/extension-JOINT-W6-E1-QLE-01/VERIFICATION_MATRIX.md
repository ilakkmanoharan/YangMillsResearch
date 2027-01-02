# QLE-01 exact verification matrix
Local actual kernel PASS, source and statement hashes in evidence/verification.json.

ID | Actual formal declaration | Scope / verdict
---|---|---
Helper | JointQLE.total_domination | finite list aggregation PASS
R01.H01 | JointQLE.bad_mass_budget | integer truncated-square bad-mass bound PASS
R01.H02 | JointQLE.bad_energy_cap | implication given bad-atom energy cap PASS; cap itself remains a physical premise
R02.H01 | JointQLE.reference_comparison | integer comparison PASS
R02.H02 | JointQLE.coupled_budget | integer joint inequality given cap PASS
R02.H03 | JointQLE.half_retention | integer half-retention implication PASS; smallness premise not established physically

P1–P5: actual interacting Wilson law, uniform budget, relative energy envelope, physical spectral assembly, continuum construction — OPEN. The real finite analysis and normalized limiting counterexample in the paper are analytic, not additional Lean declarations. No artificial separate proof paper/PR for closely dependent statements in the one focal comparison.
