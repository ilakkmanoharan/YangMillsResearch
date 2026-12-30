# Master research task list
Graph revision: 17
NEXT_TASK_ID: NONE
NEXT_ELIGIBLE_ID: task1.1.1.1.1
The next highest-priority eligible task is task1.1.1.1.1.
Dispatch state: active claim; sequential default or capacity exhausted
Active: task3

## Eligible execution order

    ORDER | PRIORITY | ID | STATUS | OBJECTIVE
       1 |  97 | task1.1.1.1.1 | ready | Quantitative even-odd current parity imbalance at physical cubic weak coupling
       2 |  97 | task1.1.1.2 | ready | Projective SU(2) signs and signed Ising embedded cluster comparison
       3 |  97 | task1.1.2 | ready | Replace extreme row range by physically weighted likelihood-tail control
       4 |  97 | task4 | ready | Construct physical innovation Gram spaces
       5 |  96 | task2.1 | ready | Formalize exact finite Markov conditional projection and disjoint-block orthogonality
       6 |  96 | task5 | ready | Renormalized centered local physical observable
       7 |  95 | task2.2 | ready | Formalize finite Wilson row range, reversible minorization and coarse inverse-moment reduction
       8 |  95 | task6 | ready | Uniform Wilson rotation matching
       9 |  94 | task1.1.1.1.2 | ready | Formalize cocycle closed-surface cover and connected witness enumeration
      10 |  94 | task1.1.1.3 | ready | Formalize good-subgraph cocycle and finite partition/semigroup lemmas
      11 |  94 | task1.1.3 | ready | Formalize finite antiperiodic shift and Haar free-energy comparison
      12 |  94 | task7 | ready | Raw H13T cut-score variance divided by block count
      13 |  92 | task1.3 | ready | Audit scalar log-oscillation and block scaling against prior Lean proofs
      14 |  91 | task10 | ready | Spectral polarization and timelike pushforward
      15 |  90 | task11 | ready | Endpoint-versus-bridge variance subtraction
      16 |  81 | task20 | ready | H13T-A exact packet, proof status and archive reconciliation

## All recursive objectives (including waiting and blocked)

    PRIORITY | ID | STATUS | PARENT | CHILDREN | OBJECTIVE
    100 | task1 | waiting_children | - | task1.1,task1.2,task1.3 | Physical running-coupling localized row estimate
    100 | task1.1 | waiting_children | task1 | task1.1.1,task1.1.2,task1.1.3 | Local log-oscillation of the integrated Wilson row likelihood
     99 | task1.1.1.1 | waiting_children | task1.1.1 | task1.1.1.1.1,task1.1.1.1.2 | Actual spin-bond winding probability / free-energy gap in weak-coupling cubic scaling
     99 | task2 | verified | - | task2.1,task2.2 | H13T-A exact Lean replay and scope repair
     98 | task1.1.1 | waiting_children | task1.1 | task1.1.1.1,task1.1.1.2,task1.1.1.3 | Joint-volume free energy of the central-boundary temporal spin twist
     98 | task3 | running | - | - | Physical fine filtration including residual gauge information
     97 | task1.1.1.1.1 | ready | task1.1.1.1 | - | Quantitative even-odd current parity imbalance at physical cubic weak coupling
     97 | task1.1.1.2 | ready | task1.1.1 | - | Projective SU(2) signs and signed Ising embedded cluster comparison
     97 | task1.1.2 | ready | task1.1 | - | Replace extreme row range by physically weighted likelihood-tail control
     97 | task4 | ready | - | - | Construct physical innovation Gram spaces
     96 | task1.2 | ready | task1 | - | Optimize temporal block scale using genuinely local estimates
     96 | task2.1 | ready | task2 | - | Formalize exact finite Markov conditional projection and disjoint-block orthogonality
     96 | task5 | ready | - | - | Renormalized centered local physical observable
     95 | task2.2 | ready | task2 | - | Formalize finite Wilson row range, reversible minorization and coarse inverse-moment reduction
     95 | task6 | ready | - | - | Uniform Wilson rotation matching
     94 | task1.1.1.1.2 | ready | task1.1.1.1 | - | Formalize cocycle closed-surface cover and connected witness enumeration
     94 | task1.1.1.3 | ready | task1.1.1 | - | Formalize good-subgraph cocycle and finite partition/semigroup lemmas
     94 | task1.1.3 | ready | task1.1 | - | Formalize finite antiperiodic shift and Haar free-energy comparison
     94 | task7 | ready | - | - | Raw H13T cut-score variance divided by block count
     93 | task8 | ready | - | - | Quantitative two-sector diagonal and cross norms
     92 | task1.3 | ready | task1 | - | Audit scalar log-oscillation and block scaling against prior Lean proofs
     92 | task9 | ready | - | - | Independent nonvanishing finite-physical-time overlap
     91 | task10 | ready | - | - | Spectral polarization and timelike pushforward
     90 | task11 | ready | - | - | Endpoint-versus-bridge variance subtraction
     89 | task12 | ready | - | - | Strict determinant margin for innovation contraction
     88 | task13 | ready | - | - | Energy window from noncircular probe bound
     87 | task14 | ready | - | - | Fourier–Laplace continuity and holomorphy
     86 | task15 | ready | - | - | Schwarz reflection and identity theorem
     85 | task16 | ready | - | - | Two-direction localization and Schwartz approximation
     84 | task17 | ready | - | - | Reflection positivity and continuum reconstruction assumptions
     83 | task18 | ready | - | - | Conditional inverse moments beyond coarse p<=1
     82 | task19 | ready | - | - | Actual charged-sector common-history overlap
     81 | task20 | ready | - | - | H13T-A exact packet, proof status and archive reconciliation

The machine-readable master is derived from graph.json; NEXT_TASK_ID applies to the default sequential policy at generation time. Recompute against current graph, time, claim status and exact Git head before dispatch. The eligible order is not proof acceptance.
