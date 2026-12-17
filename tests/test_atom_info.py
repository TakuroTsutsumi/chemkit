"""Check atom lookup, isotopes, and Cartesian mass ordering."""

import math

import numpy as np
import pytest

from chemkit.atom_info import AtomInfo, format_gamess_atom_labels, rename_isotope
from chemkit.unit_constant import unit


def test_water_lookup_preserves_order_and_duplicates() -> None:
    water = AtomInfo(["O", "H", "H"])
    assert water.number() == [8, 1, 1]
    assert water.element_name() == ["Oxygen", "Hydrogen", "Hydrogen"]
    assert water.database.index.tolist() == ["O", "H"]
    assert water.covalent_radius_bohr() == pytest.approx(np.array([0.66, 0.31, 0.31]) / 0.5291772109)


def test_isotope_masses_and_element_labels() -> None:
    labels = ["H", "D", "C", "C13"]
    atoms = AtomInfo(labels)
    assert rename_isotope(labels) == ["H", "H", "C", "C"]
    assert atoms.number() == [1, 1, 6, 6]
    masses = np.array([1.007825, 2.0140, 12.0, 13.003355]) * unit("amu2me")
    np.testing.assert_allclose(atoms.mass_me(), masses)
    np.testing.assert_allclose(atoms.mass_diagmat_me(), np.diag(np.repeat(masses, 3)))


def test_missing_mass_is_not_zero() -> None:
    assert math.isnan(AtomInfo(["Og"]).mass_me()[0])


def test_unknown_label() -> None:
    with pytest.raises(KeyError, match="Xx"):
        AtomInfo(["Xx"])


def test_format_gamess_atom_labels() -> None:
    assert format_gamess_atom_labels(["H", "O"]) == ["HYDROGEN       1.0", "OXYGEN         8.0"]
