# Virtua Our Lady Of Lourdes Hospital charity care (Camden, New Jersey, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Virtua Our Lady Of Lourdes Hospital in Camden, NJ reported $6.3M ($6,342,767) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $8.1M ($8,096,692) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $1.8M larger than the IRS Schedule H figure (22% of the larger figure).

On IRS Schedule H line 7a, Virtua Our Lady Of Lourdes Hospital reported $7,724,426 in gross expense (column c) minus $1,381,659 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $8,036,482 for uninsured patients (column 1) and $60,210 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Virtua Our Lady Of Lourdes Hospital
- Location: Camden, New Jersey
- EIN (IRS): 21-0635001
- CCN (CMS): 310029
- Ranked index position: #234 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $6,342,767
- IRS 990 Sch. H line 7a (c) gross: $7,724,426
- IRS 990 Sch. H line 7a (d) offset: $1,381,659
- IRS 990 Sch. H line 7b Medicaid (net): $26,213,424
- IRS 990 total community benefit: $40,535,667 (9.4% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $8,096,692
- CMS S-10 line 23 col 1 (uninsured): $8,036,482
- CMS S-10 line 23 col 2 (insured): $60,210
- CMS S-10 line 30 (uncompensated care): $8,184,545
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: amended
- Difference (CMS − IRS): +$1,753,925 (22% of larger)
- Total expenses (IRS 990): $432,093,606
- Total operating expenses (CMS G-3): $434,679,558
- Home-county CDC SVI (2022): 78th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/210635001/202323179349309782/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=310029)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=210635001)

## Other ranked hospitals in New Jersey

- [St. Peters University Hospital](https://troveproject.com/hospitals/st-peters-university-hospital/index.md) (New Brunswick): IRS $2.1M, CMS $34.7M
- [St. Josephs University Medical Cent](https://troveproject.com/hospitals/st-josephs-university-medical-cent/index.md) (Paterson): IRS $15.7M, CMS $46.7M
- [Deborah Heart And Lung Center](https://troveproject.com/hospitals/deborah-heart-and-lung-center/index.md) (Browns Mills): IRS $15.8M, CMS $4.6M
- [Englewood Hospital & Med Ctr](https://troveproject.com/hospitals/englewood-hospital-med-ctr/index.md) (Englewood): IRS $21.3M, CMS $15.1M
- [Virtua Mount Holly Hospital](https://troveproject.com/hospitals/virtua-mount-holly-hospital/index.md) (Mt Holly): IRS $3.6M, CMS $5.0M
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
WHERE ein = '210635001';
```

Page: https://troveproject.com/hospitals/virtua-our-lady-of-lourdes-hospital/ (updated 2026-12-10). All New Jersey hospitals: https://troveproject.com/hospitals/new-jersey/. Not medical, legal, or financial advice.
