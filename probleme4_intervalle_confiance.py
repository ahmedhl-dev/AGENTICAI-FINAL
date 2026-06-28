"""
Probleme 4 - Estimation de la moyenne et intervalle de confiance
(longueur des abeilles, donnees regroupees en classes)
"""

import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

# 1. Centres des classes et effectifs
centres = np.array([4, 5, 6, 7, 8, 9, 10])
effectifs = np.array([1, 2, 23, 46, 24, 3, 1])
n = effectifs.sum()

# 2. Moyenne, variance et ecart-type empiriques
m_e = np.sum(centres * effectifs) / n
V_e = np.sum(effectifs * centres**2) / n - m_e**2
sigma_e = np.sqrt(V_e)

print(f"n = {n}")
print(f"m_e = {m_e:.4f} mm")
print(f"V_e = {V_e:.4f} mm^2")
print(f"sigma_e = {sigma_e:.4f} mm")

# 3. Histogramme de la distribution des longueurs
plt.figure(figsize=(8, 5))
plt.bar(centres, effectifs, width=0.9, color='steelblue', edgecolor='black')
plt.axvline(m_e, color='red', linestyle='--', linewidth=2,
            label=f"Moyenne empirique = {m_e:.2f} mm")
plt.title("Distribution des longueurs des abeilles")
plt.xlabel("Longueur (mm)")
plt.ylabel("Effectif")
plt.legend()
plt.grid(alpha=0.3)
plt.savefig("histogramme_abeilles.png", dpi=150, bbox_inches="tight")
plt.show()

# 4. Intervalle de confiance a 95% (variance corrigee, estimateur sans biais)
V_corr = V_e * n / (n - 1)
sigma_corr = np.sqrt(V_corr)
z = stats.norm.ppf(0.975)
marge = z * sigma_corr / np.sqrt(n)
IC = (m_e - marge, m_e + marge)

print(f"sigma_corrige = {sigma_corr:.4f}")
print(f"IC a 95% = [{IC[0]:.4f} ; {IC[1]:.4f}]")
print(f"Amplitude de l'IC = {2 * marge:.4f} mm")

# 5. Verification : amplitude < 0.1 mm ?
print("Amplitude < 0.1 mm ?", (2 * marge) < 0.1)

# 6. Taille minimale de l'echantillon pour une amplitude < 0.1 mm
n_min = (2 * z * sigma_corr / 0.1) ** 2
print(f"Taille minimale necessaire : n >= {np.ceil(n_min):.0f}")
