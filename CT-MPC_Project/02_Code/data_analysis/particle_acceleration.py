import numpy as np

# Physical constants
e = 1.602e-19  # Elementary charge in C

def calculate_energy_gain(E_wake, L, dz):
    """
    Calculate total energy gain of a particle accelerated by a wakefield.

    Parameters:
    E_wake (float): Wakefield electric field (V/m).
    L (float): Acceleration distance (m).
    dz (float): Integration step size (m).

    Returns:
    float: Total energy gain in Joules.
    """
    z = np.arange(0, L, dz)
    total_energy = 0

    for _ in z:
        dE = e * E_wake * dz
        total_energy += dE

    return total_energy

def convert_J_to_eV(energy_joules):
    """
    Convert energy from Joules to electron-Volts (eV).
    """
    return energy_joules / e

def convert_J_to_MeV(energy_joules):
    """
    Convert energy from Joules to Mega-electron-Volts (MeV).
    """
    return energy_joules / e / 1e6
