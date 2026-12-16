# CELL 23: Phenol Extended Circuit - 7 Gates - COLOURED OUTPUT

phenol_extended_circuit = QuantumCircuit(4)

phenol_extended_circuit.ry(0.1, 0)
phenol_extended_circuit.ry(0.2, 1)
phenol_extended_circuit.ry(0.3, 2)
phenol_extended_circuit.ry(0.4, 3)

phenol_extended_circuit.cx(0, 1)
phenol_extended_circuit.cx(2, 3)

phenol_extended_circuit.rz(0.1, 0)

print("PHENOL - EXTENDED CIRCUIT")
print("Qubits:", phenol_extended_circuit.num_qubits)
print("Gates:", phenol_extended_circuit.size())

display(
    phenol_extended_circuit.draw(
        output="mpl",
        style="iqp"
    )
)
