# New Jersey nonprofit hospital charity care (TY2022)

trove matches 26 nonprofit hospital systems in New Jersey across IRS Form 990 Schedule H (tax year 2022) and CMS Medicare cost reports (Worksheet S-10, FY2022–FY2023). 24 have both figures reported, and 9 meet the single-facility, same-period criteria for the ranked index.

Among the 9 ranked single-facility hospitals in New Jersey, 9 list direct offsetting revenue in IRS line 7a column (d) and 5 report an amount on CMS Worksheet S-10 line 5. The two lines are defined differently, so they can differ even when both filings are completed correctly. A missing figure is published as not reported, never $0.

## Ranked single-facility hospitals in New Jersey (9)

| National # | Hospital | City | IRS 7a (net) | CMS S-10 L23 | CMS − IRS | % of larger |
|---:|---|---|---:|---:|---:|---:|
| 4 | [St. Peters University Hospital](https://troveproject.com/hospitals/st-peters-university-hospital/index.md) | New Brunswick | $2.1M | $34.7M | +$32.6M | 94% |
| 7 | [St. Josephs University Medical Cent](https://troveproject.com/hospitals/st-josephs-university-medical-cent/index.md) | Paterson | $15.7M | $46.7M | +$30.9M | 66% |
| 33 | [Deborah Heart And Lung Center](https://troveproject.com/hospitals/deborah-heart-and-lung-center/index.md) | Browns Mills | $15.8M | $4.6M | −$11.2M | 71% |
| 84 | [Englewood Hospital & Med Ctr](https://troveproject.com/hospitals/englewood-hospital-med-ctr/index.md) | Englewood | $21.3M | $15.1M | −$6.2M | 29% |
| 234 | [Virtua Our Lady Of Lourdes Hospital](https://troveproject.com/hospitals/virtua-our-lady-of-lourdes-hospital/index.md) | Camden | $6.3M | $8.1M | +$1.8M | 22% |
| 257 | [Virtua Mount Holly Hospital](https://troveproject.com/hospitals/virtua-mount-holly-hospital/index.md) | Mt Holly | $3.6M | $5.0M | +$1.5M | 29% |
| 279 | [West Jersey Health System](https://troveproject.com/hospitals/west-jersey-health-system/index.md) | Voorhees | $7.7M | $9.0M | +$1.3M | 14% |
| 338 | [Centrastate Medical Center](https://troveproject.com/hospitals/centrastate-medical-center/index.md) | Freehold | $6.4M | $5.6M | −$803K | 13% |
| 347 | [Kennedy University Hospital](https://troveproject.com/hospitals/kennedy-university-hospital/index.md) | Cherry Hill | $5.4M | $6.2M | +$728K | 12% |

## Other matched nonprofit hospital systems in New Jersey (17)

| Hospital or system | City | EIN | CCNs | IRS 7a (net) | CMS S-10 L23 | 990 period end |
|---|---|---|---:|---:|---:|---|
| [Rwj Barnabas Health Inc - Subordinates](https://troveproject.com/hospitals/#h=851296795) | New Brunswick | 85-1296795 | 13 | $137.6M | not reported | 2022-12-31 |
| [Hackensack Meridian Health Inc](https://troveproject.com/hospitals/#h=10649794) | Hackensack | 01-0649794 | 11 | $141.4M | $164.5M | 2022-12-31 |
| [Atlantic Health System Inc Group Return](https://troveproject.com/hospitals/#h=651301877) | Morristown | 65-1301877 | 5 | $24.8M | $35.8M | 2022-12-31 |
| [Cooper University Hospital](https://troveproject.com/hospitals/#h=210634462) | Camden | 21-0634462 | 1 | $15.8M | $25.3M | 2022-12-31 |
| [Capital Health System Inc](https://troveproject.com/hospitals/#h=223548695) | Hopewell | 22-3548695 | 2 | $72.4M | $53.3M | 2022-12-31 |
| [Inspira Medical Centers Inc](https://troveproject.com/hospitals/#h=210634484) | Vineland | 21-0634484 | 2 | $4.6M | $16.8M | 2022-12-31 |
| [The Valley Hospital](https://troveproject.com/hospitals/#h=221487307) | Ridgewood | 22-1487307 | 1 | $10.4M | $7.2M | 2022-12-31 |
| [Atlanticare Regional Medical Center](https://troveproject.com/hospitals/#h=900779828) | Pomona | 90-0779828 | 1 | $1.9M | $21.5M | 2022-12-31 |
| [Princeton Healthcare System](https://troveproject.com/hospitals/#h=210635009) | Plainsboro | 21-0635009 | 1 | $3.1M | $12.4M | 2023-06-30 |
| [Holy Name Hospital](https://troveproject.com/hospitals/#h=221487322) | Teaneck | 22-1487322 | 1 | $3.5M | $3.4M | 2022-12-31 |
| [Hunterdon Medical Center](https://troveproject.com/hospitals/#h=221537688) | Flemington | 22-1537688 | 1 | $5.7M | $5.2M | 2022-12-31 |
| [Shore Memorial Hospital](https://troveproject.com/hospitals/#h=210660835) | Somers Point | 21-0660835 | 1 | $826K | $3.6M | 2022-12-31 |
| [St Lukes Warren Hospital](https://troveproject.com/hospitals/#h=221494454) | Phillipsburg | 22-1494454 | 1 | $931K | $3.2M | 2023-06-30 |
| [St. Francis - Trenton](https://troveproject.com/hospitals/#h=223431049) | Trenton | 22-3431049 | 1 | $8.3M | not reported | 2023-06-30 |
| [Cape Regional Medical Center](https://troveproject.com/hospitals/#h=210662542) | Cape May Court House | 21-0662542 | 1 | $389K | $3.9M | 2022-12-31 |
| [Virtua Willingboro Hospital](https://troveproject.com/hospitals/#h=223612265) | Willingboro | 22-3612265 | 1 | $828K | $2.6M | 2022-12-31 |
| [Salem Medical Center](https://troveproject.com/hospitals/#h=824971362) | Salem | 82-4971362 | 1 | $986K | $816K | 2022-12-31 |

## Query New Jersey hospitals with DuckDB

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_net,
       hcris_charity_care_cost::BIGINT AS cms_s10_line23,
       charity_gap::BIGINT AS cms_minus_irs
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE state = 'NJ' AND period_aligned
ORDER BY abs(charity_gap) DESC NULLS LAST;
```

Page: https://troveproject.com/hospitals/new-jersey/ (updated 2026-12-10). Full U.S. lookup: https://troveproject.com/hospitals/. Not medical, legal, or financial advice.
