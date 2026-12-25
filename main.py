electron_geometries = {
    2: "Linear",
    3: "Trigonal planar",
    4: "Tetrahedral"
}

molecular_geometries = {
    (2, 0): "Linear",
    (3, 0): "Trigonal planar",
    (3, 1): "Trigonal pyramidal",
    (4, 0): "Tetrahedral",
    (4, 2): "Bent"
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
    }
}

print("Available molecules: H2O, CO2, CH4, NH3")

formula = input("Enter a formula: ").upper()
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