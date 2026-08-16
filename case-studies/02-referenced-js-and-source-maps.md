---
title: Directly referenced JavaScript and source-map review
evidence_class: E1-E2
status: sanitized-synthetic
authorization: synthetic reconstruction only
data_handling: no real target data retained
stop_condition: did not enumerate unreferenced paths or reconstruct proprietary source
---
# Directly Referenced JavaScript and Source-Map Review

## Scenario

An application on `https://portal.example.org` referenced hashed JavaScript and a source-map URL. The map disclosed internal module names and comments indicating a deprecated client integration, but the synthetic review found no usable secret.

## Bounded method

The review followed assets present in public HTML and `sourceMappingURL` declarations, verified content type to avoid mistaking an SPA catch-all for JavaScript, and performed offline string/context inspection. It did not guess chunk names, enumerate storage, or fetch unrelated hosts.

## Evidence and impact

**Observed:** build metadata increased architectural visibility (E2). **Not observed:** credentials, privileged endpoints, or source-level access control flaws. Source maps are not inherently vulnerabilities; severity depends on what they reveal.

## Remediation

Publish maps only when operationally justified, strip sensitive comments and paths, upload private maps to error monitoring, ensure build output never embeds secrets, and return distinct 404 responses rather than the application shell for missing static assets.
