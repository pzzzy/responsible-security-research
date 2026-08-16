---
title: Browser-delivered CMS credential exposure
evidence_class: E1-E3
status: sanitized-synthetic
authorization: synthetic reconstruction only
data_handling: no real target data retained
stop_condition: stopped after local proof that the value reached an untrusted client
---
# Browser-delivered CMS credential exposure

## Scenario

A fictional editorial site at `https://newsroom.example.com` delivered a CMS configuration object inside a browser bundle. One property was intended for server-side use but was serialized into code available to every visitor. The example credential in the fixture is deliberately invalid.

## Bounded method

1. Saved the public HTML and enumerated only its directly referenced scripts.
2. Reviewed downloaded text locally for secret-bearing configuration keys.
3. Distinguished ordinary public CMS identifiers from an opaque credential-like value.
4. Demonstrated exposure using only the local [synthetic bundle](../fixtures/synthetic_bundle.js); no provider request was made.

## Evidence and impact

**Observed:** a server-intended value crossed the browser trust boundary (E2). **Inferred:** if real and privileged, such a value could grant capabilities beyond anonymous content delivery. Privilege, validity, and backend data were intentionally not tested.

## Remediation

Keep privileged credentials server-side, expose a narrow authenticated endpoint, rotate any delivered credential, review build-time environment injection, and add secret scanning to generated assets. Public project IDs and read-only delivery configuration should not be mislabeled as secrets.
