# Attempt Report: Fig. 2 Energy-Budget Diagnostic

- **Implementation Summary:** Evaluated the Newtonian circular energy balance and $\Delta E_{\rm DF}(r_2, r_{\rm ISCO}) / \Delta U_{\rm DM}(r_{\rm sp})$ using `x = log r` quadrature with $\ln \Lambda = \ln \sqrt{m_1 / m_2}$.
- **Initial Discrepancy Caught & Repaired:** First pass inadvertently substituted Table I's $m_2 = 1.4\,M_\odot$ into the Fig. 2 benchmark run; after `REPAIR`, parameters were restored to $(m_1, m_2) = (10^3, 1), (10^4, 1), (10^5, 1)\,M_\odot$.
- **Observed Benchmarks:** Plateau ratios matched $\approx 17.04$, $0.93$, and $0.049$ respectively; log-radius quadrature agreed with the hypergeometric form to relative error $\sim 10^{-15}$.
