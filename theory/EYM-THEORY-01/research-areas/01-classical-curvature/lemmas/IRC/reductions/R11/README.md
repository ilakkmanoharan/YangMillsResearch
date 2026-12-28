# interaction-rotation-curvature.R11 — 12. IRC-11 — Conservation-preserving archival analogue

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/EYM-THEORY-01/research-areas/01-classical-curvature/lemmas/IRC/packet/manuscript.md) (Git blob `ae4aad533f58d8ffd1b77fc9916dc5e24f5689f4`).

## Original mathematical argument (verbatim)

**A:** Encode a global state $s$ into visible and hidden components $(o(s),a(s))$. A decoder $D$ satisfying $D(o(s),a(s))=s$ implies injectivity. A visible observation alone can be many-to-one: the first bit of a two-bit state loses the second; retaining both allows reconstruction. For a visible value with $k$ compatible states, at least $k$ distinct archive values are necessary for exact decoding (pigeonhole argument). Energy transfer into an archive can preserve an additive count without preserving information; conversely information injectivity alone says nothing about energy.

**O:** Design finite reversible information dynamics with nonnegative energy, finite archive capacity and specified observation channel; derive joint energy and information-capacity constraints and compare with irreversible deletion. Quantum variant: isometric encoding and partial trace, not a literal Hawking mechanism. Reduction: prove capacity and budget separately; characterize observer inaccessibility versus destruction. Acceptance: reversible model and explicit limitations. Lean: archive_transfer, decoder_implies_injective.

## Numbered hypotheses / proof targets

- [R11.H90](hypotheses/R11.H90.md)
