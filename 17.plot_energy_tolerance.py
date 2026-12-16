# CELL 17: Plot energy error as percentage of tolerance

minimal_percentage = (
    minimal_error / tolerance
) * 100

extended_percentage = (
    extended_error / tolerance
) * 100

labels = [
    "Minimal (3 gates)",
    "Extended (4 gates)"
]

percentages = [
    minimal_percentage,
    extended_percentage
]

plt.figure(figsize=(9, 5))

bars = plt.bar(labels, percentages)

plt.axhline(
    100,
    linestyle="--",
    label="Maximum permitted error"
)

for bar, value in zip(bars, percentages):

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        max(value, 0) + 1,
        f"{value:.6f}%",
        ha="center"
    )

plt.ylabel("Energy Error (% of Tolerance)")

plt.xlabel("Circuit Configuration")

plt.title("H2: Energy Accuracy vs Circuit Complexity")

plt.ylim(0, 110)

plt.legend()

plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.show()
