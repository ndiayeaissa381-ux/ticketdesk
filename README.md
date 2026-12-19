# TicketDesk

API de gestion de tickets techniques (projet pedagogique, donnees fictives).

## Lancer les tests

    python3 -m unittest discover -s tests -v

## Lancer l'API

    python3 -m app.api            # http://127.0.0.1:8000/health

## Regles metier (specification)

| Regle      | Detail                                                         |
|------------|----------------------------------------------------------------|
| Titre      | 5 a 80 caracteres, comptes apres suppression des espaces en trop |
| Priorites  | basse (1), normale (2), haute (3), critique (4) ; casse ignoree |
| Delai      | basse 72 h . normale 24 h . haute 8 h . critique 2 h            |
| Retard     | en retard **strictement apres** l'echeance                      |
| Statuts    | ouvert -> en_cours, ferme . en_cours -> ouvert, resolu .        |
|            | resolu -> en_cours, ferme . ferme : definitif                   |

## API

| Methode | Route    | Reponse                                             |
|---------|----------|-----------------------------------------------------|
| GET     | /health  | 200 {"statut": "ok", "version": "..."}              |
| GET     | /tickets | 200 et la liste des tickets                         |
| POST    | /tickets | 201 et le ticket cree . 400 si le corps est invalide |
| autre   | ...      | 404 {"erreur": "Route inconnue"}                    |
