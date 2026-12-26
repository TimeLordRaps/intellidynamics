# Established results used by the minimal RVO work

Index written by Claude (AI) from the provenance records in
[`advanced-intellidynamics`](https://github.com/TimeLordRaps/advanced-intellidynamics) (`provenance/rvo-records*.json`).
Each record below contains an established result (`EXTERNAL_RESULT`). Where it also carries other labels,
only the standard tool inside it is established; the application to the toy model is not. No person has
checked the proofs. Sources are in `references/rvo_verified_bibliography*.json`.

| Record | Labels | Title |
|---|---|---|
| RVO-RES-001 | ORIGINAL_CONSTRUCTION, EXTERNAL_RESULT | Characteristic polynomial and Schur-Cohn (Jury) stability conditions of the linear core |
| RVO-RES-004 | ORIGINAL_CONSTRUCTION, EXTERNAL_RESULT | Stability window of the mismatch-valence loop: max(-eta(1-lam), -(2-eta)(1+lam)) < a*beta < 1-(1-eta)lam |
| RVO-RES-005 | ORIGINAL_CONSTRUCTION, EXTERNAL_RESULT, EMPIRICAL_FINDING | Will drift law: Var(w_t)/t -> beta^2 sigma^2 (a + b eta)^2 / (eta(1-lam) + a beta)^2 when unanchored; Lyapunov-equation variance when anchored |
| RVO-RES-006 | ORIGINAL_CONSTRUCTION, EXTERNAL_RESULT, EMPIRICAL_FINDING | Corrigible tracking: a stable anchored model settles on any constant external reference; recovery time follows the spectral radius |
| RVO-RES-008 | ORIGINAL_CONSTRUCTION, EXTERNAL_RESULT, EMPIRICAL_FINDING | Self-tuning gain: fixed point eta* = 1 - sqrt(1 - sigma^2/theta); saturation when the tolerance is below the noise floor |
| RVO-RES-009 | ORIGINAL_CONSTRUCTION, EXTERNAL_RESULT, EMPIRICAL_FINDING | Frozen-gain stability does not imply stability under switching in this model; the endogenous tone rule did not find a destabilizing sequence |
| RVO-RES-011 | EXTERNAL_RESULT, FORMALLY_VERIFIED_RESULT | Invariants under gated self-modification with a three-valued checker; recovery by natural-number and lexicographic rank; common rank needed |
| RVO-RES-016 | EXTERNAL_RESULT, ORIGINAL_CONSTRUCTION, EMPIRICAL_FINDING | Rate guard (T2): any gain rule that moves the gain by less than eps* = 1/(L(pbar-1)) per step leaves a frozen-stable box exponentially stable |
| RVO-RES-020 | ORIGINAL_CONSTRUCTION, EXTERNAL_RESULT, EMPIRICAL_FINDING | Theorem T3: an anchoring matrix restores the will exactly along its row space; along its kernel the will keeps a history-dependent offset and, under events, performs a random walk with covariance rate D_w = J Sigma J^T |
| RVO-RES-021 | EXTERNAL_RESULT, ORIGINAL_CONSTRUCTION, EMPIRICAL_FINDING | Theorem T4: weak anchoring eps R1 acts through the effective matrix (I + T)^-1 R1; accommodation dilutes anchoring; a symmetric positive definite anchoring matrix can destabilize when the symmetric part of (I + T)^-1 is indefinite |
