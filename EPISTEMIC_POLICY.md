# Epistemic & Provenance Policy — Intellidynamics

This repository follows the shared provenance protocol defined in [`hyperintelligence/EPISTEMIC_POLICY.md`](https://github.com/TimeLordRaps/hyperintelligence/blob/main/EPISTEMIC_POLICY.md) and validated against [`provenance_record.schema.json`](https://github.com/TimeLordRaps/hyperintelligence/blob/main/schemas/provenance_record.schema.json).

## Identifier Integrity Rule

- Never fabricate a DOI, arXiv ID, page range, or publication date.
- When an identifier has not been independently verified against its primary publisher or archive in the current audit cycle, record `"identifier_status": "UNVERIFIED_ID"` and `"stable_url": null`.

## Allowed Knowledge Graph Edge Types

```text
defines
depends_on
supports
contradicts
generalizes
specializes
implements
measures
predicts
replicates
fails_to_replicate
is_analogous_to
is_equivalent_to
```

Never use `is_equivalent_to` for an analogy, or `supports` as a synonym for proof.
