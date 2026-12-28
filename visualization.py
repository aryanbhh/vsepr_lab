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


oxygen = (0, 0, 0)
hydrogen_1 = (1, 0, 0)
hydrogen_2 = (-0.33, 0.94, 0)

fig = go.Figure()

fig.add_trace(create_atom("O", oxygen, 25, "red"))
fig.add_trace(create_atom("H", hydrogen_1, 15, "lightgray"))
fig.add_trace(create_atom("H", hydrogen_2, 15, "lightgray"))

fig.add_trace(create_bond(oxygen, hydrogen_1))
fig.add_trace(create_bond(oxygen, hydrogen_2))

fig.update_layout(
    title="H₂O — VSEPR Model",
    scene=dict(
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
        zaxis=dict(visible=False),
        aspectmode="data"
    )
)

fig.show()