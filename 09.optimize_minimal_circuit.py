# CELL 09: COBYLA optimization for Minimal Circuit

def minimal_objective(parameters):

    theta = parameters[0]

    circuit = create_minimal_circuit(theta)

    energy = calculate_energy(
        circuit,
        qubit_hamiltonian
    )

    return energy


initial_parameters = [0.1]

minimal_result = minimize(
    minimal_objective,
    initial_parameters,
    method="COBYLA",
    options={
        "maxiter": 100,
        "rhobeg": 0.5,
        "tol": 1e-10
    }
)

optimal_theta = minimal_result.x[0]

minimal_circuit = create_minimal_circuit(
    optimal_theta
)

minimal_energy = calculate_energy(
    minimal_circuit,
    qubit_hamiltonian
)

print("Minimal Circuit Optimization")
print("----------------------------")
print("Success:", minimal_result.success)
print("Message:", minimal_result.message)
print("Optimal theta:", optimal_theta)
print("Optimized energy (Ha):", minimal_energy)
print("Gate count:", minimal_circuit.size())
