# CELL 08: Calculate molecular energy using Statevector

def calculate_energy(circuit, hamiltonian):

    state = Statevector.from_instruction(circuit)

    energy = state.expectation_value(
        hamiltonian
    ).real

    return float(energy)


test_energy = calculate_energy(
    minimal_test,
    qubit_hamiltonian
)

print("Test molecular energy (Ha):", test_energy)
