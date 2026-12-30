# Exact verification matrix

| Claim | Evidence | Status and limits |
|---|---|---|
| R1.H1 neutral fiber, local coboundary, full residual | companion/neutral-fiber.md and neutral-fiber-VERIFICATION.md; experiments/check.py | finite analytic; not kernel checked; synthetic center-valued geometry only |
| R2.H2 finite sum support | formal/FiberBudget.lean WilsonFiber.suffix_sum_comparison | exact kernel accepted, AX3 only |
| R2.H2 binary likelihood support | WilsonFiber.bit_likelihood_bounds | exact kernel accepted, AX3 only |
| R2.H2 p=1 inverse excess | WilsonFiber.inverse_moment_excess | exact kernel accepted, AX3 only |
| R2.H2 full moment iteration | companion/posterior-odds.md | analytic, not formalized |
| R2.H3 rare-fiber implication obstruction | companion/posterior-odds.md, evidence/check.json | exact abstract example, not physical counterexample |
| H4/H5 | physical posterior and ordering | OPEN; not verified |

Pin, source SHA256, exact audit commit/job and individual axiom lists: evidence/KERNEL_RECEIPT.json. Actual checker source at public audit commit. Python evidence is deterministic, not numerical experiment on Wilson data.
