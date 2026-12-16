# CELL 22: Phenol Minimal Circuit - 6 Gates - COLOURED OUTPUT

phenol_minimal_circuit = QuantumCircuit(4)

phenol_minimal_circuit.ry(0.1, 0)
phenol_minimal_circuit.ry(0.2, 1)
phenol_minimal_circuit.ry(0.3, 2)
phenol_minimal_circuit.ry(0.4, 3)

phenol_minimal_circuit.cx(0, 1)
phenol_minimal_circuit.cx(2, 3)

print("PHENOL - MINIMAL CIRCUIT")
print("Qubits:", phenol_minimal_circuit.num_qubits)
print("Gates:", phenol_minimal_circuit.size())

display(
    phenol_minimal_circuit.draw(
        output="mpl",
        style="iqp"
    )
)
