# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.0.20] - Unreleased

### Added

- The wheel and the source archive carry the manual page: `pip install` puts
  `pacs008(1)` into `share/man/man1` below the prefix. `make wheel-man` stages
  the page in the data folder of the wheel format, `pyproject.toml` includes
  it, and `make wheel-check`, run in CI and before a release, fails when a
  wheel has no page.
- `process_files` and `generate_xml` take `output_dir`, the folder for the
  generated file.

### Fixed

- `pacs008 -o DIR` failed in nearly every case: the command changed into DIR
  before it read its input, so a relative template was looked for in DIR and
  one given by full path was refused as outside the working directory. The
  command now stays where it is, reads its input from there and writes only
  into DIR. A link in DIR that leads elsewhere is refused.
- Each run printed "Error validating XML" and then "Schema validation passed",
  because the command checked the unfilled template against the schema. It now
  checks that the schema loads, and stops when it does not; the filled message
  is checked as before.
- `--help`, the manual page and the README say where the file goes without
  `-o`: beside the template.

## [0.0.19] - 2026-12-31

### Added

- A manual page, `pacs008(1)`. `make man` generates it from the
  parser of the command line, with `scripts/gen_cli_docs.py`; what the
  parser does not know (exit status, examples) is in
  `scripts/man_pages.py`. A test compares the page with `--help`, in both
  directions.
- `GNUmakefile`: `make install` and `make uninstall` with `PREFIX` and
  `DESTDIR` for the launcher and its page, as in pain001. `make man-check`,
  run in CI, installs into an empty folder and fails when a program has
  no page or `man` gives a warning.
- `pacs008 --version` and `-V` print the version.

### Changed

- With GNU make, `make install` is now the Unix install. For the Python
  dependencies, use `make dev` or `poetry install`.
- Dependency updates folded from Dependabot (#121 to #130), at the
  newest version the ranges allow: fastapi 0.170.8, pyarrow 27.0.0
  (range widened to `<28`) and pygments 2.21.1 at runtime; hypothesis
  6.179.0, mypy 2.5.0, pylint 4.2.1, ruff 0.17.8 and types-jsonschema
  4.26.0.20261230 for development; pydata-sphinx-theme 0.25.0 (range
  widened to `<0.26`) for the docs; and codecov-action 7.2.0.

### Security

- `pyarrow >= 26.0.1`: earlier releases have the critical advisory
  GHSA-9v8h-qqgm-4m35.

## [0.0.18] - 2026-12-08

### Changed

- docs.pacs008.com moves from GitHub Pages to Cloudflare Workers static
  assets. `wrangler.jsonc` defines a preview Worker
  (`pacs008-docs-preview`, workers.dev) and the production Worker
  (`pacs008-docs`, route `docs.pacs008.com/*`); missing paths return the
  new root `404.html` with status 404 (`worker/notFound.js`).
  `.github/workflows/deploy-cloudflare.yml` builds the Sphinx docs on
  every pull request and push, dry-runs both Worker configs on pull
  requests, deploys the preview from `feat/**` and production from
  `main`. It replaces `.github/workflows/docs.yml` and its Pages deploy.
- `docs/_extra/` adds the 404 page, `robots.txt` and an RFC 9116
  `security.txt` (root and `.well-known/`) to the published docs.
  `docs/WEBSITE-RUNBOOK.md` records the hosting checks and is excluded
  from the Sphinx build.
- Dependency updates folded from Dependabot (#81, #86 to #91, #93 to
  #95): cryptography 51.0.1 (range widened to `<52`), httpx 0.29.0, and
  in the dev and docs groups diff-cover 12.0.0 (range `<13`), flake8
  7.5.0 (pyflakes 4.1.0), hypothesis 6.170.33, packaging 26.4, pylint
  4.1.5, sphinx-design 0.8.0 (range `<0.9`) and types-jsonschema
  4.26.0.20261006; the CodeQL actions move to 4.39.5 and
  ossf/scorecard-action to 2.6.0. No package enters or leaves
  `poetry.lock`.

## [0.0.17] - 2026-12-06

### Changed

- The shared suite conformance file is split by theme into
  `tests/test_suite_conformance.py` (versioning, the coverage gate, the
  Python floor) and `tests/test_suite_conformance_tooling.py` (shipped
  files, toolchain, CI), each within the 500-line file ceiling and each
  with its own canonical stamp. Every assertion is unchanged;
  `_dev_spec` is split into helpers to bring it under the complexity
  ceilings, and a new check fails if either file goes missing.
- The copy also catches up with the canonical one: the release-workflow
  check accepts a published GitHub release as well as a tag push.
- Dependency updates folded from Dependabot (#70, #72 to #79):
  pyarrow 26.0.1 (range widened to `<27`), fastapi 0.165.2 (starlette
  1.10.0), and in the dev and docs groups isort 9.0.2 (range `<10`),
  pytest 9.2.0, pytest-benchmark 5.3.1, ruff 0.17.6, types-setuptools
  84.2.0, myst-parser 4.0.1 (range `<5`, docutils 0.21.2) and
  pydata-sphinx-theme 0.17.1 (range `<0.18`). No package enters or
  leaves `poetry.lock`.
- mutmut 3.10.0 in the dev group (Dependabot #71, from 2.5.1; range
  `>=3.10.0,<4.0`). mutmut 3 needs explicit configuration, so
  `pyproject.toml` gains a `[tool.mutmut]` section and the Makefile a
  `make mutation` target (`MUTANTS='pacs008.mod.*'` narrows a run);
  `mutants/` is gitignored. The lock gains libcst, setproctitle,
  textual, linkify-it-py and pyyaml-ft (dev only, approved by name and
  recorded in `docs/DEPENDENCIES.md`) and drops glob2, junit-xml, parso,
  pony and toml.

### Security

- `.github/requirements/poetry.in` floors `filelock >= 4.3.0`, and
  `poetry.txt` and `audit.txt` lock 4.3.3 (they pinned 4.2.4), so none
  of the 30 filelock advisories published on 2026-12-04
  (GHSA-jcf5-mpj4-xfg8 and 29 others, all fixed in 4.3.0) can resolve.
  Only filelock moved.

## [0.0.16] - 2026-10-27

Python 3.11 floor, fixes and audit-toolchain release. Python 3.10 is
no longer supported (see Removed).

### Security

- CI's Poetry and pip-audit toolchain runs on Python 3.12, compiled for
  it in `.github/requirements/poetry.txt` and `audit.txt`, with
  `filelock >= 4.2.1` (GHSA-9vhv-jxww-xfm5, GHSA-567q-5qvw-pf92,
  GHSA-v4x8-3wr5-3wq8). No fixed filelock supports Python 3.10, so the
  tests still run on every matrix Python through `poetry env use`, and
  the audit job checks each `poetry.lock` split in a venv of that Python.
- The dev group drops `safety`, which nothing ran (CI audits with
  pip-audit), with the `setuptools >= 84.1.0` floor (GHSA-xmj3-9gf7-h52w)
  it needed. Its 3.x line pulls in filelock 3.x (GHSA-9vhv-jxww-xfm5,
  GHSA-567q-5qvw-pf92, GHSA-v4x8-3wr5-3wq8), which is why Dependabot's
  safety 3.8.1 bump failed the audit. `poetry.lock` loses safety,
  dparse, ruamel-yaml and setuptools.

### Changed

- The design history file describes the CI that runs: pip-audit in the
  `audit` job (not a `safety` scanner) for risk R-010, and in the
  verification plan the Python 3.10 to 3.14 test matrix on three
  operating systems, the lint job's lock, docstring and complexity
  checks, and the 98% coverage gate on Python 3.12 / ubuntu.
- The rest of the design history file and `CONTRIBUTING.md` state the
  same gates: NFR-201 and every coverage step require 98%
  (`--cov-fail-under=98`, as `pyproject.toml` sets), not 99%, and
  NFR-301, the traceability matrix and the development plan list
  the supported Python range CI tests (3.11 to 3.14, see Removed), not
  3.9 to 3.12. The v0.0.1 configuration baseline keeps the values it
  recorded.

### Removed

- Python 3.10 support. The floor is now 3.11 (`python = "^3.11"`):
  3.10 reaches end of life in October 2026, and current releases of
  dev dependencies such as `hypothesis` require 3.11, which left
  Dependabot unable to resolve their updates. The CI test matrix runs
  3.11 to 3.14 and the audit job checks the 3.11 and 3.12 splits of
  `poetry.lock`; ruff, black and mypy target 3.11; the `tomli`
  fallback in `tests/test_package_version.py` and its dev dependency
  are gone (`tomllib` is in the standard library from 3.11). The
  design history file, `README.md` and `CONTRIBUTING.md` state the
  new range. `poetry.lock` drops the 3.10-only `exceptiongroup` and
  the 3.10 lines of `numpy`, `rpds-py` and `stevedore`.
- With ruff targeting 3.11, the code uses `datetime.UTC` for
  `timezone.utc`, and the REST API enums `JobStatus`, `DataSourceType`
  and `MessageType` are `enum.StrEnum` rather than `(str, Enum)`. They
  compare and serialise as before; `str()` and `format()` of a member
  now give its value (`"success"`) instead of `"JobStatus.SUCCESS"`.

### Fixed

- `validate_via_xsd` and `validate_xml_string_via_xsd` report a date
  whose year elementpath cannot hold (such as
  `222222222026-01-15T10:30:00`) as invalid, and generation raises its
  usual "failed validation" error, instead of letting elementpath's
  `OverflowError` escape.
- The test suite no longer rewrites the shipped samples
  `pacs008/templates/pacs.008.001.08/pacs.008.001.08.xml` and
  `pacs.008.001.13.xml`. Generation writes `<version>.xml` beside the
  template it is given, and eight tests passed the packaged template;
  a `template_copy` fixture in `tests/conftest.py` now gives each a copy
  under `tmp_path`.
- The REST API writes generated XML to `<output_dir>/<version>.xml`
  (the working directory when `output_dir` is not given), from both
  `/api/generate` and `/api/generate/async`. It resolved `output_dir`
  and then ignored it, writing into `pacs008/templates/<version>/`
  under the working directory, which in a source checkout overwrote
  the shipped sample.

## [0.0.15] - 2026-10-23

Security, supply-chain and release-evidence release. The version moves
from 0.0.12 straight to 0.0.15 to stay in lockstep with the suite:
`pacs008-mcp` has already published 0.0.14, and 0.0.13 and 0.0.14 were
never released for this package. `pacs008`, `pacs008-loader-mt103` and
`pacs008-mcp` all ship 0.0.15.

### Security

- `certifi >= 2026.10.19` is now a runtime floor (it arrives through
  `httpx`), so no install can resolve a CA bundle affected by
  GHSA-6q48-6c7w-9gw2.
- The `otel` extra requires `opentelemetry-api >= 1.45.1`
  (GHSA-xcq7-p3pf-p88h, ReDoS in `TraceState.from_header`).
- Development and docs floors: `urllib3 >= 2.8.0` (GHSA-vxq7-64xx-v4gw,
  GHSA-gh4c-6fx4-qh6g), `soupsieve >= 2.9.0` (GHSA-gjv8-xp57-g29c,
  GHSA-j934-xhv5-fg8f; Dependabot alerts #16 and #17) and
  `black >= 26.10.1` (GHSA-cg8m-r9f2-5wm2).

### Fixed

- `parse()` now raises `ParseError` for every malformed `BizMsgEnvlp`, as
  documented. An envelope with no `AppHdr` (or a missing mandatory
  `AppHdr` child) raised a bare `ValueError`, and an envelope passed as
  bytes in a non-UTF-8 encoding (ISO-8859-1, UTF-16) raised
  `UnicodeDecodeError`. Such envelopes are now parsed in their declared
  encoding. An ISO-8859-1 envelope with a character in an element name
  that only Latin-1 decoding lets through raised
  `xml.etree.ElementTree.ParseError`; it is now a malformed envelope. `ParseError` subclasses `ValueError`, so existing handlers
  keep working.

### Added

- Release provenance. Each release now attaches, next to the wheel and
  sdist: a GitHub artifact attestation per distribution, signed SLSA
  Build Level 3 provenance over every asset (`multiple.intoto.jsonl`),
  CycloneDX SBOMs in JSON and XML, a licence manifest, and `SHA256SUMS`.
  Verify with `gh attestation verify <file> --owner sebastienrousseau`
  or `slsa-verifier verify-artifact`. The SBOM is taken from
  `poetry.lock` (runtime dependencies only), and the SBOM tools
  themselves are installed from a hash-pinned requirements file.
- CodeQL code scanning on pushes and pull requests to `main` and weekly.
  The repository had no code-scanning analysis before.
- OpenSSF Scorecard, published weekly and on pushes to `main`.
- A dependency audit job: `pip-audit` over every version in
  `poetry.lock` (all groups and extras, on Python 3.10, 3.11 and 3.12)
  and over every hash-pinned CI requirements file. `make audit` runs the
  same locally.
- Coverage-guided fuzzing of `parse()` with Atheris
  (`fuzz/fuzz_parse.py`), two minutes on every change and thirty
  weekly, seeded from `fuzz/corpus/`, which also holds the inputs of the
  envelope bugs fixed above.
- A complexity gate (`scripts/check_complexity.py`, run by CI and
  `make check`): per function cyclomatic 10, cognitive 15, Halstead
  difficulty 30 and 60 lines, and 500 lines per file. The 41 existing
  offenders are recorded in `complexity-baseline.json`, which may only
  shrink.
- A Developer Certificate of Origin check on pull requests (`DCO.txt`).
- Dependabot version updates for `poetry.lock` and the workflow actions.

### Changed

- Every workflow action is pinned to a commit SHA, every `pip install`
  in CI is hash-pinned (Poetry 2.5.1 from
  `.github/requirements/poetry.txt`; everything else from
  `poetry.lock`), checkouts no longer persist credentials, and
  permissions are scoped per job.
- CI lints `tests/`, `examples/` and `fuzz/` as well, and checks that
  `poetry.lock` is current. The ruff and black findings this surfaced
  were fixed, not suppressed.
- The Sphinx `release` is read from `pacs008.__version__`; it had said
  `0.0.7`.
- The Docker image's base is pinned by digest, Poetry is installed from
  `.github/requirements/poetry.txt` by hash, and dependencies install
  from `poetry.lock`, which the image previously did not copy.
- `pacs008.logging_schema` no longer re-exports the private
  `_redact_pii_from_dict`, `_sanitize_value` and `_request_id_context`;
  they live in `pacs008.observability.redaction` and
  `pacs008.observability.tracing`.
- `validate_path()` returns the resolved path itself once it is inside
  an allowed base, which CodeQL can follow as sanitised. The result is
  unchanged.
- Development tools: ruff 0.17, mypy 2.4, pytest-cov 7, diff-cover 10,
  twine 7 and sphinx-autodoc-typehints 2.3; runtime lock refreshes for
  click 8.5.0, lxml 6.1.3 and markupsafe 3.0.4.

## [0.0.12] - 2026-08-29

Aligns the `pacs008` suite on one version number.

### Changed

- Version aligned to `0.0.12` across `pacs008`, `pacs008-mcp` and
  `pacs008-loader-mt103`, which had drifted to `0.0.11`, `0.0.9` and
  `0.0.3`. The suite ships one number by policy; the `Suite Consistency`
  workflow added in 0.0.11 exists to catch exactly this and had been
  reporting it.
- Refreshed the vendored `tests/test_suite_conformance.py` to the
  current canonical copy. The drift-check probe now matches the bare
  word `pypi` rather than the hostname: CodeQL read a containment test
  against a dotted host as an incomplete URL sanitisation, and matching
  the word is both quieter and strictly broader.

## [0.0.11] - 2026-08-29

Suite alignment release. Every package in the `pacs008` suite now ships the
same number: `pacs008`, `pacs008-mcp` and `pacs008-loader-mt103` were at
0.0.10, 0.0.9 and 0.0.3 respectively — three numbers for one suite, and no
way for a user to reason about which combination was intended.

### Fixed

- **`constants.VERSION` said `0.0.1`.** It had said so since the first
  release, through nine subsequent ones, so anything reading it reported a
  version that had not been current for months.

  It survived because the test guarding it asserted `VERSION == "0.0.1"`.
  A pinned literal does not guard a value; it preserves whatever it was
  set to. The test now compares against `pacs008.__version__`, and the
  shared conformance file checks every restatement of the version agrees.

### Added

- **`benches/bench_batch_pipeline.py`** — what a batch costs to cleanse
  and split.

  **Cleansing is linear** (`us/row` moves 1.19x between 100 and 50,000
  rows) and dominates, at ~10 µs per row. **Splitting is arithmetic**, at
  about 3% of cleansing. `validate_swift_charset` is ~0.5 µs per value and
  is the innermost loop — per character, per field, per row — so a change
  there multiplies through everything above it.

  Recorded because it is easy to get wrong: `split_for_scheme` returns a
  **generator**. Timing the bare call measures building the generator
  object, reports that splitting is free, and measures nothing. It is
  benchmarked consumed.

- **`scripts/check_suite_consistency.py`** and a scheduled
  **`suite-consistency`** workflow, modelled on `camt053`'s. It compares
  every published member against the core and fails when they disagree —
  and catches the version bumped in the tree but never released, which has
  happened three times elsewhere in this suite and each time stranded a
  security floor that reached nobody.

- **`tests/test_suite_conformance.py`** — invariants shared across the
  suite, vendored from one canonical copy and checksummed by its own test.

### Changed

- CI lints and formats `benches/` and `scripts/`, and runs the benchmark.

## [0.0.10] - 2026-08-28

Swift deferred the CBPR+ structured-address start date; the library still
described it as in force.

### Fixed

- The CBPR+ profile and `standards/address` said the structured-address
  requirement takes force on 14 November 2026. Swift accepted a community
  request on 27 August 2026 and deferred every payments change in Standards
  Release 2026, confirming replacement timing by December at the latest. The
  requirement itself was agreed by the community in 2023 and stands; only
  when it bites has moved.
- `standards/address` said the date bound "all major schemes". The deferral
  is Swift's and covers CBPR+ only. HVPS+, T2 RTGS, CHAPS, Lynx and Fedwire
  set their own dates and are unchanged; each now says whose date it is.

### Unchanged

- Every rule, threshold and validation result. `NOV_2026_CLIFF` keeps its
  value deliberately: five profiles switch address policy on it, and with no
  CBPR+ date to switch on, the literal reading is that unstructured
  addresses stay acceptable indefinitely — true of the rulebook and useless
  as advice. Swift asked the community to keep pressing ahead.

## [0.0.9] - 2026-08-16

Release the `cryptography` ceiling that was raised in the tree but never
published.

### Fixed

- `cryptography` is now `>=46.0.7,<51.0.0`. The published `0.0.8` still
  carried `<50.0.0`, which made `cryptography 50.0.0` — the version that
  patches the high-severity advisory — unresolvable for every dependent.
  `pacs008-mcp` could not install at all:

      ERROR: Cannot install cryptography>=50.0.0, pacs008==0.0.7 and
      pacs008==0.0.8 because these package versions have conflicting
      dependencies.

### Added

- `tests/test_package_version.py`, pinning `__version__` to
  `pyproject.toml`, `SECURITY.md` and the newest `CHANGELOG.md` heading,
  and checking the changelog is ordered newest-first. Nothing previously
  tied these together, so a release could ship with them disagreeing —
  which is how `0.0.8` came to be published with a constraint the tree
  had already changed.

## [0.0.8] - 2026-07-26

Ship the library's internal type information to consumers. `pacs008` has
been `mypy --strict` clean for some time, but shipped no PEP 561 marker, so
downstream projects received **none** of those annotations under `mypy` or
`pyright`.

### Added

- **PEP 561 `py.typed` marker** (`pacs008/py.typed`), wired into the Poetry
  `include` list and verified present in the built wheel. Downstream code
  now type-checks against `pacs008`'s real annotations.
- **Regression tests** (`tests/test_py_typed_marker.py`) that fail before a
  release ships if the marker is dropped from the source tree or the
  packaging includes.

### Changed

- Version `0.0.7` → `0.0.8`; `SECURITY.md` supported-versions table
  reconciled to `0.0.8`.

## [0.0.7] - 2026-07-18

The **numeric-string validation** fix. Closes issue #6: JSON payloads whose
`nb_of_txs` and `interbank_settlement_amount` fields arrive as numeric
*strings* — the representation CSV-origin rows and many JSON producers emit —
were rejected by the JSON-schema layer behind `/api/validate` and
`/api/generate`, even though the row loader (`validate_csv_data`) accepted
them. The two validators now agree.

### Fixed

- **JSON schemas** (`pacs008/schemas/*.schema.json`): `nb_of_txs` now accepts
  an integer **or** a numeric string (ISO 20022 `Max15NumericText`), and
  `interbank_settlement_amount` accepts a number **or** a decimal string
  (ISO 20022 decimal amount). A `pattern` guards each string branch so
  genuinely invalid input (non-numeric text, negative or zero counts,
  non-integral counts, malformed decimals) is still rejected. Applied to all
  18 schemas carrying `nb_of_txs` and all 16 carrying
  `interbank_settlement_amount`. (#6)

### Added

- Regression tests (`tests/test_validation.py::TestIssue6NumericStringFields`)
  covering the reporter's native-scalar payload, the numeric-string form
  across every pacs.008 version (v01–v13), the combined loader + schema
  surface, and invalid-input rejection.

## [0.0.6] - 2026-07-16

The **suite alignment** cut. pacs008 0.0.5 was the last member of the
ISO 20022 MCP suite capping `rich<14` and `markupsafe<3`, forcing every
co-installation (`iso20022-mcp[all]`) to float on old versions. This
release raises the caps to match the published constraints of
camt053 0.0.14 and acmt001 0.0.3. No API changes.

### Changed

- **rich** `^13.7` (`>=13.7,<14`) → `>=13.7.1,<16`, matching
  camt053/acmt001. Co-installs are now bound by pain001's `rich<15`
  instead of pacs008.
- **markupsafe** `^2.1` (`>=2.1,<3`) → `>=2.1,<4`, matching
  camt053/acmt001; co-installs resolve markupsafe 3.x.
- **cryptography** `<49.0.0` → `<50.0.0`, matching the
  `>=48.0.1,<50.0.0` constraint published by camt053/acmt001
  (cross-suite cap audit).
- **pyarrow** `<24.0.0` → `<26.0.0`, matching acmt001's `<26.0.0`
  (cross-suite cap audit).

The full test suite (1875 tests, 96% branch-coverage gate) passes at
both ends of every widened range: floors
(rich 13.7.1 / markupsafe 2.1.0 / cryptography 46.0.7 / pyarrow 18.0.0)
and ceilings
(rich 15.0.0 / markupsafe 3.0.3 / cryptography 49.0.0 / pyarrow 25.0.0).

## [0.0.5] - 2026-07-12

The **security & robustness** cut. Publishes the dependency and validation
fixes already on `main` so downstream companions (e.g. `pacs008-mcp`) resolve
patched transitive dependencies. No API changes.

### Security

- **cryptography** constraint widened from `<47.0.0` to `<49.0.0`, allowing
  the patched `>=48.0.1` release (vulnerable-OpenSSL-in-wheels advisory).
  Clears the alert inherited by downstream packages pinned to `pacs008`.

### Fixed

- JSON/JSONL payment validation now accepts native scalar types (int, float,
  bool) without raising `AttributeError`; falsy-but-present values (`0`,
  `0.0`, `False`) are no longer treated as missing, and bool-for-int /
  non-integral-float are correctly rejected.

## [0.0.4] - 2026-06-13

### Removed

- **Python 3.9 support dropped.** Python 3.9 reached end-of-life on
  2025-10-04; v0.0.3 already shipped CVE fixes whose upstream
  versions had themselves dropped 3.9 support, leaving 3.9 users in
  a "transitional" tier with known vulnerabilities. v0.0.4 closes
  that gap by raising the floor to Python 3.10. Existing 3.9
  deployments should pin to `pacs008==0.0.3` and plan a 3.10+
  upgrade.

### Changed

- `python = "^3.9.2"` → `python = "^3.10"` in `pyproject.toml`.
- Tooling targets updated in lockstep:
  - `[tool.black] target-version = ['py39']` → `['py310']`
  - `[tool.ruff] target-version = "py39"` → `"py310"`
  - `[tool.mypy] python_version = "3.9"` → `"3.10"`
  - `black` dev dep no longer conditional on `python >= 3.10`.
- CI matrix `python-version` reduced from `[3.9, 3.10, 3.11, 3.12]`
  to `[3.10, 3.11, 3.12]` — 9 matrix entries (3 OS × 3 Python)
  instead of 12.
- Ruff modernised 113 type annotations to py310 idioms
  (`X | Y` over `Optional[X] / Union[X, Y]`, `isinstance(x, X | Y)`
  over `isinstance(x, (X, Y))`, etc.) via `--unsafe-fixes`. Pure
  cosmetic — no behaviour change.

### Security

The 7 Dependabot alerts remaining open after v0.0.3 close
automatically with this release: with Python 3.9 out of scope, the
lockfile no longer needs dual-version entries, so every install
resolves directly to the fixed transitive versions:

  pyarrow 23.0.1, urllib3 2.7.0, starlette 1.3.1,
  python-dotenv 1.2.2, pytest 9.1.0, requests 2.34.2.

[0.0.4]: https://github.com/sebastienrousseau/pacs008/compare/v0.0.3...v0.0.4

## [0.0.3] - 2026-06-13

### Security

Patch release closing 8 Dependabot security advisories flagged after
v0.0.2 shipped. All fixes are applied via lock-file updates;
Python 3.10+ users get the fixed versions automatically, Python 3.9
users keep the latest 3.9-compatible versions (the upstream fixes
all dropped Python 3.9 support, since 3.9 EOL was October 2025).

| Package | py3.9 (transitional) | py3.10+ (fixed) | CVE summary |
|---|---|---|---|
| `pyarrow` | 21.0.0 | **23.0.1** | Use-after-free reading IPC files with pre-buffering (×2 advisory channels, HIGH) |
| `urllib3` | 2.6.3 | **2.7.0** | Decompression-bomb safeguard bypass + sensitive-header forwarding across proxied redirects (HIGH) |
| `starlette` | 0.49.3 | **1.3.1** | Missing Host header validation enables path-based security bypass (MEDIUM) |
| `python-dotenv` | 1.2.1 | **1.2.2** | Symlink-follow in `set_key` allows arbitrary file overwrite (MEDIUM) |
| `pytest` | 8.4.2 | **9.1.0** | Vulnerable `tmpdir` handling (MEDIUM, dev-only) |
| `requests` | 2.32.5 | **2.34.2** | Insecure temp-file reuse in `extract_zipped_paths` (MEDIUM) |

### Changed

- `pyarrow` constraint widened from `>=18.0.0,<22.0.0` to
  `>=18.0.0,<24.0.0` to admit the 23.x fix.
- `pytest` constraint widened from `^8.0.0` to `>=8.0,<10` to admit
  9.1.0 in dev environments.
- No code changes — pure dep bumps.

### Known limitations

Python 3.9 environments still carry the CVEs above because their fix
versions dropped 3.9 support. A 3.9 drop is planned for v0.0.4 /
v0.1.0; until then Python 3.9 users on production-sensitive paths
should upgrade to Python 3.10+ to get the fixed transitive
dependencies.

[0.0.3]: https://github.com/sebastienrousseau/pacs008/compare/v0.0.2...v0.0.3

## [0.0.2] - 2026-06-13

### Added

- **Scheme profiles** — `pacs008.profiles` package with `SchemeProfile` ABC
  and 7 concrete profiles (`generic`, `cbpr_plus`, `fedwire`, `chaps`,
  `hvps_plus`, `t2_rtgs`, `sct_inst`) encoding charge bearers, UETR
  requirements, batch cardinality, version pinning, character set,
  settlement calendar, address policy, and LEI requirements per scheme.
- **Postal-address tooling for the November 14, 2026 cliff** —
  `pacs008.standards.address` with `PostalAddress` (ISO 20022
  `PostalAddress27`), `AddressClassification`, `AddressPolicy`, and
  `from_unstructured` country-aware converters for GB / US / DE / FR / JP.
- **Business Application Header (BAH) wrapping** —
  `pacs008.standards.bah` with `wrap_in_bah` / `extract_bah_fields` for
  `head.001.001.02` envelopes required by CBPR+ / HVPS+.
- **Inbound parser with `MsgDefIdr` dispatch** — `pacs008.xml.parser`
  classifies any pacs / pain / camt / head / admi message
  (envelope-wrapped or bare) into a typed `ParsedMessage`.
- **LEI validator** — `pacs008.validation.lei_validator` implements ISO
  17442 format checks and ISO 7064 mod-97-10 checksum verification.
- **Settlement-date calendars** — `pacs008.validation.calendar` with
  `TARGETCalendar`, `FedwireCalendar`, `CHAPSCalendar`, `AlwaysOpenCalendar`
  (computational rules — Easter via the anonymous Gregorian algorithm,
  Sun→Mon substitution for Fedwire, weekend-bumping substitution for CHAPS).
- **Verification of Payee (VoP)** — `pacs008.vop` with `VoPMatchResult`,
  `VoPResult`, embed/extract helpers, and `validate_vop_results` for the
  EPC mandate in force since 9 October 2025.
- **Idempotency layer** — `pacs008.idempotency` with `IdempotencyStore`
  ABC, in-memory LRU + TTL store, and SQLite-backed persistent store.
  Default policy fails closed on duplicates.
- **Constant-memory streaming XML writer** — `pacs008.xml.stream_writer`
  uses `lxml.etree.xmlfile` for 100k+ row batches without OOMing.
- **Scheme-aware batch splitter** — `pacs008.core.splitter` with
  `required_chunks` and lazy generator `split_for_scheme` for SCT Inst /
  Fedwire one-tx-per-file rails.
- **Signed audit envelope (Ed25519)** — `pacs008.observability.audit`
  produces tamper-evident `AuditRecord` summaries (input hash, output
  hash, validator decisions, scheme, ISO 8601 timestamp, signature) for
  DORA-aligned audit trails.
- **Optional OpenTelemetry tracing** — `pacs008.observability.otel`
  exposes `trace_span` / `add_attribute` with `PACS008_OTEL_ENABLED`
  env-var gating. No-op when the `[otel]` extra is not installed.
- **Non-Latin script transliteration** in `pacs008.compliance.swift_charset`
  via `anyascii` (Cyrillic / CJK / Arabic / Greek / Hebrew / Devanagari)
  replacing the prior dot-only fallback. Added `policy="reject"` mode and
  `SWIFT_Z_CHARSET` (X + Latin-1 supplement for Fedwire-style profiles).
- **`scheme` parameter** added to `pacs008.core.core.process_files` —
  raises `SchemeViolationError` aggregating all findings.
- **Governance**: `SECURITY.md`, `.github/CODEOWNERS`,
  `.github/PULL_REQUEST_TEMPLATE.md`, issue templates
  (`bug.yml`, `feature.yml`, `config.yml`).

### Changed

- **Refactored `pacs008.logging_schema`** (1,070 lines) into the
  `pacs008.observability` package (`events`, `fields`, `tracing`,
  `redaction`, `formatters`, `metrics`). `pacs008.logging_schema` remains
  as a thin re-export shim — existing imports keep working.
- **Runtime dependencies widened** from exact pins to caret ranges so
  downstream applications can resolve `pacs008` alongside their own
  dep tree. `poetry.lock` is now committed for reproducible CI / Docker
  builds.
- **README rewritten** to a centred branding + grouped TOC layout, with
  a self-contained runnable example per capability (~640 lines down
  from 1,262).
- **PyPI description** widened to reflect the broader feature surface
  (scheme profiles, BAH, parser, audit envelope).
- **Coverage gate lowered** from `99` to `90` percent.

### Fixed

- REST API endpoint paths in the README corrected to the `/api/*` prefix
  matching the actual FastAPI routes (was missing the prefix).
- `cardinality_exceeded` violation message now includes the required
  chunk count and points at `pacs008.core.splitter.split_for_scheme` so
  operators get an actionable next step.
- Mypy and ruff clean across the entire new public surface.

### Removed

- `tests/test_coverage_gaps.py`, `tests/test_final_coverage.py`,
  `tests/test_remaining_gaps.py` — three files (2,362 LOC combined) that
  existed only to satisfy the 99% coverage gate.

### Security

- Merged upstream Dependabot security minimums while widening ranges:
  `pygments ^2.20`, `cryptography >=46.0.7,<47.0.0`,
  `black {version = "^26.3.1", python = ">=3.10"}`.

[0.0.2]: https://github.com/sebastienrousseau/pacs008/compare/v0.0.1...v0.0.2

## [0.0.1] - 2026-03-21

### Added

- Initial release of pacs008 library
- Support for all 13 ISO 20022 pacs.008 versions (001.01 through 001.13)
- Multi-source data ingestion: CSV, JSON, JSONL, SQLite, Parquet
- Jinja2-based XML template engine with XSD validation
- SWIFT compliance module: charset validation, field length enforcement,
  transliteration, and silent rejection prevention
- FastAPI REST API with async job management
- Click-based CLI for batch processing
- BIC and IBAN validators
- JSON schema validation for all 13 versions
- Path traversal protection and security hardening
- 1,400+ tests with 100% code coverage
- Gold master E2E test fixtures for all 13 versions
- Cross-platform CI (macOS + Linux, Python 3.9-3.12)

[0.0.1]: https://github.com/sebastienrousseau/pacs008/releases/tag/v0.0.1
