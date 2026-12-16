# CELL 12: COBYLA optimization for Extended Circuit

def extended_objective(parameters):

    theta, phi = parameters

    circuit = create_extended_circuit(
        theta,
        phi
    )

    energy = calculate_energy(
        circuit,
        qubit_hamiltonian
    )

    return energy


extended_result = minimize(
    extended_objective,

    # Initialize using Minimal Circuit optimum
    [optimal_theta, 0.0],

    method="COBYLA",

    options={
        "maxiter": 500,
        "rhobeg": 0.1,
        "tol": 1e-8
    }
)

optimal_theta_ext = extended_result.x[0]

optimal_phi_ext = extended_result.x[1]

extended_circuit = create_extended_circuit(
    optimal_theta_ext,
    optimal_phi_ext
)

extended_energy = calculate_energy(
    extended_circuit,
    qubit_hamiltonian
)

print("Extended Circuit Optimization")
print("------------------------------")
print("Success:", extended_result.success)
print("Message:", extended_result.message)
print("Optimal theta:", optimal_theta_ext)
print("Optimal phi:", optimal_phi_ext)
print("Optimized energy (Ha):", extended_energy)
print("Gate count:", extended_circuit.size())
