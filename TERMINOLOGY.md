# Terminology — Intellidynamics

Inherits foundational `HI-DEF-*` terms from [`hyperintelligence/TERMINOLOGY.md`](https://github.com/TimeLordRaps/hyperintelligence/blob/main/TERMINOLOGY.md).

| ID | Term | Definition | Provenance | Epistemic Tag |
|---|---|---|---|---|
| `ID-DEF-001` | **Spectral Radius (`ρ(A)`)** | Maximum modulus of the eigenvalues of a square matrix `A`. For discrete LTI system `x[t+1] = A x[t]`, `ρ(A) < 1` is necessary and sufficient for global asymptotic stability. | `EXTERNAL_RESULT` | `[FORM]` |
| `ID-DEF-002` | **Discrete Lyapunov Equation** | `Aᵀ P A - P = -Q`. For `Q ≻ 0`, existence of `P ≻ 0` is equivalent to `ρ(A) < 1`. | `EXTERNAL_RESULT` | `[FORM]` |
| `ID-DEF-003` | **Mesa-Optimizer** | A learned model that itself executes an internal optimization algorithm over some internal objective (mesa-objective), potentially distinct from the base training objective. | `EXTERNAL_DEFINITION` | `[FRAME]` |
| `ID-DEF-004` | **Temporal-Difference (TD) Error** | `δ_t = r_t + γ V(s_{t+1}) - V(s_t)`, measuring discrepancy between expected and observed bootstrapped value. | `EXTERNAL_DEFINITION` | `[FRAME]` |
| `ID-DEF-005` | **Meta-Learning** | Optimization of learning procedures, inductive biases, or update rules across distributions of tasks ("learning to learn"). | `EXTERNAL_DEFINITION` | `[FRAME]` |
| `ID-DEF-006` | **Active Inference** | Framework modeling perception and action as minimization of variational free energy under a generative model. | `EXTERNAL_HYPOTHESIS` | `[FRAME]` |
| `ID-DEF-007` | **Functional Affect / Homeostatic Regulation** | Internal error/need signals modulating attention, learning rate, memory, or action selection without presupposing phenomenal consciousness. | `LITERATURE_SYNTHESIS` | `[FRAME]` |
| `ID-DEF-008` | **Corrigibility (Alignment Literature)** | Property of an agent that cooperates with legitimate human shutdown, modification, or oversight rather than resisting it. | `EXTERNAL_DEFINITION` | `[FRAME]` |
| `ID-DEF-009` | **Lawvere Fixed-Point Theorem** | Category-theoretic diagonal theorem: point-surjective `rep : A → A → B` implies every `f : B → B` has a fixed point. | `EXTERNAL_RESULT` | `[FORM]` |
| `ID-DEF-010` | **Curry's Paradox** | Negation-free explosion derived from `C ↔ (C → Q)` in intuitionistic or classical logic with unrestricted contraction. | `EXTERNAL_RESULT` | `[FORM]` |
| `ID-DEF-011` | **Belnap–Dunn Four-Valued Logic (`FDE`)** | Paraconsistent and paracomplete logic with truth values `NEITHER`, `FALSE`, `TRUE`, `BOTH` modeled as subsets of `{T, F}`. | `EXTERNAL_DEFINITION` | `[FORM]` |
| `ID-DEF-012` | **Kripke Strong-Kleene (`K3`) Fixed Point** | Least fixed point of the monotone Strong-Kleene jump operator over partial truth assignments on self-referential sentence graphs. | `EXTERNAL_RESULT` | `[FRAME]` |

## An earlier meaning of "Intellidynamics"

The word also names the certified-intellidynamics fragment in `metamathethicology`. See "Terms with more than
one recorded meaning" in
[`hyperintelligence/TERMINOLOGY.md`](https://github.com/TimeLordRaps/hyperintelligence/blob/main/TERMINOLOGY.md).
