# NWDP access feasibility · 1 January 2027

Source credit — CPCB, CWC, CGWB and National Water Informatics Centre, Ministry of Jal Shakti. The [official directory](https://nwdp.nwic.gov.in/dataset_api/home_api_page) lists all eight manual collections under Quality. The [resource inventory](GOVERNMENT_DATA_INVENTORY.md) provides the original CSV links and resource identifiers. The national catalog counts below count download links, including different states and period partitions. They do not measure populated station coverage.


|Collection|National CSV links|Catalog cadence|Catalog last update|Format|
|---|---|---|---|---|
|[CGWB chemical](https://nwdp.nwic.gov.in/dataset/ground-water-quality-manual-chemical-parameters-cgwb-f-gfg)|62|annual|2027-01-01T00:25:54+0000|CSV downloaded, API listed|
|[CGWB physical](https://nwdp.nwic.gov.in/dataset/ground-water-quality-manual-physical-parameters-cgwb)|62|annual|2027-01-01T00:26:45+0000|CSV downloaded, API listed|
|[CPCB biological](https://nwdp.nwic.gov.in/dataset/surface-water-quality-manual-biological-parameters-cpcb)|105|monthly|2027-01-01T00:41:37+0000|CSV downloaded, API listed|
|[CPCB chemical](https://nwdp.nwic.gov.in/dataset/surface-water-quality-manual-chemical-parameters-cpcb)|106|annual|2027-01-01T00:43:26+0000|CSV downloaded, API listed|
|[CPCB physical](https://nwdp.nwic.gov.in/dataset/surface-water-quality-manual-physical-parameters-cpcb)|104|monthly|2027-01-01T00:45:12+0000|CSV downloaded, API listed|
|[CWC biological](https://nwdp.nwic.gov.in/dataset/surface-water-quality-manual-biological-parameters-cwc)|82|monthly|2027-01-01T00:42:21+0000|CSV downloaded, API listed|
|[CWC chemical](https://nwdp.nwic.gov.in/dataset/surface-water-quality-manual-chemical-parameters-andhra-pradesh-central-water-commission-cwc)|85|annual|2027-01-01T00:44:12+0000|CSV downloaded, API listed|
|[CWC physical](https://nwdp.nwic.gov.in/dataset/surface-water-quality-manual-physical-parameters-central-water-commission-cwc)|86|monthly|2027-01-01T00:46:00+0000|CSV downloaded, API listed|

## Read-only verification

The [official CWC Andhra Pradesh filter](https://nwdp.nwic.gov.in/dataset_api/api_page?resource_id=3f8f798f-b3e0-4caa-a34e-6ba2ea4d7eb2) offered JSON, XML and CSV. Selecting CWC, Andhra Pradesh, CUDDAPAH, 2 January 2021 through 2 January 2021 returned four JSON records. Despite the form's POST label, the observed browser request was GET to https://nwdp.nwic.gov.in/api/3/action/datastore_search. One-row JSON GETs using the published resource UUID and limit=1 succeeded for all 16 resources with no credentials, cookies or key supplied. CSV downloads also needed no credentials. XML was offered in the inspected form but was not tested. API totals are response metadata, not a count from downloading every page. Header comparisons omit the internal _id.


|One-row JSON query|CSV rows|API total|API minus CSV|Different API headers|
|---|---|---|---|---|
|[CGWB AP chemical](https://nwdp.nwic.gov.in/api/3/action/datastore_search?resource_id=7b9cc751-839d-412d-b0e8-44b98c1b43aa&limit=1)|10950|4|-10946|Electric Conductivity (I 1/4 S/cm)|
|[CGWB KA chemical](https://nwdp.nwic.gov.in/api/3/action/datastore_search?resource_id=cc81aa13-9628-4f64-aab7-7b414282a9fa&limit=1)|13007|13007|0|Electric Conductivity (I 1/4 S/cm)|
|[CGWB AP physical](https://nwdp.nwic.gov.in/api/3/action/datastore_search?resource_id=1fb29854-4ed9-482a-938b-20d603a1dddb&limit=1)|9961|9961|0|Temperature (AoC)|
|[CGWB KA physical](https://nwdp.nwic.gov.in/api/3/action/datastore_search?resource_id=03b7503d-fe91-497a-8900-65e5011a6221&limit=1)|10664|10664|0|Temperature (AoC)|
|[CPCB AP biological](https://nwdp.nwic.gov.in/api/3/action/datastore_search?resource_id=e33a7208-99ba-46fb-ad26-bb4f30527a37&limit=1)|1811|1704|-107|same|
|[CPCB KA biological](https://nwdp.nwic.gov.in/api/3/action/datastore_search?resource_id=49e2be45-6e31-4c11-8f95-a901186f29d7&limit=1)|3019|3019|0|same|
|[CPCB AP chemical](https://nwdp.nwic.gov.in/api/3/action/datastore_search?resource_id=497ebfa5-5fb7-4958-91e7-822a2d908999&limit=1)|1829|1829|0|same|
|[CPCB KA chemical](https://nwdp.nwic.gov.in/api/3/action/datastore_search?resource_id=5253f62c-ea7d-4012-a005-9044a36726ca&limit=1)|3019|3019|0|same|
|[CPCB AP physical](https://nwdp.nwic.gov.in/api/3/action/datastore_search?resource_id=5b6b9c20-0af6-4af4-bb0c-16cb7d40b10e&limit=1)|1393|1319|-74|Electric Conductivity (mS/cm), Temperature (oC)|
|[CPCB KA physical](https://nwdp.nwic.gov.in/api/3/action/datastore_search?resource_id=fc936b2d-a0ae-4d71-8bc6-ca95f99ee7dd&limit=1)|2115|2115|0|Electric Conductivity (mS/cm), Temperature (oC)|
|[CWC AP biological](https://nwdp.nwic.gov.in/api/3/action/datastore_search?resource_id=2539e18d-8aaf-4b4e-a459-b3a4a2a4a05d&limit=1)|1377|1377|0|same|
|[CWC KA biological](https://nwdp.nwic.gov.in/api/3/action/datastore_search?resource_id=e7f3c310-f767-4715-ad63-0ff89b6f0977&limit=1)|2678|2678|0|same|
|[CWC AP chemical](https://nwdp.nwic.gov.in/api/3/action/datastore_search?resource_id=b984b7a9-958b-4d46-8f6d-02ccbc8afdcf&limit=1)|1434|1434|0|same|
|[CWC KA chemical](https://nwdp.nwic.gov.in/api/3/action/datastore_search?resource_id=732d5241-c6e9-43cf-a335-cf126e1a6b08&limit=1)|2709|2709|0|same|
|[CWC AP physical](https://nwdp.nwic.gov.in/api/3/action/datastore_search?resource_id=3f8f798f-b3e0-4caa-a34e-6ba2ea4d7eb2&limit=1)|1730|1730|0|Electric Conductivity (mS/cm), Temperature (oC)|
|[CWC KA physical](https://nwdp.nwic.gov.in/api/3/action/datastore_search?resource_id=ff1ca632-16bf-4733-b63c-29144c235637&limit=1)|2888|2888|0|Electric Conductivity (mS/cm), Temperature (oC)|

## Decision

Use the preserved CSVs as this pilot's historical evidence. Do not concatenate API and CSV data. For the three AP differences, repeat queries at offset 0 reported non-estimated totals and offset equal to total returned no records. The reason for the differences is unknown. Even equal totals do not prove row identity.

The CWC AP physical CSV contains 714.4 μS/cm for Alladupalli at 02-01-2021 08:00. The filtered JSON displays 714.4 under mS/cm. The scales differ by 1,000. CGWB's JSON header I 1/4 S/cm is also inconsistent with the original μS/cm. JSON temperature keys use AoC or oC instead of ºC. Preserve source-specific headers. Do not infer conversions until the publisher clarifies these cases.

Catalog update times describe metadata. No guaranteed refresh interval, bulk access allowance, rate limit or service availability was confirmed. Sampling intervals vary by station and resource. These are historical observations. For any later scheduled integration, confirm applicable limits with NWIC, enforce bounded pagination, retry conservatively, retain immutable revisions and compare counts, identifiers and units before publication. Keep the CSV fallback. No recurring download job was configured.

The [NWDP copyright policy](https://nwdp.nwic.gov.in/footer/copyrightPolicy) requires accurate, non-misleading use and prominent source acknowledgement for publication. Explicitly third-party material requires separate authorization. Check resource-specific terms before distributing raw copies. Public read access alone does not settle automated redistribution rights.
