---
name: uganda
description: Use when a business plan, proposal, or investment case needs Uganda-specific currency, tax, regulatory, labour, banking, market, or risk context; this is the repository default, while `kenya` and `tanzania` own their jurisdictions and current facts still require verification.
metadata:
  portable: true
  compatible_with:
    - claude-code
    - codex
---

# Uganda Country Context

## Overview

Use this skill as the default country layer for the suite. It provides the regulatory, financial, labour, and macroeconomic context that the core plan skills should assume when no other country file is loaded.

## Use When

- Use when the business is based in Uganda or no other country context has been specified.
- Use when currency, tax, regulation, labour, banking, or risk assumptions need Uganda defaults.
- Use alongside section skills so they use the correct local context.

## Do Not Use When

- Use `country-context/kenya` or `country-context/tanzania` instead when that jurisdiction governs the decision.
- Do not use when a different country context file should govern the work.
- Do not mix Uganda assumptions into a non-Uganda plan unless comparing markets explicitly.
- Do not treat country context as a substitute for section-specific analysis.

## Required Inputs

- Confirmation that Uganda is the governing market or fallback default
- The section or workflow that needs local context
- Any sector, funder, or regulatory nuance that affects how Uganda defaults are applied
- Adjacent sections whose assumptions must stay synchronised

## Workflow

1. Confirm that Uganda should be the active context for the current task.
2. Pull only the country facts needed for the section being written.
3. Replace generic defaults with Uganda-specific currency, regulation, labour, and financing context.
4. Reconcile the local assumptions with the business model and funder type.
5. Keep terminology and institutions consistent across the plan.
6. Flag any case where Uganda defaults are inadequate or sector nuance is missing.

## Quality Bar

- Uganda defaults are applied consistently across the relevant sections.
- Local institutions, tax logic, and currency assumptions match the plan.
- Country context improves realism without crowding out section ownership.
- Deviations from the default are explicit.

## Anti-Patterns

- Mixing Uganda and non-Uganda assumptions in the same plan.
- Using local acronyms or institutions inconsistently.
- Treating macro context as proof of demand without section-level evidence.
- Copying country reference content directly into final prose.

## Outputs

- Uganda-specific assumptions for the active workflow
- Clear local substitutions for currency, tax, regulation, banking, and labour context
- Any caveats or gaps requiring sector-specific follow-up



Uganda is the **default country** for this skills suite. All core skills (01–15) apply Uganda defaults automatically. This file provides a consolidated reference.

---

## 1. Basic Country Information

| Field | Value |
|-------|-------|
| Country | Republic of Uganda |
| Capital | Kampala |
| Primary languages | English (official), Luganda, Swahili |
| Currency | Uganda Shilling |
| Currency code | **UGX** |
| Exchange rate (dated snapshot, not current) | UGX 3,550 per USD (Q1 2025/26, UBOS KEI); the Bank of Uganda's October 2026 statement reports depreciation pressure on the shilling but gives no level, so read a dated rate from the Bank of Uganda at writing time |
| **Planning assumption (2025, not a current rate)** | **UGX 3,700 per USD** (10% buffer for depreciation risk); confirm against a dated Bank of Uganda rate and show a sensitivity band before using it |
| Rate source | Bank of Uganda / UBOS Key Economic Indicators |

---

## 2. Macroeconomic Context

| Indicator | Value |
|-----------|-------|
| GDP (nominal) | ~USD 50–55 billion (FY2024/25 estimate) |
| GDP per capita | ~USD 1,100–1,200 |
| Real GDP growth | 6.3% (FY2024/25); Q1 2025/26: 4.8% |
| GDP growth forecast | 6–7% medium-term (UBOS/IMF) |
| Inflation (headline) | 3–5% (2025, dated); 4.6% in September 2026, with 7.0–7.5% projected over the next 12 months (Bank of Uganda Monetary Policy Statement, October 2026; register `UG-BOU-MPS-OCT-2026`) |
| Population | 45.9 million (NPHC 2024); Kampala: 1.797 million |
| Major economic sectors | Agriculture (22%), services (50%), industry (28%) |
| Primary data source | UBOS (ubos.org) |
| Secondary source | Bank of Uganda (bou.or.ug); IMF Article IV |

**Reference files with deeper macro data:**
- `04-market-analysis/references/uganda-macro-context-2025.md`  GDP, inflation, exchange rates, labour, trade (UBOS 2025)
- `04-market-analysis/references/uganda-human-capital-2025.md`  HCI, demographics, Vision 2040 (World Bank 2025)
- `05-target-market/references/uganda-consumer-demographics-2025.md`  generational segments, income quintiles, regional profiles

---

## 3. Business Registration and Legal Structure

| Element | Detail |
|---------|--------|
| Company registry | Uganda Registration Services Bureau (URSB)  ursb.go.ug |
| Online registration | OBRS portal (One-Stop Business Registration Service) |
| Primary legal structures | Private limited company (most common SME); sole proprietorship; partnership; public company; BCC (cooperative) |
| Most common SME structure | **Private Limited Company** (Ltd) |
| Registration cost | From UGX 90,000–250,000 depending on share capital |
| Timeline | 2–5 business days (online); delays possible |
| **NIN/BRN gate (2025)** | National Identification Number (NIN) required before TIN, trading licence, and bank account. Business Registration Number (BRN) from URSB required first |
| Foreign ownership | 100% foreign ownership generally permitted; some sectors restricted (e.g., broadcasting, fishing in specific areas) |
| Annual compliance | Annual return to URSB; audited accounts (threshold-based) |

**Reference file:** `02-company-overview/references/doing-business-uganda.md`  RSM/Baker Tilly 2025: legal structures, OBRS, employment law

---

## 4. Taxation

> Orientation only. These rates are restated for planning; they are not resolved from the accounting engine's statutory source register. On 2026-10-31 that register held the Uganda income tax, VAT, PAYE and withholding entries as `draft` (not for final output) and only the NSSF entry as `verified-current`. Resolve each rate through the register lookup for the date of use, and keep a rate that cannot be resolved `not assessed` in the model.

| Tax | Rate / Rule |
|-----|-------------|
| **Corporate income tax** | 30% (Income Tax Act Cap. 340) |
| Small business turnover tax | 1% of gross turnover; threshold UGX 50M–150M/year |
| **VAT** | **18%**; registration threshold: UGX 150 million/year |
| VAT filing | Monthly (via EFRIS  Electronic Fiscal Receipting and Invoicing System) |
| **EFRIS penalties** | UGX 8 million/month for non-compliance; mandatory for all VAT-registered businesses |
| **PAYE bands** | 0% (0–UGX 235,000/month); 10% (UGX 235,001–335,000); 20% (UGX 335,001–410,000); 30% (above UGX 410,000) |
| NSSF | Employer: 10%; Employee: 5%; total 15% of gross salary |
| WHT  dividends | 15% (resident); 15% (non-resident) |
| WHT  consultancy fees | 6% (resident) |
| WHT  rent | 15% (commercial property) |
| WHT  interest | 15% |
| Import duty | EAC Common External Tariff; 0%, 10%, 25% bands |
| Tax authority | URA (Uganda Revenue Authority)  ura.go.ug |
| Tax Compliance Certificate | Required for government tenders, bank account opening, licence renewal |

**Reference file:** `10-financial-projections/references/uganda-tax-framework.md`  full ITA Cap.340 table, PAYE bands, WHT, EFRIS, 2025 amendments

---

## 5. Regulatory Bodies (by Sector)

| Sector | Body |
|--------|------|
| Business licensing | KCCA (Kampala); District Local Government (outside Kampala) |
| Environmental | NEMA (National Environment Management Authority)  nema.go.ug |
| Food safety / quality standards | UNBS (Uganda National Bureau of Standards)  unbs.go.ug |
| Health sector | NDA (National Drug Authority); MoH |
| Financial services  banking | Bank of Uganda (BoU) |
| Financial services  insurance | Insurance Regulatory Authority (IRA) |
| Microfinance | MDIs regulated by BoU; SACCOs under MFPED/cooperative department |
| Telecommunications | UCC (Uganda Communications Commission) |
| Energy | ERA (Electricity Regulatory Authority) |
| Labour / employment | MoGLSD (Ministry of Gender, Labour and Social Development) |
| Immigration / work permits | DIA (Directorate of Citizenship and Immigration Control) |
| Agriculture inputs / seeds | MAAIF; NSCS (National Seed Certification Service) |
| Intellectual property | URSB (trademarks, patents, copyright)  ursb.go.ug; ARIPO |
| Competition | CSBAG (limited role); no standalone competition authority |

**Reference files:**
- `02-company-overview/SKILL.md`  full regulatory checklist
- `10-financial-projections/references/uganda-ip-framework.md`  URSB trademark/patent process, ARIPO, fees

---

## 6. Banking and Finance

| Element | Detail |
|---------|--------|
| Central bank | Bank of Uganda (BoU)  bou.or.ug |
| Policy rate (CBR) | 12.0% on 14 October and [9 November 2026](https://bou.or.ug/uploads/MPS_November_2026_e6a59d9364.pdf) (register `UG-BOU-MPS-OCT-2026`). Check the latest decision and obtain a written commercial offer before use |
| Commercial lending rate | 18–25% UGX (typical SME); USD loans 10–14% |
| Major commercial banks | Stanbic Uganda, Equity Bank, DFCU, Centenary Bank, Absa Uganda, KCB Uganda, Co-operative Bank, Standard Chartered |
| Development finance | Uganda Development Bank (UDB)  udb.co.ug; concessional rates 12–15%; up to UGX 10B |
| Agri-financing | aBi Finance (grants + loans for agribusiness); USAID DCA facilities |
| Microfinance / SACCOs | Pride Microfinance, Finance Trust Bank; thousands of SACCOs |
| Mobile money | MTN MoMo (largest), Airtel Money; ~80% of transactions by volume |
| Credit reference | CRB Africa; Compuscan |
| SME credit access | ~6% of SMEs have formal bank credit (IFC CPSD 2022) |
| DSCR minimum | ≥ 1.25× (standard bank requirement) |

**Reference files:**
- `11-funding-request/references/women-financing-uganda.md`  missing middle, UDB/aBi/WEF/UNCDF, psychometric scoring
- `11-funding-request/references/equity-term-sheets.md`  equity fundraising, VC/angel landscape in Uganda/EA

---

## 7. Labour Market

| Element | Detail |
|---------|--------|
| Working-age population | 23.5 million |
| Formal wage employment | ~10 million (paid workers; including informal sector) |
| NEET (youth not in employment, education, training) | 5.25 million (women 52%, men 28%) |
| Minimum wage | No national minimum wage in Uganda (sector-specific only in some gazetted industries) |
| Typical salary bands (Kampala, 2025) | |
|  Unskilled / casual | UGX 200,000–400,000/month |
|  Semi-skilled / clerical | UGX 400,000–800,000/month |
|  Technical / skilled | UGX 800,000–2,000,000/month |
|  Professional / management | UGX 2,000,000–6,000,000/month |
|  Senior management | UGX 6,000,000–15,000,000+/month |
| Employer cost multiplier | × 1.10–1.15 of gross salary (NSSF 10% + miscellaneous) |
| Key labour law | Employment Act 2006 (Cap. 219); NSSF Act |
| Annual leave | 21 working days/year |
| Notice period | 1 month (minimum) |
| EAC nationals | No work permit required (EAC Common Market Protocol, Art.10) |
| Non-EAC work permits | Class G work permit via DIA; minimum capital threshold |

**Reference files:**
- `09-management-team/references/uganda-labour-market-2025.md`  wage returns, NEET, salary bands, employer cost multiplier (World Bank 2025)
- `09-management-team/references/women-entrepreneurship-uganda.md`  gender profit gap, land rights, sector mobility (World Bank 2022)

---

## 8. Key Market Data

| Indicator | Value |
|-----------|-------|
| Population | 45.9 million (NPHC 2024) |
| Population growth | ~3.2%/year (one of highest in world) |
| Urban population | ~26% (urbanisation accelerating) |
| Kampala | 1.797 million |
| Internet penetration | ~50% (UCC 2024) |
| Mobile money penetration | ~80% of adults |
| Key exports | Coffee (largest), gold, fish, tea, flowers, maize |
| Key imports | Petroleum, machinery, vehicles, wheat, pharmaceuticals |
| Top trading partners (exports) | UAE, Kenya, South Sudan, China, EU |
| EAC market access | Free trade within EAC; 500M+ consumers in trade bloc |
| SME credit gap | UGX 8.7 trillion (IFC 2022) |

**Reference files:**
- `04-market-analysis/references/uganda-private-sector-markets.md`  IFC CPSD 2022: SME credit, fertiliser, housing deficit
- `04-market-analysis/references/eac-trade-data-2024.md`  Uganda +22% exports 2024; AfCFTA potential US$178M
- `04-market-analysis/references/eac-common-market-framework.md`  seven freedoms, RVC opportunities

---

## 9. Risk Context

| Risk category | Detail |
|---------------|--------|
| Corruption | Transparency International CPI ~2.6/10 (ranked ~142/180) |
| Political stability | Generally stable; election cycles (2026) affect public spending |
| EFRIS compliance | UGX 8M/month penalty; enforcement increasing 2025 |
| NIN/BRN gate | New 2025 rule; delays company formation if ID issues exist |
| Import levy exposure | EAC tariff bands change; USD-denominated inputs exposed to UGX depreciation |
| Land tenure | Customary land (84%); disputes common in rural projects |
| EUDR (deforestation) | EU Deforestation Regulation affects coffee, cocoa, timber, rubber exporters from 2025 |
| Electricity reliability | Load shedding risk; backup power adds 15–20% to operating costs in some areas |
| Exchange rate | UGX historically depreciates 5–10%/year vs USD; the 2025 planning assumption was UGX 3,700/$1, to be confirmed against a dated Bank of Uganda rate |
| Uganda-specific risk table | See `12-risk-analysis/references/uganda-risk-context.md` |

**Reference files:**
- `12-risk-analysis/references/global-trade-risks-2025.md`  EUDR, EAC tariff changes, currency risk
- `meta-financial-stress-test/references/stress-test-methodology.md`  Uganda historical shocks, 4-scenario framework

---

## 10. Live Metrics Files

| File | Purpose | Columns |
|------|---------|---------|
| `references/economic-metrics.csv` | Latest snapshot  100 metrics | category, metric, value, unit, data_date, source |
| `references/economic-metrics-history.csv` | Append-only time series  all historical runs | scraped_date, category, metric, value, unit, data_date, source |

Run `python tools/scrape_metrics.py uganda` to refresh (updates both files).

**For Claude:** When generating financial projections or market analysis, read `economic-metrics-history.csv` to identify trends (e.g., GDP growth trajectory, inflation direction, lending rate movement). Quote the `scraped_date` and `data_date` when citing metrics in the plan.

---

## 12. Data Sources

- UBOS (Uganda Bureau of Statistics)  ubos.org
- Bank of Uganda  bou.or.ug
- IFC CPSD Uganda 2022
- World Bank Uganda Human Capital Development Report 2025
- RSM/Baker Tilly *Doing Business in Uganda* 2025
- UBOS Kenya Economic Indicators (UBOS KEI), Q1 2025/26
- EAC Secretariat trade data 2024
- MAAIF / URA policy documents

---

## 13. Plan Author Notes

<!-- dual-compat-start -->
## Inputs

| Artefact | Source or provider | Required? | If absent |
|---|---|---|---|
| Business activity, entity, district or city, scale, audience, and decision | Client intake and owning business-plan skill | Required | Ask for the missing classifier and avoid sector-specific conclusions |
| Current macroeconomic, tax, labour, licensing, regulatory, and market facts | Uganda authorities and verified primary sources | Required for factual claims | Mark the fact unverified and omit it from load-bearing logic |
| Accounting and finance treatment | Chwezi Accounting Doctrine and qualified Ugandan professionals | Conditional | Keep the treatment provisional pending doctrine and professional review |

## Outputs

| Artefact | Consumer | Acceptance condition |
|---|---|---|
| Uganda context brief | Business-plan, proposal, valuation, risk, operations, and finance workflows | Relevant jurisdiction facts, dates, sources, assumptions, countercases, and implications are explicit |
| Current-source and assumption register | Researcher and reviewer | Every load-bearing figure or rule has source, publication or effective date, verification date, and owner |

## Evidence Produced

| Evidence | Format | Acceptance condition |
|---|---|---|
| Uganda claim traceability | Claim, evidence, warrant, assumption, countercase, and implication table | No material context claim relies only on this stored snapshot |
| Finance quality-gate result | Doctrine mapping and professional-review status | Tax, payroll, EFRIS, revenue, inventory, banking, and reporting implications pass current Chwezi review |

## Capability Contract

Read or search access is required; editing or mutation is allowed only with authorised permission.

Context work defaults to read-only research. Do not register entities, file returns, change accounts, submit licences, contact authorities, spend funds, or certify compliance. Such action requires explicit authority and the appropriate Ugandan legal, tax, regulatory, and accounting professional.

## Degraded Mode

If network access, current authority sources, or professional review is unavailable, use only durable institutional context and label time-sensitive facts `not assessed`. Do not treat a stored tax rate, exchange rate, threshold, minimum wage note, or regulator process as current.

## Decision Rules

| Choice | Action | Failure or risk avoided |
|---|---|---|
| Fact changes by Finance Act, notice, market, or local authority | Verify from the competent current source | Stale compliance or economics |
| National and district or city requirements both apply | State both layers and their authorities | Missing local licence or cost |
| Evidence sources conflict | Prefer the competent primary source and explain the conflict | Cherry-picked context |
| Context affects accounting, tax, payroll, EFRIS, banking, or reporting | Apply Chwezi doctrine and Ugandan professional review | Incorrect financial treatment |

## Workflow

1. Confirm entity, activity, district or city, audience, decision, period, and material context questions.
2. Select relevant durable content from this default context and list time-sensitive claims needing verification.
3. Verify current facts with competent Ugandan primary sources; stop if a load-bearing rule cannot be confirmed.
4. Distinguish national, local, sector, donor, and contractual requirements.
5. Translate each fact into an assumption, risk, cost, timing, operating, or funding implication.
6. Reconcile finance implications with Chwezi doctrine and qualified professional review.
7. Challenge the base case with source conflicts and downside conditions; recover by narrowing unsupported claims.
8. Release with verification dates and unassessed items visible.

## Quality Standards

Current facts must be sourced at the point of use and dated. Default routing to Uganda does not permit invented locality or sector detail. Legal, tax, regulatory, and accounting conclusions remain qualified until professionally reviewed.

## Anti-Patterns

- Treating repository defaults as client facts. Fix: confirm district, activity, entity, and audience.
- Reusing a stored tax, FX, or EFRIS rule as current. Fix: verify the competent source and effective date.
- Treating Kampala practice as national. Fix: distinguish national and local authority.
- Listing regulators without a licence trigger. Fix: confirm the actual activity and implication.
- Filling the plan with generic country praise. Fix: connect context to customer, operations, risk, finance, or funding.
- Finalising finance treatment from context notes. Fix: apply Chwezi doctrine and Ugandan professional review.

## Worked Example

For a food processor outside Kampala, verify national standards and tax rules separately from district permits, date each source, and carry licence timing and cost into implementation and cash flow instead of listing agencies without consequence.
<!-- dual-compat-end -->

## References

- Use the refreshed source owners, check dates, and competent-source routes in `../../docs/source-registers/country-market-data.md`; an overdue register or missing claim-level citation blocks release.
- Use the Ugandan authority, live-metric, and source lists above; verify every time-sensitive item before use.
- Use `country-context/kenya/SKILL.md` or `country-context/tanzania/SKILL.md` instead when those jurisdictions govern the decision.

```text
Default country: Uganda
Maintained by: Business Plan Skills project
Last updated: 12 March 2026
Data gaps: No national minimum wage (sector-specific only); PAYE bands subject to annual Finance Act changes
Conservative rule: use a labelled planning rate with a sensitivity band, not the spot rate; the 2025 assumption was UGX 3,700/$1 and must be confirmed against a dated Bank of Uganda rate before use
```
