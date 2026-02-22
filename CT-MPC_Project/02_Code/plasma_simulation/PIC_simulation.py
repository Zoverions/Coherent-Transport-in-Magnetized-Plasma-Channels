import numpy as np
import matplotlib.pyplot as plt
import argparse
import sys
import os

# Add current directory to path to allow imports if run directly
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from whistler_dispersion import whistler_dispersion
from ponderomotive_channel import ponderomotive_potential
from visualization import plot_plasma_density, plot_whistler_dispersion

# Physical constants
c = 3.0e8
e = 1.602e-19
m_e = 9.109e-31
epsilon_0 = 8.854e-12

def main(config_file=None):
    print("Starting CT-MPC PIC Simulation...")

    # Simulation Parameters
    n_e = 1e19  # Electron density (m^-3)
    B_0 = 1.0   # Magnetic field (Tesla)
    L = 10.0    # Channel length (m)

    # Derived parameters
    omega_p = np.sqrt(n_e * e**2 / (m_e * epsilon_0))
    omega_c = e * B_0 / m_e

    print(f"Plasma Frequency (omega_p): {omega_p:.2e} rad/s")
    print(f"Cyclotron Frequency (omega_c): {omega_c:.2e} rad/s")

    # 1. Whistler Dispersion Analysis
    frequencies = np.linspace(0.1 * omega_c, 0.9 * omega_c, 100)
    k_vectors = []
    valid_omegas = []

    for omega in frequencies:
        try:
            k = whistler_dispersion(omega, omega_p, omega_c)
            k_vectors.append(k)
            valid_omegas.append(omega)
        except ValueError:
            continue

    k_vectors = np.array(k_vectors)
    valid_omegas = np.array(valid_omegas)

    plot_whistler_dispersion(valid_omegas, k_vectors, filename='whistler_dispersion.png')
    print("Whistler dispersion plot saved.")

    # 2. Ponderomotive Channel Formation
    r = np.linspace(0, 100e-6, 200) # 0 to 100 microns
    E0 = 1e11 # V/m, corresponding to high intensity laser
    w0 = 20e-6 # 20 microns beam waist
    omega_0 = 2 * np.pi * 3e14 # Laser frequency (approx Ti:Sapphire)

    potential = ponderomotive_potential(E0, r, w0, omega_0)

    # Assume density depression follows potential (simplified)
    # n(r) = n_0 * exp(-Phi / T_e)
    T_e_eV = 10.0 # Electron temperature in eV
    T_e_J = T_e_eV * e

    density_profile = n_e * np.exp(-potential / T_e_J)

    plot_plasma_density(r, density_profile, filename='plasma_density_profile.png')
    print("Plasma density profile plot saved.")

    # 3. Particle Acceleration (Simplified)
    # Calculate max energy gain for a test particle
    E_wake = 1e9 # 1 GV/m
    dz = 0.01 # Step size
    z = np.arange(0, L, dz)
    energy_gain = []
    current_energy = 0

    for _ in z:
        dE = e * E_wake * dz
        current_energy += dE
        energy_gain.append(current_energy)

    print(f"Max Energy Gain over {L}m: {current_energy / e / 1e6:.2f} MeV")

    print("Simulation complete.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Run PIC simulation')
    parser.add_argument('--config', type=str, help='Path to configuration file')
    args = parser.parse_args()

    main(args.config)
