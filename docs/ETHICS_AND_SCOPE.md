# Ethics and Scope

## Principles

- **Authorization first:** test only owned systems, explicit programs, or synthetic fixtures.
- **Passive first:** prefer public HTML, directly referenced assets, published metadata, and configuration review.
- **Minimum necessary evidence:** establish the security property without collecting content or changing state.
- **No chaining:** do not use one observation to pivot into another account, service, or environment.
- **No persistence or disruption:** do not create accounts, alter records, evade controls, or stress systems.
- **Stop conditions:** stop on personal data, credible secrets, ambiguous authorization, instability, or proof sufficient for reporting.
- **Coordinated disclosure:** report privately, preserve timestamps and hashes, and publish only after authorization and remediation.

## Portfolio sanitization boundary

This portfolio preserves classes of weakness and defensive lessons, not target identity. Domains use IANA-reserved examples. Names, paths, dates, headers, credentials, hashes, response bodies, and counts are invented or coarsened. Private correspondence and tracking identifiers are excluded. An unresolved issue must not be represented with enough specificity to rediscover the target.

## Permitted demonstrations here

All fixtures are local, inert text. They may be parsed, linted, and rendered in a test harness without networking. The repository's tools perform no network requests and no credential validation.

## Out of scope

Credential use, brute force, authorization bypass attempts, data extraction, state mutation, availability testing, social engineering, and scanning unrelated hosts are outside this portfolio's methodology.
