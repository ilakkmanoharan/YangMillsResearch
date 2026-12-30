# H13T-F.R1: An exact neutral orbit fiber on the finite Wilson endpoint quotient

Ilakkuvaselvi Manoharan | Independent Researcher, Naperville, Illinois, USA | ORCID 0009-0008-8073-5416

AI-assisted derivation and exposition; research candidate, not peer reviewed. 30 December 2026 UTC.

## Abstract

We construct an explicit measurable section of a finite spatial center-twist action on a finite-lattice SU(2) gauge-orbit endpoint. The section keeps the entire SU(2) quotient rather than replacing it with an SO(3) quotient. Its neutral coordinate has the same law under every twist of a positive endpoint flow. Contractible local gauge-invariant observables can therefore be revealed at exactly zero likelihood cost, followed by the entire neutral residual. Only finitely many winding-sector bits need remain.

## Reduction R1, hypothesis H1 (finite analytic)

Let the spatial graph be a periodic d-dimensional cubical lattice with linear sizes at least two; choose a rank-r subgroup G of the flat spatial center twists (Z/2)^d. Each twist R_g multiplies the links crossing a specified seam by the corresponding center sign. Let X and Y be the two endpoints of the stationary Wilson transfer flow of H13T, with a strictly positive density relative to product quotient Haar on the finite configuration space. Define Q_g as the pushforward of Q_0 by twisting Y and M as the equal mixture.

Choose r coordinate winding cycles whose mod-2 characters form a basis of the dual of G. Fixing all but one link on a cycle, the winding product is Haar in the last link; the trace-zero equator of SU(2) has Haar measure zero. Thus all selected real half-traces are nonzero almost everywhere for all Q_g and M. Their signs specify a unique T(Y) in G; a twist adds g to this label. Define Y* = R_{T(Y)}Y, and B = (X,Y*). Then T(R_gY)=T(Y)+g, Y* is invariant, and the inverse is Y=R_TY*. The mappings are measurable on the common full-measure domain; this follows from continuity of the trace and the finite set of twists.

The restricted twist on a connected subgraph whose cycles all have trivial seam character is a center coboundary: choose a root, multiply edge signs along a path to each vertex, and use trivial cycle products for path independence. Its action there is a gauge transformation. Consequently every gauge-invariant observation supported on such a block is invariant and factors measurably through B. This includes elementary plaquette observables and nonwinding blocks, but not charged winding loops. B retains the complete representative Y*, including relative holonomies and any other unresolved neutral variables.

Under Q_g the pushforward law of B is identical to that under Q_0. On M, the conditional law of T given B is uniform: for each measurable set in B the group averaging gives equal masses to all T. Hence the filtration that reveals X, a finite list of nonwinding local observables, and then the entire neutral residual B has identical laws at every stage under Q_g and M. Its conditional Radon-Nikodym increments are 1 almost surely. Revealing the r bits of T thereafter recovers both full endpoints. No independence of overlapping blocks is needed.

## Scope and reproduction

This is an explicit admissible order for neutral local observations; it is not a bound on every prescribed order or an arbitrary charged observation. Strict positivity and quotient Haar equivalence hold at finite cutoff in the transfer setting and are not a uniform continuum estimate. The exact rational/center-valued regression is run by executing python3 experiments/check.py from this packet, not a physical Gibbs simulation. The measurable quotient argument is analytic, not a fully formalized Lean assertion.

## References and dependency

Wilson, K. G. (1974), Confinement of quarks, Phys. Rev. D 10, 2445. DOI: 10.1103/PhysRevD.10.2445. The center action is standard; we do not claim its novelty.

Osterwalder, K., Seiler, E. (1978), Gauge field theories on a lattice, Annals of Physics 110, 440-471. DOI: 10.1016/0003-4916(78)90039-8.

H13T full finite endpoint setting: https://github.com/ilakkmanoharan/YangMillsResearch/pull/92 ; H13T-E predecessor: https://github.com/ilakkmanoharan/YangMillsResearch/pull/108 . Parent integration and R2 companion in the same packet.
