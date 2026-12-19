"""Tests des statistiques TicketDesk."""

import unittest

from app.stats import compter_par_statut


class TestCompterParStatut(unittest.TestCase):
    def test_liste_vide(self):
        self.assertEqual(compter_par_statut([]), {})

    def test_comptage(self):
        tickets = [
            {"titre": "A", "statut": "ouvert"},
            {"titre": "B", "statut": "ouvert"},
            {"titre": "C", "statut": "ferme"},
        ]
        self.assertEqual(compter_par_statut(tickets), {"ouvert": 2, "ferme": 1})

    def test_ticket_sans_statut_ignore(self):
        tickets = [{"titre": "A"}, {"titre": "B", "statut": "ouvert"}]
        self.assertEqual(compter_par_statut(tickets), {"ouvert": 1})


if __name__ == "__main__":
    unittest.main()
