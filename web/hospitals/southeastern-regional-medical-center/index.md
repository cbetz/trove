# Southeastern Regional Medical Center charity care (Newnan, Georgia, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Southeastern Regional Medical Center in Newnan, GA reported $6.6M ($6,615,705) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $17.5M ($17,497,920) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $10.9M larger than the IRS Schedule H figure (62% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $2,635,771 for uninsured patients (column 1) and $14,862,149 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Southeastern Regional Medical Center
- Location: Newnan, Georgia
- EIN (IRS): 26-4572436
- CCN (CMS): 110233
- Ranked index position: #36 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $6,615,705
- IRS 990 Sch. H line 7a (c) gross: $6,615,705
- IRS 990 Sch. H line 7b Medicaid (net): $0
- IRS 990 total community benefit: $8,483,785 (4.0% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $17,497,920
- CMS S-10 line 23 col 1 (uninsured): $2,635,771
- CMS S-10 line 23 col 2 (insured): $14,862,149
- CMS S-10 line 30 (uncompensated care): $18,900,838
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$10,882,215 (62% of larger)
- Total expenses (IRS 990): $212,793,953
- Total operating expenses (CMS G-3): $217,915,949
- Home-county CDC SVI (2022): 24th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/264572436/202402269349301530/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=110233)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=264572436)

## Other ranked hospitals in Georgia

- [Hamilton Medical Center](https://troveproject.com/hospitals/hamilton-medical-center/index.md) (Dalton): IRS $16.9M, CMS $7.8M
- [Tanner Medical Center](https://troveproject.com/hospitals/tanner-medical-center/index.md) (Carrollton): IRS $10.8M, CMS $18.3M
- [Phoebe Putney Memorial Hospital](https://troveproject.com/hospitals/phoebe-putney-memorial-hospital/index.md) (Albany): IRS $46.1M, CMS $41.3M
- [Paulding Medical Center](https://troveproject.com/hospitals/paulding-medical-center/index.md) (Hiram): IRS $17.6M, CMS $21.1M
- [Atlanta Medical Center](https://troveproject.com/hospitals/atlanta-medical-center/index.md) (Atlanta): IRS $16.8M, CMS $15.0M
- [West Georgia Medical Center](https://troveproject.com/hospitals/west-georgia-medical-center/index.md) (Lagrange): IRS $19.0M, CMS $20.3M
- [Phoebe Sumter Medical Center  Inc.](https://troveproject.com/hospitals/phoebe-sumter-medical-center-inc/index.md) (Americus): IRS $4.9M, CMS $5.8M
- [Upson Regional Medical Center](https://troveproject.com/hospitals/upson-regional-medical-center/index.md) (Thomaston): IRS $3.0M, CMS $3.3M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '264572436';
```

Page: https://troveproject.com/hospitals/southeastern-regional-medical-center/ (updated 2026-12-10). All Georgia hospitals: https://troveproject.com/hospitals/georgia/. Not medical, legal, or financial advice.
