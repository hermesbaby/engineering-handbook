# Contributing to the Engineering Handbook

Read the [philosophy](docs/01-philosophy.md), [methodology](docs/02-methodology.md), [standards and assurance](docs/03-standards.md), and [conventions](docs/04-conventions.md). Preserve meaning, normative strength, existing identifiers and reference ownership; review changes independently. Apply project-specific tailoring in the consuming project, not by weakening the common baseline.

Apply the [Initial Assessment and Definition of Ready](docs/02-methodology.md#HB-004) before beginning or resuming work, proportionate to the increment. Follow the [Definition of Done](docs/02-methodology.md#definition-of-done) before integration. Human and AI contributors follow the same obligations.

## Verification

Use Python 3.12 and uv, install the pinned dependencies and build strict HTML, trace data and PDF. For PDF install Inkscape and the pinned TinyTeX toolchain (see CI). The default build has no inventory access. Only the explicit administrative publication workflow may write the handbook's inventory; consumers must import it read-only.

```bash
uv venv --python 3.12
uv pip install -r requirements.txt
uv run --no-project sphinx-build -M html docs docs/_build -W --keep-going
uv run --no-project sphinx-build -M tracey docs docs/_build -W --keep-going
uv run --no-project python tools/check_model.py docs/_build/tracey/index.tracey.json
uv run --no-project python -m unittest discover -s tests
uv run --no-project python tools/check_destinations.py --directory docs/_build/html
uv run --no-project sphinx-build -M latexpdf docs docs/_build -W --keep-going
```

Record review and CI evidence before integrating. Do not tag or publish a Tracey release.

## Public HTML deployment

Configure the repository's GitHub Pages build source as GitHub Actions once. The normal workflow packages verified HTML and deploys only on the main branch after both HTML and PDF verification. It checks the resulting public URL and actual item anchors, including all four shared engineering identities, and verifies the source revision stamp on the public site. The inventory publisher writes its independent orphan branch; the Pages job does not write an inventory. Every main push and manual Documentation workflow dispatch on main must deploy and verify the site; a disabled or misconfigured Pages source is a deployment failure. The inventory branch is already initialized, and normal publication never initializes a missing branch.


The HTML publication uses the HermesBaby Material presentation (pinned theme, shared table stylesheet, navigation and PDF header template). The files in `docs/_theme/` are derived from the exact upstream revision recorded in their attribution comments. The Pages artifact includes the verified handbook PDF next to the HTML; the PDF layout and independent trace inventory are unchanged. The strict documentation workflow checks the rendered theme and links. The website uses the exact [HermesBaby visual identity palette](https://github.com/hermesbaby/.github/blob/7970ed08663f67b9431c232e7ff73340747ffdcb/branding/README.md); the project artwork is not recolored. The HTML landing page carries the organization affiliation and links to the HermesBaby ecosystem. Specify column alignment in Markdown tables: left for prose and identifiers, center for compact categorical values, right for comparable quantities. Preserve literal examples and historical fixtures. The organization icon is referenced directly from that revision under the [HermesBaby Brand Asset License](https://github.com/hermesbaby/.github/blob/7970ed08663f67b9431c232e7ff73340747ffdcb/branding/LICENSE.md).
