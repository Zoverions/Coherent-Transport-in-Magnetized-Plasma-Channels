# Whistler Wave Mathematics

## Dispersion Relation
The dispersion relation for whistler waves in a cold, magnetized plasma is given by:

$$ \omega^2 = \omega_p^2 \frac{k^2 c^2}{\omega_c^2 + k^2 c^2} $$

However, the provided documentation in the main proposal simplifies this to a form related to group velocity:

$$ k^2 = \frac{\omega_p^2}{c^2} \frac{\omega}{\omega_c - \omega} $$
(This is the cold plasma dispersion relation for right-hand polarized waves propagating parallel to $B_0$, valid for $\omega < \omega_c$.)

## Group Velocity
The group velocity is the derivative of frequency with respect to wavenumber, $v_g = \frac{d\omega}{dk}$. For whistler waves, it can be approximated as:

$$ v_g = \frac{2c^2 \omega \omega_c}{\omega_p^2} \left(1 - \frac{\omega}{\omega_c}\right) $$

This equation shows that the group velocity depends on the frequency $\omega$, the plasma frequency $\omega_p$, and the cyclotron frequency $\omega_c$. It reaches a maximum at $\omega = \omega_c / 2$.
