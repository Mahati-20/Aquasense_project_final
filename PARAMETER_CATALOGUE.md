# Parameter catalogue · NWDP pilot

[Source files and attribution](GOVERNMENT_DATA_INVENTORY.md). 46 unique source measurement headers, 41 populated at least once. Counts include every nonblank source cell, including review flags. Zero means a supplied column was empty. A dash means no column. Counts are across both states, with individual state counts in [the quality report](DATA_QUALITY_REPORT.md).

CPCB and CWC are surface water. CGWB is groundwater. V1 column compatibility refers to the measured concept only. Header mapping would still be required. No source or unit has been changed.

## Biological resource · oxygen demand

|Verbatim header|Unit or basis|CPCB|CWC|CGWB|V1|
|---|---|---|---|---|---|
|Biochemical Oxygen Demand (mg/L)|mg/L|4608|4042|—|no|
|Chemical Oxygen Demand (mg/L)|mg/L|0|0|—|no|

## Chemical

|Verbatim header|Unit or basis|CPCB|CWC|CGWB|V1|
|---|---|---|---|---|---|
|Amonia N (mgN/L)|mgN/L|2396|1653|—|no|
|Bicarbonate (mg/L)|mg/L|0|4126|16514|no|
|Boron (mg/L)|mg/L|0|0|—|no|
|Calcium (mg/L)|mg/L|0|4126|16229|no|
|Carbonate (mg/L)|mg/L|0|4118|10737|no|
|Chloride (mg/L)|mg/L|95|4076|22733|no|
|Dissolved oxygen (mg/L)|mg/L|4366|3639|—|yes|
|Fluoride (mg/L)|mg/L|0|0|0|no|
|Hardness Calcium (mgCaCO3/L)|mgCaCO3/L|95|1128|—|no|
|Hardness_Magnesium (mg/L as CaCO3)|mg/L as CaCO3|95|1117|—|no|
|Magnesium (mg/L)|mg/L|0|4126|16310|no|
|Nitrate (mg/L)|mg/L|0|123|—|no|
|Nitrate N (mgN/L)|mgN/L|91|2702|0|no|
|Nitrite N+Nitrate N (mgN/L)|mgN/L|0|3874|—|no|
|Potassium (mg/L)|mg/L|0|0|0|no|
|Potential of Hydrogen (pH)|pH scale|4815|4006|21597|yes|
|Sodium (mg/L)|mg/L|0|4092|16121|no|
|Sodium Adsorption Ratio (%)|%|1014|3|—|no|
|Sulphate (mg/L)|mg/L|0|4108|13495|no|
|Total Alkalinity (mg/L as CaCO3)|mg/L as CaCO3|95|2135|9894|no|
|Total Dissolved Solids (mg/L)|mg/L|95|4105|3781|no|
|Total Hardness (mgCaCO3/L)|mgCaCO3/L|95|2179|15168|no|
|Total Phosphorus (mgP/L)|mgP/L|0|6|—|no|

## Groundwater-specific chemistry in these files

|Verbatim header|Unit or basis|CPCB|CWC|CGWB|V1|
|---|---|---|---|---|---|
|Phosphate(mg/L)|mg/L|—|—|764|no|
|Silica(mg/L)|mg/L|—|—|3850|no|

## Heavy metals and trace elements including metalloids

|Verbatim header|Unit or basis|CPCB|CWC|CGWB|V1|
|---|---|---|---|---|---|
|Arsenic (mg/L)|mg/L|27|760|1077|no|
|Cadmium (mg/L)|mg/L|14|937|0|no|
|Chromium (mg/L)|mg/L|36|937|0|no|
|Copper (mg/L)|mg/L|0|1021|0|no|
|Iron(mg/L)|mg/L|65|936|2329|no|
|Lead (mg/L)|mg/L|12|926|0|no|
|Manganese (mg/L)|mg/L|0|0|0|no|
|Mercury(mg/L)|mg/L|11|710|—|no|
|Nickel (mg/L)|mg/L|54|926|0|no|
|Uranium(mg/L)|mg/L|—|—|816|no|
|Zinc (mg/L)|mg/L|65|1013|0|no|

## Microbiological

|Verbatim header|Unit or basis|CPCB|CWC|CGWB|V1|
|---|---|---|---|---|---|
|Fecal Coliform (MPN/100mL)|MPN/100mL|1725|2533|—|no|
|Total Coliform (MPN/100mL)|MPN/100mL|2749|2534|—|no|

## Physical and physicochemical

|Verbatim header|Unit or basis|CPCB|CWC|CGWB|V1|
|---|---|---|---|---|---|
|Colour|not stated|240|4334|—|no|
|Electric Conductivity (μS/cm)|μS/cm|2876|4291|23571|yes|
|Odour|not stated|98|4313|—|no|
|Temperature (ºC)|ºC|0|4497|5|yes|
|Total Solids (mg/L)|mg/L|0|8|—|no|
|Turbidity (NTU)|NTU|69|3956|100|yes|

**CPCB only** — none.

**CWC only** — Copper (mg/L), Nitrate (mg/L), Nitrite N+Nitrate N (mgN/L), Total Phosphorus (mgP/L), Total Solids (mg/L).

**CGWB only** — Phosphate(mg/L), Silica(mg/L), Uranium(mg/L).

**All three** — Arsenic (mg/L), Chloride (mg/L), Electric Conductivity (μS/cm), Iron(mg/L), Potential of Hydrogen (pH), Total Alkalinity (mg/L as CaCO3), Total Dissolved Solids (mg/L), Total Hardness (mgCaCO3/L), Turbidity (NTU).

**Empty everywhere** — Boron (mg/L), Chemical Oxygen Demand (mg/L), Fluoride (mg/L), Manganese (mg/L), Potassium (mg/L).

## Interpretation

Retain the source spelling Amonia N. Nitrogen as N (mgN/L), combined nitrite plus nitrate as N, and nitrate (mg/L) are distinct. Phosphorus as P differs from phosphate. Distinguish hardness expressed as CaCO3 from elemental calcium or magnesium. Confirm the unusual percent notation on Sodium Adsorption Ratio before interpretation. Confirm uranium reporting units with the producer. Preserve µ/μ and º/° source spellings. Conductivity is not TDS. Colour and Odour have no stated unit. BOD requires method and incubation details, COD is a chemical test listed in a biological file, and total and fecal coliform cannot substitute for one another. Agency exclusivity applies only to these downloaded partitions. A column's presence never guarantees a reading at any given station.

## Cross-format warning

The CSVs use μS/cm for conductivity. Surface-water JSON uses mS/cm and groundwater JSON uses a garbled label. Temperature headers also vary. Do not scale or combine results automatically. Three API totals differ from their CSV equivalents. See the [per-resource API checks](API_FEASIBILITY_REPORT.md).
