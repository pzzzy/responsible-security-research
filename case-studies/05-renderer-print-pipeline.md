---
title: Renderer and print pipeline security
evidence_class: E2-E4
status: sanitized-synthetic
authorization: synthetic reconstruction only
data_handling: no real target data retained
stop_condition: tests remained in an offline harness with no file or network access
---
# Renderer and Print Pipeline Security

## Scenario

A synthetic receipt service converted user notes to HTML and then PDF. Its template treated the note as markup, creating resource-load and document-structure risk even when obvious script tags were blocked.

## Bounded method

The offline harness used inert strings and disabled networking and local-file access. Review traced untrusted fields to HTML sinks, compared `innerHTML` with `textContent`, applied character and line caps, and checked the final simulated artifact rather than only template source. No payload targeted a device or external service.

## Evidence and impact

**Observed in the fixture:** markup was interpreted in the unsafe path and displayed literally in the safe path. **Inferred:** real renderers may permit external fetches, layout manipulation, or excessive output depending on flags. Those capabilities were not exercised.

## Remediation

Construct DOM with text nodes, allowlist rich elements only when required, cap length and lines, disable JavaScript/network/local files, sandbox the renderer, set time/page limits, and test the exact production binary and flags.
