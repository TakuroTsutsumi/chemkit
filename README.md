# chemkit

Look up atomic properties and convert quantities between atomic units and other
units commonly used in computational chemistry. Requires Python 3.10 or later,
NumPy, and pandas.

## Installation

Install the `pychemkit` distribution from PyPI and import it as `chemkit` in Python.

```bash
python -m pip install pychemkit
```

To install from a checkout, run `python -m pip install .` in the repository root.

## Atomic data

```python
from chemkit.atom_info import AtomInfo

water = AtomInfo(["O", "H", "H"])
print(water.number())          # [8, 1, 1]
print(water.element_name())    # ['Oxygen', 'Hydrogen', 'Hydrogen']
print(water.mass_me())         # masses in electron mass units
print(water.covalent_radius_bohr())  # radii in bohr
```

Use case-sensitive element symbols. The labels `D` and `C13` select deuterium
and carbon-13. For example, `AtomInfo(["C", "C13"]).number()` returns `[6, 6]`,
while the two masses differ.

The lookup methods preserve input order and repeated atoms. The `database`
DataFrame contains one row per distinct label, with masses in u and radii in Å.
Many masses refer to a particular isotope. For instance, `C` has a mass of
12 u. Some heavier elements use abundance-weighted or representative values.
Missing numeric data appear as NaN. Negative abundance codes indicate a
weighted mass (`-1`) or a representative isotope (`-2`).

## Constants and unit conversions

Multiply a quantity by the factor returned by `unit()`. For example, the energy
difference between two states separated by 0.1 hartree is about 2.72 eV.

```python
from chemkit.unit_constant import unit, unit_checker_coordinate

print(unit("clight"))                         # 299792458.0 m/s
print(round(0.1 * unit("au2ev"), 2))          # 2.72 eV
print(round(unit("au2ang"), 6))              # 0.529177 Å per bohr
coords = [[0.0, 0.0, 0.0], [1.4, 0.0, 0.0]]
coords_angstrom = unit_checker_coordinate(coords, "au2ang")
```

| Quantity | Forward factor | Reverse factor |
| --- | --- | --- |
| Bohr to ångström | `au2ang` | `ang2au` |
| Hartree to electronvolt | `au2ev` | `ev2au` |
| Hartree to kJ/mol | `au2kjmol` | `kjmol2au` |
| Atomic time to femtosecond | `au2fs` | `fs2au` |
| Unified atomic mass unit to electron mass | `amu2me` | `me2amu` |

Use the exact keys shown above. Unknown keys raise `ValueError`.

## Data sources

See [DATA_SOURCE.md](https://github.com/TakuroTsutsumi/chemkit/blob/main/DATA_SOURCE.md)
for the choice of isotopes, radius conventions, color assignments, and the
references used to compute conversion factors.

- Masses and abundances — [NIST Handbook of Basic Atomic Spectroscopic Data](https://physics.nist.gov/PhysRefData/Handbook/periodictable.htm)
- Covalent radii — [Cordero et al. (2008)](https://doi.org/10.1039/B801115J)
- Van der Waals radii — [Mantina et al. (2009)](https://doi.org/10.1021/jp8111556)
- Atom colors — [Jmol element colors](https://jmol.sourceforge.net/jscolors/)
- Physical constants — [NIST, 2018 CODATA recommended values](https://physics.nist.gov/cuu/pdf/all_2018.pdf)

## License

The software is distributed under the [MIT License](https://github.com/TakuroTsutsumi/chemkit/blob/main/LICENSE).
