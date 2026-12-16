# CELL 07: Construct 3-gate Minimal Circuit

def create_minimal_circuit(theta):

    qc = QuantumCircuit(2)

    # Gate 1: Initial state preparation
    qc.x(0)

    # Gate 2: Parameterized rotation
    qc.ry(theta, 1)

    # Gate 3: Entangling operation
    qc.cx(1, 0)

    return qc


minimal_test = create_minimal_circuit(0.5)

print(minimal_test.draw())

print("Minimal Circuit gate count:", minimal_test.size())
