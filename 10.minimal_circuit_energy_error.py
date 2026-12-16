# CELL 10: Calculate Minimal Circuit energy error

tolerance = 1e-6

minimal_error = abs(
    minimal_energy - exact_electronic_energy
)

print("Exact reference energy:", exact_electronic_energy)

print("Minimal Circuit energy:", minimal_energy)

print("Energy error (Ha):", minimal_error)

print("Accuracy tolerance (Ha):", tolerance)

if minimal_error <= tolerance:
    print("Minimal Circuit satisfies the accuracy criterion.")
else:
    print("Minimal Circuit does not satisfy the accuracy criterion.")
