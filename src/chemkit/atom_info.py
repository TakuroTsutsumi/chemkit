"""
Return atomic information from database which defined in the below.

Example
    from chemkit.atom_info import AtomInfo
    atinfo = AtomInfo(list_atname)
    massmat = atinfo.name2massdiagmat()
    atname = atinfo.num2name()

"""
import numpy as np
import pandas as pd
from chemkit.unit_constant import unit


def rename_isotope(atname: list[str]) -> list[str]:
    """Return element labels for a backend input, e.g. D and C13 become H and C."""
    elements = {"D": "H", "C13": "C"}
    return [elements.get(name, name) for name in atname]


class AtomInfo(object):
    def __init__(self, list_atname):
        # ToDo The database might better be defined in an external file, for example database.py.
        db_atinfo = [
            {"atom": "H", "atomic_mass_amu": 1.007825, "abundance": 99.985, "covalent_radii_ang": 0.31,
             "name": "Hydrogen", "num": 1, "vdw_radii_ang": 1.1, "rgb": "255-255-255", "hex": "FFFFFF"},
            # Isotope masses and abundances follow SPPR PR #174.
            {"atom": "D", "atomic_mass_amu": 2.0140, "abundance": 0.015, "covalent_radii_ang": 0.31,
             "name": "Deuterium", "num": 1, "vdw_radii_ang": 1.1, "rgb": "255-255-255", "hex": "FFFFFF"},
            {"atom": "He", "atomic_mass_amu": 4.0026, "abundance": 99.999862, "covalent_radii_ang": 0.28,
             "name": "Helium", "num": 2, "vdw_radii_ang": 1.4, "rgb": "217-255-255", "hex": "D9FFFF"},
            {"atom": "Li", "atomic_mass_amu": 7.016003, "abundance": 92.5, "covalent_radii_ang": 1.28,
             "name": "Lithium", "num": 3, "vdw_radii_ang": 1.81, "rgb": "204-128-255", "hex": "CC80FF"},
            {"atom": "Be", "atomic_mass_amu": 9.012182, "abundance": 100, "covalent_radii_ang": 0.96,
             "name": "Beryllium", "num": 4, "vdw_radii_ang": 1.53, "rgb": "194-255-0", "hex": "C2FF00"},
            {"atom": "B", "atomic_mass_amu": 11.009305, "abundance": 80.1, "covalent_radii_ang": 0.84, "name": "Boron",
             "num": 5, "vdw_radii_ang": 1.92, "rgb": "255-181-181", "hex": "FFB5B5"},
            {"atom": "C", "atomic_mass_amu": 12, "abundance": 98.9, "covalent_radii_ang": 0.73, "name": "Carbon",
             "num": 6, "vdw_radii_ang": 1.7, "rgb": "144-144-144", "hex": "909090"},
            {"atom": "C13", "atomic_mass_amu": 13.003355, "abundance": 1.10, "covalent_radii_ang": 0.73,
             "name": "Carbon13", "num": 6, "vdw_radii_ang": 1.7, "rgb": "144-144-144", "hex": "909090"},
            {"atom": "N", "atomic_mass_amu": 14.003074, "abundance": 99.63, "covalent_radii_ang": 0.71,
             "name": "Nitrogen", "num": 7, "vdw_radii_ang": 1.55, "rgb": "48-80-248", "hex": "3050F8"},
            {"atom": "O", "atomic_mass_amu": 15.994915, "abundance": 99.76, "covalent_radii_ang": 0.66,
             "name": "Oxygen", "num": 8, "vdw_radii_ang": 1.52, "rgb": "255-13-13", "hex": "FF0D0D"},
            {"atom": "F", "atomic_mass_amu": 18.9984032, "abundance": 100, "covalent_radii_ang": 0.57,
             "name": "Fluorine", "num": 9, "vdw_radii_ang": 1.47, "rgb": "144-224-80", "hex": "90E050"},
            {"atom": "Ne", "atomic_mass_amu": 19.992435, "abundance": 90.48, "covalent_radii_ang": 0.58, "name": "Neon",
             "num": 10, "vdw_radii_ang": 1.54, "rgb": "179-227-245", "hex": "B3E3F5"},
            {"atom": "Na", "atomic_mass_amu": 22.989767, "abundance": 100, "covalent_radii_ang": 1.66, "name": "Sodium",
             "num": 11, "vdw_radii_ang": 2.27, "rgb": "171-92-242", "hex": "AB5CF2"},
            {"atom": "Mg", "atomic_mass_amu": 23.985042, "abundance": 78.99, "covalent_radii_ang": 1.41,
             "name": "Magnesium", "num": 12, "vdw_radii_ang": 1.73, "rgb": "138-255-0", "hex": "8AFF00"},
            {"atom": "Al", "atomic_mass_amu": 26.98154, "abundance": 100, "covalent_radii_ang": 1.21,
             "name": "Aluminium", "num": 13, "vdw_radii_ang": 1.84, "rgb": "191-166-166", "hex": "BFA6A6"},
            {"atom": "Si", "atomic_mass_amu": 27.976927, "abundance": 92.23, "covalent_radii_ang": 1.11,
             "name": "Silicon", "num": 14, "vdw_radii_ang": 2.1, "rgb": "240-200-160", "hex": "F0C8A0"},
            {"atom": "P", "atomic_mass_amu": 30.973762, "abundance": 100, "covalent_radii_ang": 1.07,
             "name": "Phosphorus", "num": 15, "vdw_radii_ang": 1.8, "rgb": "255-128-0", "hex": "FF8000"},
            {"atom": "S", "atomic_mass_amu": 31.97207, "abundance": 95.02, "covalent_radii_ang": 1.05, "name": "Sulfur",
             "num": 16, "vdw_radii_ang": 1.8, "rgb": "255-255-48", "hex": "FFFF30"},
            {"atom": "Cl", "atomic_mass_amu": 34.968852, "abundance": 75.77, "covalent_radii_ang": 1.02,
             "name": "Chlorine", "num": 17, "vdw_radii_ang": 1.75, "rgb": "31-240-31", "hex": "1FF01F"},
            {"atom": "Ar", "atomic_mass_amu": 39.962384, "abundance": 99.6, "covalent_radii_ang": 1.06, "name": "Argon",
             "num": 18, "vdw_radii_ang": 1.88, "rgb": "128-209-227", "hex": "80D1E3"},
            {"atom": "K", "atomic_mass_amu": 38.963707, "abundance": 93.2581, "covalent_radii_ang": 2.03,
             "name": "Potassium", "num": 19, "vdw_radii_ang": 2.75, "rgb": "143-64-212", "hex": "8F40D4"},
            {"atom": "Ca", "atomic_mass_amu": 39.962591, "abundance": 96.941, "covalent_radii_ang": 1.76,
             "name": "Calcium", "num": 20, "vdw_radii_ang": 2.31, "rgb": "61-255-0", "hex": "3DFF00"},
            {"atom": "Sc", "atomic_mass_amu": 44.95591, "abundance": 100, "covalent_radii_ang": 1.7, "name": "Scandium",
             "num": 21, "vdw_radii_ang": None, "rgb": "230-230-230", "hex": "E6E6E6"},
            {"atom": "Ti", "atomic_mass_amu": 47.947947, "abundance": 73.8, "covalent_radii_ang": 1.6,
             "name": "Titanium", "num": 22, "vdw_radii_ang": None, "rgb": "191-194-199", "hex": "BFC2C7"},
            {"atom": "V", "atomic_mass_amu": 50.943962, "abundance": 99.75, "covalent_radii_ang": 1.53,
             "name": "Vanadium", "num": 23, "vdw_radii_ang": None, "rgb": "166-166-171", "hex": "A6A6AB"},
            {"atom": "Cr", "atomic_mass_amu": 51.940509, "abundance": 83.79, "covalent_radii_ang": 1.39,
             "name": "Chromium", "num": 24, "vdw_radii_ang": None, "rgb": "138-153-199", "hex": "8A99C7"},
            {"atom": "Mn", "atomic_mass_amu": 54.938047, "abundance": 100, "covalent_radii_ang": 1.5,
             "name": "Manganese", "num": 25, "vdw_radii_ang": None, "rgb": "156-122-199", "hex": "9C7AC7"},
            {"atom": "Fe", "atomic_mass_amu": 55.934939, "abundance": 91.18, "covalent_radii_ang": 1.42, "name": "Iron",
             "num": 26, "vdw_radii_ang": None, "rgb": "224-102-51", "hex": "E06633"},
            {"atom": "Co", "atomic_mass_amu": 58.933198, "abundance": 100, "covalent_radii_ang": 1.38, "name": "Cobalt",
             "num": 27, "vdw_radii_ang": None, "rgb": "240-144-160", "hex": "F090A0"},
            {"atom": "Ni", "atomic_mass_amu": 57.935346, "abundance": 68.27, "covalent_radii_ang": 1.24,
             "name": "Nickel", "num": 28, "vdw_radii_ang": None, "rgb": "80-208-80", "hex": "50D050"},
            {"atom": "Cu", "atomic_mass_amu": 62.939598, "abundance": 69.17, "covalent_radii_ang": 1.32,
             "name": "Copper", "num": 29, "vdw_radii_ang": None, "rgb": "200-128-51", "hex": "C88033"},
            {"atom": "Zn", "atomic_mass_amu": 63.929145, "abundance": 48.6, "covalent_radii_ang": 1.22, "name": "Zinc",
             "num": 30, "vdw_radii_ang": None, "rgb": "125-128-176", "hex": "7D80B0"},
            {"atom": "Ga", "atomic_mass_amu": 68.92558, "abundance": 60.11, "covalent_radii_ang": 1.22,
             "name": "Gallium", "num": 31, "vdw_radii_ang": 1.87, "rgb": "194-143-143", "hex": "C28F8F"},
            {"atom": "Ge", "atomic_mass_amu": 73.921177, "abundance": 36.5, "covalent_radii_ang": 1.2,
             "name": "Germanium", "num": 32, "vdw_radii_ang": 2.11, "rgb": "102-143-143", "hex": "668F8F"},
            {"atom": "As", "atomic_mass_amu": 74.921594, "abundance": 100, "covalent_radii_ang": 1.19,
             "name": "Arsenic", "num": 33, "vdw_radii_ang": 1.85, "rgb": "189-128-227", "hex": "BD80E3"},
            {"atom": "Se", "atomic_mass_amu": 79.91652, "abundance": 49.8, "covalent_radii_ang": 1.2,
             "name": "Selenium", "num": 34, "vdw_radii_ang": 1.9, "rgb": "255-161-0", "hex": "FFA100"},
            {"atom": "Br", "atomic_mass_amu": 78.918336, "abundance": 50.69, "covalent_radii_ang": 1.2,
             "name": "Bromine", "num": 35, "vdw_radii_ang": 1.83, "rgb": "166-41-41", "hex": "A62929"},
            {"atom": "Kr", "atomic_mass_amu": 83.911507, "abundance": 57, "covalent_radii_ang": 1.16, "name": "Krypton",
             "num": 36, "vdw_radii_ang": 2.02, "rgb": "92-184-209", "hex": "5CB8D1"},
            {"atom": "Rb", "atomic_mass_amu": 84.911794, "abundance": 72.17, "covalent_radii_ang": 2.2,
             "name": "Rubidium", "num": 37, "vdw_radii_ang": 3.03, "rgb": "112-46-176", "hex": "702EB0"},
            {"atom": "Sr", "atomic_mass_amu": 87.905619, "abundance": 82.58, "covalent_radii_ang": 1.95,
             "name": "Strontium", "num": 38, "vdw_radii_ang": 2.49, "rgb": "0-255-0", "hex": "00FF00"},
            {"atom": "Y", "atomic_mass_amu": 88.905849, "abundance": 100, "covalent_radii_ang": 1.9, "name": "Yttrium",
             "num": 39, "vdw_radii_ang": None, "rgb": "148-255-255", "hex": "94FFFF"},
            {"atom": "Zr", "atomic_mass_amu": 89.904703, "abundance": 51.45, "covalent_radii_ang": 1.75,
             "name": "Zirconium", "num": 40, "vdw_radii_ang": None, "rgb": "148-224-224", "hex": "94E0E0"},
            {"atom": "Nb", "atomic_mass_amu": 92.906377, "abundance": 100, "covalent_radii_ang": 1.64,
             "name": "Niobium", "num": 41, "vdw_radii_ang": None, "rgb": "115-194-201", "hex": "73C2C9"},
            {"atom": "Mo", "atomic_mass_amu": 95.904678, "abundance": 16.68, "covalent_radii_ang": 1.54,
             "name": "Molybdenum", "num": 42, "vdw_radii_ang": None, "rgb": "84-181-181", "hex": "54B5B5"},
            {"atom": "Tc", "atomic_mass_amu": 98.9062, "abundance": -2, "covalent_radii_ang": 1.47,
             "name": "Technetium", "num": 43, "vdw_radii_ang": None, "rgb": "59-158-158", "hex": "3B9E9E"},
            {"atom": "Ru", "atomic_mass_amu": 101.904348, "abundance": 31.6, "covalent_radii_ang": 1.46,
             "name": "Ruthenium", "num": 44, "vdw_radii_ang": None, "rgb": "36-143-143", "hex": "248F8F"},
            {"atom": "Rh", "atomic_mass_amu": 102.9055, "abundance": 100, "covalent_radii_ang": 1.42, "name": "Rhodium",
             "num": 45, "vdw_radii_ang": None, "rgb": "10-125-140", "hex": "0A7D8C"},
            {"atom": "Pd", "atomic_mass_amu": 105.903478, "abundance": 27.33, "covalent_radii_ang": 1.39,
             "name": "Palladium", "num": 46, "vdw_radii_ang": None, "rgb": "0-105-133", "hex": "006985"},
            {"atom": "Ag", "atomic_mass_amu": 106.905092, "abundance": 51.84, "covalent_radii_ang": 1.45,
             "name": "Silver", "num": 47, "vdw_radii_ang": None, "rgb": "192-192-192", "hex": "C0C0C0"},
            {"atom": "Cd", "atomic_mass_amu": 113.903357, "abundance": 28.72, "covalent_radii_ang": 1.44,
             "name": "Cadmium", "num": 48, "vdw_radii_ang": None, "rgb": "255-217-143", "hex": "FFD98F"},
            {"atom": "In", "atomic_mass_amu": 114.9038, "abundance": 95.7, "covalent_radii_ang": 1.42, "name": "Indium",
             "num": 49, "vdw_radii_ang": 1.93, "rgb": "166-117-115", "hex": "A67573"},
            {"atom": "Sn", "atomic_mass_amu": 119.90222, "abundance": 32.59, "covalent_radii_ang": 1.39, "name": "Tin",
             "num": 50, "vdw_radii_ang": 2.17, "rgb": "102-128-128", "hex": "668080"},
            {"atom": "Sb", "atomic_mass_amu": 120.903821, "abundance": 57.3, "covalent_radii_ang": 1.39,
             "name": "Antimony", "num": 51, "vdw_radii_ang": 2.06, "rgb": "158-99-181", "hex": "9E63B5"},
            {"atom": "Te", "atomic_mass_amu": 129.906229, "abundance": 33.97, "covalent_radii_ang": 1.38,
             "name": "Tellurium", "num": 52, "vdw_radii_ang": 2.06, "rgb": "212-122-0", "hex": "D47A00"},
            {"atom": "I", "atomic_mass_amu": 126.904473, "abundance": 100, "covalent_radii_ang": 1.39, "name": "Iodine",
             "num": 53, "vdw_radii_ang": 1.98, "rgb": "148-0-148", "hex": "940094"},
            {"atom": "Xe", "atomic_mass_amu": 131.904144, "abundance": 26.9, "covalent_radii_ang": 1.4, "name": "Xenon",
             "num": 54, "vdw_radii_ang": 2.16, "rgb": "66-158-176", "hex": "429EB0"},
            {"atom": "Cs", "atomic_mass_amu": 132.905429, "abundance": 100, "covalent_radii_ang": 2.44,
             "name": "Caesium", "num": 55, "vdw_radii_ang": 3.43, "rgb": "87-23-143", "hex": "57178F"},
            {"atom": "Ba", "atomic_mass_amu": 137.327, "abundance": -1, "covalent_radii_ang": 2.15, "name": "Barium",
             "num": 56, "vdw_radii_ang": 2.68, "rgb": "0-201-0", "hex": "00C900"},
            {"atom": "La", "atomic_mass_amu": 138.9055, "abundance": -1, "covalent_radii_ang": 2.07,
             "name": "Lanthanum", "num": 57, "vdw_radii_ang": None, "rgb": "112-212-255", "hex": "70D4FF"},
            {"atom": "Ce", "atomic_mass_amu": 140.115, "abundance": -1, "covalent_radii_ang": 2.04, "name": "Cerium",
             "num": 58, "vdw_radii_ang": None, "rgb": "255-255-199", "hex": "FFFFC7"},
            {"atom": "Pr", "atomic_mass_amu": 140.907647, "abundance": 100, "covalent_radii_ang": 2.03,
             "name": "Praseodymium", "num": 59, "vdw_radii_ang": None, "rgb": "217-255-199",
             "hex": "D9FFC7"},
            {"atom": "Nd", "atomic_mass_amu": 144.24, "abundance": -1, "covalent_radii_ang": 2.01, "name": "Neodymium",
             "num": 60, "vdw_radii_ang": None, "rgb": "199-255-199", "hex": "C7FFC7"},
            {"atom": "Pm", "atomic_mass_amu": 146.915135, "abundance": 0, "covalent_radii_ang": 1.99,
             "name": "Promethium", "num": 61, "vdw_radii_ang": None, "rgb": "163-255-199", "hex": "A3FFC7"},
            {"atom": "Sm", "atomic_mass_amu": 150.36, "abundance": -1, "covalent_radii_ang": 1.98, "name": "Samarium",
             "num": 62, "vdw_radii_ang": None, "rgb": "143-255-199", "hex": "8FFFC7"},
            {"atom": "Eu", "atomic_mass_amu": 151.965, "abundance": -1, "covalent_radii_ang": 1.98, "name": "Europium",
             "num": 63, "vdw_radii_ang": None, "rgb": "97-255-199", "hex": "61FFC7"},
            {"atom": "Gd", "atomic_mass_amu": 157.25, "abundance": -1, "covalent_radii_ang": 1.96, "name": "Gadolinium",
             "num": 64, "vdw_radii_ang": None, "rgb": "69-255-199", "hex": "45FFC7"},
            {"atom": "Tb", "atomic_mass_amu": 158.925342, "abundance": 100, "covalent_radii_ang": 1.94,
             "name": "Terbium", "num": 65, "vdw_radii_ang": None, "rgb": "48-255-199", "hex": "30FFC7"},
            {"atom": "Dy", "atomic_mass_amu": 162.5, "abundance": -1, "covalent_radii_ang": 1.92, "name": "Dysprosium",
             "num": 66, "vdw_radii_ang": None, "rgb": "31-255-199", "hex": "1FFFC7"},
            {"atom": "Ho", "atomic_mass_amu": 164.93032, "abundance": 100, "covalent_radii_ang": 1.92,
             "name": "Holmium", "num": 67, "vdw_radii_ang": None, "rgb": "0-255-156", "hex": "00FF9C"},
            {"atom": "Er", "atomic_mass_amu": 167.26, "abundance": -1, "covalent_radii_ang": 1.89, "name": "Erbium",
             "num": 68, "vdw_radii_ang": None, "rgb": "0-230-117", "hex": "00E675"},
            {"atom": "Tm", "atomic_mass_amu": 168.93421, "abundance": 100, "covalent_radii_ang": 1.9, "name": "Thulium",
             "num": 69, "vdw_radii_ang": None, "rgb": "0-212-82", "hex": "00D452"},
            {"atom": "Yb", "atomic_mass_amu": 173.04, "abundance": -1, "covalent_radii_ang": 1.87, "name": "Ytterbium",
             "num": 70, "vdw_radii_ang": None, "rgb": "0-191-56", "hex": "00BF38"},
            {"atom": "Lu", "atomic_mass_amu": 174.967, "abundance": -1, "covalent_radii_ang": 1.87, "name": "Lutetium",
             "num": 71, "vdw_radii_ang": None, "rgb": "0-171-36", "hex": "00AB24"},
            {"atom": "Hf", "atomic_mass_amu": 178.49, "abundance": -1, "covalent_radii_ang": 1.75, "name": "Hafnium",
             "num": 72, "vdw_radii_ang": None, "rgb": "77-194-255", "hex": "4DC2FF"},
            {"atom": "Ta", "atomic_mass_amu": 180.9479, "abundance": -1, "covalent_radii_ang": 1.7, "name": "Tantalum",
             "num": 73, "vdw_radii_ang": None, "rgb": "77-166-255", "hex": "4DA6FF"},
            {"atom": "W", "atomic_mass_amu": 183.85, "abundance": -1, "covalent_radii_ang": 1.62, "name": "Tungsten",
             "num": 74, "vdw_radii_ang": None, "rgb": "33-148-214", "hex": "2194D6"},
            {"atom": "Re", "atomic_mass_amu": 186.207, "abundance": -1, "covalent_radii_ang": 1.51, "name": "Rhenium",
             "num": 75, "vdw_radii_ang": None, "rgb": "38-125-171", "hex": "267DAB"},
            {"atom": "Os", "atomic_mass_amu": 190.2, "abundance": -1, "covalent_radii_ang": 1.44, "name": "Osmium",
             "num": 76, "vdw_radii_ang": None, "rgb": "38-102-150", "hex": "266696"},
            {"atom": "Ir", "atomic_mass_amu": 192.22, "abundance": -1, "covalent_radii_ang": 1.41, "name": "Iridium",
             "num": 77, "vdw_radii_ang": None, "rgb": "23-84-135", "hex": "175487"},
            {"atom": "Pt", "atomic_mass_amu": 195.08, "abundance": -1, "covalent_radii_ang": 1.36, "name": "Platinum",
             "num": 78, "vdw_radii_ang": None, "rgb": "208-208-224", "hex": "D0D0E0"},
            {"atom": "Au", "atomic_mass_amu": 196.966543, "abundance": 100, "covalent_radii_ang": 1.36, "name": "Gold",
             "num": 79, "vdw_radii_ang": None, "rgb": "255-209-35", "hex": "FFD123"},
            {"atom": "Hg", "atomic_mass_amu": 200.59, "abundance": -1, "covalent_radii_ang": 1.32, "name": "Mercury",
             "num": 80, "vdw_radii_ang": None, "rgb": "184-184-208", "hex": "B8B8D0"},
            {"atom": "Tl", "atomic_mass_amu": 204.3833, "abundance": -1, "covalent_radii_ang": 1.45, "name": "Thallium",
             "num": 81, "vdw_radii_ang": 1.96, "rgb": "166-84-77", "hex": "A6544D"},
            {"atom": "Pb", "atomic_mass_amu": 207.2, "abundance": -1, "covalent_radii_ang": 1.46, "name": "Lead",
             "num": 82, "vdw_radii_ang": 2.02, "rgb": "87-89-97", "hex": "575961"},
            {"atom": "Bi", "atomic_mass_amu": 208.980347, "abundance": 100, "covalent_radii_ang": 1.48,
             "name": "Bismuth", "num": 83, "vdw_radii_ang": 2.07, "rgb": "158-79-181", "hex": "9E4FB5"},
            {"atom": "Po", "atomic_mass_amu": 210.986627, "abundance": -2, "covalent_radii_ang": 1.4,
             "name": "Polonium", "num": 84, "vdw_radii_ang": 1.97, "rgb": "171-92-0", "hex": "AB5C00"},
            {"atom": "At", "atomic_mass_amu": 209.987126, "abundance": 0, "covalent_radii_ang": 1.5, "name": "Astatine",
             "num": 85, "vdw_radii_ang": 2.02, "rgb": "117-79-69", "hex": "754F45"},
            {"atom": "Rn", "atomic_mass_amu": 220.011368, "abundance": -2, "covalent_radii_ang": 1.5, "name": "Radon",
             "num": 86, "vdw_radii_ang": 2.2, "rgb": "66-130-150", "hex": "428296"},
            {"atom": "Fr", "atomic_mass_amu": 223.019733, "abundance": -2, "covalent_radii_ang": 2.6,
             "name": "Francium", "num": 87, "vdw_radii_ang": 3.48, "rgb": "66-0-102", "hex": "420066"},
            {"atom": "Ra", "atomic_mass_amu": 226.0254, "abundance": -2, "covalent_radii_ang": 2.21, "name": "Radium",
             "num": 88, "vdw_radii_ang": 2.83, "rgb": "0-125-0", "hex": "007D00"},
            {"atom": "Ac", "atomic_mass_amu": 227.02775, "abundance": -2, "covalent_radii_ang": 2.15,
             "name": "Actinium", "num": 89, "vdw_radii_ang": None, "rgb": "112-171-250", "hex": "70ABFA"},
            {"atom": "Th", "atomic_mass_amu": 232.038054, "abundance": 100, "covalent_radii_ang": 2.06,
             "name": "Thorium", "num": 90, "vdw_radii_ang": None, "rgb": "0-186-255", "hex": "00BAFF"},
            {"atom": "Pa", "atomic_mass_amu": 231.03588, "abundance": -2, "covalent_radii_ang": 2,
             "name": "Protactinium", "num": 91, "vdw_radii_ang": None, "rgb": "0-161-255", "hex": "00A1FF"},
            {"atom": "U", "atomic_mass_amu": 238.0289, "abundance": -1, "covalent_radii_ang": 1.96, "name": "Uranium",
             "num": 92, "vdw_radii_ang": None, "rgb": "0-143-255", "hex": "008FFF"},
            {"atom": "Np", "atomic_mass_amu": 237.048167, "abundance": 0, "covalent_radii_ang": 1.9,
             "name": "Neptunium", "num": 93, "vdw_radii_ang": None, "rgb": "0-128-255", "hex": "0080FF"},
            {"atom": "Pu", "atomic_mass_amu": 242.058737, "abundance": 0, "covalent_radii_ang": 1.87,
             "name": "Plutonium", "num": 94, "vdw_radii_ang": None, "rgb": "0-107-255", "hex": "006BFF"},
            {"atom": "Am", "atomic_mass_amu": 241.056823, "abundance": 0, "covalent_radii_ang": 1.8,
             "name": "Americium", "num": 95, "vdw_radii_ang": None, "rgb": "84-92-242", "hex": "545CF2"},
            {"atom": "Cm", "atomic_mass_amu": 246.067218, "abundance": 0, "covalent_radii_ang": 1.69, "name": "Curium",
             "num": 96, "vdw_radii_ang": None, "rgb": "120-92-227", "hex": "785CE3"},
            {"atom": "Bk", "atomic_mass_amu": 247.0703, "abundance": 0, "covalent_radii_ang": None, "name": "Berkelium",
             "num": 97, "vdw_radii_ang": None, "rgb": "138-79-227", "hex": "8A4FE3"},
            {"atom": "Cf", "atomic_mass_amu": 251.07958, "abundance": 0, "covalent_radii_ang": None,
             "name": "Californium", "num": 98, "vdw_radii_ang": None, "rgb": "161-54-212", "hex": "A136D4"},
            {"atom": "Es", "atomic_mass_amu": 253.084818, "abundance": 0, "covalent_radii_ang": None,
             "name": "Einsteinium", "num": 99, "vdw_radii_ang": None, "rgb": "179-31-212", "hex": "B31FD4"},
            {"atom": "Fm", "atomic_mass_amu": None, "abundance": None, "covalent_radii_ang": None, "name": "Fermium",
             "num": 100, "vdw_radii_ang": None, "rgb": "179-31-186", "hex": "B31FBA"},
            {"atom": "Md", "atomic_mass_amu": None, "abundance": None, "covalent_radii_ang": None,
             "name": "Mendelevium", "num": 101, "vdw_radii_ang": None, "rgb": "179-13-166", "hex": "B30DA6"},
            {"atom": "No", "atomic_mass_amu": None, "abundance": None, "covalent_radii_ang": None, "name": "Nobelium",
             "num": 102, "vdw_radii_ang": None, "rgb": "189-13-135", "hex": "BD0D87"},
            {"atom": "Lr", "atomic_mass_amu": None, "abundance": None, "covalent_radii_ang": None, "name": "Lawrencium",
             "num": 103, "vdw_radii_ang": None, "rgb": "199-0-102", "hex": "C70066"},
            {"atom": "Rf", "atomic_mass_amu": None, "abundance": None, "covalent_radii_ang": None,
             "name": "Rutherfordium", "num": 104, "vdw_radii_ang": None, "rgb": "204-0-89", "hex": "CC0059"},
            {"atom": "Db", "atomic_mass_amu": None, "abundance": None, "covalent_radii_ang": None, "name": "Dubnium",
             "num": 105, "vdw_radii_ang": None, "rgb": "209-0-79", "hex": "D1004F"},
            {"atom": "Sg", "atomic_mass_amu": None, "abundance": None, "covalent_radii_ang": None, "name": "Seaborgium",
             "num": 106, "vdw_radii_ang": None, "rgb": "217-0-69", "hex": "D90045"},
            {"atom": "Bh", "atomic_mass_amu": None, "abundance": None, "covalent_radii_ang": None, "name": "Bohrium",
             "num": 107, "vdw_radii_ang": None, "rgb": "224-0-56", "hex": "E00038"},
            {"atom": "Hs", "atomic_mass_amu": None, "abundance": None, "covalent_radii_ang": None, "name": "Hassium",
             "num": 108, "vdw_radii_ang": None, "rgb": "230-0-46", "hex": "E6002E"},
            {"atom": "Mt", "atomic_mass_amu": None, "abundance": None, "covalent_radii_ang": None, "name": "Meitnerium",
             "num": 109, "vdw_radii_ang": None, "rgb": "235-0-38", "hex": "EB0026"},
            {"atom": "Ds", "atomic_mass_amu": None, "abundance": None, "covalent_radii_ang": None,
             "name": "Darmstadtium", "num": 110, "vdw_radii_ang": None, "rgb": "255-255-255", "hex": "FFFFFF"},
            {"atom": "Rg", "atomic_mass_amu": None, "abundance": None, "covalent_radii_ang": None,
             "name": "Roentgenium", "num": 111, "vdw_radii_ang": None, "rgb": "255-255-255", "hex": "FFFFFF"},
            {"atom": "Cn", "atomic_mass_amu": None, "abundance": None, "covalent_radii_ang": None,
             "name": "Copernicium", "num": 112, "vdw_radii_ang": None, "rgb": "255-255-255", "hex": "FFFFFF"},
            {"atom": "Nh", "atomic_mass_amu": None, "abundance": None, "covalent_radii_ang": None, "name": "Nihonium",
             "num": 113, "vdw_radii_ang": None, "rgb": "255-255-255", "hex": "FFFFFF"},
            {"atom": "Fl", "atomic_mass_amu": None, "abundance": None, "covalent_radii_ang": None, "name": "Flerovium",
             "num": 114, "vdw_radii_ang": None, "rgb": "255-255-255", "hex": "FFFFFF"},
            {"atom": "Mc", "atomic_mass_amu": None, "abundance": None, "covalent_radii_ang": None, "name": "Moscovium",
             "num": 115, "vdw_radii_ang": None, "rgb": "255-255-255", "hex": "FFFFFF"},
            {"atom": "Lv", "atomic_mass_amu": None, "abundance": None, "covalent_radii_ang": None,
             "name": "Livermorium", "num": 116, "vdw_radii_ang": None, "rgb": "255-255-255", "hex": "FFFFFF"},
            {"atom": "Ts", "atomic_mass_amu": None, "abundance": None, "covalent_radii_ang": None, "name": "Tennessine",
             "num": 117, "vdw_radii_ang": None, "rgb": "255-255-255", "hex": "FFFFFF"},
            {"atom": "Og", "atomic_mass_amu": None, "abundance": None, "covalent_radii_ang": None, "name": "Oganesson",
             "num": 118, "vdw_radii_ang": None, "rgb": "255-255-255", "hex": "FFFFFF"},
        ]
        self.database = pd.DataFrame(db_atinfo)
        self.database = self.database.set_index("atom", drop=False)
        self.atom_name = list_atname
        self.__extract_database()
        return

    def __extract_database(self):
        """
        Extract the database for specified atoms from self.database
        to speed up search.

        Parameters
        ----------

        Returns
        -------
        database : DataFrame
                abundance atom  atomic_mass_amu  covalent_radii_ang     hex      name  num          rgb  vdw_radii_ang
          atom
          C        98.900    C        12.000000                0.73  909090    Carbon    6  144-144-144           1.70
          O        99.760    O        15.994915                0.66  FF0D0D    Oxygen    8    255-13-13           1.52

        """
        tmp_atom_name = sorted(set(self.atom_name), key=self.atom_name.index)  # Remove duplications
        if isinstance(tmp_atom_name, str):
            t_atname = [tmp_atom_name]
        else:
            t_atname = tmp_atom_name

        # Check the consistency of the atomic name list
        l_atom = self.database.loc[:, "atom"].tolist()
        if not all([True if at in l_atom else False for at in t_atname]):
            raise KeyError("Wrong atomic names are detected: %s" % t_atname)

        self.database = self.database.loc[t_atname, :]
        return self.database

    def name(self):
        """
        Return a list of atomic names.

        Returns
        -------
        atomic_name : list-like
            ["C", "O"]
        """
        return self.atom_name

    def element_name(self):
        """
        Return a list of element names.

        Returns
        -------
        atomic_name : list-like
            ["Carbon", "Oxygen"]
        """
        return self.database.loc[self.atom_name]["name"].tolist()

    def covalent_radius_bohr(self):
        """
        Return a list of covalent radii [ang].

        Returns
        -------
        covalent_radii : list-like
            [1.37950007 1.24721924]
        """
        return (np.array(self.database.loc[self.atom_name]["covalent_radii_ang"]) * unit("ang2au")).tolist()

    def vdw_radius_bohr(self):
        """
        Return a list of van der Waalss radii [ang].

        Returns
        -------
        vdw_radii : list-like
            [1.70 1.52]

        """
        return (np.array(self.database.loc[self.atom_name]["vdw_radii_ang"]) * unit("ang2au")).tolist()

    def number(self):
        """
        Return a list of atomic number.

        Returns
        -------
        atomic_number : list-like
            [6, 8]
        """
        return self.database.loc[self.atom_name]["num"].tolist()

    def abundance(self):
        """
        Return a list of atomic abundance.

        Returns
        -------
        atomic_abundance : list-like
            [98.90, 99.76]
        """
        return self.database.loc[self.atom_name]["abundance"].tolist()

    def rgb(self):
        """
        Return a list of atomic rgb.

        Returns
        -------
        atomic_rgb : list-like
            [144-144-144, 255-13-13]
        """
        return self.database.loc[self.atom_name]["rgb"].tolist()

    def hex(self):
        """
        Return a list of atomic hex.

        Returns
        -------
        atomic_hex : list-like
            [909090, FF0D0D]
        """
        return self.database.loc[self.atom_name]["hex"].tolist()

    def mass_me(self):
        """
        Return a atomic mass vector (1 x Natoms) [me].

        Returns
        -------
        atomic_mass : list-like
            [mass_C, mass_O]
        """
        return (np.array(self.database.loc[self.atom_name]["atomic_mass_amu"]) * unit("amu2me")).tolist()

    def mass_mat_natomsx3_me(self):
        """
        Return a atomic mass matrix (Natoms x 3) [me].

        Returns
        -------
        atomic mass : list-like
            [[mass_C, mass_C, mass_C]
             [mass_O, mass_O, mass_O]]
        """
        ndim, natoms = 3, len(self.atom_name)
        np_atommass = np.array(self.mass_me())
        np_atommass_mat = (np_atommass * np.ones((ndim, natoms))).transpose()
        return np_atommass_mat.tolist()

    def mass_vec_3natoms_me(self):
        """
        Return a atomic mass vector (1 x 3Natoms) [me].

        Returns
        -------
        atomic mass : list-like
            [mass_C, mass_C, mass_C, mass_O, mass_O, mass_O]
        """
        np_atommass_mat = self.mass_mat_natomsx3_me()
        np_atommass_vec = np.ravel(np_atommass_mat)
        return np_atommass_vec.tolist()

    def mass_mat_3natomsx3natoms_me(self):
        """
        Return a atomic mass mat (3Natoms x 3Natoms) [me].

        Returns
        -------
        atomic mass : list-like
            Atomic mass matrix in electron mass units. Example::

                [[mass_C, mass_C, mass_C, mass_O, mass_O, mass_O],
                 ...,
                 [mass_C, mass_C, mass_C, mass_O, mass_O, mass_O]]
        """
        atommass_vec = self.mass_vec_3natoms_me()
        atommass_3n_3n_mat = []
        for _ in range(0, 3 * len(self.atom_name)):
            atommass_3n_3n_mat.append(atommass_vec)
        return atommass_3n_3n_mat

    def __mass_diagmat_for_hessian_me(self):
        """
        Return a inverse-squared diagonalized-atomic-mass mat (3Natoms x 3Natoms) [me].
        This is not used in SPPR program (2020/08/18)

        Returns
        -------
        atomic mass : list-like
            [[mass_C^-0.5,           0,           0,           0,           0,           0]
                                                      ...
             [          0,           0,           0,           0,           0, mass_O^-0.5]]
        """
        atommass_vec = self.mass_vec_3natoms_me()
        sqrt_atmass_vec = np.sqrt(np.array(atommass_vec))
        sqrt_inv_atmass_vec = [1 / i for i in sqrt_atmass_vec]
        np_mass_mat = np.diag(sqrt_inv_atmass_vec)
        return np_mass_mat.tolist()

    def mass_diagmat_me(self):
        """
        Return a diagonalized-atomic-mass mat (3Natoms x 3Natoms) [me].

        Returns
        -------
        atomic mass : list-like
            Mass matrix with shape (3n, 3n), where n is the number of atoms.
            Masses are in electron mass units. Example::

                [[mass_C,      0,      0,      0,      0,      0],
                 ...,
                 [     0,      0,      0,      0,      0, mass_O]]
        """
        m = np.array(self.mass_me())  # atommass_vec
        M = np.diag(np.kron(m, np.ones(3)))
        return M.tolist()


def format_gamess_atom_labels(atom_names: list[str]) -> list[str]:
    """Format element labels for the GAMESS ``$DATA`` section.

    Parameters
    ----------
    atom_names : list of str
        Element symbols in coordinate order.

    Returns
    -------
    list of str
        Uppercase element names followed by atomic numbers, such as
        ``"OXYGEN         8.0"``.
    """
    atom_info = AtomInfo(atom_names)
    return [
        f"{element_name.upper():<12}{float(atomic_number):6.1f}"
        for element_name, atomic_number in zip(atom_info.element_name(), atom_info.number())
    ]


if __name__ == "__main__":
    print("\n" * 2)

    l_atname = ["C", "O"]
    atinfo = AtomInfo(l_atname)

    print(atinfo.database)
    print(np.array(atinfo.covalent_radius_bohr()))
    print(np.array(atinfo.number()))
    print(np.array(atinfo.mass_me()))
    print(np.array(atinfo.mass_mat_natomsx3_me()))
    print(np.array(atinfo.mass_vec_3natoms_me()))
    print(np.array(atinfo.mass_mat_3natomsx3natoms_me()))
    print(np.array(atinfo.mass_diagmat_me()))
    assert format_gamess_atom_labels(["H"])[0].strip() == "HYDROGEN       1.0"
