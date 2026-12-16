# CELL 06: Calculate exact reference energy

hamiltonian_matrix = qubit_hamiltonian.to_matrix()

eigenvalues = np.linalg.eigvalsh(hamiltonian_matrix)

exact_electronic_energy = np.min(eigenvalues).real

nuclear_repulsion = (
    problem.hamiltonian.nuclear_repulsion_energy
)

exact_total_energy = (
    exact_electronic_energy + nuclear_repulsion
)

print("Exact electronic energy (Ha):", exact_electronic_energy)

print("Nuclear repulsion energy (Ha):", nuclear_repulsion)

print("Exact total energy (Ha):", exact_total_energy)
