# CELL 16: Plot molecular energy comparison

circuits = [
    "Minimal (3 gates)",
    "Extended (4 gates)"
]

energies = [
    minimal_energy,
    extended_energy
]

plt.figure(figsize=(9, 5))

plt.bar(circuits, energies)

plt.axhline(
    exact_electronic_energy,
    linestyle="--",
    label="Exact reference energy"
)

plt.ylabel("Electronic Energy (Ha)")

plt.xlabel("Circuit Configuration")

plt.title("H2: Minimal vs Extended Circuit")

plt.legend()

plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.show()
