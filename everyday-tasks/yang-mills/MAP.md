# Yang–Mills task map — revision 18
100 = highest. Blocked/waiting are OPEN, not proofs.

## Next eligible
- task1.1.1.1.1 (97) Quantitative even-odd current parity imbalance at physical cubic weak coupling
- task1.1.1.2 (97) Projective SU(2) signs and signed Ising embedded cluster comparison
- task1.1.2 (97) Replace extreme row range by physically weighted likelihood-tail control
- task4 (97) Construct physical innovation Gram spaces
- task2.1 (96) Formalize exact finite Markov conditional projection and disjoint-block orthogonality
- task5 (96) Renormalized centered local physical observable
- task2.2 (95) Formalize finite Wilson row range, reversible minorization and coarse inverse-moment reduction
- task6 (95) Uniform Wilson rotation matching
- task1.1.1.1.2 (94) Formalize cocycle closed-surface cover and connected witness enumeration
- task1.1.1.3 (94) Formalize good-subgraph cocycle and finite partition/semigroup lemmas
- task1.1.3 (94) Formalize finite antiperiodic shift and Haar free-energy comparison
- task7 (94) Raw H13T cut-score variance divided by block count
- task1.3 (92) Audit scalar log-oscillation and block scaling against prior Lean proofs
- task10 (91) Spectral polarization and timelike pushforward
- task11 (90) Endpoint-versus-bridge variance subtraction
- task20 (81) H13T-A exact packet, proof status and archive reconciliation

## Whole recursive objective tree

    task1 [100, waiting_children] Physical running-coupling localized row estimate | children=task1.1,task1.2,task1.3 | deps=- | schedule={'at': '2026-12-29T21:11:35-06:00', 'kind': 'awaiting prerequisites'} | batch=https://github.com/ilakkmanoharan/YangMillsResearch/pull/95
      task1.1 [100, waiting_children] Local log-oscillation of the integrated Wilson row likelihood | children=task1.1.1,task1.1.2,task1.1.3 | deps=- | schedule={'at': '2026-12-30T03:48:30Z', 'kind': 'awaiting prerequisites'} | batch=https://github.com/ilakkmanoharan/YangMillsResearch/pull/101
        task1.1.1 [98, waiting_children] Joint-volume free energy of the central-boundary temporal spin twist | children=task1.1.1.1,task1.1.1.2,task1.1.1.3 | deps=- | schedule={'at': '2026-12-30T05:07:21Z', 'kind': 'awaiting prerequisites'} | batch=https://github.com/ilakkmanoharan/YangMillsResearch/pull/105
          task1.1.1.1 [99, waiting_children] Actual spin-bond winding probability / free-energy gap in weak-coupling cubic scaling | children=task1.1.1.1.1,task1.1.1.1.2 | deps=- | schedule={'at': '2026-12-30T05:34:15Z', 'kind': 'awaiting prerequisites'} | batch=https://github.com/ilakkmanoharan/YangMillsResearch/pull/108
            task1.1.1.1.1 [97, ready] Quantitative even-odd current parity imbalance at physical cubic weak coupling | children=- | deps=- | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
            task1.1.1.1.2 [94, ready] Formalize cocycle closed-surface cover and connected witness enumeration | children=- | deps=- | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
          task1.1.1.2 [97, ready] Projective SU(2) signs and signed Ising embedded cluster comparison | children=- | deps=- | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
          task1.1.1.3 [94, ready] Formalize good-subgraph cocycle and finite partition/semigroup lemmas | children=- | deps=- | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
        task1.1.2 [97, ready] Replace extreme row range by physically weighted likelihood-tail control | children=- | deps=- | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
        task1.1.3 [94, ready] Formalize finite antiperiodic shift and Haar free-energy comparison | children=- | deps=- | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
      task1.2 [96, ready] Optimize temporal block scale using genuinely local estimates | children=- | deps=task1.1 | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
      task1.3 [92, ready] Audit scalar log-oscillation and block scaling against prior Lean proofs | children=- | deps=- | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
    task2 [99, verified] H13T-A exact Lean replay and scope repair | children=task2.1,task2.2 | deps=- | schedule={'at': '2026-12-29T22:42:18-06:00', 'kind': 'checkpoint recorded'} | batch=https://github.com/ilakkmanoharan/YangMillsResearch/pull/95
      task2.1 [96, ready] Formalize exact finite Markov conditional projection and disjoint-block orthogonality | children=- | deps=- | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
      task2.2 [95, ready] Formalize finite Wilson row range, reversible minorization and coarse inverse-moment reduction | children=- | deps=- | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
    task3 [98, running] Physical fine filtration including residual gauge information | children=- | deps=- | schedule={'at': '2026-12-30T05:35:54.767552+00:00', 'kind': 'claimed', 'worker': 'cloud-worker'} | batch=-
    task4 [97, ready] Construct physical innovation Gram spaces | children=- | deps=- | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
    task5 [96, ready] Renormalized centered local physical observable | children=- | deps=- | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
    task6 [95, ready] Uniform Wilson rotation matching | children=- | deps=- | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
    task7 [94, ready] Raw H13T cut-score variance divided by block count | children=- | deps=- | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
    task8 [93, ready] Quantitative two-sector diagonal and cross norms | children=- | deps=task4 | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
    task9 [92, ready] Independent nonvanishing finite-physical-time overlap | children=- | deps=task5 | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
    task10 [91, ready] Spectral polarization and timelike pushforward | children=- | deps=- | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
    task11 [90, ready] Endpoint-versus-bridge variance subtraction | children=- | deps=- | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
    task12 [89, ready] Strict determinant margin for innovation contraction | children=- | deps=task8 | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
    task13 [88, ready] Energy window from noncircular probe bound | children=- | deps=task9 | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
    task14 [87, ready] Fourier–Laplace continuity and holomorphy | children=- | deps=task10 | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
    task15 [86, ready] Schwarz reflection and identity theorem | children=- | deps=task14 | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
    task16 [85, ready] Two-direction localization and Schwartz approximation | children=- | deps=task15 | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
    task17 [84, ready] Reflection positivity and continuum reconstruction assumptions | children=- | deps=task6 | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
    task18 [83, ready] Conditional inverse moments beyond coarse p<=1 | children=- | deps=task3 | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
    task19 [82, ready] Actual charged-sector common-history overlap | children=- | deps=task4 | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
    task20 [81, ready] H13T-A exact packet, proof status and archive reconciliation | children=- | deps=- | schedule={'date': '2026-12-29', 'kind': 'priority queue; no guaranteed execution time'} | batch=-
