# CELL 11: Construct 4-gate Extended Circuit

def create_extended_circuit(theta, phi):

    qc = QuantumCircuit(2)

    # Gate 1: Initial state preparation
    qc.x(0)

    # Gate 2: Parameterized rotation
    qc.ry(theta, 1)

    # Gate 3: Entangling operation
    qc.cx(1, 0)

    # Gate 4: Additional phase rotation
    qc.rz(phi, 1)

    return qc


extended_test = create_extended_circuit(0.5, 0.1)

print(extended_test.draw())

print("Extended Circuit gate count:", extended_test.size())
