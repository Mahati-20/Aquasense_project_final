# Phase 0 · AquaSense V1 verification

1 January 2027 · Windows · Python 3.12.10 · Streamlit 1.67.0 · branch audit/deployment-readiness · base bfeeb6559ac2fa4cbba38fe5ee04d4dbf3244354

## Recovery

Before changes, Git showed a modified AquaSense/streamlit_app.py and untracked AquaSense/tests/test_manual_entry.py. Nothing staged. The ignored local folder tmpPhase01 holds HEAD.zip from git archive, commit.txt, before.json, unmodified copies of both files, package snapshots and test logs. Restore into a fresh directory by unpacking HEAD.zip and overlaying the two saved files at those original paths. The archive covers tracked code and assets. Databases stay in their original locations. Both user files still match their saved hashes.

## Environment and baseline

The nested interpreter initially failed to invoke pytest because it was absent. Installed the existing requirements-dev.txt (which includes requirements.txt) into AquaSense/.venv. Changed filelock 4.2.12 to 4.7.0 and pypdf 6.4.1 to 6.21.4. Added defusedxml 0.7.1, pytest 9.2.0, xlwt 1.3.0, iniconfig 2.3.1 and pluggy 1.7.0. No changes to existing requirements were necessary. pip check passed. requirements-phase0-windows.txt is the tested package snapshot, not a cross-platform lock. A separately provisioned Chrome is needed for the contrast test. A fresh environment rebuild has not been independently tested.

## Change and evidence

In AquaSense/aquasense/homepage.py preview(), compute each bundled sample's overall status after agent assessment. Previously validation prefilled Not rated, so the initial home CSV's missing-column fallback never ran. No scientific threshold or original reading changed. AquaSense/tests/test_downloads.py adds test_homepage_demo_export_uses_assessed_status for both profiles. The test checks the export frame before serialization. It failed before the fix with 90 Not rated, then passed with river 64 Good and 26 Critical, drinking 1 Good, 46 Moderate and 43 Critical.

- Before application edits, after setup, 74 passed and 3 subtests passed in 69.00s. After the change, 75 passed and 3 subtests passed in 78.33s. No skips or failures in either full run. See tmpPhase01/suite.log and after-suite.log. The earlier count of 73 counted definitions, not collected cases.
- Both runs used python -m pytest -q tests --tb=short in AquaSense with AQUASENSE_CONTRAST_PORT set to an isolated headless Streamlit process on loopback (8628 and 8629 respectively). Chrome exercised the rendered UI. The browser server used a separate AQUASENSE_DATA_DIR. tests/conftest.py redirects database writes to disposable storage. A sandbox temp permission error on a separate targeted run was resolved by rerunning with normal Windows temp access.
- All four existing manual-entry tests passed, including invalid-then-corrected submission, station boundaries, missing versus zero, and inclusive measurement limits. The pre-existing manual repair was sufficient. The original service on 8501 also returned ok on /_stcore/health.
- Homepage preview already filters to the latest station before the change calculations. The earlier suspected cross-station issue was not reproduced.

## Preservation

Read-only SQLite integrity_check returned ok for all three databases. Counts are observations, alerts, agent activity and processing runs. Before and after SHA-256 values matched.

|Store|Counts|SHA-256|
|---|---|---|
|Legacy|213, 145, 558, 64|4ebd17908f219dc7636d3e1ee1013728c865fab79fce854502d60f8c59934e85|
|Visitor|90, 26, 360, 1|a06e4109990102979f161de9f0588a7b6123b73d57db08368cdda8979096ad67|
|Operator backup|213, 145, 558, 65|b63cce1c9afbec7df7c1a4d7832f76cab5891536533b5c33075aae9d357c9478|

The demo CSV remained byte-identical (SHA-256 b9628f0a7c2423a76c8c306266d639b4e40225e5141bfb095ed1224787c4057c). No existing database received government observations. Streamlit, Solara, manual entry, uploads, threshold screening, analytics, maps, Mesa, synthetic scenarios, alerts, exports and private storage remain in place.
