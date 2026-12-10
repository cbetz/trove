# Virtua Mount Holly Hospital charity care (Mt Holly, New Jersey, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Virtua Mount Holly Hospital in Mt Holly, NJ reported $3.6M ($3,551,618) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $5.0M ($5,037,152) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $1.5M larger than the IRS Schedule H figure (29% of the larger figure).

On IRS Schedule H line 7a, Virtua Mount Holly Hospital reported $4,765,390 in gross expense (column c) minus $1,213,772 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $4,968,801 for uninsured patients (column 1) and $68,351 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Virtua Mount Holly Hospital
- Location: Mt Holly, New Jersey
- EIN (IRS): 21-0634562
- CCN (CMS): 310057
- Ranked index position: #257 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $3,551,618
- IRS 990 Sch. H line 7a (c) gross: $4,765,390
- IRS 990 Sch. H line 7a (d) offset: $1,213,772
- IRS 990 Sch. H line 7b Medicaid (net): $16,697,877
- IRS 990 total community benefit: $25,132,647 (6.9% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $5,037,152
- CMS S-10 line 23 col 1 (uninsured): $4,968,801
- CMS S-10 line 23 col 2 (insured): $68,351
- CMS S-10 line 30 (uncompensated care): $5,306,963
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$1,485,534 (29% of larger)
- Total expenses (IRS 990): $361,869,000
- Total operating expenses (CMS G-3): $362,364,224
- Home-county CDC SVI (2022): 24th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/210634562/202313179349309781/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=310057)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=210634562)

## Other ranked hospitals in New Jersey

- [St. Peters University Hospital](https://troveproject.com/hospitals/st-peters-university-hospital/index.md) (New Brunswick): IRS $2.1M, CMS $34.7M
- [St. Josephs University Medical Cent](https://troveproject.com/hospitals/st-josephs-university-medical-cent/index.md) (Paterson): IRS $15.7M, CMS $46.7M
- [Deborah Heart And Lung Center](https://troveproject.com/hospitals/deborah-heart-and-lung-center/index.md) (Browns Mills): IRS $15.8M, CMS $4.6M
- [Englewood Hospital & Med Ctr](https://troveproject.com/hospitals/englewood-hospital-med-ctr/index.md) (Englewood): IRS $21.3M, CMS $15.1M
- [Virtua Our Lady Of Lourdes Hospital](https://troveproject.com/hospitals/virtua-our-lady-of-lourdes-hospital/index.md) (Camden): IRS $6.3M, CMS $8.1M
- [West Jersey Health System](https://troveproject.com/hospitals/west-jersey-health-system/index.md) (Voorhees): IRS $7.7M, CMS $9.0M
- [Centrastate Medical Center](https://troveproject.com/hospitals/centrastate-medical-center/index.md) (Freehold): IRS $6.4M, CMS $5.6M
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
WHERE ein = '210634562';
```

Page: https://troveproject.com/hospitals/virtua-mount-holly-hospital/ (updated 2026-12-10). All New Jersey hospitals: https://troveproject.com/hospitals/new-jersey/. Not medical, legal, or financial advice.
