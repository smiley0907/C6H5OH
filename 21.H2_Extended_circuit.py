# CELL 21: H2 Extended Circuit - 4 Gates - COLOURED OUTPUT

h2_extended_circuit = QuantumCircuit(2)

h2_extended_circuit.x(0)
h2_extended_circuit.ry(optimal_theta_ext, 1)
h2_extended_circuit.cx(1, 0)
h2_extended_circuit.rz(optimal_phi_ext, 1)

print("H2 - EXTENDED CIRCUIT")
print("Qubits:", h2_extended_circuit.num_qubits)
print("Gates:", h2_extended_circuit.size())

display(
    h2_extended_circuit.draw(
        output="mpl",
        style="iqp"
    )
)
