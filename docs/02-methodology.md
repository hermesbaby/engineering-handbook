# Development methodology

**DR;TL:** Develop specification-driven, test-driven increments. Establish the current baseline, elicit requirements, elaborate design (including optional risk-driven feasibility experiments), specify tests and user-facing behavior, implement in small TDD cycles, verify and integrate. Correct defects at their source and keep the specification binder consistent. Apply the same methodology to human and AI contributors.

Use [conventions](04-conventions.md) for writing and preserving meaning. Apply the [standards and assurance](03-standards.md) guidance in proportion to project context; planned conformance objectives do not change approved release scope.

## Development workflow ^HB-001

The preferred progression applies to each coherent development increment, not to the whole product as a one-pass waterfall. Solid arrows show the preferred progression. Dashed arrows show representative feedback paths when discoveries or failures require revisiting an earlier activity.

```{figure} _figures/development-workflow.drawio.svg
:alt: Development workflow showing eight stages, an optional feasibility experiment during design, and eight dashed feedback paths.

Development workflow and feedback paths.
```

The following activities apply proportionately to the scope and risk of the change. Assess the impact on every relevant work product; do not make gratuitous document changes.

| Activity                    | Expected outcome                                                                                                         | Principal binder section or repository record                                                                    |
| :-------------------------- | :----------------------------------------------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------- |
| 0. Initial Assessment       | Establish the current baseline, reconcile evidence, assess readiness and coordinate the next activities.                 | All affected binder sections; Git baseline, issues and pull requests.                                            |
| 1. Requirements engineering | Elicit, analyze, refine, agree and specify requirements and acceptance criteria; record the impact on existing ones.     | 03 Product specification: stakeholders, needs and requirements.                                                  |
| 2. Software design          | Evaluate architectural consequences; apply SOLID principles and appropriate patterns; resolve significant uncertainties. | 03 Product specification: design, interfaces and decisions; 04 Verification and assurance: optional feasibility. |
| 3. Test specification       | Specify positive, negative, boundary and regression scenarios with objective expected outcomes and requirement traces.   | 04 Verification and assurance: test specification.                                                               |
| 4. User guide               | Describe intended user-facing behavior, usage, limitations and examples before implementing it.                          | 02 User documentation: user guide and reference.                                                                 |
| 5. Implementation           | Evolve executable test code and production code using TDD, the Transformation Priority Premise and refactoring.          | Production and executable test code; affected binder sections as needed.                                         |
| 6. Verification             | Run applicable tests and quality checks; inspect results and actual outputs; reconcile specifications and evidence.      | 04 Verification and assurance: actual verification evidence; CI records.                                         |
| 7. Commit and integrate     | Record coherent increments, keep the default branch buildable and integrate verified changes under the Git workflow.     | Git commits, pull request, review and release records as applicable.                                             |

Relevant work products: initial assessment, requirements, design, test specification, user guide, technical feasibility, and the related issues and pull requests.

The [recommended specification binder structure](04-conventions.md#recommended-specification-binder) organizes the enduring information produced and consulted by these activities. The numbers in the last column refer to binder sections, not workflow stages. The mapping is many-to-many and identifies principal destinations rather than exclusive ownership. Consult the overview, maintenance guidance, tailoring and evolution context whenever relevant. Keep executable code and tests in the codebase and transient work status in the issue tracker; link to durable, attributable evidence instead of duplicating it.

The binder also informs the workflow in the reverse direction: a discrepancy in a requirement, interface, test scenario or evidence record identifies which engineering activity to revisit. Explicit traceability helps identify affected work products. The feedback paths below govern corrections; the folder layout does not determine the sequence of engineering activities.

### Feedback paths

| Path | Discovery                        | Return to                |
| :--- | :------------------------------- | :----------------------- |
| F1   | Hypothesis not confirmed         | Software design          |
| F2   | Requirement conflict             | Requirements engineering |
| F3   | Untestable requirement           | Requirements engineering |
| F4   | Usability issue                  | Requirements engineering |
| F5   | Architectural/design deficiency  | Software design          |
| F6   | Missing verification scenario    | Test specification       |
| F7   | Implementation defect            | Implementation           |
| F8   | Test specification defect        | Test specification       |

Correct a defect at the level where it originated, not merely where it was discovered. For instance, a failing test that exposes an incorrect requirement returns to requirements engineering via the test specification; it must not be made green by hiding the inconsistency. Revisit all downstream affected work products. Obtain product-owner agreement for altered observable behavior, normative contradictions or scope changes; engineering choices within approved requirements can be resolved by the implementer.

## Initial Assessment ^HB-004

Before beginning or resuming engineering work, contributors establish an understanding of the current project baseline. Repository contents, approved specifications and verified engineering evidence take precedence over recollections, assumptions and historical handover information.

The initial assessment applies equally to human and AI contributors. Its depth is proportional to the scope, complexity and risk of the intended work.

An assessment is performed when a contributor joins a project, a new development session begins, interrupted work resumes, work is handed over, concurrent results are consolidated, or the underlying baseline materially changes. A brief confirmation suffices when the relevant baseline is already known and unchanged; avoid unnecessary repetition and administrative overhead.

Assess the following areas as applicable:

| Assessment area          | Expected outcome                                                                              |
| :----------------------- | :-------------------------------------------------------------------------------------------- |
| Contributor instructions | Applicable contributor and agent instructions are understood.                                 |
| Engineering methodology  | Common methodology and project-specific tailoring are understood.                             |
| Specification baseline   | Relevant requirements, design decisions, interfaces and constraints are known.                |
| Verification baseline    | Test specifications, verification evidence and applicable acceptance criteria are understood. |
| Repository state         | Current revisions, branches, pending changes and proposed integrations are known.             |
| Integration status       | Automated checks, integration failures and deployment status are understood.                  |
| Outstanding work         | Work packages, review findings, unresolved risks and technical debt are identified.           |
| Concurrent development   | Changes and active work by other contributors since the last known baseline are identified.   |
| Consistency              | Documented status is reconciled with implementation and verification evidence.                |
| Authorization            | Approved scope, decision authority and authorization boundaries are understood.               |
| Execution plan           | Dependencies, priorities and the next appropriate engineering activities are identified.      |

Distinguish approved intended behavior, actual implemented behavior, actual verification evidence, historical handover information and outstanding discrepancies between these sources. Neither implementation nor specification is silently assumed correct when they disagree. Identify discrepancies and resolve them through the applicable engineering activities, including approval where required. Record consequential findings and decisions in the authoritative project work and evidence records; the assessment need not become a separate permanent document for every session.

Initial Assessment prepares the increment; it does not prescribe a one-pass sequence. Discoveries during subsequent activities may require an updated assessment, coordination or a return to earlier activities.

## Definition of Ready

An increment is ready to begin when, in proportion to its nature and risk:

- [ ] The current baseline is understood.
- [ ] Applicable engineering obligations are identified.
- [ ] Intended scope and acceptance expectations are sufficiently understood.
- [ ] Dependencies and relevant risks are assessed.
- [ ] Authorization boundaries are understood.
- [ ] Work is coordinated with other contributors.
- [ ] Appropriate next engineering activities are identified.

Readiness is an entry condition, not an assertion that requirements engineering, design or test specification are complete. An increment may begin with an activity that resolves an identified uncertainty. If a necessary authorization or prerequisite is missing, obtain or resolve it before undertaking the affected work. The Definition of Done remains the exit condition for integration; readiness alone does not establish verification or acceptance.

## Feasibility experiments

Feasibility experiments are optional, risk-driven activities within software design. Resolve significant technical uncertainties with targeted experiments before committing to the affected production implementation. An experiment records its motivation, hypothesis, objective acceptance criteria, minimal isolated prototype, reproducible results, conclusion (confirmed, rejected or partial), limitations and implications for the design.

Record experiments and evidence in the project's technical feasibility records, including exact dependency versions, platform, input fixtures, commands and observed outputs. A failed or partial experiment informs a design revision or further investigation. Do not mark the gate complete if a critical uncertainty remains. An experiment is not production acceptance evidence; its code is disposable by default and any production reuse must meet the same implementation and verification requirements as other code.

## Engineering principles and test-driven implementation

- Apply SOLID principles, separation of concerns and suitable design patterns where they improve the design. Keep core semantics and business logic independent of source adapters, rendering and infrastructure where applicable.
- Prefer simplicity (KISS), avoid duplication of knowledge (DRY), and avoid speculative features and abstractions (YAGNI).
- Record significant architectural choices and their rationale in ADRs; update the detailed design when evidence changes a decision.
- For new or corrected behavior, write a focused executable test first, observe it fail for the intended reason (red), implement the smallest appropriate change that makes it pass (green), and refactor without changing verified behavior.
- Use Robert C. Martin's [Transformation Priority Premise](https://blog.cleancoder.com/uncle-bob/2013/05/27/TheTransformationPriorityPremise.html) to guide the choice of successive tests and small behavior-changing transformations. Prefer gradual generalization over prematurely complex implementations.
- For behavior-preserving refactoring, establish passing regression coverage before changing structure. Keep test code maintainable and independent of implementation details where possible.
- Link applicable tests to the requirements and test scenarios they verify. A declared trace is not proof of execution or success.
- Check actual supported outputs and destinations where relevant, not just successful compilation; use independent fixtures alongside dogfooding.

## Dogfooding and executable examples ^HB-002

When a product can be used for its own development or realistic engineering work, exercise new or materially changed functionality in that workflow and verify actual observable results. A syntax sample alone is not a live invocation. Independent positive, negative, boundary and regression fixtures remain necessary: dogfooding can reproduce the same defect as the implementation. Keep copyable tutorials and reference examples executable where appropriate; compare documented inputs and independent expected outcomes in disposable projects, and distinguish planned from implemented capability.

```{figure} _figures/dogfooding.svg
:alt: A dog in a chef's hat critically tastes dog food from his own bowl. A typewriter beside him holds his notes, "Great crunch. Too salty. Fix it!" Two customer dogs wait at a hatch with the sign "We open when the chef's bowl is empty."
:width: 75%

Taste it yourself, note what is wrong, and fix it before you serve it.
```

## From quality objective to evidence

Product quality is an explicit engineering concern, not a by-product of passing tests. The ISO/IEC 25010:2023 product quality model identifies functional suitability, performance efficiency, compatibility, interaction capability, reliability, security, maintainability, flexibility and safety. Assess each characteristic for relevance to the product and intended use; document project-specific priorities, measurable objectives and evidence rather than treating those choices as standardized ratings.

For each material objective, identify the affected stakeholder, operating conditions, measurable acceptance criteria, verification method, applicable configuration and evidence. Derive new product requirements through the existing approval workflow rather than silently converting objectives into release obligations.

No universal line-coverage percentage, performance limit or severity threshold is introduced by this document. Establish those criteria with the product owner using representative workloads and risk. Metrics are evidence for a decision, not a substitute for one.

```{figure} _figures/quality-evidence-cycle.svg
:alt: Quality objectives guide measurable requirements and independent verification; results are reviewed and either accepted within scope or corrective actions feed back into the objectives and requirements.

Quality objectives become actionable through agreed requirements, independent evidence and corrective action.
```

Apply risk-based review and independent fixtures to high-consequence behavior. Review quality objectives and remaining risks when the intended use changes, significant defects emerge, or a release is evaluated. A passing quality gate establishes only that its specified checks passed for the identified revision and environment.

## Engineering review and corrective actions

Record independent engineering review findings in the issue tracker of the project, for example with a dedicated label. Each finding has a unique, permanent identifier (the issue number is sufficient), reviewed revision, severity, status, references to the affected items, reproducible evidence, corrective action, and objective closure criteria. Name the affected requirements, design decisions and scenarios by their identifiers; a finding is not itself a new normative requirement.

Severity reflects the consequence: Critical (unacceptable safety, security or integrity impact), High (material violation or unacceptable acceptance risk), Medium (significant but bounded gap), or Low (minor issue). Identify blocking findings explicitly. Status is Open, In progress, Resolved (correction implemented), Verified (closure criteria independently checked), Deferred (approved later disposition), or Rejected (documented reason). Record corrective commits, actual verification results and any approved deferral or rejection. Do not equate Resolved with Verified; retain closed findings and never reuse their identifiers.

Resolve findings in priority and dependency order, using the normal specification-driven and test-driven workflow. A blocking finding prevents acceptance of the affected gate and use of the defective behavior as authoritative evidence. Obtain product-owner agreement for scope changes, deferrals or rejected findings that affect approved obligations. Do not keep a second register in the specification binder; see [specifications and progress](04-conventions.md#specifications-and-progress).

(definition-of-done)=

## Definition of done

For each development increment, assess and update the impacted work products before integration:

- [ ] Affected requirements are specified and agreed, and acceptance criteria are clear.
- [ ] Affected documentation follows the technical writing conventions; editorial revisions preserve meaning and traces, with review and verification evidence.
- [ ] Software design and relevant ADRs are current; significant technical uncertainties affecting this increment are resolved.
- [ ] Test specification includes applicable positive, negative, boundary and regression scenarios.
- [ ] User guide and reference reflect intended and implemented user-facing behavior; applicable copyable examples are verified in disposable projects.
- [ ] Applicable new or materially changed capabilities are exercised in meaningful project dogfooding, with actual supported outputs and specified other-environment behavior verified. Project-specific dogfood obligations remain explicit in tailoring.
- [ ] Production code and test code conform to the design and satisfy the applicable test scenarios.
- [ ] Requirement-to-test traceability is current and passing evidence is recorded.
- [ ] Applicable linting, formatting, tests, documentation builds and CI checks pass.
- [ ] Applicable review findings have recorded dispositions and closure evidence; blocking findings are verified before acceptance.
- [ ] Issues and the pull request reflect actual status, remaining work and evidence. The specification contains no progress information.
- [ ] Changes are coherently committed and follow the approved Git workflow.

This checklist is an impact-based gate, not a requirement to modify unaffected files. Record justified exceptions and partial progress honestly; do not represent incomplete experimentation as verified production behavior.

## Integration, quality and release

Make small coherent commits for minor steps and use feature branches for major increments. Integrate only after applicable checks pass. Choose a controlled integration workflow for the project phase; a direct-integration development phase may precede a pull-request maintenance phase. The project contributor instructions provide commands, source conventions, lint/format rules and narrow exclusion policy; the project design and release plan specify infrastructure, versioning and release gates. Do not tag or publish without the applicable authorization.

The methodology applies equally to human and AI contributors. Neither may bypass requirements, design or verification merely because implementation is easy to generate.

