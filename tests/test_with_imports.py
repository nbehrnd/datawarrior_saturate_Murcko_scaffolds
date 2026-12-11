# name:   test_with_imports.py
# author: nbehrnd@yahoo.com

"""Tests for saturate_murcko_scaffolds.py with function imports.

This file provides pytest checks for script `saturate_murcko_scaffolds.py`.
Complementary to the ones in `test_blackbox.py`, this script imports and
checks the script's functions individually."""

import os
import shlex

import pytest

from saturate_murcko_scaffolds.saturate_murcko_scaffolds import (
    get_args,
    main,
    process_input_files,
    process_smiles,
    saturate_bonds,
    saturate_carbon,
    saturate_nitrogen,
    saturate_oxygen,
    saturate_phosphorus,
    saturate_sulfur,
)


@pytest.mark.imported
@pytest.mark.parametrize(
    ("input_smiles", "output_smiles"),
    [
        (r"C=CCC", "CCCC"),
        (r"C/C=C/C", "CCCC"),
        (r"C/C=C\C", "CCCC"),
        (r"C#CCC", "CCCC"),
    ],
)
def test_saturate_bonds_drop(input_smiles: str, output_smiles: str) -> None:
    """Test reduction by removal of pound sign, equal sign, or slash.

    Input: 1-butene, (2E)- and (2Z)-butene, 1-butine; each to butane."""
    assert saturate_bonds(input_smiles) == output_smiles


@pytest.mark.imported
@pytest.mark.parametrize(
    ("input_smiles", "output_smiles"),
    [
        (r"c1ccccc1", "C1CCCCC1"),
        (r"[nH]1cccc1", r"[nH]1CCCC1"),
        (r"c1ccncc1", "C1CCnCC1"),
        (r"[Na+].c1[cH-]ccc1", r"[Na+].C1[CH-]CCC1"),
        (r"F[B-](F)(F)F.c1[cH+]ccccc1", "F[B-](F)(F)F.C1[CH+]CCCCC1"),
        (r"Cl[Sc](Cl)Cl", r"Cl[Sc](Cl)Cl"),
    ],
)
def test_saturate_carbon(input_smiles: str, output_smiles: str) -> None:
    """Test reduction of carbon by capitalization c -> C.

    Input: benzene -> cyclohexane; carbons in pyrrole, pyridine,
    sodium cyclopentadienide, tropylium tetrafluoroborate; unchanged
    retention of "c" in scandium chloride."""
    assert saturate_carbon(input_smiles) == output_smiles


@pytest.mark.imported
@pytest.mark.parametrize(
    ("input_smiles", "output_smiles"),
    [
        (r"c1cnccc1", "c1cNccc1"),
        (r"[nH]1cccc1", r"[NH]1cccc1"),
        (r"n1cncnc1", r"N1cNcNc1"),
        (r"Cl[Sn](Cl)(Cl)Cl", r"Cl[Sn](Cl)(Cl)Cl"),
    ],
)
def test_saturate_nitrogen(input_smiles: str, output_smiles: str) -> None:
    """Test reduction of nitrogen by capitalization n -> N.

    Input: n of pyridine, pyrrole, 1,3,5-triazine; unchanged retention of
    'n' in Sn"""
    assert saturate_nitrogen(input_smiles) == output_smiles


# @pytest.mark.imported
# def test_benzene() -> None:
#    """Test the reduction of benzene (aromaticity)."""
#    input_smiles = r"c1ccccc1"
#    output_smiles = r"C1CCCCC1"
#    assert saturate_carbon(input_smiles) == output_smiles


@pytest.mark.imported
def test_pyridine() -> None:
    """Test the reduction of pyridine (aromaticity)."""
    input_smiles = r"c1ccncc1"
    output_smiles = r"C1CCNCC1"
    assert saturate_nitrogen(saturate_carbon(input_smiles)) == output_smiles
    assert saturate_carbon(saturate_nitrogen(input_smiles)) == output_smiles


@pytest.mark.imported
def test_furane() -> None:
    """Test the reduction of furane (aromaticity)."""
    input_smiles = r"c1ccoc1"
    output_smiles = r"C1CCOC1"
    assert saturate_oxygen(saturate_carbon(input_smiles)) == output_smiles
    assert saturate_carbon(saturate_oxygen(input_smiles)) == output_smiles


@pytest.mark.imported
def test_phosphole() -> None:
    """Test the reduction on phosphole (aromaticity)."""
    input_smiles = r"c1ccc[pH]1"
    output_smiles = r"C1CCC[PH]1"
    assert saturate_phosphorus(saturate_carbon(input_smiles)) == output_smiles
    assert saturate_carbon(saturate_phosphorus(input_smiles)) == output_smiles


@pytest.mark.imported
def test_thiophene() -> None:
    """Test the reduction of thiophene (aromaticity)."""
    input_smiles = r"c1ccsc1"
    output_smiles = r"C1CCSC1"
    assert saturate_sulfur(saturate_carbon(input_smiles)) == output_smiles
    assert saturate_carbon(saturate_sulfur(input_smiles)) == output_smiles


@pytest.mark.imported
def test_furfual() -> None:
    """Test reduction of furfural (aromaticity and carbonyl group)."""
    input_smiles = r"c1cc(oc1)C=O"
    output_smiles = r"C1CC(OC1)CO"
    assert process_smiles(input_smiles) == output_smiles


@pytest.mark.imported
def test_tetrabutyltinhydride() -> None:
    """Test Sn is not accidentally 'reduced' to SN."""
    input_smiles = r"CCCC[SnH](CCCC)CCCC"
    output_smiles = r"CCCC[SnH](CCCC)CCCC"
    assert process_smiles(input_smiles) == output_smiles


@pytest.mark.imported
def test_selfcheck_shlex() -> None:
    """Check if `shlex` works well."""
    command = "C#CCC c1ccncc1"
    split_into_list = ["C#CCC", "c1ccncc1"]
    assert shlex.split(command) == split_into_list


@pytest.mark.parametrize(
    "inputs, reference_smiles",
    [(r"C#CCC", r"C#CCC"), (r"C#CCC c1ccncc1", r"C#CCC c1ccncc1")],
)
@pytest.mark.imported
def test_read_smiles_from_cli(inputs, reference_smiles):
    get_args(shlex.split(inputs))
    assert inputs == reference_smiles


@pytest.mark.imported
def test_read_smiles_from_a_file(capsys) -> None:
    """Check if a file present and mentioned in a list of files is read."""

    with open("example.smi", mode="w", encoding="utf-8") as new:
        new.write("C#CCC")
    list_of_files = ["example.smi"]
    process_input_files(list_of_files)
    output = capsys.readouterr().out.rstrip()

    assert output == "CCCC"
    os.remove("example.smi")


@pytest.mark.imported
def test_sequentially_process_smiles_from_cli(capsys) -> None:
    """Check processing SMILES from CLI by the main function."""
    smiles_strings = ["C#CCC", "c1ccncc1"]
    main(smiles_strings)
    output = capsys.readouterr().out.rstrip()

    assert output == "CCCC\nC1CCNCC1"


@pytest.mark.imported
def test_sequentially_process_smiles_from_files(capsys) -> None:
    """Check main function's processing of file's SMILES."""
    with open("alkenes.smi", mode="w", encoding="utf-8") as new:
        alkenes = "\n".join(["C=C", "C=CC", "C=CCC"])
        new.write(alkenes)

    with open("alkines.smi", mode="w", encoding="utf-8") as new:
        alkines = "\n".join(["C#C", "C#CC"])
        new.write(alkines)

    input_files = ["alkenes.smi", "alkines.smi"]
    main(input_files)
    output = capsys.readouterr().out.rstrip()

    assert output == "\n".join(["CC", "CCC", "CCCC", "CC", "CCC"])

    os.remove("alkenes.smi")
    os.remove("alkines.smi")
