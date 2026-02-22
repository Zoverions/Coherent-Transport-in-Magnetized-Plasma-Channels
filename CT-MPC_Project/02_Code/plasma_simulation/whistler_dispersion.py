import numpy as np

# Physical constants
c = 3.0e8  # Speed of light in m/s

def whistler_dispersion(omega, omega_p, omega_c):
    """
    Whistler wave dispersion relation.

    Parameters:
    omega (float or array): Angular frequency of the wave.
    omega_p (float): Plasma frequency.
    omega_c (float): Cyclotron frequency.

    Returns:
    float or array: Wavenumber k.
    """
    # Ensure omega is less than omega_c for valid whistler mode propagation
    if np.any(omega >= omega_c):
        raise ValueError("Frequency omega must be less than cyclotron frequency omega_c for whistler waves.")

    k_squared = (omega_p**2 / c**2) * (omega / (omega_c - omega))
    return np.sqrt(k_squared)

def group_velocity(omega, omega_p, omega_c):
    """
    Calculate group velocity for whistler waves.

    v_g = (2 * c^2 * omega * omega_c) / omega_p^2 * (1 - omega/omega_c)
    This is an approximation valid for high density plasma (omega_p >> omega_c).
    """
    # Using the formula provided in documentation
    # v_g = 2c^2 * omega * omega_c / omega_p^2 * (1 - omega/omega_c)
    # Note: Check if the term (1 - omega/omega_c)^something is correct.
    # The prompt has: v_g = \frac{2c^2 \omega \omega_c}{\omega_p^2} \left(1 - \frac{\omega}{\omega_c}\right)
    # Let's assume the prompt's formula is the one to use.

    vg = (2 * c**2 * omega * omega_c / omega_p**2) * (1 - omega / omega_c)
    return vg
