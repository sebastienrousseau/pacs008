---
orphan: true
---

# Dependency approvals

A new third-party package in `poetry.lock` needs the maintainer's
approval by name. This file records each approval: the package, what
brings it in, who publishes it, and who approved it and when.

## mutmut 3 (dev group), approved 2026-12-06

Moving the dev dependency `mutmut` from 2.5.1 to 3.10.0 (Dependabot
#71) adds five packages to `poetry.lock`. mutmut is a mutation-testing
tool run by `make mutation`; it is a dev-group dependency only, so none
of these packages is installed with `pacs008` or ships in its wheel.

Approved by name by Sebastien Rousseau on 2026-12-06.

| Package | Locked | Brought in by | Publisher |
| :--- | :--- | :--- | :--- |
| libcst | 1.9.0 | mutmut (parses and rewrites the source into mutants) | Meta, Instagram/LibCST |
| setproctitle | 1.3.8 | mutmut (names its worker processes) | Daniele Varrazzo, dvarrazzo/py-setproctitle |
| textual | 8.2.8 | mutmut (`mutmut browse` terminal UI) | Textualize (Will McGugan) |
| linkify-it-py | 2.2.0 | textual, through `markdown-it-py[linkify]` | tsutsu3, tsutsu3/linkify-it-py |
| pyyaml-ft | 8.0.0 | libcst, on Python 3.13 only | Quansight Labs (Lysandros Nikolaou) |

The same move drops five packages mutmut 2 needed: glob2, junit-xml,
parso, pony and toml.
