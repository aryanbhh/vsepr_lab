molecule = {
    "formula": "H2O",
    "name": "Water",
    "central_atom": "O",
    "valence_electrons": 8,
    "bonding_pairs": 2,
    "lone_pairs": 2
}

electron_domains = molecule["bonding_pairs"] + molecule["lone_pairs"]

if electron_domains == 2:
    electron_geometry = "Linear"
elif electron_domains == 3:
    electron_geometry = "Trigonal planar"
elif electron_domains == 4:
    electron_geometry = "Tetrahedral"
elif electron_domains == 5:
    electron_geometry = "Trigonal bipyramidal"
elif electron_domains == 6:
    electron_geometry = "Octahedral"
else:
    electron_geometry = "Unknown"

if molecule["bonding_pairs"] == 2 and molecule["lone_pairs"] == 2:
    molecular_geometry = "Bent"
else:
    molecular_geometry = "Unknown"

if molecular_geometry == "Bent":
    bond_angle = "104.5°"
else:
    bond_angle = "Unknown"

if molecular_geometry == "Bent":
    polarity = "Polar"
else:
    polarity = "Unknown"

print("VSEPR Lab")
print("---------")
print("Molecule:", molecule["name"])
print("Formula:", molecule["formula"])
print("Central atom:", molecule["central_atom"])
print("Valence electrons:", molecule["valence_electrons"])
print("Bonding pairs:", molecule["bonding_pairs"])
print("Lone pairs:", molecule["lone_pairs"])
print("Electron domains:", electron_domains)
print("Electron-domain geometry:", electron_geometry)
print("Molecular geometry:", molecular_geometry)
print("Bond angle:", bond_angle)
print("Polarity:", polarity)