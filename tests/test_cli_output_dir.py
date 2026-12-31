# Copyright (C) 2023-2026 Sebastien Rousseau.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
# http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
# implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""``--output-dir`` takes any folder, and the file goes nowhere else.

The command used to change into the output folder before it read its input:
a relative template was then looked for in the output folder, and one given
by full path was refused as outside the working directory.
"""

from __future__ import annotations

import json
import shutil
import tempfile
from pathlib import Path

import pytest
from click.testing import CliRunner, Result

import pacs008
from pacs008.cli.cli import main
from pacs008.xml.generate_xml import generate_xml, generate_xml_string

VERSION = "pacs.008.001.08"
TEMPLATES = Path(pacs008.__file__).parent / "templates" / VERSION
DATA = Path(__file__).parent / "gold_master" / "v08_uetr.json"


@pytest.fixture
def project(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A working folder with the three input files.

    The path check also allows the folder for temporary files, and
    ``tmp_path`` is inside it, so that folder moves out of the way.
    """
    scratch = tmp_path / "scratch"
    scratch.mkdir()
    monkeypatch.setattr(tempfile, "tempdir", str(scratch))
    folder = tmp_path / "project"
    copy_inputs(folder)
    monkeypatch.chdir(folder)
    return folder


def copy_inputs(folder: Path) -> None:
    """Put template.xml, schema.xsd and data.json into a new folder."""
    folder.mkdir()
    shutil.copy(TEMPLATES / "template.xml", folder / "template.xml")
    shutil.copy(TEMPLATES / f"{VERSION}.xsd", folder / "schema.xsd")
    shutil.copy(DATA, folder / "data.json")


def run(output_dir: str, inputs: str = "") -> Result:
    """Run the command on the files in ``inputs``, a prefix for the paths."""
    # fmt: off
    return CliRunner().invoke(
        main,
        [
            "-t", VERSION,
            "-m", f"{inputs}template.xml",
            "-s", f"{inputs}schema.xsd",
            "-d", f"{inputs}data.json",
            "-o", output_dir,
        ],
    )
    # fmt: on


@pytest.mark.parametrize("output_dir", ["out", "./deep/er/out", "../beside"])
def test_a_relative_output_folder_receives_the_file(
    project: Path, output_dir: str
) -> None:
    result = run(output_dir)
    assert result.exit_code == 0, result.output
    assert (project / output_dir / f"{VERSION}.xml").is_file()
    assert not (project / f"{VERSION}.xml").exists()


def test_a_full_output_path_receives_the_file(
    project: Path, tmp_path: Path
) -> None:
    result = run(str(tmp_path / "full"))
    assert result.exit_code == 0, result.output
    assert (tmp_path / "full" / f"{VERSION}.xml").is_file()


def test_inputs_given_by_full_path_work_with_a_relative_output_folder(
    project: Path,
) -> None:
    result = run("out", inputs=f"{project}/")
    assert result.exit_code == 0, result.output
    assert (project / "out" / f"{VERSION}.xml").is_file()


def test_an_output_folder_that_holds_the_inputs_works_from_elsewhere(
    project: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    monkeypatch.chdir(elsewhere)
    result = run(str(project), inputs=f"{project}/")
    assert result.exit_code == 0, result.output
    assert (project / f"{VERSION}.xml").is_file()
    assert Path.cwd() == elsewhere


def test_a_link_that_leads_out_of_the_output_folder_is_refused(
    project: Path, tmp_path: Path
) -> None:
    victim = tmp_path / "victim.txt"
    victim.write_text("untouched", encoding="utf-8")
    (project / "out").mkdir()
    (project / "out" / f"{VERSION}.xml").symlink_to(victim)
    result = run("out")
    assert result.exit_code == 1
    assert "escapes base directory" in " ".join(result.output.split())
    assert victim.read_text(encoding="utf-8") == "untouched"


@pytest.mark.parametrize("by_full_path", [True, False])
def test_an_output_folder_opens_no_other_folder_for_reading(
    project: Path, tmp_path: Path, by_full_path: bool
) -> None:
    copy_inputs(tmp_path / "private")
    prefix = f"{tmp_path}/private/" if by_full_path else "../private/"
    result = run("out", inputs=prefix)
    assert result.exit_code == 1
    assert "does not exist or is invalid" in " ".join(result.output.split())
    assert list((project / "out").iterdir()) == []


def test_a_template_that_works_is_not_reported_as_invalid(
    project: Path,
) -> None:
    result = run("out")
    assert result.exit_code == 0, result.output
    assert "Error validating" not in result.output


def test_a_broken_schema_stops_the_command_before_it_writes(
    project: Path,
) -> None:
    (project / "schema.xsd").write_text("<not closed", encoding="utf-8")
    result = run("out")
    assert result.exit_code == 1
    assert "Schema could not be loaded" in " ".join(result.output.split())
    assert list((project / "out").iterdir()) == []


@pytest.mark.parametrize("bad", ["template", "schema"])
def test_the_generator_refuses_a_path_that_climbs_out(
    project: Path, bad: str
) -> None:
    paths = {"template": "template.xml", "schema": "schema.xsd"}
    paths[bad] = "../" + paths[bad]
    with pytest.raises(ValueError, match=f"Invalid {bad} path"):
        generate_xml_string([{}], VERSION, paths["template"], paths["schema"])


def test_a_template_outside_the_working_folder_gets_no_file_beside_it(
    project: Path,
) -> None:
    """The folder for temporary files may be read, but not written to."""
    copy_inputs(Path(tempfile.gettempdir()) / "inputs")
    prefix = f"{tempfile.gettempdir()}/inputs/"
    rows = json.loads(DATA.read_text(encoding="utf-8"))
    with pytest.raises(ValueError, match="outside working directory"):
        generate_xml(
            rows, VERSION, f"{prefix}template.xml", f"{prefix}schema.xsd"
        )
