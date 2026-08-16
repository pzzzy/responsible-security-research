# Evidence Taxonomy

Use the least invasive class that supports the claim.

| Class | Name | Examples | Publication treatment |
|---|---|---|---|
| E0 | Context | documented architecture, stated scope | cite public source or mark synthetic |
| E1 | Passive observation | public HTML, headers, DNS, referenced asset names | redact unique paths and identifiers |
| E2 | Static artifact analysis | local review of directly referenced JS or source map | publish only synthetic excerpts |
| E3 | Bounded differential | catch-all comparison, anonymous versus authorized test fixture | report aggregate result, not data |
| E4 | Non-destructive control proof | locally simulated rejected mutation or revision mismatch | disclose privately; omit operational detail publicly |
| E5 | Sensitive evidence | secrets, personal data, private correspondence | never commit; store only when necessary in controlled evidence systems |

## Evidence record fields

Each case study records `evidence_class`, `authorization`, `data_handling`, `stop_condition`, and `status`. Hashes can establish integrity in private working notes, but real hashes are target-correlating identifiers and should not enter a public portfolio.

## Confidence language

- **Observed:** directly supported by retained evidence.
- **Inferred:** plausible consequence, explicitly labeled and bounded.
- **Not observed:** tested within stated limits without supporting evidence.
- **Unknown:** outside authorization, unavailable, or intentionally not tested.
