"""Statistiques TicketDesk (donnees fictives)."""


def compter_par_statut(tickets):
    """Compte les tickets par statut."""
    compte = {}
    for ticket in tickets:
        if ticket.get("statut") is None:
            continue
        statut = ticket["statut"]
        compte[statut] = compte.get(statut, 0) + 1
    return compte
