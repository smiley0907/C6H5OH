# CELL 04: Generate molecular electronic structure

driver = PySCFDriver(
    atom=geometry,
    unit=DistanceUnit.ANGSTROM,
    basis=basis_set,
    charge=charge,
    spin=spin
)

problem = driver.run()

print("Electronic-structure calculation completed.")

print("Number of particles:", problem.num_particles)

print("Number of spin orbitals:", problem.num_spin_orbitals)

print(
    "Nuclear repulsion energy:",
    problem.hamiltonian.nuclear_repulsion_energy
)
