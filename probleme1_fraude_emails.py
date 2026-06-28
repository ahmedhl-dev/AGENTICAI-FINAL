"""
Probleme 1 - Modelisation probabiliste d'un systeme de detection
de courriels frauduleux
"""

# Donnees du probleme
P_F = 0.25              # P(F) : probabilite qu'un courriel soit frauduleux
P_D_given_F = 0.92      # P(D|F) : probabilite de detection si frauduleux
P_D_given_notF = 0.06   # P(D|not F) : fausse alerte si non frauduleux

P_notF = 1 - P_F
P_notD_given_F = 1 - P_D_given_F
P_notD_given_notF = 1 - P_D_given_notF

# P(D) -- formule des probabilites totales
P_D = P_D_given_F * P_F + P_D_given_notF * P_notF

# P(F|D) -- formule de Bayes
P_F_given_D = (P_D_given_F * P_F) / P_D

# P(not D) puis P(F|not D) par Bayes
P_notD = 1 - P_D
P_F_given_notD = (P_notD_given_F * P_F) / P_notD

print(f"P(D) = {P_D:.4f}")
print(f"P(F|D) = {P_F_given_D:.4f}")
print(f"P(notD) = {P_notD:.4f}")
print(f"P(F|notD) = {P_F_given_notD:.4f}")
