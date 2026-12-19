"""Candidats de tests proposés par une IA (à ne pas découvrir automatiquement).

Outil : assistant IA (prompt : « Écris des tests unittest pour valider_titre,
changer_statut et est_en_retard » avec le code de app/tickets.py, sans le README).

Ce fichier est volontairement nommé ia_candidats.py (pas test_*) : il n'est pas
découvert par unittest discover. On l'exécute à la main pour l'analyse uniquement.
Certains tests ci-dessous contredisent la spécification : ils sont conservés tels
quels comme trace, mais ne doivent PAS être intégrés à la suite officielle.
Voir IA.md pour l'analyse détaillée.
"""

import unittest
from datetime import datetime, timedelta

from app.tickets import changer_statut, creer_ticket, est_en_retard, valider_titre


class IACandidats(unittest.TestCase):
    def test_ia_valider_titre_min(self):
        self.assertEqual(valider_titre("abcde"), "abcde")

    def test_ia_valider_titre_100_caracteres_accepte(self):
        # CONTESTÉ : l'IA affirmait accepter 100 caractères ; la spec dit max 80.
        with self.assertRaises(ValueError):
            valider_titre("a" * 100)

    def test_ia_changer_statut_ouvert_vers_resolu(self):
        # CONTESTÉ : l'IA affirmait la transition légale ; la spec l'interdit.
        ticket = creer_ticket("Imprimante HS")
        with self.assertRaisesRegex(ValueError, "Transition interdite"):
            changer_statut(ticket, "resolu")

    def test_ia_est_en_retard_avec_maintenant_reel(self):
        # CONTESTÉ : utilise datetime.now() -> non reproductible.
        ticket = creer_ticket("Imprimante HS")
        self.assertFalse(est_en_retard(datetime.now(), datetime.now(), ticket["niveau"]))

    def test_ia_est_en_retard_pile_a_echeance(self):
        ouvert = datetime(2026, 12, 15, 10, 0)
        self.assertFalse(est_en_retard(ouvert, ouvert + timedelta(hours=2), 4))


if __name__ == "__main__":
    unittest.main()
