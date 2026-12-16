# CELL 14: Compare Minimal and Extended Circuits

comparison = pd.DataFrame({

    "Circuit": [
        "Minimal",
        "Extended"
    ],

    "Qubits": [
        minimal_circuit.num_qubits,
        extended_circuit.num_qubits
    ],

    "Gates": [
        minimal_circuit.size(),
        extended_circuit.size()
    ],

    "Optimized Energy (Ha)": [
        minimal_energy,
        extended_energy
    ],

    "Energy Error (Ha)": [
        minimal_error,
        extended_error
    ],

    "Accuracy Satisfied": [
        minimal_error <= tolerance,
        extended_error <= tolerance
    ],

    "Optimizer Converged": [
        minimal_result.success,
        extended_result.success
    ]
})

print(comparison.to_string(index=False))
