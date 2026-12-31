# Playbooks

Playbooks define repeatable courses of action. A playbook may contain mandatory steps, recommended alternatives or decision branches; its applicability and evidence requirements determine its normative force. These plays implement the [methodology](../02-methodology.md) without replacing the underlying rationale.

## Development increment

Trigger: an approved need, change or defect. Inputs: current specification baseline, acceptance criteria, risk and open findings. The implementer assesses the affected work products, specifies observable behavior and tests, evaluates significant uncertainty, applies test-driven implementation and verifies actual outputs. Obtain product-owner agreement for altered observable behavior or scope. Correct discoveries at their origin; do not make a test green by hiding a contradiction. Record coherent commits, applicable checks and status. Complete the applicable Definition of Done before integration.

## Feasibility experiment

Trigger: a material unresolved technical uncertainty. Record motivation, hypothesis, objective acceptance criteria, minimal isolated prototype, exact dependencies/platform, input fixtures, commands, observed outputs, conclusion, limitations and design implications. A failed or partial experiment feeds back into design; do not mark a gate complete with a critical unresolved uncertainty. Experimental code is disposable unless production reuse meets all ordinary gates.

## Independent review and correction

Trigger: an increment or gate requiring independent assessment. Provide the exact revision, approved obligations and objective evidence. The reviewer evaluates the requirements, design, implementation, tests, outputs and trace claims independently and records reproducible findings with permanent identifiers, severity, status, corrective action and closure criteria. The implementer corrects defects in priority/dependency order with regression evidence; a blocking finding prevents acceptance until independently verified. Obtain explicit owner disposition for deferral or rejection affecting approved obligations. Keep closed findings. Use the reviewer's checklist below.

(reviewers-checklist)=

## Reviewer's checklist

This checklist collects questions that need human judgment and are therefore not automated. It complements the [Definition of Done](../02-methodology.md#definition-of-done). Extend it when a review shows a recurring problem.

**Specifications and progress** ([rules](../04-conventions.md#specifications-and-progress))

- [ ] Does every changed statement in the specification stay true when the planned work is done? Look for words such as "not yet", "pending", "planned" or "remains open".
- [ ] Is the specification free of work packages, gates, dates of completion and dated log entries?
- [ ] Is status derived by a tool instead of maintained by hand?
- [ ] Is remaining work recorded in an issue, and are small related tasks bundled?

**Binder structure and workflow** ([guidance](../04-conventions.md#recommended-specification-binder))

- [ ] Can contributors find the authoritative work products that the affected workflow activities consult or change, without duplicating engineering knowledge?
- [ ] Do discoveries or inconsistencies in those work products lead back to the appropriate engineering activity and its affected downstream work products, rather than only to editorial or implementation changes?

## Verification and release

Trigger: a gate or candidate release. Identify the exact candidate revision, supported configurations, applicable requirements, scenarios and risks. Execute independent positive, negative, boundary, regression, actual-output, integration and quality checks appropriate to scope. Include installation or distribution checks where applicable. Record actual results, failures, environment, immutable artifact identity and review dispositions; do not silently waive a check or present unavailable evidence as passing. Integration and release acceptance are separate decisions. Release only with the applicable approval; retain reproducible versioned evidence, residual limitations and provenance.
