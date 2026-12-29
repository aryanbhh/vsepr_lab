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
            color=color
        ),
        text=[element],
        textposition="middle center"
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
        scene=dict(
            xaxis=dict(visible=False),
            yaxis=dict(visible=False),
            zaxis=dict(visible=False),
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
        (1, 0.6, 0),
        (-1, 0.6, 0)
    ],
    "Trigonal planar": [
        (0, 0, 0),
        (1, 0, 0),
        (-0.5, 0.87, 0),
        (-0.5, -0.87, 0)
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
        (-0.5, 0.87, 0.5),
        (-0.5, -0.87, 0.5)
    ],
    "Trigonal bipyramidal": [
        (0, 0, 0),
        (1, 0, 0),
        (-0.5, 0.87, 0),
        (-0.5, -0.87, 0),
        (0, 0, 1.2),
        (0, 0, -1.2)
    ],
    "Seesaw": [
        (0, 0, 0),
        (1, 0, 0),
        (-0.5, 0.87, 0),
        (-0.5, -0.87, 0),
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


def build_molecule(central_atom, outer_atom, geometry):
    coordinates = geometry_coordinates[geometry]

    atoms = [
        {
            "element": central_atom,
            "position": coordinates[0],
            "size": 25,
            "color": "red"
        }
    ]

    bonds = []

    for position in coordinates[1:]:
        atoms.append(
            {
                "element": outer_atom,
                "position": position,
                "size": 15,
                "color": "lightgray"
            }
        )

        bonds.append(
            (coordinates[0], position)
        )

    return atoms, bonds