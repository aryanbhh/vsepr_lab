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
        "valence_electrons": 8,
        "bonding_domains": 2,
        "lone_pairs": 2,
        "bond_angle": "104.5°",
        "polarity": "Polar"
    },
    "CO2": {
        "name": "Carbon Dioxide",
        "central_atom": "C",
        "valence_electrons": 16,
        "bonding_domains": 2,
        "lone_pairs": 0,
        "bond_angle": "180°",
        "polarity": "Non-polar"
    },
    "CH4": {
        "name": "Methane",
        "central_atom": "C",
        "valence_electrons": 8,
        "bonding_domains": 4,
        "lone_pairs": 0,
        "bond_angle": "109.5°",
        "polarity": "Non-polar"
    },
    "NH3": {
        "name": "Ammonia",
        "central_atom": "N",
        "valence_electrons": 8,
        "bonding_domains": 3,
        "lone_pairs": 1,
        "bond_angle": "107°",
        "polarity": "Polar"
    },
    "PCl5": {
        "name": "Phosphorus pentachloride",
        "central_atom": "P",
        "valence_electrons": 40,
        "bonding_domains": 5,
        "lone_pairs": 0,
        "bond_angle": "90° and 120°",
        "polarity": "Non-polar"
    },
    "SF4": {
        "name": "Sulfur tetrafluoride",
        "central_atom": "S",
        "valence_electrons": 34,
        "bonding_domains": 4,
        "lone_pairs": 1,
        "bond_angle": "Approximately 87°, 102°, and 173°",
        "polarity": "Polar"
    },
    "ClF3": {
        "name": "Chlorine trifluoride",
        "central_atom": "Cl",
        "valence_electrons": 28,
        "bonding_domains": 3,
        "lone_pairs": 2,
        "bond_angle": "Approximately 90° and 180°",
        "polarity": "Polar"
    },
    "XeF2": {
        "name": "Xenon difluoride",
        "central_atom": "Xe",
        "valence_electrons": 22,
        "bonding_domains": 2,
        "lone_pairs": 3,
        "bond_angle": "180°",
        "polarity": "Non-polar"
    },
    "SF6": {
        "name": "Sulfur hexafluoride",
        "central_atom": "S",
        "valence_electrons": 48,
        "bonding_domains": 6,
        "lone_pairs": 0,
        "bond_angle": "90°",
        "polarity": "Non-polar"
    },
    "BrF5": {
        "name": "Bromine pentafluoride",
        "central_atom": "Br",
        "valence_electrons": 42,
        "bonding_domains": 5,
        "lone_pairs": 1,
        "bond_angle": "Approximately 90°",
        "polarity": "Polar"
    },
    "XeF4": {
        "name": "Xenon tetrafluoride",
        "central_atom": "Xe",
        "valence_electrons": 36,
        "bonding_domains": 4,
        "lone_pairs": 2,
        "bond_angle": "90°",
        "polarity": "Non-polar"
    },
    "BF3": {
        "name": "Boron trifluoride",
        "central_atom": "B",
        "valence_electrons": 24,
        "bonding_domains": 3,
        "lone_pairs": 0,
        "bond_angle": "120°",
        "polarity": "Non-polar"
    },
    "SO2": {
        "name": "Sulfur dioxide",
        "central_atom": "S",
        "valence_electrons": 18,
        "bonding_domains": 2,
        "lone_pairs": 1,
        "bond_angle": "Approximately 119°",
        "polarity": "Polar"
    },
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
    print("Valence electrons:", molecule["valence_electrons"])
    print("Bonding domains:", molecule["bonding_domains"])
    print("Lone pairs:", molecule["lone_pairs"])
    print("Electron domains:", electron_domains)
    print("Electron-domain geometry:", electron_geometry)
    print("Molecular geometry:", molecular_geometry)
    print("Bond angle:", molecule["bond_angle"])
    print("Polarity:", molecule["polarity"])