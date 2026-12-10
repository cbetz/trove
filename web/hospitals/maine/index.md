# Maine nonprofit hospital charity care (TY2022)

trove matches 25 nonprofit hospital systems in Maine across IRS Form 990 Schedule H (tax year 2022) and CMS Medicare cost reports (Worksheet S-10, FY2022–FY2023). 25 have both figures reported, and 1 meets the single-facility, same-period criteria for the ranked index.

Among the 1 ranked single-facility hospitals in Maine, 0 list direct offsetting revenue in IRS line 7a column (d) and 1 report an amount on CMS Worksheet S-10 line 5. The two lines are defined differently, so they can differ even when both filings are completed correctly. A missing figure is published as not reported, never $0.

## Ranked single-facility hospitals in Maine (1)

| National # | Hospital | City | IRS 7a (net) | CMS S-10 L23 | CMS − IRS | % of larger |
|---:|---|---|---:|---:|---:|---:|
| 442 | [St. Marys Regional Medical Center](https://troveproject.com/hospitals/st-marys-regional-medical-center/index.md) | Lewiston | $1.9M | $1.7M | −$205K | 11% |

## Other matched nonprofit hospital systems in Maine (24)

| Hospital or system | City | EIN | CCNs | IRS 7a (net) | CMS S-10 L23 | 990 period end |
|---|---|---|---:|---:|---:|---|
| [MaineHealth](https://troveproject.com/hospitals/#h=10238552) | Portland | 01-0238552 | 8 | $37.9M | $28.6M | 2023-09-30 |
| [Eastern Maine Medical Center](https://troveproject.com/hospitals/#h=10211501) | Bangor | 01-0211501 | 1 | $1.8M | $7.6M | 2023-09-30 |
| [Mainegeneral Medical Center](https://troveproject.com/hospitals/#h=320265031) | Augusta | 32-0265031 | 1 | $11.7M | $236K | 2023-06-30 |
| [Central Maine Medical Center](https://troveproject.com/hospitals/#h=10211494) | Lewiston | 01-0211494 | 1 | $1.2M | $751K | 2023-06-30 |
| [Mercy Hospital](https://troveproject.com/hospitals/#h=10211534) | Portland | 01-0211534 | 1 | $221K | $2.2M | 2023-09-30 |
| [York Hospital](https://troveproject.com/hospitals/#h=10212444) | York | 01-0212444 | 1 | $139K | $166K | 2022-12-31 |
| [St Joseph Hospital](https://troveproject.com/hospitals/#h=10212435) | Bangor | 01-0212435 | 1 | $724K | $805K | 2022-12-31 |
| [The Aroostook Medical Center](https://troveproject.com/hospitals/#h=10372148) | Presque Isle | 01-0372148 | 1 | $94K | $1.1M | 2023-09-30 |
| [Redington-fairview General Hospital](https://troveproject.com/hospitals/#h=10284446) | Skowhegan | 01-0284446 | 1 | $1.6M | $396K | 2023-06-30 |
| [Maine Coast Memorial Hospital](https://troveproject.com/hospitals/#h=10198331) | Ellsworth | 01-0198331 | 1 | $151K | $172K | 2023-09-30 |
| [Mount Desert Island Hospital](https://troveproject.com/hospitals/#h=10211797) | Bar Harbor | 01-0211797 | 1 | $205K | $156K | 2023-04-30 |
| [Inland Hospital](https://troveproject.com/hospitals/#h=10217211) | Waterville | 01-0217211 | 1 | $49K | $660K | 2023-09-30 |
| [Northern Maine Medical Center](https://troveproject.com/hospitals/#h=10234189) | Fort Kent | 01-0234189 | 1 | $74K | $1K | 2023-09-30 |
| [Mayo Regional Hospital](https://troveproject.com/hospitals/#h=843689003) | Dover-Foxcroft | 84-3689003 | 1 | $173K | $248K | 2023-09-30 |
| [Down East Community Hospital](https://troveproject.com/hospitals/#h=10263198) | Machias | 01-0263198 | 1 | $268K | $422K | 2022-12-31 |
| [Sebasticook Valley Hospital](https://troveproject.com/hospitals/#h=10263628) | Pittsfield | 01-0263628 | 1 | $78K | $35K | 2023-09-30 |
| [Bridgton Hospital](https://troveproject.com/hospitals/#h=10130427) | Bridgton | 01-0130427 | 1 | $574K | $85K | 2023-06-30 |
| [Houlton Regional Hospital](https://troveproject.com/hospitals/#h=237134386) | Houlton | 23-7134386 | 1 | $1.8M | $145K | 2023-09-30 |
| [Rumford Hospital](https://troveproject.com/hospitals/#h=10215227) | Rumford | 01-0215227 | 1 | $314K | $38K | 2023-06-30 |
| [Blue Hill Memorial Hospital](https://troveproject.com/hospitals/#h=10227195) | Blue Hill | 01-0227195 | 1 | $45K | $32K | 2023-09-30 |
| [Millinocket Regional Hospital](https://troveproject.com/hospitals/#h=10223482) | Millinocket | 01-0223482 | 1 | $114K | $214K | 2023-06-30 |
| [Calais Community Hospital](https://troveproject.com/hospitals/#h=862728785) | Calais | 86-2728785 | 1 | $24K | $37K | 2022-12-31 |
| [Penobscot Valley Hospital](https://troveproject.com/hospitals/#h=10545327) | Lincoln | 01-0545327 | 1 | $85K | $133K | 2022-12-31 |
| [Charles A Dean Memorial Hospital](https://troveproject.com/hospitals/#h=43341666) | Greenville | 04-3341666 | 1 | $25K | $3K | 2023-09-30 |

## Query Maine hospitals with DuckDB

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_net,
       hcris_charity_care_cost::BIGINT AS cms_s10_line23,
       charity_gap::BIGINT AS cms_minus_irs
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE state = 'ME' AND period_aligned
ORDER BY abs(charity_gap) DESC NULLS LAST;
```

Page: https://troveproject.com/hospitals/maine/ (updated 2026-12-10). Full U.S. lookup: https://troveproject.com/hospitals/. Not medical, legal, or financial advice.
