# Centrastate Medical Center charity care (Freehold, New Jersey, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Centrastate Medical Center in Freehold, NJ reported $6.4M ($6,353,651) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $5.6M ($5,550,753) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $803K larger than the CMS Worksheet S-10 figure (13% of the larger figure).

On IRS Schedule H line 7a, Centrastate Medical Center reported $7,048,798 in gross expense (column c) minus $695,147 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $5,128,200 for uninsured patients (column 1) and $422,553 for insured patients (column 2).

The cost report also shows $793,147 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Centrastate Medical Center
- Location: Freehold, New Jersey
- EIN (IRS): 22-1750190
- CCN (CMS): 310111
- Ranked index position: #338 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $6,353,651
- IRS 990 Sch. H line 7a (c) gross: $7,048,798
- IRS 990 Sch. H line 7a (d) offset: $695,147
- IRS 990 Sch. H line 7b Medicaid (net): $14,750,006
- IRS 990 total community benefit: $29,632,055 (7.8% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $5,550,753
- CMS S-10 line 23 col 1 (uninsured): $5,128,200
- CMS S-10 line 23 col 2 (insured): $422,553
- CMS S-10 line 5 (DSH / provider tax): $793,147
- CMS S-10 line 30 (uncompensated care): $7,167,564
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$802,898 (13% of larger)
- Total expenses (IRS 990): $379,581,592
- Total operating expenses (CMS G-3): $379,110,501
- Home-county CDC SVI (2022): 21st national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/221750190/202343179349307189/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=310111)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=221750190)

## Other ranked hospitals in New Jersey

- [St. Peters University Hospital](https://troveproject.com/hospitals/st-peters-university-hospital/index.md) (New Brunswick): IRS $2.1M, CMS $34.7M
- [St. Josephs University Medical Cent](https://troveproject.com/hospitals/st-josephs-university-medical-cent/index.md) (Paterson): IRS $15.7M, CMS $46.7M
- [Deborah Heart And Lung Center](https://troveproject.com/hospitals/deborah-heart-and-lung-center/index.md) (Browns Mills): IRS $15.8M, CMS $4.6M
- [Englewood Hospital & Med Ctr](https://troveproject.com/hospitals/englewood-hospital-med-ctr/index.md) (Englewood): IRS $21.3M, CMS $15.1M
- [Virtua Our Lady Of Lourdes Hospital](https://troveproject.com/hospitals/virtua-our-lady-of-lourdes-hospital/index.md) (Camden): IRS $6.3M, CMS $8.1M
- [Virtua Mount Holly Hospital](https://troveproject.com/hospitals/virtua-mount-holly-hospital/index.md) (Mt Holly): IRS $3.6M, CMS $5.0M
- [West Jersey Health System](https://troveproject.com/hospitals/west-jersey-health-system/index.md) (Voorhees): IRS $7.7M, CMS $9.0M
- [Kennedy University Hospital](https://troveproject.com/hospitals/kennedy-university-hospital/index.md) (Cherry Hill): IRS $5.4M, CMS $6.2M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '221750190';
```

Page: https://troveproject.com/hospitals/centrastate-medical-center/ (updated 2026-12-10). All New Jersey hospitals: https://troveproject.com/hospitals/new-jersey/. Not medical, legal, or financial advice.
