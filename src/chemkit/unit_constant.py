"""Physical constants and conversion factors based on CODATA 2018."""

import logging

import numpy as np


def unit(constant: str = "dummy", logger: logging.Logger | None = None) -> float | int:
    """Look up a physical constant or a unit conversion factor by name.

    Parameters
    ----------
    constant : str, optional
        Case-sensitive key, e.g. "clight" (m/s) or "au2ang" (Å per bohr).
        The default key "dummy" returns zero.
    logger : logging.Logger, optional
        Log the key and its value at INFO level.

    Returns
    -------
    float or int
        Physical constant or multiplier for the requested conversion.

    Raises
    ------
    ValueError
        If the key is unknown.

    References
    ----------
    NIST, 2018 CODATA recommended values, https://physics.nist.gov/cuu/pdf/all_2018.pdf
    """
    def dummy():
        """
        For default

        Returns
        -------
        0
        """
        return 0

    # Physical constants
    def clight():
        """
        Speed of light in vacuum in [m/s]
        Ref. https://physics.nist.gov/cgi-bin/cuu/Value?c

        Returns
        -------
        2.99792458 * 10 ** 8
        """
        return 2.99792458 * 10 ** 8

    def boltzmann():
        """
        Boltzmann constant in [J/K]
        Ref. https://physics.nist.gov/cgi-bin/cuu/Value?k

        Returns
        -------
        1.380649 * 10 ** -23
        """
        return 1.380649 * 10 ** -23

    def boltzmann_au():
        """
        Boltzmann constant in [hartree/K]
        Ref. https://physics.nist.gov/cgi-bin/cuu/Value?k

        Returns
        -------
        3.1668115634607643e-06
        """
        return boltzmann() * j2au()

    def planck():
        """
        Planck constant in [Js = J/Hz]
        Ref. https://physics.nist.gov/cgi-bin/cuu/Value?h

        Returns
        -------
        6.62607015 * 10 ** -34
        """
        return 6.62607015 * 10 ** -34

    def planck_bar():
        """
        Reduced Planck constant (Dirac's constant) in [Js = J/Hz]
        Ref. https://physics.nist.gov/cgi-bin/cuu/Value?h

        Returns
        -------
        1.054571817 * 10 ** -34
        """
        return 1.054571817 * 10 ** -34

    def gas_constant():
        """
        Gas constant in [J/(mol K)]
        Ref. https://physics.nist.gov/cgi-bin/cuu/Value?r

        Returns
        -------
        8.314462618
        """
        return 8.314462618

    def me():
        """
        Electron mass in [kg]
        Ref. http://physics.nist.gov/cgi-bin/cuu/Value?me

        Returns
        -------
        9.1093837015 * 10 ** -31
        """
        return 9.1093837015 * 10 ** -31

    def mp():
        """
        Proton mass in [kg]
        Ref. https://physics.nist.gov/cuu/pdf/all_2018.pdf

        Returns
        -------
        1.67262192369 * 10 ** -27
        """
        return 1.67262192369 * 10 ** -27

    def mn():
        """
        Neutron mass in [kg]
        Ref. https://physics.nist.gov/cuu/pdf/all_2018.pdf

        Returns
        -------
        1.67492749804 * 10 ** -27
        """
        return 1.67492749804 * 10 ** -27

    def bohr_radius():
        """
        Bohr radius in [m]
        Ref. https://physics.nist.gov/cgi-bin/cuu/Value?bohrrada0

        Returns
        -------
        5.291772109 * 10 ** -11
        """
        return 5.291772109 * 10 ** -11

    def avogadro_constant():
        """
        Avogadro constant in [/mol]
        Ref. https://physics.nist.gov/cgi-bin/cuu/Value?na

        Returns
        -------
        6.02214076 * 10 ** 23
        """
        return 6.02214076 * 10 ** 23

    # Length
    def ang2m():
        """
        Angstrom [ang] to Meter [m]

        Returns
        -------
        1.0 * 10 ** -10
        """
        return 1.0 * 10 ** -10

    def m2ang():
        """
        Meter [m] to Angstrom [ang]

        Returns
        -------
        1.0 * 10 ** 10
        """
        return 1.0 / ang2m()

    def au2m():
        """
        Bohr radius [bohr] to Meter [m]
        Ref. https://physics.nist.gov/cgi-bin/cuu/Value?bohrrada0

        Returns
        -------
        5.291772109 * 10 ** -11
        """
        return 5.291772109 * 10 ** -11

    def au2ang():
        """
        Bohr radius [bohr] to Angstrom [ang]

        Returns
        -------
        0.5291772108999999
        """
        return au2m() * m2ang()

    def ang2au():
        """
        Angstrom [ang] to Bohr radius [bohr]

        Returns
        -------
        1.8897261246364836
        """
        return 1.0 / au2ang()

    # Mass
    def me2kg():
        """
        Electron mass [me] to Kilogram [kg]
        Ref. http://physics.nist.gov/cgi-bin/cuu/Value?me

        Returns
        -------
        9.1093837015 * 10 ** -31
        """
        return 9.1093837015 * 10 ** -31

    def kg2me():
        """
        Kilogram [kg] to Electron mass [me]

        Returns
        -------
        1.0977691057577633e+30
        """
        return 1.0 / me2kg()

    def amu2kg():
        """
        Atomic mass unit (Atomic mass constant) [amu] to Kilogram [kg]
        Ref. https://physics.nist.gov/cgi-bin/cuu/Value?u

        Returns
        -------
        1.66053906660 * 10 ** -27
        """
        return 1.66053906660 * 10 ** -27

    def amu2me():
        """
        Atomic mass unit (Atomic mass constant) [amu] to Electron mass [me]

        Returns
        -------
        1822.888486217313
        """
        return amu2kg() * kg2me()

    def me2amu():
        """
        Electron mass [me] to Atomic mass unit (Atomic mass constant) [amu]

        Returns
        -------
        0.0005485799090624057
        """
        return 1.0 / amu2me()

    def au2kg():
        """
        Atomic units (based on electron mass) [me] to Kilogram [kg]

        Returns
        -------
        9.1093837015e-31
        """
        return me2kg()

    def kg2au():
        """
        Kilogram [kg] to Atomic units (based on electron mass) [me]

        Returns
        -------
        1.0977691057577633e+30
        """
        return 1.0 / me2kg()

    def au2amu():
        """
        Atomic units (based on electron mass) [me] to Atomic mass unit (Atomic mass constant) [amu]

        Returns
        -------
        0.0005485799090624057
        """
        return me2amu()

    def amu2au():
        """
        Atomic mass unit (Atomic mass constant) [amu] to Atomic units (based on electron mass) [me]

        Returns
        -------
        1822.888486217313
        """
        return amu2me()

    # Time units
    def s2ps():
        """
        Second [s] to Pico-second [ps]

        Returns
        -------
        1.0 * 10 ** 12
        """
        return 1.0 * 10 ** 12

    def ps2s():
        """
        Pico-second [ps] to Second [s]

        Returns
        -------
        1e-12
        """
        return 1.0 / s2ps()

    def s2fs():
        """
        Second [s] to Femto-second [fs]

        Returns
        -------
        1.0 * 10 ** 15
        """
        return 1.0 * 10 ** 15

    def fs2s():
        """
        Femto-second [fs] to Second [s]

        Returns
        -------
        1e-15
        """
        return 1.0 / s2fs()

    def au2s():
        """
        Atomic unit of time (Jiffy) [au(time)] to Second [s]
        Ref. https://physics.nist.gov/cgi-bin/cuu/CCValue?aut

        Returns
        -------
        2.41888432658 * 10 ** -17
        """
        return 2.41888432658 * 10 ** -17

    def s2au():
        """
        Second [s] to Atomic unit of time (Jiffy) [au(time)]

        Returns
        -------
        4.134137333527953e+16
        """
        return 1.0 / au2s()

    def au2ps():
        """
        Atomic unit of time (Jiffy) [au(time)] to Pico-second [ps]

        Returns
        -------
        2.41888432658e-05
        """
        return au2s() * s2ps()

    def ps2au():
        """
        Pico-second [ps] to Atomic unit of time (Jiffy) [au(time)]

        Returns
        -------
        41341.37333527953
        """
        return 1.0 / au2ps()

    def au2fs():
        """
        Atomic unit of time (Jiffy) [au(time)] to Femto-second [fs]

        Returns
        -------
        0.0241888432658
        """
        return au2s() * s2fs()

    def fs2au():
        """
        Femto-second [fs] to Atomic unit of time (Jiffy) [au(time)]

        Returns
        -------
        41.34137333527953
        """
        return 1.0 / au2fs()

    # Energy Equivalents
    # Ref. https://physics.nist.gov/cuu/pdf/factors_2018.pdf
    def au2j():
        """
        Atomic unit of energy [hartree] to Joule [J]
        Ref. https://physics.nist.gov/cgi-bin/cuu/Value?Ahr

        Returns
        -------
        4.35974472220 * 10 ** -18
        """
        return 4.35974472220 * 10 ** -18

    def j2au():
        """
        Joule [J] to Atomic unit of energy [hartree]

        Returns
        -------
        2.2937122784000598e+17
        """
        return 1.0 / au2j()

    def au2ev():
        """
        Atomic unit of energy [hartree] to Electron volt [eV]
        Ref. https://physics.nist.gov/cgi-bin/cuu/Value?Rhrev

        Returns
        -------
        27.2113862459
        """
        return 27.2113862459

    def ev2au():
        """
        Electron volt [eV] to Atomic unit of energy [hartree]

        Returns
        -------
        0.036749322175773834
        """
        return 1.0 / au2ev()

    def au2jmol():
        """
        Atomic unit of energy [hartree] to Joule [J/mol]

        Returns
        -------
        2625499.63947555
        """
        return au2j() * avogadro_constant()

    def jmol2au():
        """
        Joule [J/mol] to Atomic unit of energy [hartree]

        Returns
        -------
        3.808798847139634e-07
        """
        return 1.0 / au2jmol()

    def au2kjmol():
        """
        Atomic unit of energy [hartree] to Kilo-Joule [kJ/mol]

        Returns
        -------
        2625.49963947555
        """
        return au2jmol() * 10 ** -3  # [J/mol => kJ/mol]

    def kjmol2au():
        """
        Kilo-Joule [kJ/mol] to Atomic unit of energy [hartree]

        Returns
        -------
        0.0003808798847139634
        """
        return 1.0 / au2kjmol()

    def kcal2kj():
        """
        Kilo-Calorie [kcal] to Kilo-Joule [kJ]
        Definition: 1cal = 4.184J  (Ref. ??)(Thermochemical calorie)

        Returns
        -------
        4.184
        """
        return 4.184

    def kj2kcal():
        """
        Kilo-Joule [kJ] to Kilo-Calorie [kcal]

        Returns
        -------
        0.2390057361376673
        """
        return 1.0 / kcal2kj()

    def au2kcalmol():
        """
        Atomic unit of energy [hartree] to Kilo-Calorie [kcal/mol]

        Returns
        -------
        627.5094740620339
        """
        return au2kjmol() * kj2kcal()

    def kcalmol2au():
        """
        Kilo-Calorie [kcal/mol] to Atomic unit of energy [hartree]

        Returns
        -------
        0.0015936014376432231
        """
        return 1.0 / au2kcalmol()

    def au2kelvin():
        """
        Hartree [au] to Kelvin [K]
        Ref. https://physics.nist.gov/cgi-bin/cuu/Value?hrk

        Returns
        -------
        3.15775024804 * 10 ** 5
        """
        return 3.15775024804 * 10 ** 5

    def kelvin2au():
        """
        Kelvin [K] to Hartree [au]
        Ref. https://physics.nist.gov/cgi-bin/cuu/Value?hrk

        Returns
        -------
        3.1668115634562768e-06
        """
        return 1.0 / au2kelvin()

    def au2inv_m():
        """
        Hartree [au] to Inverse Meter [/m]
        Ref. https://physics.nist.gov/cgi-bin/cuu/Value?hrminv

        Returns
        -------
        2.19474631363 * 10 ** 7
        """
        return 2.19474631363 * 10 ** 7

    def au2inv_cm():
        """
        Hartree [au] to Inverse Centi-Meter [/cm]
        Inverse Centi-Meter [/cm] = Frequency = Wave number

        Returns
        -------
        219474.63136300002
        """
        return au2inv_m() * 10 ** -2

    def inv_cm2au():
        """
        Inverse Centi-Meter [/cm] to Hartree [au]
        Inverse Centi-Meter [/cm] = Frequency = Wave number

        Returns
        -------
        4.5563352529160885e-06
        """
        return 1.0 / au2inv_cm()

    def au2wavenumber():
        """
        Hartree [au] to Inverse Centi-Meter [/cm]
        Inverse Centi-Meter [/cm] = Frequency = Wave number

        Returns
        -------
        219474.63136300002
        """
        return au2inv_cm()

    def wavenumber2au():
        """
        Inverse Centi-Meter [/cm] to Hartree [au]
        Inverse Centi-Meter [/cm] = Frequency = Wave number

        Returns
        -------
        4.5563352529160885e-06
        """
        return 1.0 / au2wavenumber()

    def inv_m2hz():
        """
        Inverse Meter [/m] to Hertz [Hz = /s]
        Ref. https://physics.nist.gov/cgi-bin/cuu/Value?minvhz

        Returns
        -------
        299792458
        """
        return 299792458

    def inv_cm2hz():
        """
        Inverse Centi-Meter [/cm] to Hertz [Hz = /s]

        Returns
        -------
        29979245800
        """
        return inv_m2hz() * 10 ** 2

    def hz2inv_cm():
        """
        Hertz [Hz = /s] to Inverse Centi-Meter [/cm]

        Returns
        -------
        3.33564095198152e-11
        """
        return 1.0 / inv_cm2hz()

    def hz2ghz():
        """
        Hertz [Hz = /s] to Giga-Hertz [GHz]

        Returns
        -------
        10 ** -9
        """
        return 10 ** -9

    # Only explicitly listed conversion functions can be selected by callers.
    factors = {
        "dummy": dummy,
        "clight": clight,
        "boltzmann": boltzmann,
        "boltzmann_au": boltzmann_au,
        "planck": planck,
        "planck_bar": planck_bar,
        "gas_constant": gas_constant,
        "me": me,
        "mp": mp,
        "mn": mn,
        "bohr_radius": bohr_radius,
        "avogadro_constant": avogadro_constant,
        "ang2m": ang2m,
        "m2ang": m2ang,
        "au2m": au2m,
        "au2ang": au2ang,
        "ang2au": ang2au,
        "me2kg": me2kg,
        "kg2me": kg2me,
        "amu2kg": amu2kg,
        "amu2me": amu2me,
        "me2amu": me2amu,
        "au2kg": au2kg,
        "kg2au": kg2au,
        "au2amu": au2amu,
        "amu2au": amu2au,
        "s2ps": s2ps,
        "ps2s": ps2s,
        "s2fs": s2fs,
        "fs2s": fs2s,
        "au2s": au2s,
        "s2au": s2au,
        "au2ps": au2ps,
        "ps2au": ps2au,
        "au2fs": au2fs,
        "fs2au": fs2au,
        "au2j": au2j,
        "j2au": j2au,
        "au2ev": au2ev,
        "ev2au": ev2au,
        "au2jmol": au2jmol,
        "jmol2au": jmol2au,
        "au2kjmol": au2kjmol,
        "kjmol2au": kjmol2au,
        "kcal2kj": kcal2kj,
        "kj2kcal": kj2kcal,
        "au2kcalmol": au2kcalmol,
        "kcalmol2au": kcalmol2au,
        "au2kelvin": au2kelvin,
        "kelvin2au": kelvin2au,
        "au2inv_m": au2inv_m,
        "au2inv_cm": au2inv_cm,
        "inv_cm2au": inv_cm2au,
        "au2wavenumber": au2wavenumber,
        "wavenumber2au": wavenumber2au,
        "inv_m2hz": inv_m2hz,
        "inv_cm2hz": inv_cm2hz,
        "hz2inv_cm": hz2inv_cm,
        "hz2ghz": hz2ghz,
    }
    if constant not in factors:
        raise ValueError(f"Unknown physical constant or conversion factor: {constant!r}")
    value = factors[constant]()
    if logger is not None:
        logger.info("Call %10s = %18.10f ." % (constant, value))
    return value


def unit_checker_coordinate(coord, unit_key="keep"):
    """
    Convert the unit of coordinate into the specified unit.

    Parameters
    ----------
    coord : List[List[float]] or List[List[List[float]]]
        A single molecular coordinate (N atoms x 3) or a list of molecular coordinates
        or a list of molecular coordinates (M molecules x N atoms x 3).
    unit_key : str, default: "keep"
        The keyword of unit convertor: "keep", "au2ang", "ang2au", and so on.

    Returns
    -------
    List[List[float]] or List[List[List[float]]]
        A unit-converted molecular coordinate (N atoms x 3) or a list of unit-converted molecular coordinates
    """
    if unit_key == "keep":
        return coord
    elif unit_key == "au2ang":
        return (np.array(coord) * unit("au2ang")).tolist()
    elif unit_key == "ang2au":
        return (np.array(coord) * unit("ang2au")).tolist()
    else:
        raise Exception("unit_key = %s is not supported." % unit_key)


if __name__ == "__main__":
    assert unit("clight") == 299792458
    assert np.isclose(unit("au2ang") * unit("ang2au"), 1.0)
