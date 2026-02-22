import numpy as np

# Physical constants
e = 1.602e-19  # Elementary charge in C
m_e = 9.109e-31  # Electron mass in kg

def ponderomotive_potential(E0, r, w0, omega_0):
    """
    Calculate ponderomotive potential.

    Parameters:
    E0 (float): Electric field amplitude (V/m).
    r (float or array): Radial distance (m).
    w0 (float): Beam waist (m).
    omega_0 (float): Laser frequency (rad/s).

    Returns:
    float or array: Ponderomotive potential.
    """
    # P_pond = e^2 * E0^2 / (4 * m_e * omega_0^2) * exp(-2 * r^2 / w0^2)
    # Note: The snippet didn't divide by omega_0 in the exponent, but it's part of the prefactor.

    potential = (e**2 * E0**2 / (4 * m_e * omega_0**2)) * np.exp(-2 * r**2 / w0**2)
    return potential

def ponderomotive_threshold(n_e, T_e):
    """
    Calculate ponderomotive threshold for channel formation.

    P_pond > n_e * k_B * T_e

    Parameters:
    n_e (float): Electron density (m^-3).
    T_e (float): Electron temperature (K).

    Returns:
    float: Threshold ponderomotive potential (J).
    """
    k_B = 1.38e-23  # Boltzmann constant
    return n_e * k_B * T_e
