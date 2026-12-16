# CELL 13: Calculate Extended Circuit energy error

extended_error = abs(
    extended_energy - exact_electronic_energy
)

print("Exact reference energy:", exact_electronic_energy)

print("Extended Circuit energy:", extended_energy)

print("Energy error (Ha):", extended_error)

print("Accuracy tolerance (Ha):", tolerance)

if extended_error <= tolerance:
    print("Extended Circuit satisfies the accuracy criterion.")
else:
    print("Extended Circuit does not satisfy the accuracy criterion.")
