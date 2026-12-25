"""Established mathematical baseline models for Intellidynamics.

Provides reproducible reference implementations of *standard, existing* results
so that `advanced-intellidynamics` can benchmark against established theory
rather than renaming elementary dynamical systems or control theory.
"""

from __future__ import annotations

import math
import numpy as np

BOLTZMANN_K_J_PER_K: float = 1.380649e-23


def spectral_radius(matrix: np.ndarray) -> float:
    """Compute the spectral radius rho(A) = max |lambda_i(A)|."""
    eigvals = np.linalg.eigvals(np.asarray(matrix, dtype=float))
    return float(np.max(np.abs(eigvals)))


def is_discrete_lti_stable(matrix: np.ndarray) -> bool:
    """Necessary and sufficient stability condition for x[t+1] = A x[t]: rho(A) < 1."""
    return spectral_radius(matrix) < 1.0


def solve_discrete_lyapunov_series(
    a: np.ndarray, q: np.ndarray, max_terms: int = 500, tol: float = 1e-12
) -> tuple[np.ndarray, float]:
    """Approximate P = sum_{k=0}^{inf} (A^T)^k Q A^k for discrete Lyapunov equation A^T P A - P = -Q.

    Returns (P, residual_frobenius_norm). Raises ValueError if rho(A) >= 1.
    """
    a = np.asarray(a, dtype=float)
    q = np.asarray(q, dtype=float)
    if spectral_radius(a) >= 1.0:
        raise ValueError("Discrete Lyapunov series diverges when spectral radius >= 1")

    p = np.zeros_like(q, dtype=float)
    ak = np.eye(a.shape[0], dtype=float)
    for _ in range(max_terms):
        term = ak.T @ q @ ak
        p += term
        if float(np.linalg.norm(term, ord="fro")) < tol:
            break
        ak = ak @ a
    residual = float(np.linalg.norm(a.T @ p @ a - p + q, ord="fro"))
    return p, residual


def td_error_update(
    value_s: float,
    reward: float,
    value_s_next: float,
    gamma: float = 0.99,
    alpha: float = 0.1,
) -> tuple[float, float]:
    """Standard Sutton & Barto temporal-difference (TD(0)) error and value update."""
    delta = reward + gamma * value_s_next - value_s
    return delta, value_s + alpha * delta


def landauer_erasure_joules(bits: float, temperature_k: float) -> float:
    """Landauer (1961) minimum heat dissipation (Joules) for erasing `bits` at `temperature_k` K."""
    if bits < 0 or temperature_k <= 0:
        raise ValueError("Require bits >= 0 and temperature_k > 0")
    return bits * BOLTZMANN_K_J_PER_K * temperature_k * math.log(2.0)


def main() -> None:
    a = np.array([[0.7, 0.2], [0.1, 0.6]])
    p, res = solve_discrete_lyapunov_series(a, np.eye(2))
    delta, new_v = td_error_update(value_s=0.5, reward=1.0, value_s_next=0.8)
    print(f"LTI rho(A)={spectral_radius(a):.4f}, stable={is_discrete_lti_stable(a)}, Lyapunov residual={res:.2e}")
    print(f"TD(0) delta={delta:.4f}, V_new={new_v:.4f}")
    print(f"Landauer 1 bit @ 300 K = {landauer_erasure_joules(1.0, 300.0):.6e} J")


if __name__ == "__main__":
    main()
