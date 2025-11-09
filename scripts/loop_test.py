import numpy as np
from scipy import integrate
import matplotlib.pyplot as plt

# --- smoothed loop integral Σ_Λ ---
def sigma(m, Lam):
    f = lambda k: (k**3 * np.exp(-2*k**2/Lam**2)) / (k**2 + m**2)
    val, err = integrate.quad(f, 0, np.inf, limit=200)
    return val/(16*np.pi**2)

m = 1.0
Lams = [0.5, 1, 2, 5, 10]
vals = [sigma(m, L) for L in Lams]

print("Lambda   Sigma_Lambda")
for L, v in zip(Lams, vals):
    print(f"{L:6.2f}   {v:10.6e}")

plt.plot(Lams, vals, 'o-')
plt.xlabel('Λ (regulator scale)')
plt.ylabel('ΣΛ (loop value)')
plt.title('SSToE loop-integral convergence')
plt.grid(True)
plt.savefig('../figures/loop_convergence.png', dpi=200)
plt.show()
