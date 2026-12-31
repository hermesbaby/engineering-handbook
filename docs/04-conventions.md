# Conventions

The engineering documentation serves human readers first, including readers whose first language is not English. It uses clear, natural American English and precise engineering terminology. A specification describes the product and its obligations; it is not an implementation prompt. The writing conventions apply equally to human and AI contributors.

## Reference framework

The following sources inform the writing conventions. Their adoption is selective and does not establish conformance to the publications.

- [ISO 24495-1:2023, Plain language](https://www.iso.org/standard/78907.html) is the primary editorial reference for clear, reader-oriented engineering documentation. It complements, rather than replaces, discipline-specific guidance on requirements, architecture and other engineering work products.
- [ISO/IEC/IEEE 29148:2018](https://www.iso.org/standard/72089.html) provides the requirements-engineering context and the basis for well-formed requirements.
- [INCOSE Guide to Writing Requirements, version 4 (2023), summary sheet](https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf) provides practical guidance on necessary, appropriate, unambiguous, complete, singular, feasible, verifiable, correct and conforming requirements.
- [ISO/IEC Directives, Part 2, clause 7](https://www.iec.ch/standards-development/isoiec-directives-part-2) provides the convention for differentiating obligations, recommendations, permissions and capabilities.
- [ASD-STE100, Issue 9 (2025)](https://www.asd-ste100.org/about_STE.html), especially its descriptive-writing guidance in Part 1, informs readability, terminology consistency, sentence structure and the distinction between description and procedure. The controlled dictionary and fixed sentence-length limits are not mandatory.
- The [Microsoft Writing Style Guide](https://learn.microsoft.com/en-us/style-guide/global-communications/writing-tips) and [Google Developer Documentation Style Guide](https://developers.google.com/style/voice) provide complementary guidance for natural, readable software documentation.

## Language by document purpose

| Content                           | Preferred formulation                                                                                     |
| :-------------------------------- | :-------------------------------------------------------------------------------------------------------- |
| Stakeholder needs                 | Declarative statements describing what stakeholders need and why.                                         |
| Normative software requirements   | Explicit subject, normative verb, required behavior or property, and applicable conditions and limits.    |
| Architecture and design           | Declarative present tense describing components, responsibilities, interfaces and mechanisms.             |
| Architectural decisions           | Explicit decision, context, rationale, alternatives and consequences; distinguish proposed from accepted. |
| Test specification                | Preconditions, inputs, actions and objectively observable expected results; imperative for actions only.  |
| User guide                        | Descriptive explanations for concepts and behavior; imperative instructions for user tasks.               |
| Methodology and contributor rules | Clear obligations and direct instructions when addressing contributors.                                   |
| Issues and pull requests          | Factual evidence and status; direct action statements for pending tasks.                                  |

A requirement normally follows the pattern: subject + shall (or shall not) + behavior or property + any conditions, constraints and acceptance criteria. For example, "The tool shall resolve identifiers using case-sensitive exact matching." The architecture describes the agreed design: "The identity registry uses case-sensitive exact matching." Present-tense design descriptions do not assert that a mechanism is already implemented; implementation status remains separate, in the issue tracker.

## Normative language

| Form      | Meaning                                                      |
| :-------- | :----------------------------------------------------------- |
| shall     | An obligation imposed by the specification.                  |
| shall not | A prohibition imposed by the specification.                  |
| should    | A recommendation, not a mandatory requirement.               |
| may       | A permitted option.                                          |
| can       | A possibility or capability, not a permission or obligation. |
| must      | An external constraint, where that distinction is necessary. |

Use the same modal meaning consistently. Do not silently convert an obligation to a recommendation, a permission to a capability, or an informative statement to a requirement. The imperative mood is appropriate for steps and contributor instructions, but not for product descriptions or the normal formulation of software requirements.

## General writing conventions ^HB-003

- Use an explicit subject and active voice when that clarifies responsibility. Passive voice is appropriate when the actor is irrelevant or already clear.
- Prefer complete sentences, short focused paragraphs and one principal idea per sentence. Use headings, lists, tables and diagrams when they communicate the structure more clearly than prose.
- Use one consistent term for each engineering concept. Preserve exact technical terms, identifiers, API names, grammar and source syntax; introduce definitions rather than substitute approximate synonyms.
- Prefer direct, precise wording over telegraphic fragments, unnecessary abstractions, repetition and vague qualifiers. State conditions, limits, units, exceptions and responsibility explicitly when established.
- Requirements should be independently understandable and verifiable. Prefer singular requirements for new specifications; use separate statements within an existing item when this improves readability without changing scope. Do not split or merge existing identified items as a purely editorial operation.
- Keep normative text, rationale, examples, planned behavior and observed evidence distinguishable. An illustrative example is not an additional requirement or verification result.
- Treat readability targets as guidance, not a mechanical word-count gate. Semantic precision takes precedence over brevity and sentence-length targets.

(specifications-and-progress)=

## Specifications and progress

A specification binder describes what is true for a revision of the product, and why. Issues and pull requests describe what should change, who does it and how far it is. Three rules of thumb help to keep them apart:

1. **If a sentence becomes wrong only because work progressed, it belongs in an issue.** The product did not change, so the specification should not need a change either.
2. **If a document only grows by dated entries, it is a log.** Logs belong in issues, pull requests and releases.
3. **Derived status is fine; status that someone maintains by hand is not.** A coverage view that a tool generates from the trace relationships is always current.

These rules indicate a smell, not an error. Use judgment.

| Statement in a specification                                | Assessment                                                     |
| :---------------------------------------------------------- | :------------------------------------------------------------- |
| "The writer switch waits for the acceptance of the reader." | Smell: wrong as soon as the reader is accepted.                |
| "Automatic discovery: planned."                             | Smell: wrong as soon as the work is done. Plan it in an issue. |
| "Version 1 of the format is read-only."                     | Fine: changes only when the product changes.                   |
| "This decision is superseded by a later one."               | Fine: the decision itself changed.                             |
| A generated list of requirements without a test             | Fine: derived from the current documents.                      |

Keep the effort for tracking small:

- Work that fits in one pull request needs no issue. The pull request is the record.
- Open an issue if the work outlives one pull request, needs a decision or matters to users.
- Bundle small related tasks in one issue with a checklist. Give a task its own issue only when it needs its own discussion.

The [reviewer's checklist](06-playbooks/index.md#reviewers-checklist) contains the corresponding questions.

(recommended-specification-binder)=

## Recommended specification binder structure

**Organize engineering knowledge by its purpose, not by the chronological order in which it was created.** The binder is the enduring, version-controlled engineering memory of a product. The [development workflow](02-methodology.md#HB-001) describes how contributors establish, change and verify that knowledge in each increment. The structure and the workflow complement each other: the workflow identifies the information to consult or update; the binder makes that information discoverable and helps identify which engineering activity to revisit when a discrepancy is found.

The following reference structure is adapted from [sphinx-tracey's specification binder](https://github.com/hermesbaby/sphinx-tracey/blob/9ac0e51934bec6683a361b659d604f86f71f7355/docs/index.md). It is a recommendation, not a mandatory directory hierarchy or a claim that every engineering work product is required for every project.

```text
docs/
├── index.md
├── 01-overview/
├── 02-user-documentation/
│   ├── 01-user-guide/
│   ├── 02-engineering-practices/
│   └── 03-reference/
├── 03-specification/
│   ├── 01-stakeholder-requirements/
│   ├── 02-system-and-software-requirements/
│   ├── 03-architecture/
│   ├── 04-detailed-design/
│   ├── 05-interface-specifications/
│   └── 06-design-decisions/
├── 04-verification-and-assurance/
│   ├── 01-test-specification/
│   ├── 02-technical-feasibility/
│   └── 03-verification-evidence/
├── 05-development-and-maintenance/
│   ├── 01-engineering-tailoring/
│   └── 02-maintainer-guide/
├── 06-evolution/
└── _figures/
```

| Section                      | Guiding question                                      | Typical contents                                                                                         |
| :--------------------------- | :---------------------------------------------------- | :------------------------------------------------------------------------------------------------------- |
| Product overview             | What is the product and why does it exist?             | Purpose, intended use, context, capabilities and value.                                                  |
| User documentation           | How do I use it?                                      | Tutorials, task-oriented guides, examples, limitations and reference information.                        |
| Product specification        | What is required, how is it designed and why?         | Stakeholders and needs, requirements, architecture, detailed design, interfaces and accepted decisions.   |
| Verification and assurance   | How do we establish confidence in the product?        | Test scenarios, feasibility hypotheses and conclusions, risks and references to version-specific evidence. |
| Development and maintenance  | How do we develop and maintain it?                    | Project-specific tailoring, contribution, build, maintenance and release procedures.                      |
| Evolution                    | In which direction might the product develop?         | Strategy, candidate capabilities and relevant engineering history, clearly distinguished from approved scope. |

### Rules of thumb

- Start small. An individual Markdown file is sufficient for a topic until its size or complexity justifies subdivision. When splitting it into a directory, provide an `index.md` describing the section and linking to its contents.
- Use numeric prefixes when a stable reading order is useful. Treat them as navigation, not engineering item identities or process-stage numbers. Preserve identifiers, relationships and meaningful links when moving or subdividing documents.
- Provide a root index with purpose, scope and reading paths for users, developers, reviewers, auditors and AI contributors. Documents should be findable both through navigation and through traceability.
- Tailor the structure to the product, audience, applicable obligations, complexity and risk. Systems projects may distinguish system, hardware and software specifications; small software projects may combine architecture and detailed design. Avoid empty placeholder hierarchies.
- Keep one authoritative location for each engineering item and use references elsewhere. Distinguish requirements, design, user guidance, candidate ideas and verification evidence, even where they share a document.
- Record project-specific methodology and applicable handbook revision in engineering tailoring; link to the common handbook rather than copy it. Keep progress, dated logs and pending tasks in issues, pull requests or release records as described in [Specifications and progress](#specifications-and-progress). Retain or reference durable, revision-specific evidence as appropriate; a generated summary is not a substitute for the underlying evidence.

### Relationship to the engineering workflow

The [workflow's activity-to-work-product mapping](02-methodology.md#HB-001) provides the forward direction: each activity consults and, when warranted, updates the relevant binder contents or repository records. The binder provides the reverse direction: its contents, explicit trace relationships and review findings direct contributors to the appropriate activity when deficiencies are discovered.

For example, a test scenario without an objectively observable expected result calls for test specification; an ambiguous requirement calls for requirements engineering; an unsupported design assumption calls for design and possibly a feasibility experiment. A failing executable test can reveal any of these deficiencies, not just an implementation defect. Correct the source of the problem according to the workflow feedback paths, then reconcile affected downstream work products.

Do not infer a process dependency or traceability relationship from folder order or containment. The same section can be consulted and refined during several activities; the overview and evolution sections are cross-cutting context rather than additional development stages. Review the consistency of the affected work products in every increment instead of treating completion of a document or directory as a process gate.

## Plain language in engineering documentation

ISO 24495-1:2023 provides a language-independent approach to communication that takes the reader's purpose, knowledge and context into account. Plain language is not a controlled vocabulary or a requirement to simplify technical concepts for a general audience. It preserves the precision and detail qualified readers need. The following application of its four principles is specific to engineering documentation.

| Principle | Application to engineering documentation |
| :-------- | :--------------------------------------- |
| Relevant | Identify the intended readers, their tasks and the information they need to make engineering decisions. Include necessary constraints, rationale and evidence; omit unrelated or redundant content. |
| Findable | Organize information around readers' tasks and engineering concepts. Use informative headings, stable identifiers, navigable cross-references, and tables or diagrams when appropriate. |
| Understandable | Use natural language, consistent technical terms, explicit actors and conditions, and explain unfamiliar concepts at the level appropriate for the audience. Preserve technical precision and normative distinctions. |
| Usable | Check whether intended readers can apply the information to their tasks, such as implementing a requirement, reviewing a decision, executing a test or operating a product. Use feedback and observable task outcomes to improve the documentation. |

These principles reinforce each other. Readability scores and automated style checks can help identify potential problems, but they cannot establish whether a document is useful or technically correct. Review the rendered document as well as its source; assess usability with representative readers and tasks in proportion to the scope and risk of the change. Where direct reader evaluation is not feasible, record the limitations of alternative review evidence rather than claim equivalent validation.

### Examples

The examples illustrate editorial choices, not new product requirements.

| Document purpose | Less direct formulation | Preferred formulation |
| :--------------- | :---------------------- | :-------------------- |
| Requirement | The execution of the validation of configuration parameters shall be performed by the system before the initiation of measurement. | The system shall validate the configuration parameters before starting the measurement. |
| Architecture description | The persistence of measurement data is facilitated through the utilization of a document-oriented database. | The system stores measurement data in a document-oriented database. |
| Design description | Implement a parser that extracts identifier definitions from Markdown documents. | The parser extracts identifier definitions from Markdown documents. |

The design example assumes that the mechanism is already an agreed design rather than a pending implementation task. The appropriate grammatical form depends on the purpose and approved status of the statement.

### Application by human and AI contributors

The same editorial expectations apply regardless of who writes the documentation. Use the following guidance when writing, reviewing or instructing an AI contributor:

> Apply the plain language principles of ISO 24495-1:2023. Write precise, concise, natural language appropriate to the intended technical audience. Preserve technical meaning, established terminology, normative distinctions, traceability and necessary engineering detail. Organize information so readers can find, understand and use it. Follow the document-specific writing conventions and the meaning-preserving revision procedure.

For a documentation review, consider whether:

- The intended readers and their tasks are identifiable, and the information is relevant to them.
- Readers can locate the relevant information, including applicable constraints and references.
- Wording, terminology, structure and illustrations communicate the intended meaning without introducing ambiguity or losing precision.
- The information supports the intended engineering or user task, with appropriate review or usability evidence.
- Any editorial rewrite preserves obligations, scope, identifiers and traceability.

ISO 24495-1 is the general editorial reference; ISO/IEC/IEEE 29148 informs requirement quality, the ISO/IEC Directives inform normative forms, and selected ASD-STE100 guidance supports clarity and consistency. The [ISO House Style](https://www.iso.org/ISO-house-style.html) provides additional publicly accessible guidance on applying plain language to technical standards. A claim of conformity to ISO 24495-1 requires a separate scoped assessment against the applicable standard; following this handbook or using the above AI instruction alone does not establish conformity.

## Meaning-preserving editorial revisions

A linguistic revision is a refactoring of the specification, not a change to the agreed product. Before editing, identify the exact baseline revision. Compare each revised item with its original and preserve all obligations, prohibitions, permissions, optionality, actors, conditions, logical operators, quantifiers, limits, exceptions, error handling, acceptance criteria and implementation or verification status. Preserve intended ambiguity if resolving it would require a product-owner decision; record the issue separately rather than guess.

Keep item identifiers, defining anchors, structural scopes, relationship types and endpoints, and authored trace references intact. Do not alter literal examples, grammar, decision tables, code, historical evidence or test inputs while improving surrounding prose unless separately justified and approved. In documentation processed by a traceability tool, wording and structural changes can affect recognized occurrences and typed edges even when the prose appears equivalent.

Review the old and new text item by item, checking that the revised statement implies the original and the original implies the revised statement. An excluded option must not become merely optional. An explicit verification activity must not become only a statement of its expected result. Introducing a grammatical subject must neither impose a new component responsibility nor broaden the scope of an obligation. Preserve the approval status of planned capabilities separately from implementation status. Use an independent reviewer when available. Compare the derived trace models from the baseline and revision for item identities, families, semantic edges, authored reference ownership and diagnostics; allow only justified presentation and source-position differences. Verify applicable regression tests and strict documentation builds with actual HTML and PDF output. Automated checks supplement semantic review but cannot establish equivalence of natural-language specifications on their own.

Record the baseline, the scope of the editorial change, semantic-review results, trace comparison and build evidence. Keep editorial changes separate from changes of behavior, requirements, decisions or evidence. If equivalence is uncertain or the original is inconsistent, stop the affected rewrite and obtain product-owner agreement in a separate change.

## Documentation identity and presentation

Engineering documentation is a controlled source artifact, but exported pages often circulate separately from Git or the complete document. Readers need to identify the project, document, revision and canonical source repository. Use human-readable provenance, not a second source of truth or a certification of review, approval or release. A dirty working tree, unknown metadata and incomplete history must not be presented as an exact clean release. Keep private credentials and machine-local details out of published metadata.

Prefer readable layouts, adaptive figures and useful table widths over hardcoded presentation tweaks. Preserve aspect ratio, captions and native numbering and destinations; verify the actual rendered outputs, including pagination, links, cover and representative pages. Technology-specific geometry and styling belong to the relevant profile or product tailoring.

### Table column alignment

Choose column alignment by the semantic role of its contents, not by a uniform visual default. Use these rules of thumb:

| Content                                    | Alignment |
| :----------------------------------------- | :-------- |
| Requirements, descriptions and explanations | Left      |
| Identifiers, references and commands        | Left      |
| Compact status and priority indicators      | Center    |
| Traceability matrix cells                   | Center    |
| Comparable numerical quantities and totals  | Right     |

Left alignment provides a consistent starting point for reading prose and scanning identifiers. Centering helps compare compact categorical values and matrix intersections, but becomes harder to read when text wraps. Right alignment makes numerical magnitudes easier to compare; numeric-looking identifiers, version strings and lists of references are not quantities. Use consistent precision and units where numbers are compared.

Express the column alignment explicitly in the Markdown delimiter row (`:---` for left, `:---:` for center, `---:` for right). For tables generated by a documentation extension, apply the equivalent semantic alignment through its renderer or stylesheet. Verify the actual rendered result; not all output builders interpret alignment hints identically. Do not modify the meaning, item identities, traceability, historical evidence or literal syntax examples merely to improve presentation.

For example, the table below also demonstrates all three alignments:

| Activity       |  Status  | Items |
| :------------- | :------: | ----: |
| Design review  | Complete |    12 |
| Test review    | Pending  |     3 |

## Repository conventions

Use version-controlled source, reproducible dependency definitions, documented quality commands and narrow, justified exclusions. Preserve historical evidence and original fixture bytes. Use clear contributor entry points with reading order and precise commands. Do not bypass checks by broadening exclusions or suppressing tests. Project-specific settings, build tooling and commands remain in project instructions.
