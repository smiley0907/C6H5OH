# CELL 05: Map molecular Hamiltonian to qubit Hamiltonian

mapper = ParityMapper(
    num_particles=problem.num_particles
)

second_q_hamiltonian = problem.hamiltonian.second_q_op()

qubit_hamiltonian = mapper.map(second_q_hamiltonian)

print("Qubit Hamiltonian:")
print(qubit_hamiltonian)

print("Number of qubits:", qubit_hamiltonian.num_qubits)
