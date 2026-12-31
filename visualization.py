import plotly.graph_objects as go


def create_bond(start, end):
    return go.Scatter3d(
        x=[start[0], end[0]],
        y=[start[1], end[1]],
        z=[start[2], end[2]],
        mode="lines",
        line=dict(width=8)
    )


def create_atom(element, position, size, color):
    return go.Scatter3d(
        x=[position[0]],
        y=[position[1]],
        z=[position[2]],
        mode="markers+text",
        marker=dict(
            size=size,
            color=color,
            line=dict(
                width=2,
                color="black"
            )
        ),
        text=[element],
        textposition="middle center",
        textfont=dict(
            color="black",
            size=12
        )
    )


def show_molecule(atoms, bonds, title):
    fig = go.Figure()

    for atom in atoms:
        fig.add_trace(
            create_atom(
                atom["element"],
                atom["position"],
                atom["size"],
                atom["color"]
            )
        )

    for bond in bonds:
        fig.add_trace(
            create_bond(bond[0], bond[1])
        )

    fig.update_layout(
    title=title,
    paper_bgcolor="#111111",
    plot_bgcolor="#111111",
    font=dict(color="white"),
    scene=dict(
        xaxis=dict(
            visible=False,
            backgroundcolor="#111111"
        ),
        yaxis=dict(
            visible=False,
            backgroundcolor="#111111"
        ),
        zaxis=dict(
            visible=False,
            backgroundcolor="#111111"
        ),
        aspectmode="data"
    )
)

    fig.show()


geometry_coordinates = {
    "Linear": [
        (0, 0, 0),
        (1.5, 0, 0)
    ],
    "Bent": [
        (0, 0, 0),
        (1, 0, 0),
        (-0.25, 0.968, 0)
    ],
    "Trigonal planar": [
        (0, 0, 0),
        (1, 0, 0),
        (-0.5, 0.866, 0),
        (-0.5, -0.866, 0)
    ],
    "Tetrahedral": [
        (0, 0, 0),
        (1, 1, 1),
        (-1, -1, 1),
        (-1, 1, -1),
        (1, -1, -1)
    ],
    "Trigonal pyramidal": [
        (0, 0, 0),
        (1, 0, 0.5),
        (-0.5, 0.866, 0.5),
        (-0.5, -0.866, 0.5)
    ],
    "Trigonal bipyramidal": [
        (0, 0, 0),
        (1, 0, 0),
        (-0.5, 0.866, 0),
        (-0.5, -0.866, 0),
        (0, 0, 1.2),
        (0, 0, -1.2)
    ],
    "Seesaw": [
        (0, 0, 0),
        (1, 0, 0),
        (-0.5, 0.866, 0),
        (-0.5, -0.866, 0),
        (0, 0, 1.2)
    ],
    "T-shaped": [
        (0, 0, 0),
        (1, 0, 0),
        (-1, 0, 0),
        (0, 1, 0)
    ],
    "Octahedral": [
        (0, 0, 0),
        (1, 0, 0),
        (-1, 0, 0),
        (0, 1, 0),
        (0, -1, 0),
        (0, 0, 1),
        (0, 0, -1)
    ],
    "Square pyramidal": [
        (0, 0, 0),
        (1, 0, 0),
        (-1, 0, 0),
        (0, 1, 0),
        (0, -1, 0),
        (0, 0, 1.2)
    ],
    "Square planar": [
        (0, 0, 0),
        (1, 0, 0),
        (-1, 0, 0),
        (0, 1, 0),
        (0, -1, 0)
    ]
}

element_colors = {
    "H": "white",
    "C": "gray",
    "N": "blue",
    "O": "red",
    "F": "green",
    "P": "orange",
    "S": "yellow",
    "Cl": "green",
    "Br": "brown",
    "Xe": "purple"
}

def build_molecule(central_atom, outer_atom, geometry):
    coordinates = geometry_coordinates[geometry]

    atoms = [
        {
            "element": central_atom,
            "position": coordinates[0],
            "size": 25,
            "color": element_colors[central_atom]
        }
    ]

    bonds = []

    for position in coordinates[1:]:
        atoms.append(
            {
                "element": outer_atom,
                "position": position,
                "size": 15,
                "color": element_colors[outer_atom]
            }
        )

        bonds.append(
            (coordinates[0], position)
        )

    return atoms, bonds

    return atoms, bonds