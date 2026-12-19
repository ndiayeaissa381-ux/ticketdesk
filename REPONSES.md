# Réponses — TP 3

## 01
Figer `ruff==0.17.6` garantit des résultats reproductibles : la même version applique les mêmes règles sur tous les postes et en CI. Avec `ruff>=0.17`, une mise à jour pourrait ajouter une règle et faire échouer la CI sans changement du code. `.venv/` contient des binaires et des chemins propres à la machine : il est volumineux, non portable, et se reconstruit à partir de `requirements-dev.txt`.

## A1
`est_en_retard` reçoit `maintenant` en paramètre pour être pure et déterministe. Les tests contrôlent ainsi l'instant « courant » (avant, pile, après l'échéance, 4 jours après) sans horloge réelle, sans `sleep`, et sans risque de test instable.

## A2
`changer_statut` renvoie une copie pour éviter les effets de bord : le ticket initial reste intact (audit, rollback). Le test `test_ticket_original_inchange` le vérifie : après l'appel, `self.ticket["statut"]` vaut toujours `"ouvert"`.

## A3
Non. `127.0.0.1` est l'interface loopback : seule la machine locale peut appeler l'API. C'est prudent car l'API n'a ni authentification ni persistance. En séance 04, dans un conteneur, il faudra écouter sur `0.0.0.0` pour que le port publié (`-p`) atteigne le serveur, tout en gardant l'isolation du réseau Docker.

## B1
Classes d'équivalence pour `valider_titre` : trop court (0–4), valide (5–80), trop long (81+), types invalides, espaces en trop nettoyés. Limites testées : 0, 4, 5, 80, 81, plus `"    HS!     "` (longueur brute 12, nettoyée 3). Tester 4 et 5 prouve que la frontière est exactement à 5 : tester seulement 5 ne détecterait ni l'acceptation de 4, ni le rejet de 5.

## B2
Avec `subTest`, chaque cas est rapporté séparément : on voit « longueur=4 FAIL » tandis que 0 et 81 continuent et sont rapportés. Une simple boucle s'arrête au premier échec et cache les autres résultats.

## B3
`setUp` crée un ticket neuf avant chaque test. Si l'objet était partagé, un test qui le modifie affecterait les suivants : les résultats dépendraient de l'ordre d'exécution et deviendraient non reproductibles.

## C1
`test_api.py` n'est pas un test unitaire mais un test d'intégration : serveur HTTP + parsing + stockage + règles métier coopèrent. Pyramide : `test_regles.py` (unitaire, base), `test_api.py` (intégration, milieu), `smoke.sh` (test de bout en bout / smoke, sommet).

## C2
Le port 0 laisse le système choisir un port libre : pas de collision avec 8000 ni entre tests. Vider `api.TICKETS` dans `setUp` rend chaque test indépendant (id=1, liste vide garantie au départ).

## C3
Sans `trap ... EXIT`, un échec de `curl` laisserait le serveur en arrière-plan actif (processus orphelin, port occupé). Vérifier le contenu JSON (`"statut": "ok"`) et pas seulement le code 200 prouve que l'API est réellement saine ; l'échec provoqué (`"degrade"`) a renvoyé 1.

## D1
À 77 %, manquaient dans `app/api.py` : le `except (ValueError, TypeError)` (corps invalide), la branche « corps non-objet JSON », le 404 de `do_GET` et le retour anticipé du 404 de `do_POST`. `app/stats.py` était à 0 % (jamais appelé).

## D2
La couverture mesure l'exécution, pas l'échec : aucun test n'appelait `compter_par_statut`, donc 0 % sans qu'aucun test ne soit rouge.

## D3
Ce n'est pas tricher : le bloc `__main__` est le point d'entrée CLI, exécuté seulement par `python -m app.api`, pas lors des imports. Il est vérifié de bout en bout par `smoke.sh`, qui lance précisément cette commande.

## E1
B006 : `statuts=[]` partage une liste mutable entre appels. E722 : `except:` nu capture aussi KeyboardInterrupt/SystemExit et masque les erreurs. E711 : `== None` est remplacé par `is None`, la comparaison d'identité correcte. (F401/F841 : imports inutilisés, variable morte.)

## E2
Écrire `tests/test_stats.py` avant le nettoyage verrouille le comportement actuel : les tests prouvent après le refactor qu'aucune régression n'a été introduite.

## E3
Un fichier mal formaté fait échouer `ruff format --check .` (job rouge, fusion bloquée). Un `except:` nu est signalé par `ruff check` (E722) avec annotation sur la PR. Il faut corriger puis repousser.

## F1
Étapes : installation, shellcheck, healthcheck, lint/format, tests+coverage, smoke. « Tests et couverture » est généralement la plus longue. `pull_request:` déclenche la CI sur chaque mise à jour de la PR indépendamment du filtre `push` sur `main`, pour vérifier avant la fusion.

## F2
Ouvrir tôt donne un retour CI immédiat à chaque push et permet au binôme de voir progresser le travail et de commenter avant la fin.

## G1
`ecoule.seconds` est la composante secondes du timedelta, pas la durée totale. Pour 96 h : `days=4`, `seconds=0` ; `0 > 259200` est faux. D'où le bug pour tout ticket âgé de plus d'un jour.

## G2
Les tests B ne dépassaient pas 24 h : `days=0`, donc `seconds` coïncidait avec la durée. La classe manquante était « écart ≥ 24 h (days > 0) », couverte par le test à 4 jours. La couverture de ligne était pourtant à 100 %.

## G3
`ecoule.days * 86400 + ecoule.seconds` est correct arithmétiquement mais moins lisible et reconstruit manuellement une durée. La comparaison directe de timedelta est la meilleure correction. Modifier l'attendu du test reviendrait à protéger le bug : le test encode la spécification.

## H1
M1 survivait : le test utilisait la constante `TITRE_MAX` importée du code, donc le mutant la changeait aussi. En écrivant le littéral `80` issu du README, le mutant 79 est détecté. Après ajout des littéraux et de la table complète des transitions : 8/8.

## H2
Oui : l'IA proposait d'accepter 100 caractères, de permettre `ouvert -> resolu` et d'utiliser `datetime.now()`. Sans la spécification, elle a deviné des règles fausses. Le test avait tort ; le README fait autorité.

## H3
IA : 2/8 ; ma suite avant : 7/8 ; après : 8/8. L'IA a manqué les limites littérales, la table des transitions, les SLA et l'injection du temps. Il lui manquait la spécification et la discipline des valeurs limites.

## I1
Commentaire reçu : « RAPPORT_TESTS.md ne cite pas le commit de correction du #1042 » — j'ai ajouté le hash du commit `fix:`. La suggestion de nommer les sous-tests « depart/arrivee » m'a fait changer d'avis : le nommage rend l'échec plus lisible.

## I2
Le merge commit conserve l'historique (test rouge puis fix vert, commits docs/ci/refactor) ; le squash l'écraserait. `git log --graph` montre la branche `feature/qualite-tests` diverger puis revenir via un commit de fusion (losange).
