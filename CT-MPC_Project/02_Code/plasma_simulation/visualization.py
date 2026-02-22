import matplotlib.pyplot as plt

def plot_plasma_density(r, n_e, filename='plasma_density_profile.png'):
    """
    Plot plasma density profile.

    Parameters:
    r (array): Radial position (m).
    n_e (array): Electron density (m^-3).
    filename (str): Output filename.
    """
    plt.figure()
    plt.semilogy(r, n_e, 'b-', label='Electron Density')
    plt.xlabel('Radial Position (m)')
    plt.ylabel('Density (m$^{-3}$)')
    plt.title('Plasma Channel Profile')
    plt.grid(True)
    plt.savefig(filename)
    plt.close()

def plot_whistler_dispersion(omega, k, filename='whistler_dispersion.png'):
    """
    Plot whistler dispersion relation.

    Parameters:
    omega (array): Angular frequency (rad/s).
    k (array): Wavenumber (m^-1).
    filename (str): Output filename.
    """
    plt.figure()
    plt.plot(k, omega, 'r-', label='Whistler Mode')
    plt.xlabel(r'Wavenumber k (m$^{-1}$)')
    plt.ylabel(r'Frequency $\omega$ (rad/s)')
    plt.title('Whistler Wave Dispersion Relation')
    plt.grid(True)
    plt.savefig(filename)
    plt.close()
