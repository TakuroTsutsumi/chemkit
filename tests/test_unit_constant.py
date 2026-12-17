"""Check constants, conversion factors, and coordinate shapes."""

import logging

import numpy as np
import pytest

from chemkit.unit_constant import unit, unit_checker_coordinate


def test_physical_constants() -> None:
    assert unit("clight") == 299792458
    assert unit("planck") == pytest.approx(6.62607015e-34, rel=1e-12, abs=0)
    assert unit("amu2me") == pytest.approx(1822.8884862, rel=1e-9)


@pytest.mark.parametrize(
    "forward, reverse, expected",
    [
        ("au2ang", "ang2au", 0.5291772109),
        ("au2ev", "ev2au", 27.2113862459),
        ("au2kjmol", "kjmol2au", 2625.499639),
        ("au2fs", "fs2au", 0.0241888432658),
    ],
)
def test_conversion_factors(forward: str, reverse: str, expected: float) -> None:
    assert unit(forward) == pytest.approx(expected, rel=1e-9)
    assert unit(forward) * unit(reverse) == pytest.approx(1.0)


@pytest.mark.parametrize("shape", [(2, 3), (2, 2, 3)])
def test_coordinate_conversion(shape: tuple[int, ...]) -> None:
    coords = np.arange(np.prod(shape)).reshape(shape).tolist()
    converted = unit_checker_coordinate(coords, "au2ang")
    np.testing.assert_allclose(converted, np.array(coords) * 0.5291772109)
    np.testing.assert_allclose(unit_checker_coordinate(converted, "ang2au"), coords)
    assert unit_checker_coordinate(coords) == coords


def test_nucleon_masses_in_kg() -> None:
    # NIST CODATA 2018, https://physics.nist.gov/cuu/pdf/all_2018.pdf
    assert unit("mp") == pytest.approx(1.67262192369e-27, rel=1e-12, abs=0)
    assert unit("mn") == pytest.approx(1.67492749804e-27, rel=1e-12, abs=0)


@pytest.mark.parametrize("key", ["unknown", "clight if True else dummy", "logger"])
def test_only_registered_keys_are_accepted(key: str) -> None:
    with pytest.raises(ValueError, match="Unknown physical constant"):
        unit(key)


def test_logging_does_not_change_result(caplog: pytest.LogCaptureFixture) -> None:
    with caplog.at_level(logging.INFO):
        assert unit("clight", logger=logging.getLogger("chemkit")) == 299792458
    assert len(caplog.records) == 1
    assert "clight" in caplog.text
