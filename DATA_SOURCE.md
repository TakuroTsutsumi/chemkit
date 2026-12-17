# Data sources and conventions

This guide describes the values used by chemkit 0.1.0 and the choices that
affect how to interpret them. The package works offline.

## Physical constants and unit conversions

`chemkit.unit_constant.unit()` uses selected values from the **2018 CODATA
adjustment**. For reproducible calculations, use the archived 2018 references
below. The NIST pages for individual constants may show a later adjustment.

| Quantity | Examples of keys | Reference |
| --- | --- | --- |
| Physical constants and atomic units | `clight`, `planck`, `me`, `mp`, `mn`, `amu2kg`, `au2s` | [NIST, 2018 CODATA recommended values](https://physics.nist.gov/cuu/pdf/all_2018.pdf) |
| Energy equivalents | `au2j`, `au2ev`, `au2kelvin`, `au2inv_m` | [NIST, 2018 CODATA energy equivalents](https://physics.nist.gov/cuu/pdf/factors_2018.pdf) |
| Thermochemical calorie | `kcal2kj`, `kj2kcal` | [NIST Special Publication 811, Appendix B.9](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9) |

Some constants are stored at reduced precision. The module computes other
factors from these values. For example, `amu2me` divides the mass of 1 u
in kilograms by the electron mass in kilograms. For molar energies,
`au2kjmol` multiplies the energy of one hartree in joules by the Avogadro
constant and divides by 1,000. One thermochemical kilocalorie equals 4.184 kJ.

## Atomic masses and isotope abundances

`chemkit.atom_info.AtomInfo` uses masses and abundances selected from the
[NIST Handbook of Basic Atomic Spectroscopic Data](https://www.nist.gov/pml/handbook-basic-atomic-spectroscopic-data)
(SRD 108, November 2013 data update). The `atomic_mass_amu` column is in
unified atomic mass units (u). The `mass_me()` method converts these values
to electron mass units.

For light elements, an element symbol generally selects the most abundant
isotope. For example, `C` selects carbon-12 (12 u). Use
[`D` for deuterium](https://physics.nist.gov/PhysRefData/Handbook/Tables/hydrogentable1.htm)
and [`C13` for carbon-13](https://physics.nist.gov/PhysRefData/Handbook/Tables/carbontable1.htm).
Some heavier elements use a weighted mass or a representative isotope.

| `abundance` | Interpretation in chemkit |
| --- | --- |
| 0 through 100 | Isotopic abundance in percent, including a reported zero |
| `-1` | The mass is an abundance-weighted value. |
| `-2` | A representative isotope was selected. |
| `NaN` | No abundance is stored for this label. |

## Atomic radii

The `covalent_radii_ang` and `vdw_radii_ang` columns store radii in ångströms.
The methods `covalent_radius_bohr()` and `vdw_radius_bohr()` return bohr.
Missing radii appear as `NaN`. Isotopes use the same radii as their elements.

- **Covalent radii** follow B. Cordero et al., [Covalent radii revisited](https://doi.org/10.1039/B801115J),
  *Dalton Transactions* (2008), 2832–2838. The table covers H through Cm.
  Chemkit uses 0.73 Å for carbon and averages the low-spin and high-spin
  values for Mn, Fe, and Co.
- **Van der Waals radii** follow M. Mantina et al.,
  [Consistent van der Waals Radii for the Whole Main Group](https://doi.org/10.1021/jp8111556),
  *The Journal of Physical Chemistry A* **113** (2009), 5806–5812.

## Atom colors

The author chose the palette with the [Jmol element colors](https://jmol.sourceforge.net/jscolors/)
as a reference. The `rgb` and `hex` columns encode the same colors.
For example, carbon is `144-144-144` in RGB and `909090` in hexadecimal.

- H through Mt (atomic numbers 1–109) match the Jmol default element colors.
- D uses the color of H, and C13 uses the color of C.
- Ds through Og (atomic numbers 110–118) use white (`FFFFFF`) in this release.

## Attribution and reuse

The MIT License covers the chemkit software. The references above identify
the sources of the scientific values and color conventions. Each source
retains its own terms for reuse of its original materials. See also
[NIST's policy on Standard Reference Data](https://www.nist.gov/srd/public-law).
