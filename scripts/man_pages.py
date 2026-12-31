# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""What the manual pages say that the parsers do not know.

``scripts/gen_cli_docs.py`` puts this beside the options and commands it
reads from each program's own parser. Every example here has been run.
"""

from __future__ import annotations

from dataclasses import dataclass

Terms = tuple[tuple[str, str], ...]


@dataclass(frozen=True)
class Page:
    """The hand-written part of one program's manual page."""

    program: str
    summary: str
    parser: str
    description: tuple[str, ...]
    exit_status: Terms
    examples: Terms
    see_also: tuple[str, ...]
    environment: Terms = ()
    files: Terms = ()


REPOSITORY = "https://github.com/sebastienrousseau/pacs008"

PAGES = (
    Page(
        program="pacs008",
        summary="write ISO 20022 pacs.008 credit transfers from data files",
        parser="pacs008.__main__:cli",
        description=(
            "pacs008 reads payments from a CSV, SQLite, JSON, JSON Lines or "
            "Parquet file, fills an XML template with them, and checks the "
            "result against the official schema. It writes the result beside "
            "the template, with the message type as its name: "
            "pacs.008.001.08.xml.",
            "The template and the data file must be in the current folder or "
            "below it. With --output-dir, the command works in that folder "
            "instead: give full paths to files inside it.",
            "The Python package has a template and a schema for each message "
            "type, in its folder templates. The command uses no network.",
        ),
        exit_status=(
            ("0", "The file was written, or --dry-run found no fault."),
            ("1", "The data or schema is not valid, or writing failed."),
            ("2", "An option is wrong or missing, or a file is not there."),
        ),
        files=(
            (
                "The file of --config",
                "An INI file. In its section [Paths], "
                "xml_template_file_path, xsd_schema_file_path and "
                "data_file_path take the place of --template, --schema and "
                "--data.",
            ),
        ),
        examples=(
            (
                "Copy the template and the schema of a message type here:",
                "pkg=$(python3 -c 'import pacs008; print(*pacs008.__path__)')\n"
                "cp $pkg/templates/pacs.008.001.08/template.xml .\n"
                "cp $pkg/templates/pacs.008.001.08/pacs.008.001.08.xsd .",
            ),
            (
                "Check the payments without writing a file:",
                "pacs008 -t pacs.008.001.08 -m template.xml \\\n"
                "    -s pacs.008.001.08.xsd -d payments.csv --dry-run",
            ),
            (
                "Write them to pacs.008.001.08.xml:",
                "pacs008 -t pacs.008.001.08 -m template.xml \\\n"
                "    -s pacs.008.001.08.xsd -d payments.csv",
            ),
        ),
        see_also=("The manual: https://docs.pacs008.com/",),
    ),
)
