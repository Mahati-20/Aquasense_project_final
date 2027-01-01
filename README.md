# AquaSense

AquaSense V1 screens water-quality readings using Streamlit, four Mesa agents and SQLite. This release includes Phase 0 stabilization and a separate Phase 1 archive of historical government observations for Karnataka and Andhra Pradesh.

## Run the application

On Windows with Python 3.12 installed, run `.\run.bat` from the repository root and open [localhost:8501](http://127.0.0.1:8501). See the [application README](AquaSense/README.md) for manual setup, test instructions and assessment limitations, and the [deployment guide](AQUASENSE_DEPLOYMENT_GUIDE.md) for operations.

The app starts with synthetic demo readings. The government archive has not been imported into the dashboard. The screening results do not certify drinking-water safety.

## Government data and attribution

**Data producers** — Central Pollution Control Board (CPCB), Central Water Commission (CWC) and Central Ground Water Board (CGWB). Downloaded 1 January 2027 from the [National Water Data Portal](https://nwdp.nwic.gov.in/) of the National Water Informatics Centre (NWIC), Department of Water Resources, River Development and Ganga Rejuvenation, Ministry of Jal Shakti, Government of India.

The [archive](government_raw/) contains 16 original CSV files and their JSON provenance manifests. The [inventory](GOVERNMENT_DATA_INVENTORY.md) links to every source. Preserve the original bytes, filenames and source credits. Follow the [NWDP copyright policy](https://nwdp.nwic.gov.in/footer/copyrightPolicy), including its third-party exclusion. Analysis and interpretations are AquaSense's own.

The two-state pilot contains 70,584 source rows, including rows with no measurements and potential overlap across categories. Read the [quality findings](DATA_QUALITY_REPORT.md) and [API discrepancies](API_FEASIBILITY_REPORT.md) before using the data.

## Release documentation

- [V1 stabilization and verification](PHASE_0_STABILISATION.md)
- [Tested Windows dependency snapshot](requirements-phase0-windows.txt)
- [Parameter catalogue](PARAMETER_CATALOGUE.md)
- [Phase 2 schema recommendation](PHASE_2_SCHEMA_RECOMMENDATION.md) — proposal only

Historical reports describe earlier workspaces. Local databases, recovery backups and execution logs are excluded from this independent repository.
