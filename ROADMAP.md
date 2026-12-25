# Roadmap — Intellidynamics

## Milestone 1 (Current)
- [x] Initial taxonomy across 11 core domains.
- [x] Seed literature atlas & machine-readable bibliography (`references/bibliography.json`) with honest `UNVERIFIED_ID` flags where DOIs/arXiv IDs were not live-fetched.
- [x] Machine-readable knowledge graph using all 13 canonical edge types.
- [x] Reproducible baseline library (`established-models/models.py`): discrete LTI stability/spectral radius, discrete Lyapunov residual check, TD-error update, Landauer bound, and discrete replicator dynamics.
- [x] Automated pytest suite and GitHub Actions CI.

## Milestone 2 (Next)
- [ ] Live-verify DOIs/arXiv IDs for every `UNVERIFIED_ID` entry in `references/bibliography.json`.
- [ ] Add published experimental reproductions (e.g., meta-RL adaptation curves, linear stability phase diagrams, classic in-context optimization toy demonstrations).
- [ ] Expand literature atlas with mechanistic interpretability, continual learning, collective intelligence, and replication-status audits.
- [ ] Cross-check every `AID-*` claim in `advanced-intellidynamics` against `ID-*` baselines to prevent terminological duplication.
