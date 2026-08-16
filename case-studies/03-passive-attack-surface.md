---
title: Passive attack-surface assessment
evidence_class: E0-E3
status: sanitized-synthetic
authorization: synthetic reconstruction only
data_handling: no real target data retained
stop_condition: stopped at inventory and response classification; no authentication attempts
---
# Passive Attack-Surface Assessment

## Scenario

A synthetic company used `example.net` for production and several clearly labeled non-production hosts. Public certificate and DNS metadata suggested legacy names, while HTTP responses showed that many apparent endpoints were the same SPA shell.

## Bounded method

The assessment inventoried public names, grouped them by function, and compared each response with a guaranteed-nonexistent path using status, media type, and body digest. Only responses distinct from the catch-all baseline were classified as endpoints. No port sweep, login attempt, rate test, or directory brute force was performed.

## Evidence and impact

**Observed:** one synthetic staging host presented a distinct generic server banner; five apparent admin paths were false positives caused by catch-all routing. **Unknown:** authorization and backend behavior. This prevented an inflated finding count and focused remediation on asset ownership.

## Remediation

Maintain an external asset inventory, retire stale DNS, gate non-production systems, minimize banners, monitor certificate issuance, and configure missing paths to return accurate status codes.
