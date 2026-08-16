# Contributing

Contributions must be safe to publish and useful without target-specific details.

1. Work only from authorized or wholly synthetic material.
2. Use reserved example domains (`example.com`, `example.org`, `example.net`, `.invalid`).
3. Replace credentials with obvious fakes; never preserve a real prefix/suffix or fingerprint.
4. Remove company names, private URLs, report/ticket IDs, correspondence, personal data, and unresolved details.
5. State method, boundary, evidence class, limitations, and remediation.
6. Run `python3 scripts/validate_repo.py` and `python3 -m unittest discover -s tests -v`.
7. Review the diff as if it were immediately public.

Do not submit exploit automation, credential-validation tooling for third-party systems, bulk collection logic, or instructions that exceed the bounded methods in [the ethics statement](docs/ETHICS_AND_SCOPE.md).
