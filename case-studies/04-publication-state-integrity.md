---
title: Publication-state integrity
evidence_class: E1-E3
status: sanitized-synthetic
authorization: synthetic reconstruction only
data_handling: no real target data retained
stop_condition: stopped after metadata-only differential; no draft body was retrieved
---
# Publication-State Integrity

## Scenario

A fictional headless CMS separated `published` and `preview` views. A browser-facing integration appeared to request preview metadata. The research question was whether anonymous users could infer unpublished items.

## Bounded method

A wholly local fixture compared anonymous and preview-mode result sets using only invented IDs, state labels, and counts. The test deliberately excluded titles, bodies, author fields, schedules, and personal data. No live CMS request or token use occurred.

## Evidence and impact

**Observed in the synthetic model:** a mis-scoped client credential could reveal that unpublished records exist. **Not claimed:** access to any real draft or embargoed announcement. Publication-state metadata can still reveal timing and strategy, so the boundary deserves explicit testing.

## Remediation

Keep preview credentials out of browsers, enforce state filters server-side, use short-lived editor sessions, separate delivery and preview datasets where practical, log preview access, and regression-test anonymous queries.
