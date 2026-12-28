# Contributing to the Engineering Handbook

Read the [philosophy](docs/01-philosophy.md), [methodology](docs/02-methodology.md), [standards and assurance](docs/03-standards.md), and [conventions](docs/04-conventions.md). Preserve meaning, normative strength, existing identifiers and reference ownership; review changes independently. Apply project-specific tailoring in the consuming project, not by weakening the common baseline.

## Verification

Use Python 3.12 and uv, install the pinned dependencies and build strict HTML, trace data and PDF. For PDF install Inkscape and the pinned TinyTeX toolchain (see CI). The default build has no inventory access. Only the explicit administrative publication workflow may write the handbook's inventory; consumers must import it read-only.

```bash
uv venv --python 3.12
uv pip install -r requirements.txt
uv run --no-project sphinx-build -M html docs docs/_build -W --keep-going
uv run --no-project sphinx-build -M tracey docs docs/_build -W --keep-going
uv run --no-project python tools/check_model.py docs/_build/tracey/project.tracey.json
uv run --no-project sphinx-build -M latexpdf docs docs/_build -W --keep-going
```

Record review and CI evidence before integrating. Do not tag or publish a Tracey release.
