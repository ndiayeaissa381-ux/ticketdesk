# Rapport de tests — TicketDesk 0.2.0

Date : 19/12/2026 · Commit testé : branche `feature/qualite-tests`
Environnement : Python 3.13 (CI GitHub Actions) / Python 3.15 (local Windows), système Windows 11 / Ubuntu

## Résultats

| Suite             | Tests | Résultat | Durée |
|-------------------|-------|----------|-------|
| unittest (tests/) | 31    | OK       | ~0,6 s |
| smoke.sh          | 1     | OK       | ~1 s   |

## Couverture

Total : **100 %** (seuil 90 %). Lignes et branches toutes couvertes dans `app/`.
Le bloc `if __name__ == "__main__":` est exclu de la mesure et vérifié par le smoke test.

## Mutation

Score : **8/8**. M1 survivait initialement car le test importait `TITRE_MAX` du code au lieu d'écrire le littéral `80` de la spécification ; ajout du littéral et de la table complète des transitions (4 × 5).

## Défauts trouvés

| Ticket | Description | Test qui le prouve | Commit de correction |
|--------|-------------|--------------------|----------------------|
| #1042  | `est_en_retard` ignorait `timedelta.days` : un ticket de 96 h n'était jamais en retard | `test_basse_ouvert_depuis_quatre_jours` | `fix: compte les jours dans est_en_retard (#1042)` |

## Un problème rencontré pendant le TP

Symptôme : `ruff check --fix` proposait pour F841 de remplacer `total = len(tickets)` par l'expression nue `len(tickets)`, laissant une ligne inutile. Cause : correction automatique « unsafe ». Correction : suppression manuelle de la ligne. Preuve : `ruff check .` affiche « All checks passed! » et les 31 tests restent verts.

## Limites

Ce que ces tests ne prouvent pas encore : accès concurrents au stockage en mémoire, montée en charge, sécurité/auth, comportement réseau réel au-delà de 127.0.0.1, persistance après redémarrage.
