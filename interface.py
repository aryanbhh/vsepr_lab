import tkinter as tk
from tkinter import ttk
from visualization import build_molecule, show_molecule


def create_interface(molecules, molecular_geometries):
    root = tk.Tk()
    root.title("VSEPR Lab")
    root.geometry("650x650")
    root.configure(bg="#111111")

    title = tk.Label(
        root,
        text="VSEPR LAB",
        font=("Arial", 26, "bold"),
        bg="#111111",
        fg="white"
    )
    title.pack(pady=(25, 5))

    subtitle = tk.Label(
        root,
        text="Explore molecular geometry using VSEPR theory",
        font=("Arial", 11),
        bg="#111111",
        fg="#bbbbbb"
    )
    subtitle.pack(pady=(0, 20))

    selector_frame = tk.Frame(
        root,
        bg="#111111"
    )
    selector_frame.pack()

    label = tk.Label(
        selector_frame,
        text="Molecule:",
        font=("Arial", 12),
        bg="#111111",
        fg="white"
    )
    label.pack(side="left", padx=(0, 10))

    molecule_selector = ttk.Combobox(
        selector_frame,
        values=list(molecules.keys()),
        state="readonly",
        width=18,
        font=("Arial", 12)
    )
    molecule_selector.pack(side="left")

    molecule_selector.set(list(molecules.keys())[0])

    analyze_button = tk.Button(
        root,
        text="ANALYZE",
        font=("Arial", 11, "bold"),
        bg="#333333",
        fg="white",
        activebackground="#444444",
        activeforeground="white",
        padx=30,
        pady=8
    )
    analyze_button.pack(pady=18)

    results_frame = tk.Frame(
        root,
        bg="#1b1b1b",
        padx=25,
        pady=18
    )
    results_frame.pack(
        fill="x",
        padx=45
    )

    molecule_name = tk.Label(
        results_frame,
        text="Select a molecule to begin",
        font=("Arial", 18, "bold"),
        bg="#1b1b1b",
        fg="white"
    )
    molecule_name.pack(pady=(0, 10))

    shape_label = tk.Label(
        results_frame,
        text="Shape: —",
        font=("Arial", 12),
        bg="#1b1b1b",
        fg="#dddddd"
    )
    shape_label.pack(pady=3)

    angle_label = tk.Label(
        results_frame,
        text="Bond Angle: —",
        font=("Arial", 12),
        bg="#1b1b1b",
        fg="#dddddd"
    )
    angle_label.pack(pady=3)

    polarity_label = tk.Label(
        results_frame,
        text="Polarity: —",
        font=("Arial", 12),
        bg="#1b1b1b",
        fg="#dddddd"
    )
    polarity_label.pack(pady=3)

    domain_label = tk.Label(
        results_frame,
        text="Electron Domains: —",
        font=("Arial", 12),
        bg="#1b1b1b",
        fg="#dddddd"
    )
    domain_label.pack(pady=3)

    explanation_frame = tk.Frame(
        root,
        bg="#1b1b1b",
        padx=25,
        pady=15
    )
    explanation_frame.pack(
        fill="x",
        padx=45,
        pady=(15, 0)
    )

    explanation_title = tk.Label(
        explanation_frame,
        text="Why?",
        font=("Arial", 14, "bold"),
        bg="#1b1b1b",
        fg="white"
    )
    explanation_title.pack(anchor="w")

    explanation_label = tk.Label(
        explanation_frame,
        text="",
        font=("Arial", 11),
        bg="#1b1b1b",
        fg="#cccccc",
        wraplength=550,
        justify="left"
    )
    explanation_label.pack(
        anchor="w",
        pady=(7, 0)
    )

    def analyze():
        formula = molecule_selector.get()
        molecule = molecules[formula]

        electron_domains = (
            molecule["bonding_domains"] + molecule["lone_pairs"]
        )

        molecular_geometry = molecular_geometries[
            (electron_domains, molecule["lone_pairs"])
        ]

        molecule_name.config(
            text=f'{molecule["name"]} ({formula})'
        )

        shape_label.config(
            text=f"Shape: {molecular_geometry}"
        )

        angle_label.config(
            text=f'Bond Angle: {molecule["bond_angle"]}'
        )

        polarity_label.config(
            text=f'Polarity: {molecule["polarity"]}'
        )

        domain_label.config(
            text=f"Electron Domains: {electron_domains}"
        )

        explanation_label.config(
            text=molecule["explanation"]
        )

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

    analyze_button.config(
        command=analyze
    )

    root.mainloop()