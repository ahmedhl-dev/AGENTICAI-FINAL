"""
Probleme 3 - Regression lineaire (population mondiale 1950-2020)
"""

import numpy as np
import matplotlib.pyplot as plt

x = np.array([1950, 1955, 1960, 1965, 1970, 1975, 1980, 1985, 1990,
              1995, 2000, 2005, 2010, 2015, 2020])
y = np.array([2.54, 2.77, 3.03, 3.34, 3.70, 4.08, 4.46, 4.87, 5.33,
              5.74, 6.14, 6.54, 6.96, 7.38, 7.80])

x_moy, y_moy = np.mean(x), np.mean(y)

# Nuage de points et point moyen
plt.figure(figsize=(8, 5))
plt.scatter(x, y, color='steelblue', label="Donnees (annee, population)")
plt.scatter(x_moy, y_moy, color='red', marker='x', s=120, linewidths=3,
            label=f"Point moyen ({x_moy:.0f}, {y_moy:.2f})")
plt.xlabel("Annee")
plt.ylabel("Population mondiale (milliards d'habitants)")
plt.title("Evolution de la population mondiale (1950-2020)")
plt.legend()
plt.grid(alpha=0.3)
plt.savefig("nuage_population.png", dpi=150, bbox_inches="tight")
plt.show()

# Coefficient de correlation lineaire
r = np.corrcoef(x, y)[0, 1]
print(f"r = {r:.4f}")

# Droite de regression y = a*x + b (moindres carres)
a, b = np.polyfit(x, y, 1)
print(f"a = {a:.6f}")
print(f"b = {b:.6f}")

# Predictions / extrapolation
pred_2050 = a * 2050 + b
pred_2057 = a * 2057 + b
print(f"Prediction population en 2050 : {pred_2050:.4f} milliards")
print(f"Prediction population en 2057 : {pred_2057:.4f} milliards")

# Nuage de points avec la droite de regression
plt.figure(figsize=(8, 5))
plt.scatter(x, y, color='steelblue', label="Donnees")
plt.plot(x, a * x + b, color='red', label=f"Regression : y = {a:.4f}x + {b:.2f}")
plt.xlabel("Annee")
plt.ylabel("Population mondiale (milliards d'habitants)")
plt.title("Regression lineaire - Population mondiale")
plt.legend()
plt.grid(alpha=0.3)
plt.savefig("regression_population.png", dpi=150, bbox_inches="tight")
plt.show()
