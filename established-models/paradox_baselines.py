"""Established paradox-logic baselines for Intellidynamics (`ID-MOD-004`).

Implements three standard, textbook reference models so that
`advanced-intellidynamics` builds on established logic rather than reinventing it:
1. Belnap–Dunn four-valued logic (`FDE`, Belnap 1977 / Dunn 1976).
2. Kripke Strong-Kleene (`K3`) least fixed-point evaluator (Kripke 1975).
3. Exhaustive finite check of static conjunction monotonicity over `n_worlds`.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from itertools import product


class FDEVal(Enum):
    """Truth values represented as subsets of {'T', 'F'}."""

    NEITHER = frozenset()
    FALSE = frozenset({"F"})
    TRUE = frozenset({"T"})
    BOTH = frozenset({"T", "F"})


def fde_not(a: FDEVal) -> FDEVal:
    """De Morgan negation: swaps 'T' and 'F' membership."""
    s = a.value
    out = set()
    if "F" in s:
        out.add("T")
    if "T" in s:
        out.add("F")
    return FDEVal(frozenset(out))


def fde_and(a: FDEVal, b: FDEVal) -> FDEVal:
    """FDE conjunction: T in a∧b iff T in a and T in b; F in a∧b iff F in a or F in b."""
    out = set()
    if "T" in a.value and "T" in b.value:
        out.add("T")
    if "F" in a.value or "F" in b.value:
        out.add("F")
    return FDEVal(frozenset(out))


def fde_or(a: FDEVal, b: FDEVal) -> FDEVal:
    """FDE disjunction: T in a∨b iff T in a or T in b; F in a∨b iff F in a and F in b."""
    out = set()
    if "T" in a.value or "T" in b.value:
        out.add("T")
    if "F" in a.value and "F" in b.value:
        out.add("F")
    return FDEVal(frozenset(out))


def fde_entails(premise: FDEVal, conclusion: FDEVal) -> bool:
    """Truth-preserving FDE entailment: 'T' ∈ premise ⇒ 'T' ∈ conclusion.

    Non-explosive: `fde_entails(BOTH, FALSE)` is False.
    """
    return ("T" not in premise.value) or ("T" in conclusion.value)


# ── Kripke Strong Kleene (K3) finite sentence graphs ──────────────────────────


@dataclass(frozen=True)
class SentenceNode:
    kind: str  # "const", "ref", "not", "and", "or"
    args: tuple[str, ...] = ()
    const_val: FDEVal = FDEVal.NEITHER


def _k3_eval_node(node: SentenceNode, env: dict[str, FDEVal]) -> FDEVal:
    if node.kind == "const":
        return node.const_val
    if node.kind == "ref":
        return env[node.args[0]]
    if node.kind == "not":
        return fde_not(env[node.args[0]])
    if node.kind == "and":
        return fde_and(env[node.args[0]], env[node.args[1]])
    if node.kind == "or":
        return fde_or(env[node.args[0]], env[node.args[1]])
    raise ValueError(f"Unknown node kind: {node.kind!r}")


def k3_jump(graph: dict[str, SentenceNode], env: dict[str, FDEVal]) -> dict[str, FDEVal]:
    """One application of the monotone Strong-Kleene jump operator."""
    return {name: _k3_eval_node(node, env) for name, node in graph.items()}


def k3_least_fixed_point(graph: dict[str, SentenceNode], max_iter: int = 100) -> dict[str, FDEVal]:
    """Compute the least fixed point starting from the all-NEITHER valuation."""
    env = {name: FDEVal.NEITHER for name in graph}
    for _ in range(max_iter):
        nxt = k3_jump(graph, env)
        if nxt == env:
            return env
        env = nxt
    raise RuntimeError("K3 fixed-point iteration did not converge within max_iter")


def liar_graph() -> dict[str, SentenceNode]:
    """L = ¬L."""
    return {"L": SentenceNode("not", ("L",))}


def truth_teller_graph() -> dict[str, SentenceNode]:
    """T = T (has three distinct fixed points: NEITHER, TRUE, FALSE)."""
    return {"T": SentenceNode("ref", ("T",))}


def grounded_chain_graph() -> dict[str, SentenceNode]:
    """A = TRUE, B = ¬A, C = ¬B."""
    return {
        "A": SentenceNode("const", const_val=FDEVal.TRUE),
        "B": SentenceNode("not", ("A",)),
        "C": SentenceNode("not", ("B",)),
    }


def check_static_monotonicity_exhaustive(n_worlds: int = 3) -> tuple[int, int]:
    """Exhaustively enumerate all (P, Q) predicate pairs over `n_worlds` worlds.

    Returns (total_pairs_checked, violation_count) where a violation is
    `not BaseSat(P, Q) and JointSat(P, Q)`.
    """
    all_preds = list(product((False, True), repeat=n_worlds))
    total = 0
    violations = 0
    for p in all_preds:
        for q in all_preds:
            total += 1
            base_sat = any(p) and any(q)
            joint_sat = any(a and b for a, b in zip(p, q))
            if (not base_sat) and joint_sat:
                violations += 1
    return total, violations


def main() -> None:
    print(f"FDE non-explosion check: entails(BOTH, FALSE)={fde_entails(FDEVal.BOTH, FDEVal.FALSE)}")
    print(f"K3 liar LFP: { {k: v.name for k, v in k3_least_fixed_point(liar_graph()).items()} }")
    print(f"K3 truth-teller LFP: { {k: v.name for k, v in k3_least_fixed_point(truth_teller_graph()).items()} }")
    print(f"K3 grounded LFP: { {k: v.name for k, v in k3_least_fixed_point(grounded_chain_graph()).items()} }")
    total, violations = check_static_monotonicity_exhaustive(3)
    print(f"Static monotonicity exhaustive (n_worlds=3): {total} pairs checked, {violations} violations")


if __name__ == "__main__":
    main()
