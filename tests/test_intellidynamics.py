import importlib.util
import json
import math
from pathlib import Path

import numpy as np
import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent

spec = importlib.util.spec_from_file_location(
    "models", REPO_ROOT / "established-models" / "models.py"
)
models = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(models)


def test_knowledge_graph_uses_valid_relations_and_nodes():
    kg = json.loads((REPO_ROOT / "knowledge-graph" / "graph.json").read_text(encoding="utf-8"))
    allowed = set(kg["allowed_relations"])
    assert len(allowed) == 13
    node_ids = {n["id"] for n in kg["nodes"]}
    for edge in kg["edges"]:
        assert edge["source"] in node_ids
        assert edge["target"] in node_ids
        assert edge["relation"] in allowed


def test_bibliography_matches_atlas_ids():
    bib = json.loads((REPO_ROOT / "references" / "bibliography.json").read_text(encoding="utf-8"))
    atlas = (REPO_ROOT / "literature" / "atlas.md").read_text(encoding="utf-8")
    for entry in bib["entries"]:
        assert entry["id"] in atlas


def test_lti_stability_and_lyapunov():
    a_stable = np.array([[0.7, 0.2], [0.1, 0.6]])
    assert models.is_discrete_lti_stable(a_stable) is True
    p, res = models.solve_discrete_lyapunov_series(a_stable, np.eye(2))
    assert res < 1e-10
    eigvals = np.linalg.eigvalsh(p)
    assert np.all(eigvals > 0)

    a_unstable = np.array([[1.1, 0.0], [0.0, 0.5]])
    assert models.is_discrete_lti_stable(a_unstable) is False
    with pytest.raises(ValueError):
        models.solve_discrete_lyapunov_series(a_unstable, np.eye(2))


spec_p = importlib.util.spec_from_file_location(
    "paradox_baselines", REPO_ROOT / "established-models" / "paradox_baselines.py"
)
pb = importlib.util.module_from_spec(spec_p)
assert spec_p.loader is not None
import sys
sys.modules[spec_p.name] = pb
spec_p.loader.exec_module(pb)


def test_td_error_update():
    delta, v_new = models.td_error_update(value_s=0.5, reward=1.0, value_s_next=0.8, gamma=0.9, alpha=0.2)
    expected_delta = 1.0 + 0.9 * 0.8 - 0.5
    assert math.isclose(delta, expected_delta, rel_tol=1e-12)
    assert math.isclose(v_new, 0.5 + 0.2 * expected_delta, rel_tol=1e-12)


def test_fde_non_explosion_and_de_morgan():
    assert pb.fde_entails(pb.FDEVal.BOTH, pb.FDEVal.FALSE) is False
    assert pb.fde_entails(pb.FDEVal.BOTH, pb.FDEVal.TRUE) is True
    assert pb.fde_entails(pb.FDEVal.NEITHER, pb.FDEVal.TRUE) is True
    assert pb.fde_not(pb.FDEVal.BOTH) is pb.FDEVal.BOTH
    assert pb.fde_not(pb.FDEVal.NEITHER) is pb.FDEVal.NEITHER
    assert pb.fde_and(pb.FDEVal.TRUE, pb.FDEVal.BOTH) is pb.FDEVal.BOTH
    assert pb.fde_or(pb.FDEVal.FALSE, pb.FDEVal.BOTH) is pb.FDEVal.BOTH


def test_kripke_k3_fixed_points():
    assert pb.k3_least_fixed_point(pb.liar_graph()) == {"L": pb.FDEVal.NEITHER}
    tt = pb.truth_teller_graph()
    assert pb.k3_least_fixed_point(tt) == {"T": pb.FDEVal.NEITHER}
    # Truth-teller also fixes TRUE and FALSE
    assert pb.k3_jump(tt, {"T": pb.FDEVal.TRUE}) == {"T": pb.FDEVal.TRUE}
    assert pb.k3_jump(tt, {"T": pb.FDEVal.FALSE}) == {"T": pb.FDEVal.FALSE}
    assert pb.k3_least_fixed_point(pb.grounded_chain_graph()) == {
        "A": pb.FDEVal.TRUE,
        "B": pb.FDEVal.FALSE,
        "C": pb.FDEVal.TRUE,
    }


def test_static_monotonicity_exhaustive():
    total, violations = pb.check_static_monotonicity_exhaustive(n_worlds=3)
    assert total == 64
    assert violations == 0
