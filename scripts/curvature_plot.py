import numpy as np
import matplotlib.pyplot as plt

# --- Simple smoothed-Kretschmann demonstration ---
# We use the standard Schwarzschild Kretschmann ~ 48 G^2 M^2 / r^6
# and a smoothed version replacing r^2 -> (r^2 + tau^2)
# This is an effective / demonstrative model that clearly shows finiteness.

def K_schwarzschild(r, M=1.0, G=1.0):
    return 48.0 * (G**2) * (M**2) / (r**6)

def K_sstoe(r, M=1.0, tau=1e-2, G=1.0):
    return 48.0 * (G**2) * (M**2) / (r**2 + tau**2)**3

# parameter choices (units arbitrary; consistent)
M = 1.0        # mass scale (set to 1 for demonstration)
tau_list = [1e-2, 1e-3, 1e-4]   # three smoothing lengthscales to show behavior
rs = np.logspace(-6, 2, 800)    # radial points from very small to large

plt.figure(figsize=(8,6))
# Plot classical (divergent) curve for reference (avoid r=0 by starting at small r)
plt.loglog(rs, K_schwarzschild(rs, M=M), '--', label='Schwarzschild (diverges)')

# Plot smoothed curves for each tau
for tau in tau_list:
    Ks = K_sstoe(rs, M=M, tau=tau)
    plt.loglog(rs, Ks, label=f'SSToE tau={tau:.0e}')

plt.xlabel('r (distance from nominal singularity)')
plt.ylabel('Kretschmann scalar K = R_{abcd}R^{abcd}')
plt.title('Kretschmann scalar: GR vs SSToE smoothing')
plt.legend()
plt.grid(True, which='both', ls=':', alpha=0.6)
plt.ylim(1e-12, 1e6)   # adjust to get good vertical span; tweak if needed
plt.xlim(rs.min(), rs.max())
plt.ylim(1e-12, 1e12)
plt.xlim(1e-5, 1)
plt.savefig('../figures/kretschmann.png', dpi=250, bbox_inches='tight')
plt.show()
