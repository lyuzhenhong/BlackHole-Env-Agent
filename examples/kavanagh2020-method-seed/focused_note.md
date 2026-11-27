# Focused Reading Note: Halo Feedback Energy Budget

## Reading Goal

Determine how to test static-spike self-consistency before running full coupled phase-space evolution $f(E, t)$, and establish the exact quadrature conventions needed to reproduce Fig. 2.

## Core Relations

- Newtonian circular orbit energy balance combining quadrupole gravitational-wave emission and Chandrasekhar dynamical friction.
- Static-spike energy-budget diagnostic:

$$
\frac{\Delta E_{\rm DF}(r_2, r_{\rm ISCO})}{\Delta U_{\rm DM}(r_{\rm sp})}\,.
$$

- When this ratio approaches or exceeds $\mathcal{O}(1)$, the static-spike approximation breaks down and dynamic halo feedback (`f(E, t)` evolution and `rho_DM(r, t)` reconstruction) is mandatory.
- For radial integrals spanning several decades down to $r_{\rm ISCO}$, change variables to $x = \ln r$ to resolve the inner spike contribution cleanly.
