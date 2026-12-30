# Title

A common-transport defect criterion and opposed-staple obstruction

Ilakkuvaselvi Manoharan | Independent Researcher, Naperville, Illinois, USA | ORCID 0009-0008-8073-5416

30 December 2026 | v0.1 | ChatGPT-assisted derivation, computation and drafting; no independent scientific review recorded.

# Conjecture

The Yang-Mills existence and mass gap problem remains open. This is a conditional finite-lattice reduction and explicit counterexample to unrestricted same-frame alignment.

# Research area

YM-THEORY-01; 02-charged-sector; W6-D1 / W6-E1; W6-D1.R3.H13T-I-NEUTRAL-ANCHOR.

# Abstract

We establish an anchor-based quantitative geometric criterion for conditional Wilson link overlap and construct finite periodic configurations whose gauge-invariant relative staple loops oppose each other. The missing surviving-pair law is isolated; an unrestricted pointwise alignment assertion is false.

# Focal lemma

Reduce common-frame link alignment to gauge-invariant relative loop defects, and identify the necessary conditional control.

# Reduction R01: anchor defect

On a periodic d-dimensional lattice of side L≥4, let e have endpoints x and y=x+e₁. For each transverse direction and sign let Sᵢ be the oriented three-edge path from x to y around the plaquette adjacent to e; m=2(d−1). Orient the conditional so its density on u∈SU(2) is proportional to exp(h·u) with h=β∑Sᵢ, under the unit-quaternion representation. This follows by writing each adjacent plaquette contribution as Re Tr(u Sᵢ⁻¹)/2. Let P be another path from x to y not using e. Holonomies Sᵢ and P transform by the same left and right gauge rotations. Define D=m⁻¹∑‖SᵢP⁻¹−1‖². This equals m⁻¹∑‖Sᵢ−P‖², hence is gauge invariant.

Let v=m⁻¹∑Sᵢ. Unit quaternions satisfy v·P=1−D/2, so ‖v‖≥1−D/2; convexity gives ‖v−P‖≤√D. If D<2, a=v/‖v‖ exists; the reverse triangle inequality yields ‖a−P‖≤|1−‖v‖|+‖v−P‖≤2√D. For a pair of histories with identified P transport in a common frame, the axes obey ‖a−b‖≤2(√D₁+√D₂); also βm(1−Dⱼ/2)≤rⱼ≤βm.

For βm≥1, if D₁+D₂≤A/(βm) and βm≥A, r,s≥βm/2≥R/2 where R=max(1,r,s); the axis chord is at most 2√(2A)/√R. Thus the explicit common-cap estimate from #149 supplies overlap at least (1/2)^(3/2) exp(−(1+2√(2A))²/2)/√(6π) when R>1 (and e^(−2) when R=1). This is an exact pointwise finite conditional implication, with a separate requirement that pair transport is identified; not an unconditional physical bound.

# Hypothesis H01: surviving-history condition and support obstruction

Let F be the joint filtration before the local heat bath, with an F-measurable survival event; let G be a coarser history sigma-field. If, under the conditional law given G and survival, P transports can be identified and E[D₁+D₂ | G,survival]≤C/(βm), Markov's inequality gives Pr(D₁+D₂≤A/(βm) | G,survival)≥1−C/A for A>C, βm≥A. The preceding cap gives a positive expected local matching chance on that event. The filtration, transport identification and conditional defect expectation are hypotheses, not consequences of an unconditional Gibbs mean.

Actual separated boundary configurations exist. Set x=0 and e along coordinate 1. In the first boundary all links are +1. In the second set precisely the m distinct links parallel to e at x±eⱼ, j=2,…,d, to the central quaternion −1; all other links +1. Each oriented staple is −1 in the second boundary and +1 in the first. Choose P to take two steps in coordinate 2, one in coordinate 1, then two steps back. L≥4 makes the middle link distinct from the modified links and the detour excludes e, so P=+1 in both. The relative loops SᵢP⁻¹ are central ±1 and cannot be made equal by independent gauge transformations. In an anchored common frame the conditional fields have r=s=mβ and axis chord exactly 2. The real scalar trace of uP⁻¹ separates the local heat baths as β→∞: by the radial tail estimate in #149, fixed-size neighborhoods of the two opposite centers have probability approaching 1 exponentially up to a polynomial factor. This refutes an all-boundaries axis bound O(R^(−1/2)), even with a common anchor. It does not refute a favorable-event bound for the actual surviving joint law.

At finite β>0 every open cylinder has positive Gibbs measure. More quantitatively, let E be all edges in e's m staples and P (excluding e); prescribe target quaternions on E, and radius ε∈(0,1] in the chord metric. If N is the number of plaquettes touching E, the conditional density on E given arbitrary external links, relative to product Haar, is at least exp(−2βN), because the E-dependent Wilson exponent has range ≤2βN. Each Haar ball has volume at least cε³, c=√3/(3π). Thus the conditional probability of the prescribed cylinder is at least exp(−2βN)(cε³)^|E|. All staple and anchor holonomies are continuous; choosing ε small leaves chord bounded away from zero and radii a fixed fraction of βm. This lower bound is for each marginal's boundary, not a simultaneous event for an arbitrary coupling. Finite persistence under a prescribed finite heat-bath update sequence can be obtained by staying within suitable open cylinders at each step, with a product of positive conditional bounds; it can decay exponentially with β and length. There is no assertion of typical persistent separation, nor that these boundaries satisfy a particular charged bridge survival law.

# Verification

Run python3 experiments/check.py from packet root. The exact integer-sign construction covers nine periodic lattices (d=2,3,4 and L=4,5,6), including all adjacent staple paths, anchor path and plaquette support. 1,800 seeded floating-point tests compare the deterministic radius and normalized-axis inequalities on quaternion arrays; these are regression checks, not probability samples. See evidence/check.json. No Lean executable or exact formalization is available in this run; no kernel or axiom verdict, no verified official target.

# Limitations

Independent scientific reviewer acceptance, actual survival-adapted defect control, full neutral transfer matching, volume-uniform hazard, and continuum results remain open.

# References

Shared link cap and density: https://github.com/ilakkmanoharan/YangMillsResearch/pull/149 (original derivation a03a14589918309861c532f106911cc55cc19e0d; current predecessor f252cc6bd07c5e6282ae5cfaf9a072532b3a8f25). Local occupation reduction: https://github.com/ilakkmanoharan/YangMillsResearch/pull/146. The results below are derived directly from the finite Wilson action; no claim of independent literature priority.
