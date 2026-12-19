## TP 3 · Tests proposés par l'IA

Outil : assistant IA (dans le cadre du TP)
Prompt : « Écris des tests unittest pour valider_titre, changer_statut et est_en_retard » avec le code de `app/tickets.py`, **sans** la spécification du README.

| Test proposé | Limite visée ? | Reproductible ? | Conforme à la spécification ? | Gardé ? |
|--------------|----------------|-----------------|-------------------------------|---------|
| valider_titre accepte "abcde" | oui (5) | oui | oui | oui (adapté) |
| valider_titre accepte 100 caractères | non (doit être 80) | oui | non : max 80 selon le README | non — corrigé |
| changer_statut ouvert -> resolu | non | oui | non : transition interdite | non — testé comme interdit |
| est_en_retard avec datetime.now() | non | non | non : horloge réelle | non — heure fixe |
| est_en_retard à 2 h pile | oui (strict) | oui | oui | oui |

Score de mutation : IA 2/8 · ma suite avant 7/8 · ma suite après 8/8

Test contesté : « valider_titre accepte 100 caractères ». L'IA affirmait que 100 était valide ; la spécification du README dit 5 à 80 caractères. J'ai établi la vérité en confrontant l'assertion au tableau des règles métier, puis corrigé le test candidat (`assertRaises(ValueError)`) sans toucher au code. Deux autres tests contredisant la spec (`ouvert -> resolu`, `datetime.now()`) ont été corrigés de la même façon. La réponse brute est conservée dans `tests/ia_candidats.py`.
