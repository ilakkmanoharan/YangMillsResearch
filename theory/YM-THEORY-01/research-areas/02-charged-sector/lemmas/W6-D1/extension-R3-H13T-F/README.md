# H13T-F research packet

One scientific parent manuscript and two distinct review components. See manuscript.md and pdf/manuscript.pdf; R1 and R2 editable sources and PDFs in companion/. R1 proves a finite neutral orbit section and the zero-cost neutral residual; R2 derives posterior likelihood budgets and the rare-fiber obstruction. Exact three scoped Lean declarations accepted, see evidence/KERNEL_RECEIPT.json. No full theorem or continuum proof. See HYPOTHESES.md and VERIFICATION_MATRIX.md.

Reproduce from this packet: python3 experiments/check.py; see individual verification files. For PDFs: python3 experiments/render_pdf.py (ReportLab and DejaVu fonts). For Lean: cd formal && sha256sum -c SHA256SUMS && lake update && lake exe cache get && lake env lean FiberBudget.lean.
