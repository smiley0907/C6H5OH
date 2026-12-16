# CELL 01: Check Python and package versions

import sys
import importlib.metadata as metadata

print("Python version:", sys.version)

packages = [
    "qiskit",
    "qiskit-nature",
    "pyscf",
    "scipy",
    "numpy",
    "matplotlib",
    "pandas"
]

for package in packages:
    try:
        print(f"{package}: {metadata.version(package)}")
    except metadata.PackageNotFoundError:
        print(f"{package}: NOT INSTALLED")
