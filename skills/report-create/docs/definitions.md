# report-create Definitions

## Purpose

Produce an attributed knowledge report for an explicit request and make it discoverable in the master index.

## Operation

Read registered evidence, create a local report and register it in the existing Knowledge reports table. The default location is `assets/reports/{report-id}.md`. Create its asset group on first use. This instruction-only package requires no runtime.

## Requirements

- **Format:** The entry point identifies a report-creation request and its local deliverables.
- **Guidelines:** Retain sources, surface uncertainty and return the report for human review.
- **Structure:** Link evidence retrieval, identifier guidance, the catalog and package assessment.
- **Operation:** Create a cited report and one matching index row while preserving existing work. Handle collisions, interrupted registrations and retries.
