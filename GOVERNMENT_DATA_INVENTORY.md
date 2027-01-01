# Government water-quality inventory · Phase 1

**Source credit** — Central Pollution Control Board (CPCB), Central Water Commission (CWC) and Central Ground Water Board (CGWB), through the [National Water Data Portal](https://nwdp.nwic.gov.in/) of NWIC, Department of Water Resources, River Development and Ganga Rejuvenation, Ministry of Jal Shakti, Government of India. Analysis by AquaSense. Retrieved 1 January 2027.

16 original manual-acquisition CSVs from eight catalogs. KA means Karnataka and AP means Andhra Pradesh. CPCB and CWC cover surface water and CGWB covers groundwater. Selected completed catalog periods ending in 2025 for comparable historical pilots. These are historical resources from two states. National or continuous station coverage is not established.

**70,584 file rows, 49,513 with one or more populated measurement fields.** The categories may represent overlapping events. Do not sum station counts or equate rows with unique samples. A populated field can still be suspect.

Stations are counted as distinct verbatim Station labels, including rows without measurements. The source supplies no stable station-code column. SlNo is a row reference and LGD codes identify areas. The combinations column counts distinct station label, latitude and longitude triples, including blank coordinates. Across both states and all categories the distinct triples per agency are CGWB 3612, CPCB 488, CWC 67. These are provisional location keys only. Original station identifiers and raw readings remain in every CSV.

Data Acquisition Time is the only available time field. Ranges below use its calendar date, with day first. No timezone or separate laboratory sampling time is asserted. A manual collection label cannot distinguish laboratory from field testing or establish use of a sensor. Actual cadence can differ from the published collection description. Intervals below use all recorded rows, even empty ones. See the [quality audit](DATA_QUALITY_REPORT.md), [parameter inventory](PARAMETER_CATALOGUE.md) and [access notes](API_FEASIBILITY_REPORT.md).


|Original download|Rows|Populated rows|Station labels|Combinations|District labels|Recorded dates|Populated fields|Catalog cadence|
|---|---|---|---|---|---|---|---|---|
|[CGWB AP chemical](https://nwdp.nwic.gov.in/dataset/7bb1e7c7-bcc1-48bb-8bcd-32c19473804a/resource/7b9cc751-839d-412d-b0e8-44b98c1b43aa/download/gwq_chemical_parameter_manual_cgwb_ap_1961_2025.csv)|10950|10948|1538|1569|14|2000-05-25 to 2023-05-25|17|annual|
|[CGWB KA chemical](https://nwdp.nwic.gov.in/dataset/7bb1e7c7-bcc1-48bb-8bcd-32c19473804a/resource/cc81aa13-9628-4f64-aab7-7b414282a9fa/download/gwq_chemical_parameter_manual_cgwb_ka_1961_2025.csv)|13007|13007|2007|2043|27|2000-05-25 to 2025-05-08|17|annual|
|[CGWB AP physical](https://nwdp.nwic.gov.in/dataset/8776ef37-904a-4700-b3e6-6ad4ca62fdc6/resource/1fb29854-4ed9-482a-938b-20d603a1dddb/download/gwq_physical_parameter_manual_cgwb_ap_1961_2025.csv)|9961|9|1501|1512|14|2000-05-25 to 2022-05-31|2|annual|
|[CGWB KA physical](https://nwdp.nwic.gov.in/dataset/8776ef37-904a-4700-b3e6-6ad4ca62fdc6/resource/03b7503d-fe91-497a-8900-65e5011a6221/download/gwq_physical_parameter_manual_cgwb_ka_1961_2025.csv)|10664|96|1892|1919|27|2000-05-25 to 2018-05-25|1|annual|
|[CPCB AP biological](https://nwdp.nwic.gov.in/dataset/e97bcc1b-895e-4eb9-a826-09d52f7b5ca0/resource/e33a7208-99ba-46fb-ad26-bb4f30527a37/download/swq_biological_parameter_manual_cpcb_ap_2021_2025.csv)|1811|1783|209|209|18|2021-01-01 to 2021-12-27|3|monthly|
|[CPCB KA biological](https://nwdp.nwic.gov.in/dataset/e97bcc1b-895e-4eb9-a826-09d52f7b5ca0/resource/49e2be45-6e31-4c11-8f95-a901186f29d7/download/swq_biological_parameter_manual_cpcb_ka_2021_2025.csv)|3019|3016|269|273|24|2021-01-01 to 2021-12-31|3|monthly|
|[CPCB AP chemical](https://nwdp.nwic.gov.in/dataset/d54d7702-d21f-408f-8dc0-2665bde47201/resource/497ebfa5-5fb7-4958-91e7-822a2d908999/download/swq_chemical_parameter_manual_cpcb_ap_2021_2025.csv)|1829|1801|215|215|18|2021-01-01 to 2021-12-27|19|annual|
|[CPCB KA chemical](https://nwdp.nwic.gov.in/dataset/d54d7702-d21f-408f-8dc0-2665bde47201/resource/5253f62c-ea7d-4012-a005-9044a36726ca/download/swq_chemical_parameter_manual_cpcb_ka_2021_2025.csv)|3019|3016|269|273|24|2021-01-01 to 2021-12-31|11|annual|
|[CPCB AP physical](https://nwdp.nwic.gov.in/dataset/c547abaa-fbdc-4f46-b152-dc023be0c75c/resource/5b6b9c20-0af6-4af4-bb0c-16cb7d40b10e/download/swq_physical_parameter_manual_cpcb_ap_2021_2025.csv)|1393|1216|214|214|18|2021-01-01 to 2021-12-27|4|monthly|
|[CPCB KA physical](https://nwdp.nwic.gov.in/dataset/c547abaa-fbdc-4f46-b152-dc023be0c75c/resource/fc936b2d-a0ae-4d71-8bc6-ca95f99ee7dd/download/swq_physical_parameter_manual_cpcb_ka_2021_2025.csv)|2115|1805|269|273|24|2021-01-01 to 2021-12-30|3|monthly|
|[CWC AP biological](https://nwdp.nwic.gov.in/dataset/8192ef7e-5c40-4055-81c7-0f9fd22b13fd/resource/2539e18d-8aaf-4b4e-a459-b3a4a2a4a05d/download/swq_biological_parameter_manual_cwc_ap_2021_2025.csv)|1377|1377|22|22|11|2021-01-01 to 2025-04-21|3|monthly|
|[CWC KA biological](https://nwdp.nwic.gov.in/dataset/8192ef7e-5c40-4055-81c7-0f9fd22b13fd/resource/e7f3c310-f767-4715-ad63-0ff89b6f0977/download/swq_biological_parameter_manual_cwc_ka_2021_2025.csv)|2678|2678|42|42|22|2021-01-01 to 2025-03-21|3|monthly|
|[CWC AP chemical](https://nwdp.nwic.gov.in/dataset/4e4c6fcc-6f5a-4a7f-822c-a101581e4767/resource/b984b7a9-958b-4d46-8f6d-02ccbc8afdcf/download/swq_chemical_parameter_manual_cwc_ap_2021_2025.csv)|1434|1434|22|22|11|2021-01-01 to 2025-04-21|27|annual|
|[CWC KA chemical](https://nwdp.nwic.gov.in/dataset/4e4c6fcc-6f5a-4a7f-822c-a101581e4767/resource/732d5241-c6e9-43cf-a335-cf126e1a6b08/download/swq_chemical_parameter_manual_cwc_ka_2021_2025.csv)|2709|2709|44|44|23|2021-01-01 to 2025-03-21|29|annual|
|[CWC AP physical](https://nwdp.nwic.gov.in/dataset/76963a16-8fce-4459-afd9-ffa6c2455396/resource/3f8f798f-b3e0-4caa-a34e-6ba2ea4d7eb2/download/swq_physical_parameter_manual_cwc_ap_2021_2025.csv)|1730|1730|23|23|11|2021-01-01 to 2025-04-21|5|monthly|
|[CWC KA physical](https://nwdp.nwic.gov.in/dataset/76963a16-8fce-4459-afd9-ffa6c2455396/resource/ff1ca632-16bf-4733-b63c-29144c235637/download/swq_physical_parameter_manual_cwc_ka_2021_2025.csv)|2888|2888|43|43|22|2021-01-01 to 2025-03-21|6|monthly|

## CGWB AP chemical

[Ground Water Quality Chemical Parameters CGWB Andhra Pradesh (1961 - 2025) Manual](https://nwdp.nwic.gov.in/dataset/ground-water-quality-manual-chemical-parameters-cgwb-f-gfg) · [original CSV](https://nwdp.nwic.gov.in/dataset/7bb1e7c7-bcc1-48bb-8bcd-32c19473804a/resource/7b9cc751-839d-412d-b0e8-44b98c1b43aa/download/gwq_chemical_parameter_manual_cgwb_ap_1961_2025.csv) · [local file](government_raw/CGWB/chemical/gwq_chemical_parameter_manual_cgwb_ap_1961_2025.csv)

- Original filename `gwq_chemical_parameter_manual_cgwb_ap_1961_2025.csv`. Retrieved 2027-01-01T17:42:13.285581+00:00 UTC. SHA-256 `457aa6fb135290bb0bc0bf6db36e8ac978b78ab4609864d3fed048dd5b0b0519`.
- Dataset ID `7bb1e7c7-bcc1-48bb-8bcd-32c19473804a`, resource ID `7b9cc751-839d-412d-b0e8-44b98c1b43aa`.
- Agency CGWB. State Andhra Pradesh. District labels (14) — ANANTAPUR, CHITTOOR, CUDDAPAH, EAST GODAVARI, GUNTUR, KRISHNA, KURNOOL, Khammam, NELLORE, PRAKASAM, SRIKAKULAM, VISAKHAPATNAM, VIZIANAGARAM, WEST GODAVARI.
- 1538 station labels, 1569 label-coordinate combinations, 1538 labels with a populated measurement. 10832 rows with coordinate pairs in bounds.
- 10950 rows, 10948 populated. Acquisition timestamps 2000-05-25 to 2023-05-25 across all rows and 2000-05-25 to 2023-05-25 with any measurement. Catalog acquisition is manual, annual. Median interval between distinct recorded days within a label-coordinate combination is 365 days across 9378 intervals.
- Original headers in file order — SlNo, Station, Agency, State LGD Code, State, District LGD Code, District, Tehsil, Block, Village, River, Basin, Tributary, Subtributary, SubSubtributary, Local River, Latitude, Longitude, Data Acquisition Time, Potential of Hydrogen (pH), Electric Conductivity (μS/cm), Total Dissolved Solids (mg/L), Carbonate (mg/L), Bicarbonate (mg/L), Total Alkalinity (mg/L as CaCO3), Chloride (mg/L), Nitrate N (mgN/L), Sulphate (mg/L), Phosphate(mg/L), Silica(mg/L), Fluoride (mg/L), Total Hardness (mgCaCO3/L), Calcium (mg/L), Magnesium (mg/L), Sodium (mg/L), Potassium (mg/L), Iron(mg/L), Arsenic (mg/L), Uranium(mg/L), Manganese (mg/L), Copper (mg/L), Lead (mg/L), Zinc (mg/L), Nickel (mg/L), Cadmium (mg/L), Chromium (mg/L).
- Fields containing values — Potential of Hydrogen (pH), Electric Conductivity (μS/cm), Total Dissolved Solids (mg/L), Carbonate (mg/L), Bicarbonate (mg/L), Total Alkalinity (mg/L as CaCO3), Chloride (mg/L), Sulphate (mg/L), Phosphate(mg/L), Silica(mg/L), Total Hardness (mgCaCO3/L), Calcium (mg/L), Magnesium (mg/L), Sodium (mg/L), Iron(mg/L), Arsenic (mg/L), Uranium(mg/L).

## CGWB KA chemical

[Ground Water Quality Chemical Parameters CGWB Karnataka (1961 - 2025) Manual](https://nwdp.nwic.gov.in/dataset/ground-water-quality-manual-chemical-parameters-cgwb-f-gfg) · [original CSV](https://nwdp.nwic.gov.in/dataset/7bb1e7c7-bcc1-48bb-8bcd-32c19473804a/resource/cc81aa13-9628-4f64-aab7-7b414282a9fa/download/gwq_chemical_parameter_manual_cgwb_ka_1961_2025.csv) · [local file](government_raw/CGWB/chemical/gwq_chemical_parameter_manual_cgwb_ka_1961_2025.csv)

- Original filename `gwq_chemical_parameter_manual_cgwb_ka_1961_2025.csv`. Retrieved 2027-01-01T17:42:11.592382+00:00 UTC. SHA-256 `501bdada913bd38f548f4cdee7f5d48663d121bdae542cf2009c5bf55fc0753f`.
- Dataset ID `7bb1e7c7-bcc1-48bb-8bcd-32c19473804a`, resource ID `cc81aa13-9628-4f64-aab7-7b414282a9fa`.
- Agency CGWB. State Karnataka. District labels (27) — Bagalkote, Bangalore Rural, Bangalore Urban, Belgaum, Bellary, Bidar, Bijapur, Chamarajanagara, Chikkamagaluru, Chitradurga, Dakshin Kannada, Davanagere, Dharwad, Gadag, Hassan, Haveri, Kalaburagi, Kodagu, Kolar, Koppal, Mandya, Mysore, Raichur, Shivamogga, Tumkur, Udupi, Uttara Kannada.
- 2007 station labels, 2043 label-coordinate combinations, 2007 labels with a populated measurement. 13007 rows with coordinate pairs in bounds.
- 13007 rows, 13007 populated. Acquisition timestamps 2000-05-25 to 2025-05-08 across all rows and 2000-05-25 to 2025-05-08 with any measurement. Catalog acquisition is manual, annual. Median interval between distinct recorded days within a label-coordinate combination is 366 days across 10956 intervals.
- Original headers in file order — SlNo, Station, Agency, State LGD Code, State, District LGD Code, District, Tehsil, Block, Village, River, Basin, Tributary, Subtributary, SubSubtributary, Local River, Latitude, Longitude, Data Acquisition Time, Potential of Hydrogen (pH), Electric Conductivity (μS/cm), Total Dissolved Solids (mg/L), Carbonate (mg/L), Bicarbonate (mg/L), Total Alkalinity (mg/L as CaCO3), Chloride (mg/L), Nitrate N (mgN/L), Sulphate (mg/L), Phosphate(mg/L), Silica(mg/L), Fluoride (mg/L), Total Hardness (mgCaCO3/L), Calcium (mg/L), Magnesium (mg/L), Sodium (mg/L), Potassium (mg/L), Iron(mg/L), Arsenic (mg/L), Uranium(mg/L), Manganese (mg/L), Copper (mg/L), Lead (mg/L), Zinc (mg/L), Nickel (mg/L), Cadmium (mg/L), Chromium (mg/L).
- Fields containing values — Potential of Hydrogen (pH), Electric Conductivity (μS/cm), Total Dissolved Solids (mg/L), Carbonate (mg/L), Bicarbonate (mg/L), Total Alkalinity (mg/L as CaCO3), Chloride (mg/L), Sulphate (mg/L), Phosphate(mg/L), Silica(mg/L), Total Hardness (mgCaCO3/L), Calcium (mg/L), Magnesium (mg/L), Sodium (mg/L), Iron(mg/L), Arsenic (mg/L), Uranium(mg/L).

## CGWB AP physical

[Ground Water Quality Physical Parameters CGWB Andhra Pradesh (1961 - 2025) Manual](https://nwdp.nwic.gov.in/dataset/ground-water-quality-manual-physical-parameters-cgwb) · [original CSV](https://nwdp.nwic.gov.in/dataset/8776ef37-904a-4700-b3e6-6ad4ca62fdc6/resource/1fb29854-4ed9-482a-938b-20d603a1dddb/download/gwq_physical_parameter_manual_cgwb_ap_1961_2025.csv) · [local file](government_raw/CGWB/physical/gwq_physical_parameter_manual_cgwb_ap_1961_2025.csv)

- Original filename `gwq_physical_parameter_manual_cgwb_ap_1961_2025.csv`. Retrieved 2027-01-01T17:42:11.225442+00:00 UTC. SHA-256 `311edc5a0e8c1c3fd10da2608129f7753acdd01c7a4f170f8e4ea42b384465be`.
- Dataset ID `8776ef37-904a-4700-b3e6-6ad4ca62fdc6`, resource ID `1fb29854-4ed9-482a-938b-20d603a1dddb`.
- Agency CGWB. State Andhra Pradesh. District labels (14) — ANANTAPUR, CHITTOOR, CUDDAPAH, EAST GODAVARI, GUNTUR, KRISHNA, KURNOOL, Khammam, NELLORE, PRAKASAM, SRIKAKULAM, VISAKHAPATNAM, VIZIANAGARAM, WEST GODAVARI.
- 1501 station labels, 1512 label-coordinate combinations, 9 labels with a populated measurement. 9843 rows with coordinate pairs in bounds.
- 9961 rows, 9 populated. Acquisition timestamps 2000-05-25 to 2022-05-31 across all rows and 2016-05-25 to 2022-05-31 with any measurement. Catalog acquisition is manual, annual. Median interval between distinct recorded days within a label-coordinate combination is 365 days across 8446 intervals.
- Original headers in file order — SlNo, Station, Agency, State LGD Code, State, District LGD Code, District, Tehsil, Block, Village, River, Basin, Tributary, Subtributary, SubSubtributary, Local River, Latitude, Longitude, Data Acquisition Time, Temperature (ºC), Turbidity (NTU).
- Fields containing values — Temperature (ºC), Turbidity (NTU).

## CGWB KA physical

[Ground Water Quality Physical Parameters CGWB Karnataka (1961 - 2025) Manual](https://nwdp.nwic.gov.in/dataset/ground-water-quality-manual-physical-parameters-cgwb) · [original CSV](https://nwdp.nwic.gov.in/dataset/8776ef37-904a-4700-b3e6-6ad4ca62fdc6/resource/03b7503d-fe91-497a-8900-65e5011a6221/download/gwq_physical_parameter_manual_cgwb_ka_1961_2025.csv) · [local file](government_raw/CGWB/physical/gwq_physical_parameter_manual_cgwb_ka_1961_2025.csv)

- Original filename `gwq_physical_parameter_manual_cgwb_ka_1961_2025.csv`. Retrieved 2027-01-01T17:42:10.522272+00:00 UTC. SHA-256 `73fb007653393d64a5cdb5a9b3bc9a6c1130320eb9e4190d4faa7b248e687186`.
- Dataset ID `8776ef37-904a-4700-b3e6-6ad4ca62fdc6`, resource ID `03b7503d-fe91-497a-8900-65e5011a6221`.
- Agency CGWB. State Karnataka. District labels (27) — Bagalkote, Bangalore Rural, Bangalore Urban, Belgaum, Bellary, Bidar, Bijapur, Chamarajanagara, Chikkamagaluru, Chitradurga, Dakshin Kannada, Davanagere, Dharwad, Gadag, Hassan, Haveri, Kalaburagi, Kodagu, Kolar, Koppal, Mandya, Mysore, Raichur, Shivamogga, Tumkur, Udupi, Uttara Kannada.
- 1892 station labels, 1919 label-coordinate combinations, 91 labels with a populated measurement. 10664 rows with coordinate pairs in bounds.
- 10664 rows, 96 populated. Acquisition timestamps 2000-05-25 to 2018-05-25 across all rows and 2016-05-25 to 2018-05-25 with any measurement. Catalog acquisition is manual, annual. Median interval between distinct recorded days within a label-coordinate combination is 366 days across 8745 intervals.
- Original headers in file order — SlNo, Station, Agency, State LGD Code, State, District LGD Code, District, Tehsil, Block, Village, River, Basin, Tributary, Subtributary, SubSubtributary, Local River, Latitude, Longitude, Data Acquisition Time, Temperature (ºC), Turbidity (NTU).
- Fields containing values — Turbidity (NTU).

## CPCB AP biological

[Surface Water Quality Biological Parameters CPCB Andhra Pradesh (2021 - 2025) Manual](https://nwdp.nwic.gov.in/dataset/surface-water-quality-manual-biological-parameters-cpcb) · [original CSV](https://nwdp.nwic.gov.in/dataset/e97bcc1b-895e-4eb9-a826-09d52f7b5ca0/resource/e33a7208-99ba-46fb-ad26-bb4f30527a37/download/swq_biological_parameter_manual_cpcb_ap_2021_2025.csv) · [local file](government_raw/CPCB/biological/swq_biological_parameter_manual_cpcb_ap_2021_2025.csv)

- Original filename `swq_biological_parameter_manual_cpcb_ap_2021_2025.csv`. Retrieved 2027-01-01T17:42:06.792923+00:00 UTC. SHA-256 `d0e55d35d12206011aa0e566de573e09ebea1a996c7ed8ffd2e6c244b0998b42`.
- Dataset ID `e97bcc1b-895e-4eb9-a826-09d52f7b5ca0`, resource ID `e33a7208-99ba-46fb-ad26-bb4f30527a37`.
- Agency CPCB. State Andhra Pradesh. District labels (18) — ANANTAPUR, CHITTOOR, CUDDAPAH, EAST GODAVARI, GUNTUR, KRISHNA, KURNOOL, Kadapa, Khammam, Mahbubnagar, NELLORE, PRAKASAM, Rangareddy, SRIKAKULAM, VISAKHAPATNAM, VIZIANAGARAM, WEST GODAVARI, Warangal.
- 209 station labels, 209 label-coordinate combinations, 198 labels with a populated measurement. 1811 rows with coordinate pairs in bounds.
- 1811 rows, 1783 populated. Acquisition timestamps 2021-01-01 to 2021-12-27 across all rows and 2021-01-01 to 2021-12-27 with any measurement. Catalog acquisition is manual, monthly. Median interval between distinct recorded days within a label-coordinate combination is 31 days across 1602 intervals.
- Original headers in file order — SlNo, Station, Agency, State LGD Code, State, District LGD Code, District, Tehsil, Block, Village, River, Basin, Tributary, Subtributary, SubSubtributary, Local River, Latitude, Longitude, Data Acquisition Time, Biochemical Oxygen Demand (mg/L), Chemical Oxygen Demand (mg/L), Fecal Coliform (MPN/100mL), Total Coliform (MPN/100mL).
- Fields containing values — Biochemical Oxygen Demand (mg/L), Fecal Coliform (MPN/100mL), Total Coliform (MPN/100mL).

## CPCB KA biological

[Surface Water Quality Biological Parameters CPCB Karnataka (2021 - 2025) Manual](https://nwdp.nwic.gov.in/dataset/surface-water-quality-manual-biological-parameters-cpcb) · [original CSV](https://nwdp.nwic.gov.in/dataset/e97bcc1b-895e-4eb9-a826-09d52f7b5ca0/resource/49e2be45-6e31-4c11-8f95-a901186f29d7/download/swq_biological_parameter_manual_cpcb_ka_2021_2025.csv) · [local file](government_raw/CPCB/biological/swq_biological_parameter_manual_cpcb_ka_2021_2025.csv)

- Original filename `swq_biological_parameter_manual_cpcb_ka_2021_2025.csv`. Retrieved 2027-01-01T17:42:06.316462+00:00 UTC. SHA-256 `451de7385ee9f6956e6bcdb808cbf9402d0f93c62d284d1a76002ca5df19eefb`.
- Dataset ID `e97bcc1b-895e-4eb9-a826-09d52f7b5ca0`, resource ID `49e2be45-6e31-4c11-8f95-a901186f29d7`.
- Agency CPCB. State Karnataka. District labels (24) — Bagalkote, Bangalore Rural, Bangalore Urban, Belgaum, Bellary, Bidar, Bijapur, Chamarajanagara, Chikkamagaluru, Chitradurga, Davanagere, Dharwad, Hassan, Haveri, Kalaburagi, Kolar, Koppal, Mandya, Mysore, Raichur, Shivamogga, Tumkur, Udupi, Uttara Kannada.
- 269 station labels, 273 label-coordinate combinations, 268 labels with a populated measurement. 3019 rows with coordinate pairs in bounds.
- 3019 rows, 3016 populated. Acquisition timestamps 2021-01-01 to 2021-12-31 across all rows and 2021-01-01 to 2021-12-31 with any measurement. Catalog acquisition is manual, monthly. Median interval between distinct recorded days within a label-coordinate combination is 30 days across 2746 intervals.
- Original headers in file order — SlNo, Station, Agency, State LGD Code, State, District LGD Code, District, Tehsil, Block, Village, River, Basin, Tributary, Subtributary, SubSubtributary, Local River, Latitude, Longitude, Data Acquisition Time, Biochemical Oxygen Demand (mg/L), Chemical Oxygen Demand (mg/L), Fecal Coliform (MPN/100mL), Total Coliform (MPN/100mL).
- Fields containing values — Biochemical Oxygen Demand (mg/L), Fecal Coliform (MPN/100mL), Total Coliform (MPN/100mL).

## CPCB AP chemical

[Surface Water Quality Chemical Parameters CPCB Andhra Pradesh (2021 - 2025) Manual](https://nwdp.nwic.gov.in/dataset/surface-water-quality-manual-chemical-parameters-cpcb) · [original CSV](https://nwdp.nwic.gov.in/dataset/d54d7702-d21f-408f-8dc0-2665bde47201/resource/497ebfa5-5fb7-4958-91e7-822a2d908999/download/swq_chemical_parameter_manual_cpcb_ap_2021_2025.csv) · [local file](government_raw/CPCB/chemical/swq_chemical_parameter_manual_cpcb_ap_2021_2025.csv)

- Original filename `swq_chemical_parameter_manual_cpcb_ap_2021_2025.csv`. Retrieved 2027-01-01T17:42:07.034567+00:00 UTC. SHA-256 `1138bcf535d307df479f54f3d02614762ada941122bb2d8537bff00adfad172c`.
- Dataset ID `d54d7702-d21f-408f-8dc0-2665bde47201`, resource ID `497ebfa5-5fb7-4958-91e7-822a2d908999`.
- Agency CPCB. State Andhra Pradesh. District labels (18) — ANANTAPUR, CHITTOOR, CUDDAPAH, EAST GODAVARI, GUNTUR, KRISHNA, KURNOOL, Kadapa, Khammam, Mahbubnagar, NELLORE, PRAKASAM, Rangareddy, SRIKAKULAM, VISAKHAPATNAM, VIZIANAGARAM, WEST GODAVARI, Warangal.
- 215 station labels, 215 label-coordinate combinations, 204 labels with a populated measurement. 1829 rows with coordinate pairs in bounds.
- 1829 rows, 1801 populated. Acquisition timestamps 2021-01-01 to 2021-12-27 across all rows and 2021-01-01 to 2021-12-27 with any measurement. Catalog acquisition is manual, annual. Median interval between distinct recorded days within a label-coordinate combination is 31 days across 1614 intervals.
- Original headers in file order — SlNo, Station, Agency, State LGD Code, State, District LGD Code, District, Tehsil, Block, Village, River, Basin, Tributary, Subtributary, SubSubtributary, Local River, Latitude, Longitude, Data Acquisition Time, Amonia N (mgN/L), Boron (mg/L), Carbonate (mg/L), Calcium (mg/L), Chloride (mg/L), Dissolved oxygen (mg/L), Total Dissolved Solids (mg/L), Fluoride (mg/L), Bicarbonate (mg/L), Potassium (mg/L), Magnesium (mg/L), Sodium (mg/L), Nitrite N+Nitrate N (mgN/L), Potential of Hydrogen (pH), Sulphate (mg/L), Total Phosphorus (mgP/L), Arsenic (mg/L), Total Alkalinity (mg/L as CaCO3), Cadmium (mg/L), Chromium (mg/L), Iron(mg/L), Hardness Calcium (mgCaCO3/L), Mercury(mg/L), Hardness_Magnesium (mg/L as CaCO3), Total Hardness (mgCaCO3/L), Manganese (mg/L), Nitrate N (mgN/L), Nickel (mg/L), Lead (mg/L), Zinc (mg/L), Sodium Adsorption Ratio (%), Nitrate (mg/L), Copper (mg/L).
- Fields containing values — Amonia N (mgN/L), Chloride (mg/L), Dissolved oxygen (mg/L), Total Dissolved Solids (mg/L), Potential of Hydrogen (pH), Arsenic (mg/L), Total Alkalinity (mg/L as CaCO3), Cadmium (mg/L), Chromium (mg/L), Iron(mg/L), Hardness Calcium (mgCaCO3/L), Mercury(mg/L), Hardness_Magnesium (mg/L as CaCO3), Total Hardness (mgCaCO3/L), Nitrate N (mgN/L), Nickel (mg/L), Lead (mg/L), Zinc (mg/L), Sodium Adsorption Ratio (%).

## CPCB KA chemical

[Surface Water Quality Chemical Parameters CPCB Karnataka (2021 - 2025) Manual](https://nwdp.nwic.gov.in/dataset/surface-water-quality-manual-chemical-parameters-cpcb) · [original CSV](https://nwdp.nwic.gov.in/dataset/d54d7702-d21f-408f-8dc0-2665bde47201/resource/5253f62c-ea7d-4012-a005-9044a36726ca/download/swq_chemical_parameter_manual_cpcb_ka_2021_2025.csv) · [local file](government_raw/CPCB/chemical/swq_chemical_parameter_manual_cpcb_ka_2021_2025.csv)

- Original filename `swq_chemical_parameter_manual_cpcb_ka_2021_2025.csv`. Retrieved 2027-01-01T17:42:06.473075+00:00 UTC. SHA-256 `bbc7a6547fb358416053137b48b25a0eb786c73b8f57a2e35fd21ea400396501`.
- Dataset ID `d54d7702-d21f-408f-8dc0-2665bde47201`, resource ID `5253f62c-ea7d-4012-a005-9044a36726ca`.
- Agency CPCB. State Karnataka. District labels (24) — Bagalkote, Bangalore Rural, Bangalore Urban, Belgaum, Bellary, Bidar, Bijapur, Chamarajanagara, Chikkamagaluru, Chitradurga, Davanagere, Dharwad, Hassan, Haveri, Kalaburagi, Kolar, Koppal, Mandya, Mysore, Raichur, Shivamogga, Tumkur, Udupi, Uttara Kannada.
- 269 station labels, 273 label-coordinate combinations, 268 labels with a populated measurement. 3019 rows with coordinate pairs in bounds.
- 3019 rows, 3016 populated. Acquisition timestamps 2021-01-01 to 2021-12-31 across all rows and 2021-01-01 to 2021-12-31 with any measurement. Catalog acquisition is manual, annual. Median interval between distinct recorded days within a label-coordinate combination is 30 days across 2746 intervals.
- Original headers in file order — SlNo, Station, Agency, State LGD Code, State, District LGD Code, District, Tehsil, Block, Village, River, Basin, Tributary, Subtributary, SubSubtributary, Local River, Latitude, Longitude, Data Acquisition Time, Amonia N (mgN/L), Boron (mg/L), Carbonate (mg/L), Calcium (mg/L), Chloride (mg/L), Dissolved oxygen (mg/L), Total Dissolved Solids (mg/L), Fluoride (mg/L), Bicarbonate (mg/L), Potassium (mg/L), Magnesium (mg/L), Sodium (mg/L), Nitrite N+Nitrate N (mgN/L), Potential of Hydrogen (pH), Sulphate (mg/L), Total Phosphorus (mgP/L), Arsenic (mg/L), Total Alkalinity (mg/L as CaCO3), Cadmium (mg/L), Chromium (mg/L), Iron(mg/L), Hardness Calcium (mgCaCO3/L), Mercury(mg/L), Hardness_Magnesium (mg/L as CaCO3), Total Hardness (mgCaCO3/L), Manganese (mg/L), Nitrate N (mgN/L), Nickel (mg/L), Lead (mg/L), Zinc (mg/L), Sodium Adsorption Ratio (%), Nitrate (mg/L), Copper (mg/L).
- Fields containing values — Amonia N (mgN/L), Chloride (mg/L), Dissolved oxygen (mg/L), Total Dissolved Solids (mg/L), Potential of Hydrogen (pH), Total Alkalinity (mg/L as CaCO3), Hardness Calcium (mgCaCO3/L), Hardness_Magnesium (mg/L as CaCO3), Total Hardness (mgCaCO3/L), Nitrate N (mgN/L), Sodium Adsorption Ratio (%).

## CPCB AP physical

[Surface Water Quality Physical Parameters CPCB Andhra Pradesh (2021 - 2025) Manual](https://nwdp.nwic.gov.in/dataset/surface-water-quality-manual-physical-parameters-cpcb) · [original CSV](https://nwdp.nwic.gov.in/dataset/c547abaa-fbdc-4f46-b152-dc023be0c75c/resource/5b6b9c20-0af6-4af4-bb0c-16cb7d40b10e/download/swq_physical_parameter_manual_cpcb_ap_2021_2025.csv) · [local file](government_raw/CPCB/physical/swq_physical_parameter_manual_cpcb_ap_2021_2025.csv)

- Original filename `swq_physical_parameter_manual_cpcb_ap_2021_2025.csv`. Retrieved 2027-01-01T17:42:06.670367+00:00 UTC. SHA-256 `4b8d352b5e6633f6d0d84d55e63c6c00409e452112077415202bd2d0d6d17dce`.
- Dataset ID `c547abaa-fbdc-4f46-b152-dc023be0c75c`, resource ID `5b6b9c20-0af6-4af4-bb0c-16cb7d40b10e`.
- Agency CPCB. State Andhra Pradesh. District labels (18) — ANANTAPUR, CHITTOOR, CUDDAPAH, EAST GODAVARI, GUNTUR, KRISHNA, KURNOOL, Kadapa, Khammam, Mahbubnagar, NELLORE, PRAKASAM, Rangareddy, SRIKAKULAM, VISAKHAPATNAM, VIZIANAGARAM, WEST GODAVARI, Warangal.
- 214 station labels, 214 label-coordinate combinations, 153 labels with a populated measurement. 1393 rows with coordinate pairs in bounds.
- 1393 rows, 1216 populated. Acquisition timestamps 2021-01-01 to 2021-12-27 across all rows and 2021-01-01 to 2021-12-27 with any measurement. Catalog acquisition is manual, monthly. Median interval between distinct recorded days within a label-coordinate combination is 31 days across 1179 intervals.
- Original headers in file order — SlNo, Station, Agency, State LGD Code, State, District LGD Code, District, Tehsil, Block, Village, River, Basin, Tributary, Subtributary, SubSubtributary, Local River, Latitude, Longitude, Data Acquisition Time, Electric Conductivity (μS/cm), Colour, Odour, Turbidity (NTU), Temperature (ºC), Total Solids (mg/L).
- Fields containing values — Electric Conductivity (μS/cm), Colour, Odour, Turbidity (NTU).

## CPCB KA physical

[Surface Water Quality Physical Parameters CPCB Karnataka (2021 - 2025) Manual](https://nwdp.nwic.gov.in/dataset/surface-water-quality-manual-physical-parameters-cpcb) · [original CSV](https://nwdp.nwic.gov.in/dataset/c547abaa-fbdc-4f46-b152-dc023be0c75c/resource/fc936b2d-a0ae-4d71-8bc6-ca95f99ee7dd/download/swq_physical_parameter_manual_cpcb_ka_2021_2025.csv) · [local file](government_raw/CPCB/physical/swq_physical_parameter_manual_cpcb_ka_2021_2025.csv)

- Original filename `swq_physical_parameter_manual_cpcb_ka_2021_2025.csv`. Retrieved 2027-01-01T17:42:06.285645+00:00 UTC. SHA-256 `ab588aedd6678f171e9b02e3f8c81694da5774a82b04d6856215e191d5e14a93`.
- Dataset ID `c547abaa-fbdc-4f46-b152-dc023be0c75c`, resource ID `fc936b2d-a0ae-4d71-8bc6-ca95f99ee7dd`.
- Agency CPCB. State Karnataka. District labels (24) — Bagalkote, Bangalore Rural, Bangalore Urban, Belgaum, Bellary, Bidar, Bijapur, Chamarajanagara, Chikkamagaluru, Chitradurga, Davanagere, Dharwad, Hassan, Haveri, Kalaburagi, Kolar, Koppal, Mandya, Mysore, Raichur, Shivamogga, Tumkur, Udupi, Uttara Kannada.
- 269 station labels, 273 label-coordinate combinations, 161 labels with a populated measurement. 2115 rows with coordinate pairs in bounds.
- 2115 rows, 1805 populated. Acquisition timestamps 2021-01-01 to 2021-12-30 across all rows and 2021-01-01 to 2021-12-30 with any measurement. Catalog acquisition is manual, monthly. Median interval between distinct recorded days within a label-coordinate combination is 29 days across 1842 intervals.
- Original headers in file order — SlNo, Station, Agency, State LGD Code, State, District LGD Code, District, Tehsil, Block, Village, River, Basin, Tributary, Subtributary, SubSubtributary, Local River, Latitude, Longitude, Data Acquisition Time, Electric Conductivity (μS/cm), Colour, Odour, Turbidity (NTU), Temperature (ºC), Total Solids (mg/L).
- Fields containing values — Electric Conductivity (μS/cm), Colour, Turbidity (NTU).

## CWC AP biological

[Surface Water Quality Biological Parameters CWC Andhra Pradesh (2021 - 2025) Manual](https://nwdp.nwic.gov.in/dataset/surface-water-quality-manual-biological-parameters-cwc) · [original CSV](https://nwdp.nwic.gov.in/dataset/8192ef7e-5c40-4055-81c7-0f9fd22b13fd/resource/2539e18d-8aaf-4b4e-a459-b3a4a2a4a05d/download/swq_biological_parameter_manual_cwc_ap_2021_2025.csv) · [local file](government_raw/CWC/biological/swq_biological_parameter_manual_cwc_ap_2021_2025.csv)

- Original filename `swq_biological_parameter_manual_cwc_ap_2021_2025.csv`. Retrieved 2027-01-01T17:42:10.129120+00:00 UTC. SHA-256 `ffd590914c503613082c065104f31d58975e31aa29724b93a91bd0c54556133c`.
- Dataset ID `8192ef7e-5c40-4055-81c7-0f9fd22b13fd`, resource ID `2539e18d-8aaf-4b4e-a459-b3a4a2a4a05d`.
- Agency CWC. State Andhra Pradesh. District labels (11) — ANANTAPUR, CUDDAPAH, EAST GODAVARI, ELURU, GUNTUR, KRISHNA, KURNOOL, NELLORE, PRAKASAM, SRIKAKULAM, VISAKHAPATNAM.
- 22 station labels, 22 label-coordinate combinations, 22 labels with a populated measurement. 1377 rows with coordinate pairs in bounds.
- 1377 rows, 1377 populated. Acquisition timestamps 2021-01-01 to 2025-04-21 across all rows and 2021-01-01 to 2025-04-21 with any measurement. Catalog acquisition is manual, monthly. Median interval between distinct recorded days within a label-coordinate combination is 10 days across 1352 intervals.
- Original headers in file order — SlNo, Station, Agency, State LGD Code, State, District LGD Code, District, Tehsil, Block, Village, River, Basin, Tributary, Subtributary, SubSubtributary, Local River, Latitude, Longitude, Data Acquisition Time, Biochemical Oxygen Demand (mg/L), Chemical Oxygen Demand (mg/L), Fecal Coliform (MPN/100mL), Total Coliform (MPN/100mL).
- Fields containing values — Biochemical Oxygen Demand (mg/L), Fecal Coliform (MPN/100mL), Total Coliform (MPN/100mL).

## CWC KA biological

[Surface Water Quality Biological Parameters CWC Karnataka (2021 - 2025) Manual](https://nwdp.nwic.gov.in/dataset/surface-water-quality-manual-biological-parameters-cwc) · [original CSV](https://nwdp.nwic.gov.in/dataset/8192ef7e-5c40-4055-81c7-0f9fd22b13fd/resource/e7f3c310-f767-4715-ad63-0ff89b6f0977/download/swq_biological_parameter_manual_cwc_ka_2021_2025.csv) · [local file](government_raw/CWC/biological/swq_biological_parameter_manual_cwc_ka_2021_2025.csv)

- Original filename `swq_biological_parameter_manual_cwc_ka_2021_2025.csv`. Retrieved 2027-01-01T17:42:09.728931+00:00 UTC. SHA-256 `a2a2885e7d99f7a4e694d4290055d44cf70549f699ec5638d0d11b447cff7140`.
- Dataset ID `8192ef7e-5c40-4055-81c7-0f9fd22b13fd`, resource ID `e7f3c310-f767-4715-ad63-0ff89b6f0977`.
- Agency CWC. State Karnataka. District labels (22) — Bagalkote, Belgaum, Bellary, Bidar, Chamarajanagara, Chikkamagaluru, Chitradurga, Dakshin Kannada, Davanagere, Hassan, Haveri, Kalaburagi, Kodagu, Mandya, Mysore, Raichur, Ramanagar, Shivamogga, Tumkur, Udupi, Uttara Kannada, Yadgir.
- 42 station labels, 42 label-coordinate combinations, 42 labels with a populated measurement. 2678 rows with coordinate pairs in bounds.
- 2678 rows, 2678 populated. Acquisition timestamps 2021-01-01 to 2025-03-21 across all rows and 2021-01-01 to 2025-03-21 with any measurement. Catalog acquisition is manual, monthly. Median interval between distinct recorded days within a label-coordinate combination is 11 days across 2624 intervals.
- Original headers in file order — SlNo, Station, Agency, State LGD Code, State, District LGD Code, District, Tehsil, Block, Village, River, Basin, Tributary, Subtributary, SubSubtributary, Local River, Latitude, Longitude, Data Acquisition Time, Biochemical Oxygen Demand (mg/L), Chemical Oxygen Demand (mg/L), Fecal Coliform (MPN/100mL), Total Coliform (MPN/100mL).
- Fields containing values — Biochemical Oxygen Demand (mg/L), Fecal Coliform (MPN/100mL), Total Coliform (MPN/100mL).

## CWC AP chemical

[Surface Water Quality Chemical Parameters CWC Andhra Pradesh (2021 - 2025) Manual](https://nwdp.nwic.gov.in/dataset/surface-water-quality-manual-chemical-parameters-andhra-pradesh-central-water-commission-cwc) · [original CSV](https://nwdp.nwic.gov.in/dataset/4e4c6fcc-6f5a-4a7f-822c-a101581e4767/resource/b984b7a9-958b-4d46-8f6d-02ccbc8afdcf/download/swq_chemical_parameter_manual_cwc_ap_2021_2025.csv) · [local file](government_raw/CWC/chemical/swq_chemical_parameter_manual_cwc_ap_2021_2025.csv)

- Original filename `swq_chemical_parameter_manual_cwc_ap_2021_2025.csv`. Retrieved 2027-01-01T17:42:08.771947+00:00 UTC. SHA-256 `3b6a050078a3c4483f9e3760db13c457193a118db47e9ebd428901a808e3f90d`.
- Dataset ID `4e4c6fcc-6f5a-4a7f-822c-a101581e4767`, resource ID `b984b7a9-958b-4d46-8f6d-02ccbc8afdcf`.
- Agency CWC. State Andhra Pradesh. District labels (11) — ANANTAPUR, CUDDAPAH, EAST GODAVARI, ELURU, GUNTUR, KRISHNA, KURNOOL, NELLORE, PRAKASAM, SRIKAKULAM, VISAKHAPATNAM.
- 22 station labels, 22 label-coordinate combinations, 22 labels with a populated measurement. 1434 rows with coordinate pairs in bounds.
- 1434 rows, 1434 populated. Acquisition timestamps 2021-01-01 to 2025-04-21 across all rows and 2021-01-01 to 2025-04-21 with any measurement. Catalog acquisition is manual, annual. Median interval between distinct recorded days within a label-coordinate combination is 10 days across 1408 intervals.
- Original headers in file order — SlNo, Station, Agency, State LGD Code, State, District LGD Code, District, Tehsil, Block, Village, River, Basin, Tributary, Subtributary, SubSubtributary, Local River, Latitude, Longitude, Data Acquisition Time, Amonia N (mgN/L), Boron (mg/L), Carbonate (mg/L), Calcium (mg/L), Chloride (mg/L), Dissolved oxygen (mg/L), Total Dissolved Solids (mg/L), Fluoride (mg/L), Bicarbonate (mg/L), Potassium (mg/L), Magnesium (mg/L), Sodium (mg/L), Nitrite N+Nitrate N (mgN/L), Potential of Hydrogen (pH), Sulphate (mg/L), Total Phosphorus (mgP/L), Arsenic (mg/L), Total Alkalinity (mg/L as CaCO3), Cadmium (mg/L), Chromium (mg/L), Iron(mg/L), Hardness Calcium (mgCaCO3/L), Mercury(mg/L), Hardness_Magnesium (mg/L as CaCO3), Total Hardness (mgCaCO3/L), Manganese (mg/L), Nitrate N (mgN/L), Nickel (mg/L), Lead (mg/L), Zinc (mg/L), Sodium Adsorption Ratio (%), Nitrate (mg/L), Copper (mg/L).
- Fields containing values — Amonia N (mgN/L), Carbonate (mg/L), Calcium (mg/L), Chloride (mg/L), Dissolved oxygen (mg/L), Total Dissolved Solids (mg/L), Bicarbonate (mg/L), Magnesium (mg/L), Sodium (mg/L), Nitrite N+Nitrate N (mgN/L), Potential of Hydrogen (pH), Sulphate (mg/L), Total Phosphorus (mgP/L), Arsenic (mg/L), Total Alkalinity (mg/L as CaCO3), Cadmium (mg/L), Chromium (mg/L), Iron(mg/L), Hardness Calcium (mgCaCO3/L), Mercury(mg/L), Total Hardness (mgCaCO3/L), Nitrate N (mgN/L), Nickel (mg/L), Lead (mg/L), Zinc (mg/L), Nitrate (mg/L), Copper (mg/L).

## CWC KA chemical

[Surface Water Quality Chemical Parameters CWC Karnataka (2021 - 2025) Manual](https://nwdp.nwic.gov.in/dataset/surface-water-quality-manual-chemical-parameters-andhra-pradesh-central-water-commission-cwc) · [original CSV](https://nwdp.nwic.gov.in/dataset/4e4c6fcc-6f5a-4a7f-822c-a101581e4767/resource/732d5241-c6e9-43cf-a335-cf126e1a6b08/download/swq_chemical_parameter_manual_cwc_ka_2021_2025.csv) · [local file](government_raw/CWC/chemical/swq_chemical_parameter_manual_cwc_ka_2021_2025.csv)

- Original filename `swq_chemical_parameter_manual_cwc_ka_2021_2025.csv`. Retrieved 2027-01-01T17:42:08.363955+00:00 UTC. SHA-256 `d4d094a64ad33e4238c1a2f6dce6fa894a6826721d9b743624154a292b3268c9`.
- Dataset ID `4e4c6fcc-6f5a-4a7f-822c-a101581e4767`, resource ID `732d5241-c6e9-43cf-a335-cf126e1a6b08`.
- Agency CWC. State Karnataka. District labels (23) — Bagalkote, Belgaum, Bellary, Bidar, Bijapur, Chamarajanagara, Chikkamagaluru, Chitradurga, Dakshin Kannada, Davanagere, Hassan, Haveri, Kalaburagi, Kodagu, Mandya, Mysore, Raichur, Ramanagar, Shivamogga, Tumkur, Udupi, Uttara Kannada, Yadgir.
- 44 station labels, 44 label-coordinate combinations, 44 labels with a populated measurement. 2709 rows with coordinate pairs in bounds.
- 2709 rows, 2709 populated. Acquisition timestamps 2021-01-01 to 2025-03-21 across all rows and 2021-01-01 to 2025-03-21 with any measurement. Catalog acquisition is manual, annual. Median interval between distinct recorded days within a label-coordinate combination is 10 days across 2653 intervals.
- Original headers in file order — SlNo, Station, Agency, State LGD Code, State, District LGD Code, District, Tehsil, Block, Village, River, Basin, Tributary, Subtributary, SubSubtributary, Local River, Latitude, Longitude, Data Acquisition Time, Amonia N (mgN/L), Boron (mg/L), Carbonate (mg/L), Calcium (mg/L), Chloride (mg/L), Dissolved oxygen (mg/L), Total Dissolved Solids (mg/L), Fluoride (mg/L), Bicarbonate (mg/L), Potassium (mg/L), Magnesium (mg/L), Sodium (mg/L), Nitrite N+Nitrate N (mgN/L), Potential of Hydrogen (pH), Sulphate (mg/L), Total Phosphorus (mgP/L), Arsenic (mg/L), Total Alkalinity (mg/L as CaCO3), Cadmium (mg/L), Chromium (mg/L), Iron(mg/L), Hardness Calcium (mgCaCO3/L), Mercury(mg/L), Hardness_Magnesium (mg/L as CaCO3), Total Hardness (mgCaCO3/L), Manganese (mg/L), Nitrate N (mgN/L), Nickel (mg/L), Lead (mg/L), Zinc (mg/L), Sodium Adsorption Ratio (%), Nitrate (mg/L), Copper (mg/L).
- Fields containing values — Amonia N (mgN/L), Carbonate (mg/L), Calcium (mg/L), Chloride (mg/L), Dissolved oxygen (mg/L), Total Dissolved Solids (mg/L), Bicarbonate (mg/L), Magnesium (mg/L), Sodium (mg/L), Nitrite N+Nitrate N (mgN/L), Potential of Hydrogen (pH), Sulphate (mg/L), Total Phosphorus (mgP/L), Arsenic (mg/L), Total Alkalinity (mg/L as CaCO3), Cadmium (mg/L), Chromium (mg/L), Iron(mg/L), Hardness Calcium (mgCaCO3/L), Mercury(mg/L), Hardness_Magnesium (mg/L as CaCO3), Total Hardness (mgCaCO3/L), Nitrate N (mgN/L), Nickel (mg/L), Lead (mg/L), Zinc (mg/L), Sodium Adsorption Ratio (%), Nitrate (mg/L), Copper (mg/L).

## CWC AP physical

[Surface Water Quality Physical Parameters CWC Andhra Pradesh (2021 - 2025) Manual](https://nwdp.nwic.gov.in/dataset/surface-water-quality-manual-physical-parameters-central-water-commission-cwc) · [original CSV](https://nwdp.nwic.gov.in/dataset/76963a16-8fce-4459-afd9-ffa6c2455396/resource/3f8f798f-b3e0-4caa-a34e-6ba2ea4d7eb2/download/swq_physical_parameter_manual_cwc_ap_2021_2025.csv) · [local file](government_raw/CWC/physical/swq_physical_parameter_manual_cwc_ap_2021_2025.csv)

- Original filename `swq_physical_parameter_manual_cwc_ap_2021_2025.csv`. Retrieved 2027-01-01T17:42:10.015838+00:00 UTC. SHA-256 `b3afdf80c2d83a415a613b4ac7df9111c21a54a6fbe804949c8d0bdaa670c7c8`.
- Dataset ID `76963a16-8fce-4459-afd9-ffa6c2455396`, resource ID `3f8f798f-b3e0-4caa-a34e-6ba2ea4d7eb2`.
- Agency CWC. State Andhra Pradesh. District labels (11) — ANANTAPUR, CUDDAPAH, EAST GODAVARI, ELURU, GUNTUR, KRISHNA, KURNOOL, NELLORE, PRAKASAM, SRIKAKULAM, VISAKHAPATNAM.
- 23 station labels, 23 label-coordinate combinations, 23 labels with a populated measurement. 1730 rows with coordinate pairs in bounds.
- 1730 rows, 1730 populated. Acquisition timestamps 2021-01-01 to 2025-04-21 across all rows and 2021-01-01 to 2025-04-21 with any measurement. Catalog acquisition is manual, monthly. Median interval between distinct recorded days within a label-coordinate combination is 10 days across 1703 intervals.
- Original headers in file order — SlNo, Station, Agency, State LGD Code, State, District LGD Code, District, Tehsil, Block, Village, River, Basin, Tributary, Subtributary, SubSubtributary, Local River, Latitude, Longitude, Data Acquisition Time, Electric Conductivity (μS/cm), Colour, Odour, Turbidity (NTU), Temperature (ºC), Total Solids (mg/L).
- Fields containing values — Electric Conductivity (μS/cm), Colour, Odour, Turbidity (NTU), Temperature (ºC).

## CWC KA physical

[Surface Water Quality Physical Parameters CWC Karnataka (2021 - 2025) Manual](https://nwdp.nwic.gov.in/dataset/surface-water-quality-manual-physical-parameters-central-water-commission-cwc) · [original CSV](https://nwdp.nwic.gov.in/dataset/76963a16-8fce-4459-afd9-ffa6c2455396/resource/ff1ca632-16bf-4733-b63c-29144c235637/download/swq_physical_parameter_manual_cwc_ka_2021_2025.csv) · [local file](government_raw/CWC/physical/swq_physical_parameter_manual_cwc_ka_2021_2025.csv)

- Original filename `swq_physical_parameter_manual_cwc_ka_2021_2025.csv`. Retrieved 2027-01-01T17:42:09.580579+00:00 UTC. SHA-256 `819bde7b2f17e7981a6ce766b38d0adc8894878ee4b2a8130e191fbd13caf44e`.
- Dataset ID `76963a16-8fce-4459-afd9-ffa6c2455396`, resource ID `ff1ca632-16bf-4733-b63c-29144c235637`.
- Agency CWC. State Karnataka. District labels (22) — Bagalkote, Belgaum, Bellary, Bidar, Chamarajanagara, Chikkamagaluru, Chitradurga, Dakshin Kannada, Davanagere, Hassan, Haveri, Kalaburagi, Kodagu, Mandya, Mysore, Raichur, Ramanagar, Shivamogga, Tumkur, Udupi, Uttara Kannada, Yadgir.
- 43 station labels, 43 label-coordinate combinations, 43 labels with a populated measurement. 2888 rows with coordinate pairs in bounds.
- 2888 rows, 2888 populated. Acquisition timestamps 2021-01-01 to 2025-03-21 across all rows and 2021-01-01 to 2025-03-21 with any measurement. Catalog acquisition is manual, monthly. Median interval between distinct recorded days within a label-coordinate combination is 10 days across 2831 intervals.
- Original headers in file order — SlNo, Station, Agency, State LGD Code, State, District LGD Code, District, Tehsil, Block, Village, River, Basin, Tributary, Subtributary, SubSubtributary, Local River, Latitude, Longitude, Data Acquisition Time, Electric Conductivity (μS/cm), Colour, Odour, Turbidity (NTU), Temperature (ºC), Total Solids (mg/L).
- Fields containing values — Electric Conductivity (μS/cm), Colour, Odour, Turbidity (NTU), Temperature (ºC), Total Solids (mg/L).

