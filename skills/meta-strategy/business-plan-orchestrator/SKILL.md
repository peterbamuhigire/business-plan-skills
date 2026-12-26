---
name: business-plan-orchestrator
description: Use when governing a serious business-plan engagement end to end, from intake and evidence design through sections, model, challenge, assembly, rendering, and release; use 00-plan-assembly only for final packaging and proposal-architect for bids or tenders.
metadata:
  portable: true
  compatible_with:
    - claude-code
    - codex
---

# Business Plan Orchestrator

<!-- dual-compat-start -->

Use the [strategy specialist guide](references/strategy-specialists.md) to select contributors by decision and agree the evidence each should return.

## Required business plan package

Every new or revised business plan includes three deliverables, even when the request simply says “write a business plan”. Produce the **Business Plan** (editable DOCX and a PDF reading copy by default), **Presentation** (editable PPTX) and **Financial Model** (one editable, formula-driven, multi-sheet XLSX). A request for Word or PDF sets the plan format. Keep the other two outputs. Scale the depth to the audience, including short and internal plans. A task expressly confined to one component, review or question stays within that scope.

Use `10-financial-projections`, `pitch-deck`, `meta-presentation-design` and `00-plan-assembly`. Apply the document, design and spreadsheet handoffs. Build in this order.

1. **Financial Model.** Make one workbook the source of all calculable tables. Put clearly labelled editable starting cash, borrowing, rate, term, grace, price, volume targets and cost drivers on a starting sheet. Preserve baseline values, currency, units, dates, input sources and scenario choices. Link the dashboard, funding gap, uses, sales, costs, debt schedule, working capital, projected profit, cash flow, balance sheet, break-even and downside tests. Handle a zero loan. Distinguish retained reserves from spendable cash. See the projections skill for checks.
2. **Business Plan.** Write the decision, customers, evidence, operations, implementation, finances, risks and funding or resource request for the intended reader. Use the approved model period and assumptions. Render and inspect the reading copy.
3. **Presentation.** Create an actual PowerPoint with audience-specific conclusions, editable tables or charts, speaker notes and an explicit decision. Explain the offer, demand evidence, route to customers, operating capacity, economics, funding, downside and next steps. A script or a slide PDF alone is insufficient.

On every issue, reconcile the ask, equity, sales targets, costs, cash, debt and downside across all three. Identify snapshots and record the shared version and scenario. Rebuild affected outputs after edits. Open the files, inspect rendered pages and slides, change key inputs in a workbook copy and check downstream changes. Restore the base case. Keep missing evidence visible and deliver useful drafts with named gaps.

Record paths in `deliverables.business_plan` (DOCX or PDF), `deliverables.presentation` (PPTX) and `deliverables.financial_model` (XLSX). Use the delivered workbook as the spreadsheet handoff input. Run `python -X utf8 tools/release-gate/validate_release_bundle.py <bundle.json> --check-deliverables` before calling even an internal package complete. A missing file blocks completion. A valid blocked record still prohibits release.

## Produce the front cover

Every new or revised business plan starts with a finished, business-specific front cover. Generate and retain its reusable cover prompt with the artwork in the project. Reuse an approved supplied cover and its prompt on revision, updating them when the brief changes. The cover belongs to the written plan. Keep the presentation and financial model as the other two outputs.

1. Confirm the exact title, subtitle, author credit, intended audience, page size, format and rights to supplied materials. Use only authorised names and contact details. Keep private contact information out of external image requests. Do not imply another customer’s identity, approval or ownership.
2. Save a copy-ready text prompt in Covers. Specify the exact lettering and line breaks, an activity or product specific to this business, local setting, framing, focal point, light, palette, clear space for type, trim margins and exclusions. Describe what is actually funded. Avoid fabricated premises, customers, certification marks and unsupported scale. If finished artwork is supplied without a prompt, record a reusable brief for it and identify its origin accurately.
3. Preserve source artwork and the prompt. Use the supplied cover when approved. Otherwise create an original illustration or commission it through the available authorised workflow. Set accurate typography locally if generated lettering fails. Include the cover as the first page of every issued plan format. Preserve aspect ratio, legibility, alternative text or accessible title, linked contents, body folios and bookmarks. Start running headers with the body.
4. Inspect the final export at full page and thumbnail size. Check title and byline character by character against the brief. Check cropped edges, embedded fonts, duplicate titles, blank leaves, contrast, page references and consistency with the deck. Verify the delivered file opens with the right artwork. Record the prompt path, artwork path and first-page review under `cover` in the release record. If something is missing, keep the edition internal and continue other work. Never report a prompt as a finished cover.

## Test the three opening views together

Introduce the business to a new financier on slide one using the approved cover photo, offer, customer, location and request. Present before handing over the plan and spreadsheet. Put the authorised byline on the plan and contact details on its inside page, then check bookmarks, folios and the credit line against the final export. Open the financial model on a matching overview with live funding, cash and debt measures and direct links to the editable inputs. Proofread the three files and their rendered views, including the speaker notes, worksheet labels and citations. Remove repetitive pitch language and replace unsupported claims with the evidence needed.

## Use the model to make the recommendation

Report each material experiment in the written plan. State the base, the changed input, what stays fixed, the period, the result in money and operating units, the threshold crossed and the resulting action. Include a favourable result and its constraints where supported. Name the accountable role and the evidence needed to proceed, revise or stop. Distinguish simulated findings from observed demand. Carry the most decision-changing result into the executive summary and the pitch. Record the workbook case and cells so a reviewer can reproduce it. A list of tests in a separate audit file cannot substitute for the commercial conclusion.

## Use When

- Governing a full bank, DFI, investor, grant, owner-board, feasibility, or strategic-partner business-plan engagement.
- Resuming a multi-stage plan where evidence, section, model, review, and release states must remain traceable.
- Deciding whether a completed-looking plan may progress to assembly, rendering, committee rehearsal, or external release.

## Do Not Use When

- For final document ordering alone, use `00-plan-assembly` instead.
- For a single section with no cross-plan dependencies, route to the owning pipeline skill.
- For bids, tenders, EOIs, or RFP responses, use `proposal-architect`; for a pitch-only engagement, use `pitch-deck`.

## Required Inputs

| Input artefact | Source/provider | Required | Behaviour when absent |
|---|---|---:|---|
| Engagement brief, decision, audience, jurisdiction, scope, and authority | `00-client-intake` and engagement owner | Yes | Stop drafting and return the missing intake questions. |
| Evidence plan and claim register | Digital research engine and section owners | Yes | Block each load-bearing unsupported claim; do not replace it with plausible filler. |
| Section, model, risk, regulatory, and funding work products | Pipeline and specialist skills | Conditional | Mark the dependent stage blocked and return it to the named owner. |
| Release bundle and cross-engine handoff evidence | Release owner and external engines | Yes for release | Produce a blocked bundle from the template; never infer a pass. |

## Workflow

1. Freeze the decision brief: audience, funding instrument, jurisdiction, reporting framework, business stage, deliverable family, permissions, and release authority. Stop if the decision or audience is unresolved; recover through `00-client-intake`.
2. Build the claim-and-evidence plan before prose. Apply the digital research engine's source evaluation, evidence discipline, verification, and synthesis controls. Block unsupported load-bearing claims and assign gaps to owners. Within evidence design, run `meta-strategic-factor-analysis` (PESTEL, forces, EFAS/IFAS/SFAS, TOWS) where strategy choice is load-bearing, then `meta-strategic-options-evaluation` to choose the strategy and pass the 35-word strategy-statement gate; use `meta-strategic-audit` first for an existing organisation and `meta-international-market-entry` when the plan crosses borders.
2a. Before drafting any section, run `meta-business-model-design`: section drafting stays blocked until the GEL final evaluation passes or the owner records an exception. Its scored model feeds sections 03, 07 and 10.
3. Select the smallest section stack using the audience route in [the stage-gate map](references/end-to-end-stage-gates.md). Add country, sector, finance, valuation, sustainability, digital, website, execution, and `meta-operational-readiness-due-diligence` overlays only when triggered by the operating model or jurisdiction.
4. Draft and review one decision-bearing section or model assumption at a time. Inspect the existing evidence and dependency chain before changing it, exercise its base and downside case, make one deliberate refinement, then run business-logic review, writing quality, and the anti-slop audit. Return contradictions to the owning section instead of reconciling them silently.
5. Build the integrated model and funding logic. Apply the Chwezi finance doctrine, identify the reporting basis, reconcile narrative and workbook assumptions, run formula-map, recalculate the workbook with `tools/workbook-audit/recalc_check.py` (no spreadsheet engine means `not-assessed`, never a pass) and the stress tests, and stop on a finance blocker.
6. Run synthesis, operational-readiness, regulatory screens, due diligence, bankability or valuation, and audience-specific red-team review. Preserve dissent, conditions, countercases, and unresolved checks.
7. Assemble only approved versions through `00-plan-assembly`, then execute every applicable handoff in [the cross-engine delivery contract](../../../references/cross-engine-delivery-contract.md). Missing render, reviewer, security, spreadsheet, research, finance, or document evidence remains `not-assessed`, never passed.
8. Populate the release-evidence bundle, validate it with `tools/release-gate/validate_release_bundle.py`, and release only when the gate returns `release`. Recover a blocked bundle by closing the named finding and rerunning all affected upstream gates.

## Decision Rules

| Condition or evidence | Action | Failure or risk avoided |
|---|---|---|
| Decision, audience, jurisdiction, or authority is missing | Stop at intake and request the exact missing field | A generic plan optimised for no real decision |
| A load-bearing claim lacks verified claim-level evidence | Block the claim and section; record a gap and owner | Fabricated market, legal, or commercial certainty |
| Narrative, model, funding ask, and implementation plan disagree | Return the conflict to the owning skills and retain no preferred value until reconciled | Polished but internally impossible plans |
| A mandatory finance, regulatory, workbook, security, or professional review fails | Keep release state `blocked` regardless of narrative score | Score averaging conceals a knockout risk |
| All applicable stages and handoffs pass with evidence and release authority is recorded | Validate the bundle, assemble the final package, and release | Untraceable or premature publication |

## Quality Standards

- One governing thesis connects customer evidence, market choice, operating model, economics, implementation, risk, and funding.
- Every load-bearing claim exposes source, warrant, assumption, countercase, confidence, and decision implication.
- Model assumptions, plan prose, use of funds, milestones, and downside cases reconcile to named versions.
- A failed or unavailable gate has an owner, consequence, recovery action, and restart condition.
- Release evidence includes handoffs, reviewer notes, audit log, checklist, render state, and explicit authority; client submission remains a human-authorised action.

## Anti-Patterns

- Drafting all sections before evidence design. Correction: create the claim-and-evidence plan first.
- Treating section completion as plan completion. Correction: reconcile dependencies and run synthesis and audience gates.
- Averaging a blocker into a high readiness score. Correction: apply blocker precedence.
- Letting a downstream editor choose between conflicting figures. Correction: return the conflict to the owning model or section.
- Calling a Markdown script a rendered deliverable. Correction: retain renderer output and visual-review evidence.
- Treating an official portal as proof of a copied fact. Correction: verify the exact claim, effective date, jurisdiction, and source record.
- Publishing because the automated bundle passes. Correction: require recorded release authority and the applicable human or professional review.

## Outputs

| Output artefact | Consumer | Acceptance condition |
|---|---|---|
| Business Plan, Presentation and Financial Model | Owner and intended reader | Written plan, editable PPTX and recalculating XLSX opened, checked and reconciled to the same case |
| Stage register and dependency map | Section owners and engagement lead | Every required stage has owner, status, evidence, blocker, and restart condition. |
| Cross-engine handoff register | Finance, research, design, document, spreadsheet, and security reviewers | Applicability, input version, output evidence, acceptance result, caveat, and receiver are explicit. |
| Release-evidence bundle | Release reviewer and `00-plan-assembly` | Schema validation passes and the release decision follows blocker precedence. |
| Blocked-release report | Engagement owner | Every failed or unassessed mandatory check names consequence, owner, and recovery action. |

## Evidence Produced

| Evidence | Format | Acceptance condition |
|---|---|---|
| Stage and decision trace | Release-bundle JSON plus source-linked records | A reviewer can reproduce progression from intake to release. |
| Model and finance trace | Formula map, reconciliations, stress cases, doctrine gate | No broken reference, unexplained external link, missing required scenario, or finance blocker remains. |
| Finalisation trace | Render record, reviewer notes, audit log, checklist, and authority record | Files exist, statuses agree, and unavailable checks are not reported as passes. |

## Capability Contract

This skill may read authorised engagement artefacts, coordinate drafting, execute local validators, and write the requested plan assets. It may not invent evidence, alter approved management assumptions without traceable owner approval, certify legal or financial compliance, contact funders, spend money, submit applications, or publish externally without explicit authority. Committee simulation and automated validation are decision support, not approval.

## Degraded Mode

Without network evidence, finance tooling, a renderer, a specialist engine, or reviewer access, continue only with the verified subset. Mark the affected stage or handoff `not-assessed`, narrow the conclusion, issue the smallest recovery request, and keep release blocked where the missing check is mandatory. Do not convert tool absence into a pass.

## Worked Example

A DFI plan has complete prose and an audited workbook, but its environmental and social screen and PDF render review are unavailable. Record both handoffs as `not-assessed`, preserve the model result, and return a blocked release bundle even if the committee score is high.

## References

- [End-to-end stage gates](references/end-to-end-stage-gates.md) — load for audience routes, stage ownership, and restart rules.
- [Cross-engine delivery contract](../../../references/cross-engine-delivery-contract.md) — load before finance, research, design, document, spreadsheet, or security handoff.
- [Business-plan release gate](../../../docs/quality-gates/business-plan-release-gate.md) — load for blocker precedence and the final release decision.
- [Release-evidence bundle template](../../../templates/release-evidence-bundle.json) — copy and replace every placeholder before validation.
- [Business-model design and GEL scoring](../meta-business-model-design/SKILL.md) — load at step 2a before any section is drafted.
- [Strategic factor analysis](../meta-strategic-factor-analysis/SKILL.md) and [strategic options evaluation](../meta-strategic-options-evaluation/SKILL.md) — load during evidence design when the plan must show a chosen strategy and rejected options.

<!-- dual-compat-end -->
