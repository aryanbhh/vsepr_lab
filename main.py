from visualization import build_molecule, show_molecule


electron_geometries = {
    2: "Linear",
    3: "Trigonal planar",
    4: "Tetrahedral",
    5: "Trigonal bipyramidal",
    6: "Octahedral"
}


molecular_geometries = {
    (2, 0): "Linear",
    (3, 0): "Trigonal planar",
    (3, 1): "Bent",
    (4, 0): "Tetrahedral",
    (4, 1): "Trigonal pyramidal",
    (4, 2): "Bent",
    (5, 0): "Trigonal bipyramidal",
    (5, 1): "Seesaw",
    (5, 2): "T-shaped",
    (5, 3): "Linear",
    (6, 0): "Octahedral",
    (6, 1): "Square pyramidal",
    (6, 2): "Square planar"
}


molecules = {
    "H2O": {
        "name": "Water",
        "central_atom": "O",
        "outer_atom": "H",
        "valence_electrons": 8,
        "bonding_domains": 2,
        "lone_pairs": 2,
        "bond_angle": "104.5°",
        "polarity": "Polar",
        "explanation": "Oxygen has 4 electron domains: 2 bonding pairs and 2 lone pairs. The lone pairs repel the bonding pairs, producing a bent molecular shape and a bond angle of about 104.5°."
    },
    "CO2": {
        "name": "Carbon Dioxide",
        "central_atom": "C",
        "outer_atom": "O",
        "valence_electrons": 16,
        "bonding_domains": 2,
        "lone_pairs": 0,
        "bond_angle": "180°",
        "polarity": "Non-polar",
        "explanation": "Carbon has 2 electron domains and no lone pairs. The electron domains spread out as far as possible, producing a linear shape with a bond angle of 180°."
    },
    "CH4": {
        "name": "Methane",
        "central_atom": "C",
        "outer_atom": "H",
        "valence_electrons": 8,
        "bonding_domains": 4,
        "lone_pairs": 0,
        "bond_angle": "109.5°",
        "polarity": "Non-polar",
        "explanation": "Carbon has 4 bonding domains and no lone pairs. The bonding pairs spread out in a tetrahedral arrangement, giving methane a bond angle of 109.5°."
    },
    "NH3": {
        "name": "Ammonia",
        "central_atom": "N",
        "outer_atom": "H",
        "valence_electrons": 8,
        "bonding_domains": 3,
        "lone_pairs": 1,
        "bond_angle": "107°",
        "polarity": "Polar",
        "explanation": "Nitrogen has 4 electron domains: 3 bonding pairs and 1 lone pair. The lone pair repels the bonding pairs, producing a trigonal pyramidal shape with a bond angle of about 107°."
    },
    "PCl5": {
        "name": "Phosphorus pentachloride",
        "central_atom": "P",
        "outer_atom": "Cl",
        "valence_electrons": 40,
        "bonding_domains": 5,
        "lone_pairs": 0,
        "bond_angle": "90° and 120°",
        "polarity": "Non-polar",
        "explanation": "Phosphorus has 5 bonding domains and no lone pairs. The electron domains arrange themselves in a trigonal bipyramidal geometry with bond angles of 90°, 120°, and 180°."
    },
    "SF4": {
        "name": "Sulfur tetrafluoride",
        "central_atom": "S",
        "outer_atom": "F",
        "valence_electrons": 34,
        "bonding_domains": 4,
        "lone_pairs": 1,
        "bond_angle": "Approximately 87°, 102°, and 173°",
        "polarity": "Polar",
        "explanation": "Sulfur has 5 electron domains: 4 bonding pairs and 1 lone pair. The lone pair occupies an equatorial position, giving SF4 a seesaw molecular shape with bond angles that are slightly different from the ideal 90° and 120°."
    },
    "ClF3": {
        "name": "Chlorine trifluoride",
        "central_atom": "Cl",
        "outer_atom": "F",
        "valence_electrons": 28,
        "bonding_domains": 3,
        "lone_pairs": 2,
        "bond_angle": "Approximately 90° and 180°",
        "polarity": "Polar",
        "explanation": "Chlorine has 5 electron domains: 3 bonding pairs and 2 lone pairs. The lone pairs occupy equatorial positions, leaving a T-shaped molecular geometry."
    },
    "XeF2": {
        "name": "Xenon difluoride",
        "central_atom": "Xe",
        "outer_atom": "F",
        "valence_electrons": 22,
        "bonding_domains": 2,
        "lone_pairs": 3,
        "bond_angle": "180°",
        "polarity": "Non-polar",
        "explanation": "Xenon has 5 electron domains: 2 bonding pairs and 3 lone pairs. The three lone pairs occupy equatorial positions, leaving the two fluorine atoms opposite each other and producing a linear shape with a bond angle of 180°."
    },
    "SF6": {
        "name": "Sulfur hexafluoride",
        "central_atom": "S",
        "outer_atom": "F",
        "valence_electrons": 48,
        "bonding_domains": 6,
        "lone_pairs": 0,
        "bond_angle": "90°",
        "polarity": "Non-polar",
        "explanation": "Sulfur has 6 bonding domains and no lone pairs. The bonding domains arrange themselves in an octahedral geometry, producing bond angles of 90° and 180°."
    },
    "BrF5": {
        "name": "Bromine pentafluoride",
        "central_atom": "Br",
        "outer_atom": "F",
        "valence_electrons": 42,
        "bonding_domains": 5,
        "lone_pairs": 1,
        "bond_angle": "Approximately 90°",
        "polarity": "Polar",
        "explanation": "Bromine has 6 electron domains: 5 bonding pairs and 1 lone pair. The lone pair produces a square pyramidal molecular geometry with bond angles close to 90°."
    },
    "XeF4": {
        "name": "Xenon tetrafluoride",
        "central_atom": "Xe",
        "outer_atom": "F",
        "valence_electrons": 36,
        "bonding_domains": 4,
        "lone_pairs": 2,
        "bond_angle": "90°",
        "polarity": "Non-polar",
        "explanation": "Xenon has 6 electron domains: 4 bonding pairs and 2 lone pairs. The lone pairs occupy opposite positions, leaving a square planar molecular geometry with bond angles of 90°."
    },
    "BF3": {
        "name": "Boron trifluoride",
        "central_atom": "B",
        "outer_atom": "F",
        "valence_electrons": 24,
        "bonding_domains": 3,
        "lone_pairs": 0,
        "bond_angle": "120°",
        "polarity": "Non-polar",
        "explanation": "Boron has 3 bonding domains and no lone pairs. The electron domains spread out in a trigonal planar arrangement, producing bond angles of 120°."
    },
    "SO2": {
        "name": "Sulfur dioxide",
        "central_atom": "S",
        "outer_atom": "O",
        "valence_electrons": 18,
        "bonding_domains": 2,
        "lone_pairs": 1,
        "bond_angle": "Approximately 119°",
        "polarity": "Polar",
        "explanation": "Sulfur has 3 electron domains: 2 bonding regions and 1 lone pair. The lone pair causes the molecule to have a bent shape with a bond angle of approximately 119°."
    }
}


print("Available molecules:", ", ".join(molecules))
formula = input("Enter a formula: ").strip()

molecule = molecules.get(formula)

if molecule is None:
    print("That molecule is not available yet.")
else:
    electron_domains = (
        molecule["bonding_domains"] + molecule["lone_pairs"]
    )

    electron_geometry = electron_geometries[electron_domains]

    shape_key = (electron_domains, molecule["lone_pairs"])
    molecular_geometry = molecular_geometries[shape_key]

    print("\nVSEPR Lab")
    print("---------")
    print("Molecule:", molecule["name"])
    print("Formula:", formula)
    print("Central atom:", molecule["central_atom"])
    print("Total valence electrons:", molecule["valence_electrons"])
    print("Bonding domains:", molecule["bonding_domains"])
    print("Lone pairs:", molecule["lone_pairs"])
    print("Electron domains:", electron_domains)
    print("Electron-domain geometry:", electron_geometry)
    print("Molecular geometry:", molecular_geometry)
    print("Bond angle:", molecule["bond_angle"])
    print("Polarity:", molecule["polarity"])
    print("Explanation:", molecule["explanation"])

    atoms, bonds = build_molecule(
        molecule["central_atom"],
        molecule["outer_atom"],
        molecular_geometry
    )

    show_molecule(
        atoms,
        bonds,
        f"{formula} — {molecular_geometry}"
    )