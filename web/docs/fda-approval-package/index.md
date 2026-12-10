# What is an FDA approval package?

The approval letter, the label and FDA's review documents: what each one is and where to find it.

Updated November 27, 2026.

**An FDA approval package is the set of documents FDA releases after it approves a drug: the approval letter, the approved label, and FDA's own reviews of the application.** FDA posts them on Drugs@FDA for products approved by its Center for Drug Evaluation and Research (CDER). The reviews are the most detailed public record of why a drug was approved.

For any of the 332 novel approvals in trove's index, the drug page links each document directly. Example: [Filsuvez](https://troveproject.com/drugs/filsuvez/) has its label, approval letter, review documents and Drug Trials Snapshot one click away.

## What is in an approval package

| Document | Who writes it | What it tells you |
|---|---|---|
| Approval letter | FDA, to the sponsor | The approved indication, the agreed labeling, postmarketing requirements and commitments, any REMS, and the FDA contact for the application |
| Label (prescribing information) | The sponsor, approved by FDA | Indications, dosing, warnings, adverse reactions, use in specific populations, clinical studies |
| Summary review | FDA division or office leadership | The decision and the reasoning, across disciplines, in one document |
| Clinical (medical) review | FDA medical officer | The trials, the endpoints, efficacy and safety findings, the reviewer's recommendation |
| Statistical review | FDA statistician | Trial design, analysis of the primary and secondary endpoints, subgroups, missing data |
| Clinical pharmacology review | FDA clinical pharmacologist | Pharmacokinetics, dose selection, drug interactions |
| Nonclinical (pharmacology/toxicology) review | FDA pharmacologist | Animal and laboratory studies |
| Chemistry (product quality) review | FDA chemists | Manufacturing, formulation, stability |

FDA's own short definitions, from the Drugs@FDA glossary: an approval letter is "an official communication from FDA to a new drug application (NDA) sponsor that allows the commercial marketing of the product", and a review is "the basis of FDA's decision to approve an application ... a comprehensive analysis of clinical trial data and other information prepared by FDA drug application reviewers." Newer packages often combine several disciplines into one document titled Multi-Discipline Review or Integrated Review.

The label is the sponsor's document, approved by FDA. The reviews are FDA's documents. The label says what the drug is approved for; the reviews say why FDA agreed, and where reviewers had reservations.

## What is the Summary Basis of Approval?

"Summary basis of approval" (SBA) is the name FDA's disclosure regulation, 21 CFR 314.430, uses for the agency's summary of the safety and effectiveness data behind an approval. People still say "SBA" for the approval package as a whole. On current CDER packages you will not usually find a document with that title: the equivalent is the Summary Review, with the discipline reviews behind it. For cell and gene therapies and other CBER products, FDA publishes a **Summary Basis for Regulatory Action** (SBRA) on the product's page.

## What is in an FDA approval letter?

An approval letter is a few pages long. It names the application and the product, states that the application is approved and for which use, refers to the agreed labeling, and lists what the sponsor must do after approval: postmarketing requirements and commitments, any required pediatric studies, and any Risk Evaluation and Mitigation Strategy (REMS). A drug approved under accelerated approval has its confirmatory trial requirement in the letter. It closes by naming the FDA regulatory project manager to call with questions about the application, and is signed by an FDA division or office director.

## How to find an approval package on Drugs@FDA

- Open [Drugs@FDA](https://www.accessdata.fda.gov/scripts/cder/daf/) and search by drug name or application number.
- On the application's page, expand "Approval Date(s) and History, Letters, Labels, Reviews".
- In the "Original Approvals or Tentative Approvals" table, the row for submission ORIG-1 links the **Label**, the **Letter** and the **Review**. "Review" opens a table of contents with every review document as a PDF.

The application page has a stable address: `https://www.accessdata.fda.gov/scripts/cder/daf/index.cfm?event=overview.process&ApplNo=215064`, with the six-digit NDA or BLA number at the end. Document addresses usually follow these shapes, though FDA does not guarantee them (corrected letters and combined applications are named differently):

```
label    .../drugsatfda_docs/label/2023/215064s000lbl.pdf
letter   .../drugsatfda_docs/appletter/2023/215064Orig1s000ltr.pdf
reviews  .../drugsatfda_docs/nda/2023/215064Orig1s000TOC.html
```

Reviews are posted some time after approval, so a recent approval can have a letter and label but no review link yet. Of the 296 CDER approvals from 2021–2026 in trove's index, 237 have an approval letter posted and 236 have review documents, as FDA's records stood when trove read them in November 2026. Twelve of the 14 without review documents were approved in 2026.

## Approval packages for cell and gene therapies (CBER)

Products licensed by the Center for Biologics Evaluation and Research are not in Drugs@FDA. Each has its own page under fda.gov/vaccines-blood-biologics with the package insert, approval letter, Summary Basis for Regulatory Action and review memos. trove links that page for the 36 CBER products in its index, for example [Casgevy](https://troveproject.com/drugs/casgevy/).

## What an approval package does not contain

- **Patient-level trial data.** Reviews summarize and re-analyze the trials; the data sets are not released. Trial registrations and results are on [ClinicalTrials.gov](https://clinicaltrials.gov).
- **Anything after approval.** Later label changes and new indications are separate supplements, each with its own letter, listed lower on the Drugs@FDA page.
- **Unredacted text.** Trade secrets and confidential commercial information are blacked out.

## Read an approval package with Claude

The [fda-analyst](https://troveproject.com/skills/fda-analyst/) skill fetches these documents at question time and answers from them, for example "what was the primary endpoint in the pivotal trial?" or "what postmarketing requirements are in the approval letter?"

## Sources

- U.S. Food and Drug Administration, [Drugs@FDA Glossary of Terms](https://www.fda.gov/drugs/drug-approvals-and-databases/drugsfda-glossary-terms) (approval letter, label, review).
- U.S. Food and Drug Administration, [Drugs@FDA](https://www.accessdata.fda.gov/scripts/cder/daf/).
- 21 CFR 314.430 (public disclosure of data and information in an application; Summary Basis of Approval).
- Counts of posted documents: trove's read of FDA's Drugs@FDA data through openFDA, November 2026, published in [fda_approvals_nme_recent.json](https://troveproject.com/data/fda_approvals_nme_recent.json).

---

Canonical HTML: https://troveproject.com/docs/fda-approval-package/ (updated 2026-11-28). Overview for LLMs: https://troveproject.com/llms.txt · Full briefing: https://troveproject.com/llms-full.txt. Source code (MIT): https://github.com/cbetz/trove. Not medical, legal, or financial advice.
