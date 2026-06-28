"""
Probleme 2 - Authentification biometrique et modelisation probabiliste
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# -----------------------------------------------------------------
# Partie 1 : Simulation de X ~ B(20, 0.95) sur 1000 experiences
# -----------------------------------------------------------------
np.random.seed(42)  # reproductibilite
n, p = 20, 0.95
nb_experiences = 1000

x = np.random.binomial(n, p, size=nb_experiences)

# Statistiques empiriques
moyenne_empirique = np.mean(x)
variance_empirique = np.var(x)        # biaisee (division par N)
ecart_type_empirique = np.std(x)

# Statistiques theoriques
moyenne_theorique = n * p
variance_theorique = n * p * (1 - p)

print(f"Moyenne empirique : {moyenne_empirique:.4f}")
print(f"Variance empirique : {variance_empirique:.4f}")
print(f"Ecart-type empirique : {ecart_type_empirique:.4f}")
print(f"Moyenne theorique : {moyenne_theorique}")
print(f"Variance theorique : {variance_theorique}")
print(f"Ecart relatif moyenne : "
      f"{abs(moyenne_empirique - moyenne_theorique) / moyenne_theorique * 100:.2f}%")
print(f"Ecart relatif variance : "
      f"{abs(variance_empirique - variance_theorique) / variance_theorique * 100:.2f}%")

# Histogramme avec moyennes theorique et empirique
plt.figure(figsize=(8, 5))
plt.hist(x, bins=range(int(x.min()), int(x.max()) + 2), align='left',
         color='steelblue', edgecolor='black', rwidth=0.8, density=True)
plt.axvline(moyenne_theorique, color='red', linestyle='--', linewidth=2,
            label=f"Moyenne theorique = {moyenne_theorique}")
plt.axvline(moyenne_empirique, color='green', linestyle='-', linewidth=2,
            label=f"Moyenne empirique = {moyenne_empirique:.2f}")
plt.title("Distribution simulee de X ~ B(20, 0.95)")
plt.xlabel("Nombre de connexions correctement reconnues (X)")
plt.ylabel("Frequence relative")
plt.legend()
plt.grid(alpha=0.3)
plt.savefig("histogramme_X.png", dpi=150, bbox_inches="tight")
plt.show()

# Probabilites experimentales vs theoriques
P_X18_exp = np.mean(x == 18)
P_Xge19_exp = np.mean(x >= 19)
print(f"P(X=18) experimentale : {P_X18_exp:.4f} (theorique : 0.1887)")
print(f"P(X>=19) experimentale : {P_Xge19_exp:.4f} (theorique : 0.7358)")

# -----------------------------------------------------------------
# Partie 2 : Approximation normale (n = 200 connexions)
# -----------------------------------------------------------------
n2, p2 = 200, 0.95
mu = n2 * p2
sigma = np.sqrt(n2 * p2 * (1 - p2))

# Avec correction de continuite
P_Xge185 = 1 - stats.norm.cdf(184.5, loc=mu, scale=sigma)
P_180_195 = (stats.norm.cdf(195.5, loc=mu, scale=sigma)
             - stats.norm.cdf(179.5, loc=mu, scale=sigma))

print(f"mu = {mu}, sigma = {sigma:.4f}")
print(f"P(X>=185) = {P_Xge185:.4f}")
print(f"P(180<=X<=195) = {P_180_195:.4f}")
