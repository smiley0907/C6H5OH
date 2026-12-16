# CELL 20: H2 Minimal Circuit - 3 Gates

h2_minimal_circuit = QuantumCircuit(2)

h2_minimal_circuit.x(0)
h2_minimal_circuit.ry(optimal_theta, 1)
h2_minimal_circuit.cx(1, 0)

print("H2 MINIMAL CIRCUIT")
print(h2_minimal_circuit.draw())
print("Qubits:", h2_minimal_circuit.num_qubits)
print("Gates:", h2_minimal_circuit.size())
