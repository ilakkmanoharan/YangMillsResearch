# YM-MIDPOINT-OBSTRUCTION.R4 — 5. Localized conditional midpoint decomposition, including exterior information

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/01-labels-and-affinity/lemmas/YM-MIDPOINT-OBSTRUCTION/packet/manuscript.md) (Git blob `3abf88dbf911dd5a764b0bb56fe274c2b81bba61`).

## Original mathematical argument (verbatim)

Let pi_E be any common measurable observation E of the two laws, e.g. a specified physical-scale block endpoint plus a retained exterior history, and write p_E,q_E for their marginal densities against a common measure. Disintegrate mu and nu into the corresponding conditional laws mu_e,nu_e. All applications here can use finite products of compact group coordinates or finite labels, with standard Borel spaces and positive densities. Where both marginals are positive, define r_e=A(mu_e,nu_e) in [0,1], and A_E=integral sqrt(p_E q_E). If A_E>0, define the midpoint observation law omega(de)=sqrt(p_E q_E) de/A_E. Fubini applied to the geometric-mean density gives the exact identity

    A(mu,nu) = A_E E_omega[r_e],
    I(F) = -log A_E - log E_omega[exp(-J_e)],
    J_e=-log r_e.                                                   (6)

In particular I(F)>=-log A_E and, by Jensen,
    I(F) <= -log A_E + E_omega J_e                               (7)
when the RHS is finite. For matching conditional reference measures with log-likelihood Delta_e=-log(d nu_e/d mu_e), J_e itself equals the midpoint tilted-variance integral analogous to (1). The normalized log-likelihood is essential: one cannot insert the unconditional action difference without the marginal normalizations. If omega(J_e<=K)>=p>0 and A_E>=eta>0 then
    A(mu,nu)>=eta p exp(-K), I(F)<=-log(eta p)+K.                    (8)
Unlike a worst-case conditional bound, the latter admits bad exterior histories and does not require J_e integrable. Crucially the probability p is evaluated under the midpoint observation law, not under either unnormalized original law. For nested observations the affinity loss telescopes through the conditional midpoint laws; applying (7) gives an additive sufficient entropy budget at each retained scale. A joint exterior with a macroscopically distinguishable terminal twist can itself have A_E->0, as (5) shows. No amount of conditional interior improvement repairs that loss. Use local observables and prove their specific control, rather than presuming that a global Hellinger bound follows from spectral mixing.

For a projected finite label pair the same exact identity applies to its probability vectors, regardless of whether the fine transport is Haar-preserving. A lower bound on projected overlap still implies the sufficient charged-sector estimate in SignedTransportCongestion.md; it is not in general necessary. The positive-chain routing obstruction there, and now the actual Wilson global-affinity obstruction here, motivate a direct sector quadratic-form estimate or localized projective norms instead of a global change of measure. We do not claim a uniform localized gate in (8) for the interacting running-coupling law.

## Numbered hypotheses / proof targets

- [R4.H90](hypotheses/R4.H90.md)
