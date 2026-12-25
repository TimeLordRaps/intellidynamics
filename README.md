# Intellidynamics

**Systematic, provenance-backed synthesis of what humanity has already established, proposed, or investigated concerning the dynamics of intelligence.**

> **Program triad:**
> - **[`hyperintelligence`](https://github.com/TimeLordRaps/hyperintelligence)** — Grounding foundation: ontology, vocabulary, and mathematical/logical/physical/ethical constraints.
> - **[`intellidynamics`](https://github.com/TimeLordRaps/intellidynamics)** *(this repository)* — Literature atlas, structured knowledge graph, and reproducible baselines of established science.
> - **[`advanced-intellidynamics`](https://github.com/TimeLordRaps/advanced-intellidynamics)** — Original research frontier inheriting `HI-*` definitions and `ID-*` baselines.

## Scope & Intellectual Honesty

`intellidynamics` does **not** claim original discoveries. Its job is to organize existing science with explicit provenance so that `advanced-intellidynamics` can identify genuine open gaps rather than rediscovering established control theory, reinforcement learning, cybernetics, or dynamical systems under new terminology.

Every substantive claim distinguishes:
- **Established mathematical/physical results** vs. **empirical findings** vs. **published hypotheses** vs. **speculative frameworks**.
- **Analogy** (`is_analogous_to`) vs. **equivalence** (`is_equivalent_to`).
- **Source discovery** vs. **program synthesis**.

Identifier policy: DOI/arXiv identifiers are included **only** when verified; unverified identifiers are explicitly recorded as `UNVERIFIED_ID` rather than guessed.

## Repository Structure

```text
intellidynamics/
  README.md
  RESEARCH_CHARTER.md
  EPISTEMIC_POLICY.md
  TERMINOLOGY.md
  ROADMAP.md
  CITATION.cff
  LICENSE_STATUS.md
  CONTRIBUTING.md
  taxonomy/intelligence_dynamics_taxonomy.md
  literature/atlas.md
  references/bibliography.json
  knowledge-graph/graph.json
  open-problems/catalog.md
  established-models/
    models.py
    paradox_baselines.py
  provenance/records.json
  tests/test_intellidynamics.py
```

## Quickstart & Verification

```bash
python -m pip install pytest numpy
pytest -v
python established-models/models.py
python established-models/paradox_baselines.py
```

## Epistemic & Licensing Notice

See [`EPISTEMIC_POLICY.md`](EPISTEMIC_POLICY.md) and [`LICENSE_STATUS.md`](LICENSE_STATUS.md). No private artifacts are included.
