# Responsible Security Research

A publication-safe portfolio by Luke Schneider demonstrating passive-first security research, evidence handling, bounded validation, false-positive rejection, and remediation-oriented reporting.

> **Sanitized by design:** every organization, host, credential, identifier, timestamp, and response is synthetic. Nothing here identifies an affected party or an unresolved finding.

These case studies preserve the defensible methodology behind real research while deliberately excluding operational target details. The companion defensive CLI [Surfaceproof](https://github.com/pzzzy/surfaceproof) implements exact-host policy, bounded collection, redacted evidence, and run comparison for public web artifacts.

## Case studies

| Case | Theme | Primary lesson |
|---|---|---|
| [CMS credential exposure](case-studies/01-browser-cms-credential-exposure.md) | Browser-delivered configuration | Public delivery defeats secret intent |
| [Referenced JavaScript and maps](case-studies/02-referenced-js-and-source-maps.md) | Direct artifact review | Follow only page-referenced assets |
| [Passive attack surface](case-studies/03-passive-attack-surface.md) | Exposure inventory | Baseline catch-alls before classifying endpoints |
| [Publication-state integrity](case-studies/04-publication-state-integrity.md) | Draft/published boundaries | Compare access modes using metadata-only samples |
| [Renderer and print pipeline](case-studies/05-renderer-print-pipeline.md) | Untrusted text rendering | Test the actual output artifact and cap inputs |
| [Bounded negative result](case-studies/06-bounded-negative-result.md) | Responsible non-finding | Document limits and stop when evidence is absent |

## Repository map

- `case-studies/` — generalized narratives with methods, limits, and remediation
- `docs/` — [ethics and scope](docs/ETHICS_AND_SCOPE.md), [evidence taxonomy](docs/EVIDENCE_TAXONOMY.md), and a [publication checklist](docs/PUBLICATION_CHECKLIST.md)
- `templates/` — reusable assessment and case-study templates
- `fixtures/` — explicitly synthetic artifacts for validator tests
- `scripts/validate_repo.py` — offline publication-safety and link validator
- `tests/` — standard-library unit tests

## Local validation

```sh
python3 scripts/validate_repo.py
python3 -m unittest discover -s tests -v
```

The validator is intentionally conservative. It checks required files, case-study metadata, local Markdown links, fixture safety labels, forbidden private-data markers, and credential-like strings outside the one synthetic fixture allowlist.

## What this demonstrates

- disciplined distinction between public identifiers, credential candidates, fixtures, observations, and confirmed impact
- direct-reference closure rather than uncontrolled crawling
- hashes, timestamps, scope records, stop conditions, and explicit evidence classes
- restraint when additional proof would require authentication, mutation, credential use, or unclear authorization
- reporting that treats bounded negative results as useful analytical outcomes

## Safety posture

Research represented here was generalized to preserve useful methodology without publishing operational details. No raw credentials, sensitive URLs, private correspondence, report IDs, or unresolved target details belong in this repository. See [SECURITY.md](SECURITY.md) before reporting a repository issue.

## Author

Luke Schneider — [github.com/pzzzy](https://github.com/pzzzy)

## License

Code and prose are available under the [MIT License](LICENSE). Ethical and legal obligations still apply independently of copyright permission.
