# Phase 2 review proposal · no migration or implementation

Design from [observed pilot data](GOVERNMENT_DATA_INVENTORY.md) and [review flags](DATA_QUALITY_REPORT.md). Keep V1 SQLite and its private data separate throughout Phase 1.

|Proposed entity|Required evidence and behavior|
|---|---|
|Source, dataset, resource version|Agency, NWDP dataset UUID, resource UUID, publisher URL, filename, format, retrieval time, published update, SHA-256 and terms. One immutable snapshot per resource and content hash.|
|Import run and raw row|Parser version, outcome, counts, row ordinal, original SlNo and raw text reference. Idempotent within a snapshot. Keep each revision and supersession link.|
|Station and station alias|Internal immutable key, agency, verbatim Station label, source code if eventually supplied, state and district LGD codes, water domain, well or river metadata. Neither name nor coordinates uniquely establish identity.|
|Location history|Original coordinate strings, parsed pair, date of applicability and confidence. Missing pairs stay null. Check coordinate and administrative conflicts before linking.|
|Sampling event and source links|Original Data Acquisition Time string, parsed local datetime, precision and timezone when known. Preserve acquisition and sampling time separately. No assumption of UTC. Use a source-scoped event candidate per row. Reconcile overlapping categories only with documented evidence.|
|Parameter, alias and unit|Stable concept, category, matrix, method, reporting basis, canonical unit, publisher-specific header and version. Keep nitrate as N separate from nitrate and combined nitrogen. Do not infer a conversion from matching numbers.|
|Measurement|One row per event and parameter occurrence. Keep original numeric spelling or text, exact decimal where valid, original unit, qualifier, detection limit, method and source-column position. Derived conversions use separate value, rule version and trace.|
|Evidence and flags|Distinguish absent column, blank cell, explicitly missing, malformed, censored, suspect, verified and conflicting. Retain empty source rows for coverage audits. Do not count them as evidence.|
|Assessment and criteria|Reference immutable standards version and event-specific measurement evidence. Track required versus available criteria separately from exceedances. No new screening thresholds in Phase 1.|

Use candidate lookup indexes on agency, original station label and location, on station and acquisition time, and on parameter and event. Enforce uniqueness for a source snapshot, row ordinal and column ordinal. Never enforce uniqueness on label and timestamp alone. The two Eluru III pH results illustrate the loss this would cause.

Acceptance checks should reconcile all 70,584 rows, 1,069,088 measurement slots and 315,108 populated cells including suspect values. Preserve 46 verbatim headers, including five entirely blank ones. Re-importing an unchanged archive should add no evidence. A corrected publication should keep both source versions. Retain original readings even when a V1 bound fails. No public ingestion of visitor, demonstration or scenario data.
