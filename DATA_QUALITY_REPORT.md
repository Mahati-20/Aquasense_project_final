# Phase 1 data quality · NWDP pilot

See [source inventory and attribution](GOVERNMENT_DATA_INVENTORY.md). All 16 CSV hashes matched their acquisition manifests. All rows passed CSV width checks. Original bytes, numerical spelling, missing cells and timestamps are preserved.

## Results

- 753,980 of 1,069,088 measurement cells were blank (70.526%). Blank means empty or whitespace, excluding the first 19 metadata fields. Zeros count as present. This describes sparsity of supplied columns, not laboratory failure rates. Percentages are rounded only for display.
- 21,071 rows have no populated measurement. Only 9 AP and 96 KA groundwater physical rows contain a value. Use populated coverage when assessing feasibility.
- No repeated full rows or exact repeats after excluding SlNo within a file. The event-key test counts additional rows sharing Station, Latitude, Longitude and Data Acquisition Time. Both AP groundwater files contain three extra rows on these keys. For example Eluru III chemical rows 2558 and 2559 show pH 7.9 and 8.4. Retain both pending source review. Matching keys across parameter families are not proof of the same sample.
- AP groundwater has 118 blank coordinate pairs per file. Bounds checks do not validate location accuracy. Multiple coordinate pairs can share names. No coordinate was inferred.
- All acquisition timestamps parse as day-month-year plus hours and minutes. Midnight and repeated dates do not establish collection precision. Compare source cadence with the observed intervals in the inventory.
- 123 review flags below. Numeric checks cover finite decimal syntax, negative non-temperature results and pH outside V1's 0–14 intake bounds. Colour and odour are descriptive. These checks cannot establish laboratory validity. Retain negative traces, malformed strings and outliers exactly. Do not split concatenated values, fill blanks, automatically zero tiny negatives or discard records.
- No same-name header unit variation was identified. Nitrate bases, hardness conventions and other incompatible measurements are discussed in the [catalogue](PARAMETER_CATALOGUE.md). No unit conversions were performed.


|Resource|Blank %|Blank cells|Cells|Empty rows|Full duplicates|Excluding SlNo|Event repeats|Valid coordinate pairs|Bad dates|Flags|
|---|---|---|---|---|---|---|---|---|---|---|
|CGWB AP chemical|64.275%|190028|295650|2|0|0|3|10832|0|0|
|CGWB KA chemical|74.554%|261825|351189|0|0|0|0|13007|0|118|
|CGWB AP physical|99.955%|19913|19922|9952|0|0|3|9843|0|0|
|CGWB KA physical|99.550%|21232|21328|10568|0|0|0|10664|0|0|
|CPCB AP biological|52.733%|3820|7244|28|0|0|0|1811|0|0|
|CPCB KA biological|53.147%|6418|12076|3|0|0|0|3019|0|0|
|CPCB AP chemical|90.584%|54674|60357|28|0|0|0|1829|0|0|
|CPCB KA chemical|92.118%|91774|99627|3|0|0|0|3019|0|3|
|CPCB AP physical|82.400%|6887|8358|177|0|0|0|1393|0|0|
|CPCB KA physical|85.721%|10878|12690|310|0|0|0|2115|0|0|
|CWC AP biological|58.987%|3249|5508|0|0|0|0|1377|0|0|
|CWC KA biological|36.053%|3862|10712|0|0|0|0|2678|0|1|
|CWC AP chemical|57.212%|27074|47322|0|0|0|0|1434|0|0|
|CWC KA chemical|51.497%|46037|89397|0|0|0|0|2709|0|1|
|CWC AP physical|23.102%|2398|10380|0|0|0|0|1730|0|0|
|CWC KA physical|22.570%|3911|17328|0|0|0|0|2888|0|0|

## Flagged source cells

|Resource|SlNo|Station|Source timestamp|Field|Raw string|Review reason|
|---|---|---|---|---|---|---|
|CGWB KA chemical|182|Alaguda|30-05-2019 08:00|Silica(mg/L)|-0.0033340733|Negative concentration or count|
|CGWB KA chemical|183|Alaguda|30-05-2020 08:00|Silica(mg/L)|-0.0033340733|Negative concentration or count|
|CGWB KA chemical|473|Anemall|30-05-2019 08:00|Silica(mg/L)|-0.0022261925|Negative concentration or count|
|CGWB KA chemical|474|Anemall|30-05-2020 08:00|Silica(mg/L)|-0.0022261925|Negative concentration or count|
|CGWB KA chemical|985|Badakanakoppalu|30-05-2019 08:00|Silica(mg/L)|-0.0020974972|Negative concentration or count|
|CGWB KA chemical|986|Badakanakoppalu|30-05-2020 08:00|Silica(mg/L)|-0.0020974972|Negative concentration or count|
|CGWB KA chemical|1112|Bailhongal|30-05-2019 08:00|Silica(mg/L)|-0.0017509371|Negative concentration or count|
|CGWB KA chemical|1113|Bailhongal|30-05-2020 08:00|Silica(mg/L)|-0.0017509371|Negative concentration or count|
|CGWB KA chemical|1502|Basavanagudi|30-05-2019 08:00|Silica(mg/L)|-0.0019741945|Negative concentration or count|
|CGWB KA chemical|1503|Basavanagudi|30-05-2020 08:00|Silica(mg/L)|-0.0019741945|Negative concentration or count|
|CGWB KA chemical|1566|Bastwad|30-05-2019 08:00|Silica(mg/L)|-0.0016216558|Negative concentration or count|
|CGWB KA chemical|1567|Bastwad|30-05-2020 08:00|Silica(mg/L)|-0.0016216558|Negative concentration or count|
|CGWB KA chemical|1662|Bekud|30-05-2019 08:00|Silica(mg/L)|-0.0031981089|Negative concentration or count|
|CGWB KA chemical|1663|Bekud|30-05-2020 08:00|Silica(mg/L)|-0.0031981089|Negative concentration or count|
|CGWB KA chemical|1767|Bellad Bagewadi|30-05-2019 08:00|Silica(mg/L)|-0.0013013802|Negative concentration or count|
|CGWB KA chemical|1768|Bellad Bagewadi|30-05-2020 08:00|Silica(mg/L)|-0.0013013802|Negative concentration or count|
|CGWB KA chemical|1897|Bevinahalli|30-05-2019 08:00|Silica(mg/L)|-0.0027208938|Negative concentration or count|
|CGWB KA chemical|1898|Bevinahalli|30-05-2020 08:00|Silica(mg/L)|-0.0027208938|Negative concentration or count|
|CGWB KA chemical|2331|Budikote|30-05-2019 08:00|Silica(mg/L)|-0.0029331432|Negative concentration or count|
|CGWB KA chemical|2332|Budikote|30-05-2020 08:00|Silica(mg/L)|-0.0029331432|Negative concentration or count|
|CGWB KA chemical|2335|Budikunte|30-05-2019 08:00|Silica(mg/L)|-0.00068359333|Negative concentration or count|
|CGWB KA chemical|2336|Budikunte|30-05-2020 08:00|Silica(mg/L)|-0.00068359333|Negative concentration or count|
|CGWB KA chemical|2534|Chattahalli|30-05-2019 08:00|Silica(mg/L)|-0.0021598563|Negative concentration or count|
|CGWB KA chemical|2535|Chattahalli|30-05-2020 08:00|Silica(mg/L)|-0.0021598563|Negative concentration or count|
|CGWB KA chemical|2661|Chikkanandi|30-05-2019 08:00|Silica(mg/L)|-0.00056432275|Negative concentration or count|
|CGWB KA chemical|2662|Chikkanandi|30-05-2020 08:00|Silica(mg/L)|-0.00056432275|Negative concentration or count|
|CGWB KA chemical|3078|Deveerammanahalli|30-05-2019 08:00|Silica(mg/L)|-0.0037391754|Negative concentration or count|
|CGWB KA chemical|3079|Deveerammanahalli|30-05-2020 08:00|Silica(mg/L)|-0.0037391754|Negative concentration or count|
|CGWB KA chemical|3333|Examba|30-05-2019 08:00|Silica(mg/L)|-0.002542845|Negative concentration or count|
|CGWB KA chemical|3334|Examba|30-05-2020 08:00|Silica(mg/L)|-0.002542845|Negative concentration or count|
|CGWB KA chemical|3424|Galatga|30-05-2019 08:00|Silica(mg/L)|-0.002045838|Negative concentration or count|
|CGWB KA chemical|3425|Galatga|30-05-2020 08:00|Silica(mg/L)|-0.002045838|Negative concentration or count|
|CGWB KA chemical|3585|Ghodageri|30-05-2019 08:00|Silica(mg/L)|-0.004091898|Negative concentration or count|
|CGWB KA chemical|3586|Ghodageri|30-05-2020 08:00|Silica(mg/L)|-0.004091898|Negative concentration or count|
|CGWB KA chemical|3631|Godachi|30-05-2019 08:00|Silica(mg/L)|-0.004287746|Negative concentration or count|
|CGWB KA chemical|3632|Godachi|30-05-2020 08:00|Silica(mg/L)|-0.004287746|Negative concentration or count|
|CGWB KA chemical|3824|Gotur|30-05-2019 08:00|Silica(mg/L)|-0.0011114071|Negative concentration or count|
|CGWB KA chemical|3825|Gotur|30-05-2020 08:00|Silica(mg/L)|-0.0011114071|Negative concentration or count|
|CGWB KA chemical|4048|Gunji|30-05-2019 08:00|Silica(mg/L)|-0.0014227236|Negative concentration or count|
|CGWB KA chemical|4049|Gunji|30-05-2020 08:00|Silica(mg/L)|-0.0014227236|Negative concentration or count|
|CGWB KA chemical|4126|Halaga|30-05-2019 08:00|Silica(mg/L)|-0.0015707068|Negative concentration or count|
|CGWB KA chemical|4127|Halaga|30-05-2020 08:00|Silica(mg/L)|-0.0015707068|Negative concentration or count|
|CGWB KA chemical|4270|Hallakki|30-05-2019 08:00|Silica(mg/L)|-0.0043453607|Negative concentration or count|
|CGWB KA chemical|4271|Hallakki|30-05-2020 08:00|Silica(mg/L)|-0.0043453607|Negative concentration or count|
|CGWB KA chemical|4309|Halyal1|30-05-2019 08:00|Silica(mg/L)|-0.0022570414|Negative concentration or count|
|CGWB KA chemical|4310|Halyal1|30-05-2020 08:00|Silica(mg/L)|-0.0022570414|Negative concentration or count|
|CGWB KA chemical|4581|Harlakudi|30-05-2019 08:00|Silica(mg/L)|-0.0009885164|Negative concentration or count|
|CGWB KA chemical|4582|Harlakudi|30-05-2020 08:00|Silica(mg/L)|-0.0009885164|Negative concentration or count|
|CGWB KA chemical|5142|Hosapatna|30-05-2019 08:00|Silica(mg/L)|-0.0018404793|Negative concentration or count|
|CGWB KA chemical|5143|Hosapatna|30-05-2020 08:00|Silica(mg/L)|-0.0018404793|Negative concentration or count|
|CGWB KA chemical|5213|Hsr Layout|30-05-2019 08:00|Silica(mg/L)|-0.00037462212|Negative concentration or count|
|CGWB KA chemical|5214|Hsr Layout|30-05-2020 08:00|Silica(mg/L)|-0.00037462212|Negative concentration or count|
|CGWB KA chemical|5784|Jayapura|30-05-2019 08:00|Silica(mg/L)|-0.00015934174|Negative concentration or count|
|CGWB KA chemical|5785|Jayapura|30-05-2020 08:00|Silica(mg/L)|-0.00015934174|Negative concentration or count|
|CGWB KA chemical|5981|Kahalli|30-05-2019 08:00|Silica(mg/L)|-0.004780632|Negative concentration or count|
|CGWB KA chemical|5982|Kahalli|30-05-2020 08:00|Silica(mg/L)|-0.004780632|Negative concentration or count|
|CGWB KA chemical|6174|Kallahallimandya|30-05-2019 08:00|Silica(mg/L)|-0.00037774674|Negative concentration or count|
|CGWB KA chemical|6175|Kallahallimandya|30-05-2020 08:00|Silica(mg/L)|-0.00037774674|Negative concentration or count|
|CGWB KA chemical|6784|Kethupura|30-05-2019 08:00|Silica(mg/L)|-0.0005298459|Negative concentration or count|
|CGWB KA chemical|6785|Kethupura|30-05-2020 08:00|Silica(mg/L)|-0.0005298459|Negative concentration or count|
|CGWB KA chemical|6799|Khanagaon|30-05-2019 08:00|Silica(mg/L)|-0.0020085357|Negative concentration or count|
|CGWB KA chemical|6800|Khanagaon|30-05-2020 08:00|Silica(mg/L)|-0.0020085357|Negative concentration or count|
|CGWB KA chemical|6843|Khotanatti|30-05-2019 08:00|Silica(mg/L)|-0.0037074739|Negative concentration or count|
|CGWB KA chemical|6844|Khotanatti|30-05-2020 08:00|Silica(mg/L)|-0.0037074739|Negative concentration or count|
|CGWB KA chemical|7159|Koppa1|30-05-2019 08:00|Silica(mg/L)|-0.00046092784|Negative concentration or count|
|CGWB KA chemical|7160|Koppa1|30-05-2020 08:00|Silica(mg/L)|-0.00046092784|Negative concentration or count|
|CGWB KA chemical|7292|Krishnarajanagara1|30-05-2019 08:00|Silica(mg/L)|-0.00044489838|Negative concentration or count|
|CGWB KA chemical|7293|Krishnarajanagara1|30-05-2020 08:00|Silica(mg/L)|-0.00044489838|Negative concentration or count|
|CGWB KA chemical|7360|Kuduchi|30-05-2019 08:00|Silica(mg/L)|-0.001733258|Negative concentration or count|
|CGWB KA chemical|7361|Kuduchi|30-05-2020 08:00|Silica(mg/L)|-0.001733258|Negative concentration or count|
|CGWB KA chemical|8144|Malagalu|30-05-2019 08:00|Silica(mg/L)|-0.0016957715|Negative concentration or count|
|CGWB KA chemical|8145|Malagalu|30-05-2020 08:00|Silica(mg/L)|-0.0016957715|Negative concentration or count|
|CGWB KA chemical|8242|Mallasandra|30-05-2019 08:00|Silica(mg/L)|-0.0007608422|Negative concentration or count|
|CGWB KA chemical|8243|Mallasandra|30-05-2020 08:00|Silica(mg/L)|-0.0007608422|Negative concentration or count|
|CGWB KA chemical|8405|Mangsuli|30-05-2019 08:00|Silica(mg/L)|-0.0031375051|Negative concentration or count|
|CGWB KA chemical|8406|Mangsuli|30-05-2020 08:00|Silica(mg/L)|-0.0031375051|Negative concentration or count|
|CGWB KA chemical|8619|Mayagowdanahalli|30-05-2019 08:00|Silica(mg/L)|-0.00010201177|Negative concentration or count|
|CGWB KA chemical|8620|Mayagowdanahalli|30-05-2020 08:00|Silica(mg/L)|-0.00010201177|Negative concentration or count|
|CGWB KA chemical|8777|Mole|30-05-2019 08:00|Silica(mg/L)|-0.0014498893|Negative concentration or count|
|CGWB KA chemical|8778|Mole|30-05-2020 08:00|Silica(mg/L)|-0.0014498893|Negative concentration or count|
|CGWB KA chemical|9215|Naganur|30-05-2019 08:00|Silica(mg/L)|-0.00282379|Negative concentration or count|
|CGWB KA chemical|9216|Naganur|30-05-2020 08:00|Silica(mg/L)|-0.00282379|Negative concentration or count|
|CGWB KA chemical|9225|Nagarbetta|30-05-2019 08:00|Silica(mg/L)|-0.0015197337|Negative concentration or count|
|CGWB KA chemical|9226|Nagarbetta|30-05-2020 08:00|Silica(mg/L)|-0.0015197337|Negative concentration or count|
|CGWB KA chemical|9819|Nirna|30-05-2019 08:00|Silica(mg/L)|-0.0028761863|Negative concentration or count|
|CGWB KA chemical|9820|Nirna|30-05-2020 08:00|Silica(mg/L)|-0.0028761863|Negative concentration or count|
|CGWB KA chemical|9980|Parsanahalli|30-05-2019 08:00|Silica(mg/L)|-0.0023753727|Negative concentration or count|
|CGWB KA chemical|9981|Parsanahalli|30-05-2020 08:00|Silica(mg/L)|-0.0023753727|Negative concentration or count|
|CGWB KA chemical|10667|Sangankeri|30-05-2019 08:00|Silica(mg/L)|-0.0016431637|Negative concentration or count|
|CGWB KA chemical|10668|Sangankeri|30-05-2020 08:00|Silica(mg/L)|-0.0016431637|Negative concentration or count|
|CGWB KA chemical|10694|Sankeshwar|30-05-2019 08:00|Silica(mg/L)|-0.0025964105|Negative concentration or count|
|CGWB KA chemical|10695|Sankeshwar|30-05-2020 08:00|Silica(mg/L)|-0.0025964105|Negative concentration or count|
|CGWB KA chemical|10872|Seegodu|30-05-2019 08:00|Silica(mg/L)|-0.0018226658|Negative concentration or count|
|CGWB KA chemical|10873|Seegodu|30-05-2020 08:00|Silica(mg/L)|-0.0018226658|Negative concentration or count|
|CGWB KA chemical|11173|Shivapura|30-05-2019 08:00|Silica(mg/L)|-0.000120165|Negative concentration or count|
|CGWB KA chemical|11174|Shivapura|30-05-2020 08:00|Silica(mg/L)|-0.000120165|Negative concentration or count|
|CGWB KA chemical|11244|Siddalingapura|30-05-2019 08:00|Silica(mg/L)|-0.0007113642|Negative concentration or count|
|CGWB KA chemical|11245|Siddalingapura|30-05-2020 08:00|Silica(mg/L)|-0.0007113642|Negative concentration or count|
|CGWB KA chemical|11504|Sona|30-05-2019 08:00|Silica(mg/L)|-0.003487529|Negative concentration or count|
|CGWB KA chemical|11505|Sona|30-05-2020 08:00|Silica(mg/L)|-0.003487529|Negative concentration or count|
|CGWB KA chemical|11687|Sulebhavi|30-05-2019 08:00|Silica(mg/L)|-0.0015534555|Negative concentration or count|
|CGWB KA chemical|11688|Sulebhavi|30-05-2020 08:00|Silica(mg/L)|-0.0015534555|Negative concentration or count|
|CGWB KA chemical|11750|Suntikoppa|30-05-2019 08:00|Silica(mg/L)|-0.00089316635|Negative concentration or count|
|CGWB KA chemical|11751|Suntikoppa|30-05-2020 08:00|Silica(mg/L)|-0.00089316635|Negative concentration or count|
|CGWB KA chemical|12146|Titimathi|30-05-2019 08:00|Silica(mg/L)|-0.004427358|Negative concentration or count|
|CGWB KA chemical|12147|Titimathi|30-05-2020 08:00|Silica(mg/L)|-0.004427358|Negative concentration or count|
|CGWB KA chemical|12181|T.Settigere|30-05-2019 08:00|Silica(mg/L)|-0.0037580743|Negative concentration or count|
|CGWB KA chemical|12182|T.Settigere|30-05-2020 08:00|Silica(mg/L)|-0.0037580743|Negative concentration or count|
|CGWB KA chemical|12483|Vadagere|30-05-2019 08:00|Silica(mg/L)|-0.00062842347|Negative concentration or count|
|CGWB KA chemical|12484|Vadagere|30-05-2020 08:00|Silica(mg/L)|-0.00062842347|Negative concentration or count|
|CGWB KA chemical|12597|Vasanthpura|30-05-2019 08:00|Silica(mg/L)|-0.0024214466|Negative concentration or count|
|CGWB KA chemical|12598|Vasanthpura|30-05-2020 08:00|Silica(mg/L)|-0.0024214466|Negative concentration or count|
|CGWB KA chemical|12839|Yebaratti|30-05-2019 08:00|Silica(mg/L)|-0.0015599794|Negative concentration or count|
|CGWB KA chemical|12840|Yebaratti|30-05-2020 08:00|Silica(mg/L)|-0.0015599794|Negative concentration or count|
|CGWB KA chemical|12853|Yedrav|30-05-2019 08:00|Silica(mg/L)|-0.0019076191|Negative concentration or count|
|CGWB KA chemical|12854|Yedrav|30-05-2020 08:00|Silica(mg/L)|-0.0019076191|Negative concentration or count|
|CGWB KA chemical|7350|Kudtha Muger|30-05-2019 08:00|Magnesium (mg/L)|-2.7000624e-14|Negative concentration or count|
|CGWB KA chemical|7351|Kudtha Muger|30-05-2020 08:00|Magnesium (mg/L)|-2.7000624e-14|Negative concentration or count|
|CPCB KA chemical|2300|RAMAMMANA KERE|09-08-2021 08:30|Amonia N (mgN/L)|0.41.83|Malformed or qualified|
|CPCB KA chemical|2300|RAMAMMANA KERE|09-08-2021 08:30|Dissolved oxygen (mg/L)|3.16.2|Malformed or qualified|
|CPCB KA chemical|2300|RAMAMMANA KERE|09-08-2021 08:30|Potential of Hydrogen (pH)|78.2|pH outside V1 bounds|
|CWC KA biological|371|Cholachagudda|11-06-2024 09:00|Total Coliform (MPN/100mL)|-9.2e+06|Negative concentration or count|
|CWC KA chemical|2261|T. BEKKUPE|11-04-2024 08:30|Potential of Hydrogen (pH)|79|pH outside V1 bounds|

## CGWB AP chemical


|Exact header|Present|Blank|Blank %|Review flags|
|---|---|---|---|---|
|Potential of Hydrogen (pH)|10839|111|1.014%|0|
|Electric Conductivity (μS/cm)|10938|12|0.110%|0|
|Total Dissolved Solids (mg/L)|1924|9026|82.429%|0|
|Carbonate (mg/L)|5102|5848|53.406%|0|
|Bicarbonate (mg/L)|9858|1092|9.973%|0|
|Total Alkalinity (mg/L as CaCO3)|6602|4348|39.708%|0|
|Chloride (mg/L)|10632|318|2.904%|0|
|Nitrate N (mgN/L)|0|10950|100.000%|0|
|Sulphate (mg/L)|8565|2385|21.781%|0|
|Phosphate(mg/L)|48|10902|99.562%|0|
|Silica(mg/L)|806|10144|92.639%|0|
|Fluoride (mg/L)|0|10950|100.000%|0|
|Total Hardness (mgCaCO3/L)|9468|1482|13.534%|0|
|Calcium (mg/L)|9791|1159|10.584%|0|
|Magnesium (mg/L)|9857|1093|9.982%|0|
|Sodium (mg/L)|9686|1264|11.543%|0|
|Potassium (mg/L)|0|10950|100.000%|0|
|Iron(mg/L)|1464|9486|86.630%|0|
|Arsenic (mg/L)|38|10912|99.653%|0|
|Uranium(mg/L)|4|10946|99.963%|0|
|Manganese (mg/L)|0|10950|100.000%|0|
|Copper (mg/L)|0|10950|100.000%|0|
|Lead (mg/L)|0|10950|100.000%|0|
|Zinc (mg/L)|0|10950|100.000%|0|
|Nickel (mg/L)|0|10950|100.000%|0|
|Cadmium (mg/L)|0|10950|100.000%|0|
|Chromium (mg/L)|0|10950|100.000%|0|

## CGWB KA chemical


|Exact header|Present|Blank|Blank %|Review flags|
|---|---|---|---|---|
|Potential of Hydrogen (pH)|10758|2249|17.291%|0|
|Electric Conductivity (μS/cm)|12633|374|2.875%|0|
|Total Dissolved Solids (mg/L)|1857|11150|85.723%|0|
|Carbonate (mg/L)|5635|7372|56.677%|0|
|Bicarbonate (mg/L)|6656|6351|48.828%|0|
|Total Alkalinity (mg/L as CaCO3)|3292|9715|74.691%|0|
|Chloride (mg/L)|12101|906|6.965%|0|
|Nitrate N (mgN/L)|0|13007|100.000%|0|
|Sulphate (mg/L)|4930|8077|62.097%|0|
|Phosphate(mg/L)|716|12291|94.495%|0|
|Silica(mg/L)|3044|9963|76.597%|116|
|Fluoride (mg/L)|0|13007|100.000%|0|
|Total Hardness (mgCaCO3/L)|5700|7307|56.177%|0|
|Calcium (mg/L)|6438|6569|50.504%|0|
|Magnesium (mg/L)|6453|6554|50.388%|2|
|Sodium (mg/L)|6435|6572|50.527%|0|
|Potassium (mg/L)|0|13007|100.000%|0|
|Iron(mg/L)|865|12142|93.350%|0|
|Arsenic (mg/L)|1039|11968|92.012%|0|
|Uranium(mg/L)|812|12195|93.757%|0|
|Manganese (mg/L)|0|13007|100.000%|0|
|Copper (mg/L)|0|13007|100.000%|0|
|Lead (mg/L)|0|13007|100.000%|0|
|Zinc (mg/L)|0|13007|100.000%|0|
|Nickel (mg/L)|0|13007|100.000%|0|
|Cadmium (mg/L)|0|13007|100.000%|0|
|Chromium (mg/L)|0|13007|100.000%|0|

## CGWB AP physical


|Exact header|Present|Blank|Blank %|Review flags|
|---|---|---|---|---|
|Temperature (ºC)|5|9956|99.950%|0|
|Turbidity (NTU)|4|9957|99.960%|0|

## CGWB KA physical


|Exact header|Present|Blank|Blank %|Review flags|
|---|---|---|---|---|
|Temperature (ºC)|0|10664|100.000%|0|
|Turbidity (NTU)|96|10568|99.100%|0|

## CPCB AP biological


|Exact header|Present|Blank|Blank %|Review flags|
|---|---|---|---|---|
|Biochemical Oxygen Demand (mg/L)|1683|128|7.068%|0|
|Chemical Oxygen Demand (mg/L)|0|1811|100.000%|0|
|Fecal Coliform (MPN/100mL)|715|1096|60.519%|0|
|Total Coliform (MPN/100mL)|1026|785|43.346%|0|

## CPCB KA biological


|Exact header|Present|Blank|Blank %|Review flags|
|---|---|---|---|---|
|Biochemical Oxygen Demand (mg/L)|2925|94|3.114%|0|
|Chemical Oxygen Demand (mg/L)|0|3019|100.000%|0|
|Fecal Coliform (MPN/100mL)|1010|2009|66.545%|0|
|Total Coliform (MPN/100mL)|1723|1296|42.928%|0|

## CPCB AP chemical


|Exact header|Present|Blank|Blank %|Review flags|
|---|---|---|---|---|
|Amonia N (mgN/L)|708|1121|61.290%|0|
|Boron (mg/L)|0|1829|100.000%|0|
|Carbonate (mg/L)|0|1829|100.000%|0|
|Calcium (mg/L)|0|1829|100.000%|0|
|Chloride (mg/L)|91|1738|95.025%|0|
|Dissolved oxygen (mg/L)|1447|382|20.886%|0|
|Total Dissolved Solids (mg/L)|91|1738|95.025%|0|
|Fluoride (mg/L)|0|1829|100.000%|0|
|Bicarbonate (mg/L)|0|1829|100.000%|0|
|Potassium (mg/L)|0|1829|100.000%|0|
|Magnesium (mg/L)|0|1829|100.000%|0|
|Sodium (mg/L)|0|1829|100.000%|0|
|Nitrite N+Nitrate N (mgN/L)|0|1829|100.000%|0|
|Potential of Hydrogen (pH)|1800|29|1.586%|0|
|Sulphate (mg/L)|0|1829|100.000%|0|
|Total Phosphorus (mgP/L)|0|1829|100.000%|0|
|Arsenic (mg/L)|27|1802|98.524%|0|
|Total Alkalinity (mg/L as CaCO3)|91|1738|95.025%|0|
|Cadmium (mg/L)|14|1815|99.235%|0|
|Chromium (mg/L)|36|1793|98.032%|0|
|Iron(mg/L)|65|1764|96.446%|0|
|Hardness Calcium (mgCaCO3/L)|91|1738|95.025%|0|
|Mercury(mg/L)|11|1818|99.399%|0|
|Hardness_Magnesium (mg/L as CaCO3)|91|1738|95.025%|0|
|Total Hardness (mgCaCO3/L)|91|1738|95.025%|0|
|Manganese (mg/L)|0|1829|100.000%|0|
|Nitrate N (mgN/L)|87|1742|95.243%|0|
|Nickel (mg/L)|54|1775|97.048%|0|
|Lead (mg/L)|12|1817|99.344%|0|
|Zinc (mg/L)|65|1764|96.446%|0|
|Sodium Adsorption Ratio (%)|811|1018|55.659%|0|
|Nitrate (mg/L)|0|1829|100.000%|0|
|Copper (mg/L)|0|1829|100.000%|0|

## CPCB KA chemical


|Exact header|Present|Blank|Blank %|Review flags|
|---|---|---|---|---|
|Amonia N (mgN/L)|1688|1331|44.087%|1|
|Boron (mg/L)|0|3019|100.000%|0|
|Carbonate (mg/L)|0|3019|100.000%|0|
|Calcium (mg/L)|0|3019|100.000%|0|
|Chloride (mg/L)|4|3015|99.868%|0|
|Dissolved oxygen (mg/L)|2919|100|3.312%|1|
|Total Dissolved Solids (mg/L)|4|3015|99.868%|0|
|Fluoride (mg/L)|0|3019|100.000%|0|
|Bicarbonate (mg/L)|0|3019|100.000%|0|
|Potassium (mg/L)|0|3019|100.000%|0|
|Magnesium (mg/L)|0|3019|100.000%|0|
|Sodium (mg/L)|0|3019|100.000%|0|
|Nitrite N+Nitrate N (mgN/L)|0|3019|100.000%|0|
|Potential of Hydrogen (pH)|3015|4|0.132%|1|
|Sulphate (mg/L)|0|3019|100.000%|0|
|Total Phosphorus (mgP/L)|0|3019|100.000%|0|
|Arsenic (mg/L)|0|3019|100.000%|0|
|Total Alkalinity (mg/L as CaCO3)|4|3015|99.868%|0|
|Cadmium (mg/L)|0|3019|100.000%|0|
|Chromium (mg/L)|0|3019|100.000%|0|
|Iron(mg/L)|0|3019|100.000%|0|
|Hardness Calcium (mgCaCO3/L)|4|3015|99.868%|0|
|Mercury(mg/L)|0|3019|100.000%|0|
|Hardness_Magnesium (mg/L as CaCO3)|4|3015|99.868%|0|
|Total Hardness (mgCaCO3/L)|4|3015|99.868%|0|
|Manganese (mg/L)|0|3019|100.000%|0|
|Nitrate N (mgN/L)|4|3015|99.868%|0|
|Nickel (mg/L)|0|3019|100.000%|0|
|Lead (mg/L)|0|3019|100.000%|0|
|Zinc (mg/L)|0|3019|100.000%|0|
|Sodium Adsorption Ratio (%)|203|2816|93.276%|0|
|Nitrate (mg/L)|0|3019|100.000%|0|
|Copper (mg/L)|0|3019|100.000%|0|

## CPCB AP physical


|Exact header|Present|Blank|Blank %|Review flags|
|---|---|---|---|---|
|Electric Conductivity (μS/cm)|1071|322|23.116%|0|
|Colour|236|1157|83.058%|0|
|Odour|98|1295|92.965%|0|
|Turbidity (NTU)|66|1327|95.262%|0|
|Temperature (ºC)|0|1393|100.000%|0|
|Total Solids (mg/L)|0|1393|100.000%|0|

## CPCB KA physical


|Exact header|Present|Blank|Blank %|Review flags|
|---|---|---|---|---|
|Electric Conductivity (μS/cm)|1805|310|14.657%|0|
|Colour|4|2111|99.811%|0|
|Odour|0|2115|100.000%|0|
|Turbidity (NTU)|3|2112|99.858%|0|
|Temperature (ºC)|0|2115|100.000%|0|
|Total Solids (mg/L)|0|2115|100.000%|0|

## CWC AP biological


|Exact header|Present|Blank|Blank %|Review flags|
|---|---|---|---|---|
|Biochemical Oxygen Demand (mg/L)|1371|6|0.436%|0|
|Chemical Oxygen Demand (mg/L)|0|1377|100.000%|0|
|Fecal Coliform (MPN/100mL)|444|933|67.756%|0|
|Total Coliform (MPN/100mL)|444|933|67.756%|0|

## CWC KA biological


|Exact header|Present|Blank|Blank %|Review flags|
|---|---|---|---|---|
|Biochemical Oxygen Demand (mg/L)|2671|7|0.261%|0|
|Chemical Oxygen Demand (mg/L)|0|2678|100.000%|0|
|Fecal Coliform (MPN/100mL)|2089|589|21.994%|0|
|Total Coliform (MPN/100mL)|2090|588|21.957%|1|

## CWC AP chemical


|Exact header|Present|Blank|Blank %|Review flags|
|---|---|---|---|---|
|Amonia N (mgN/L)|1084|350|24.407%|0|
|Boron (mg/L)|0|1434|100.000%|0|
|Carbonate (mg/L)|1426|8|0.558%|0|
|Calcium (mg/L)|1429|5|0.349%|0|
|Chloride (mg/L)|1379|55|3.835%|0|
|Dissolved oxygen (mg/L)|1323|111|7.741%|0|
|Total Dissolved Solids (mg/L)|1414|20|1.395%|0|
|Fluoride (mg/L)|0|1434|100.000%|0|
|Bicarbonate (mg/L)|1429|5|0.349%|0|
|Potassium (mg/L)|0|1434|100.000%|0|
|Magnesium (mg/L)|1429|5|0.349%|0|
|Sodium (mg/L)|1391|43|2.999%|0|
|Nitrite N+Nitrate N (mgN/L)|1361|73|5.091%|0|
|Potential of Hydrogen (pH)|1432|2|0.139%|0|
|Sulphate (mg/L)|1422|12|0.837%|0|
|Total Phosphorus (mgP/L)|1|1433|99.930%|0|
|Arsenic (mg/L)|163|1271|88.633%|0|
|Total Alkalinity (mg/L as CaCO3)|13|1421|99.093%|0|
|Cadmium (mg/L)|281|1153|80.404%|0|
|Chromium (mg/L)|309|1125|78.452%|0|
|Iron(mg/L)|323|1111|77.476%|0|
|Hardness Calcium (mgCaCO3/L)|4|1430|99.721%|0|
|Mercury(mg/L)|131|1303|90.865%|0|
|Hardness_Magnesium (mg/L as CaCO3)|0|1434|100.000%|0|
|Total Hardness (mgCaCO3/L)|4|1430|99.721%|0|
|Manganese (mg/L)|0|1434|100.000%|0|
|Nitrate N (mgN/L)|1263|171|11.925%|0|
|Nickel (mg/L)|283|1151|80.265%|0|
|Lead (mg/L)|301|1133|79.010%|0|
|Zinc (mg/L)|325|1109|77.336%|0|
|Sodium Adsorption Ratio (%)|0|1434|100.000%|0|
|Nitrate (mg/L)|1|1433|99.930%|0|
|Copper (mg/L)|327|1107|77.197%|0|

## CWC KA chemical


|Exact header|Present|Blank|Blank %|Review flags|
|---|---|---|---|---|
|Amonia N (mgN/L)|569|2140|78.996%|0|
|Boron (mg/L)|0|2709|100.000%|0|
|Carbonate (mg/L)|2692|17|0.628%|0|
|Calcium (mg/L)|2697|12|0.443%|0|
|Chloride (mg/L)|2697|12|0.443%|0|
|Dissolved oxygen (mg/L)|2316|393|14.507%|0|
|Total Dissolved Solids (mg/L)|2691|18|0.664%|0|
|Fluoride (mg/L)|0|2709|100.000%|0|
|Bicarbonate (mg/L)|2697|12|0.443%|0|
|Potassium (mg/L)|0|2709|100.000%|0|
|Magnesium (mg/L)|2697|12|0.443%|0|
|Sodium (mg/L)|2701|8|0.295%|0|
|Nitrite N+Nitrate N (mgN/L)|2513|196|7.235%|0|
|Potential of Hydrogen (pH)|2574|135|4.983%|1|
|Sulphate (mg/L)|2686|23|0.849%|0|
|Total Phosphorus (mgP/L)|5|2704|99.815%|0|
|Arsenic (mg/L)|597|2112|77.962%|0|
|Total Alkalinity (mg/L as CaCO3)|2122|587|21.669%|0|
|Cadmium (mg/L)|656|2053|75.784%|0|
|Chromium (mg/L)|628|2081|76.818%|0|
|Iron(mg/L)|613|2096|77.372%|0|
|Hardness Calcium (mgCaCO3/L)|1124|1585|58.509%|0|
|Mercury(mg/L)|579|2130|78.627%|0|
|Hardness_Magnesium (mg/L as CaCO3)|1117|1592|58.767%|0|
|Total Hardness (mgCaCO3/L)|2175|534|19.712%|0|
|Manganese (mg/L)|0|2709|100.000%|0|
|Nitrate N (mgN/L)|1439|1270|46.881%|0|
|Nickel (mg/L)|643|2066|76.264%|0|
|Lead (mg/L)|625|2084|76.929%|0|
|Zinc (mg/L)|688|2021|74.603%|0|
|Sodium Adsorption Ratio (%)|3|2706|99.889%|0|
|Nitrate (mg/L)|122|2587|95.496%|0|
|Copper (mg/L)|694|2015|74.382%|0|

## CWC AP physical


|Exact header|Present|Blank|Blank %|Review flags|
|---|---|---|---|---|
|Electric Conductivity (μS/cm)|1550|180|10.405%|0|
|Colour|1692|38|2.197%|0|
|Odour|1675|55|3.179%|0|
|Turbidity (NTU)|1356|374|21.618%|0|
|Temperature (ºC)|1709|21|1.214%|0|
|Total Solids (mg/L)|0|1730|100.000%|0|

## CWC KA physical


|Exact header|Present|Blank|Blank %|Review flags|
|---|---|---|---|---|
|Electric Conductivity (μS/cm)|2741|147|5.090%|0|
|Colour|2642|246|8.518%|0|
|Odour|2638|250|8.657%|0|
|Turbidity (NTU)|2600|288|9.972%|0|
|Temperature (ºC)|2788|100|3.463%|0|
|Total Solids (mg/L)|8|2880|99.723%|0|


## Cross-format warning

The CSVs use μS/cm for conductivity. Surface-water JSON uses mS/cm and groundwater JSON uses a garbled label. Temperature headers also vary. Do not scale or combine results automatically. Three API totals differ from their CSV equivalents. See the [per-resource API checks](API_FEASIBILITY_REPORT.md).
