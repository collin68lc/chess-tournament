from models.player import Player
from models.match import Match


class Tournamentcontroller:

    def choice_the_winner(match, choice):
        """Return the winning player for a choice ("1", "2", or "0" for a draw)."""
        if choice == "1":
            return match.match_result[0][0]
        if choice == "2":
            return match.match_result[1][0]
        if choice == "0":
            return None
        raise ValueError("Choix invalide.")


if __name__ == "__main__":
    p1 = Player("Carlsen", "Magnus", "30/11/1990", "AB12345")
    p2 = Player("Petit", "Maurice", "24/08/1994", "AB56789")
    m = Match(p1, p2)
    print(choice_the_winner(m, "1"))    # Carlsen Magnus (AB12345)
    print(choice_the_winner(m, "2"))    # Petit Maurice (AB56789)
    print(choice_the_winner(m, "0"))    # None
    try:
        choice_the_winner(m, "5")
    except ValueError as error:
        print(error)                    # Choix invalide.
