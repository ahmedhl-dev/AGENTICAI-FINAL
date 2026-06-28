# Probabilités et Statistique pour Machine Learning — Corrections

Scripts Python correspondant aux 4 problèmes de l'évaluation
*Probabilités et Statistique pour Machine Learning* (ENSET Mohammedia — Université Hassan II Casablanca).

## Contenu

| Fichier | Sujet |
|---|---|
| `probleme1_fraude_emails.py` | Détection de courriels frauduleux — probabilités totales, théorème de Bayes |
| `probleme2_authentification_biometrique.py` | Authentification biométrique — loi binomiale, simulation, approximation normale |
| `probleme3_regression_lineaire.py` | Régression linéaire — population mondiale 1950-2020, corrélation, extrapolation |
| `probleme4_intervalle_confiance.py` | Estimation de la moyenne et intervalle de confiance — données regroupées en classes |

## Prérequis

```bash
pip install numpy matplotlib scipy
```

## Exécution

Chaque script est autonome :

```bash
python3 probleme1_fraude_emails.py
python3 probleme2_authentification_biometrique.py
python3 probleme3_regression_lineaire.py
python3 probleme4_intervalle_confiance.py
```

Les scripts 2, 3 et 4 génèrent des figures (`.png`) dans le dossier courant.

## Résultats clés vérifiés

- Problème 1 : `P(D) = 0.2750`, `P(F|D) = 0.8364`, `P(F|notD) = 0.0276`
- Problème 2 : `E(X) = 19`, `V(X) = 0.95`, `P(X>=185) ≈ 0.963` (n=200, approximation normale)
- Problème 3 : `r = 0.9979`, `a = 0.077457`, `b = -148.7738`
- Problème 4 : `IC à 95% ≈ [6.8485 ; 7.2115] mm`, `n_min = 1318`
