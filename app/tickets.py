"""TicketDesk : regles metier des tickets (donnees fictives)."""

from datetime import timedelta

PRIORITES = {"basse": 1, "normale": 2, "haute": 3, "critique": 4}
DELAIS_HEURES = {1: 72, 2: 24, 3: 8, 4: 2}
TRANSITIONS = {
    "ouvert": {"en_cours", "ferme"},
    "en_cours": {"ouvert", "resolu"},
    "resolu": {"en_cours", "ferme"},
    "ferme": set(),
}
TITRE_MIN = 5
TITRE_MAX = 80


def niveau_priorite(label):
    """Retourne le niveau numerique d'une priorite."""
    cle = label.strip().lower()
    if cle not in PRIORITES:
        raise ValueError(f"Priorité inconnue : {label}")
    return PRIORITES[cle]


def valider_titre(titre):
    """Retourne le titre nettoye, ou leve une erreur s'il est invalide."""
    if not isinstance(titre, str):
        raise TypeError("Le titre doit être une chaîne de caractères")
    propre = " ".join(titre.split())
    if not TITRE_MIN <= len(propre) <= TITRE_MAX:
        raise ValueError(f"Le titre doit faire entre {TITRE_MIN} et {TITRE_MAX} caracteres")
    return propre


def creer_ticket(titre, priorite="normale"):
    """Cree un ticket au statut « ouvert »."""
    if not isinstance(priorite, str):
        raise TypeError("La priorité doit être une chaîne de caractères")
    niveau = niveau_priorite(priorite)
    return {
        "titre": valider_titre(titre),
        "priorite": priorite.strip().lower(),
        "niveau": niveau,
        "statut": "ouvert",
        "delai_heures": DELAIS_HEURES[niveau],
    }


def changer_statut(ticket, nouveau):
    """Retourne une copie du ticket avec son nouveau statut, si la transition est permise."""
    actuel = ticket["statut"]
    if nouveau not in TRANSITIONS[actuel]:
        raise ValueError(f"Transition interdite : {actuel} -> {nouveau}")
    return {**ticket, "statut": nouveau}


def est_en_retard(ouvert_le, maintenant, niveau):
    """Indique si le delai de resolution est depasse (strictement)."""
    return maintenant - ouvert_le > timedelta(hours=DELAIS_HEURES[niveau])
