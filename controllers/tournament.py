from models.tournament import Tournament
from views.tournament import TournamentView


class TournamentController:
    """Functionality of tournament menu."""

    def __init__(self):
        self.view = TournamentView()

    def create_tournament(self):
        """Ask the data, create the tournament and save it."""
        data = self.view.ask_new_tournament()
        tournament = Tournament(
            data["name"], data["location"],
            data["start_date"], data["end_date"],
            description=data["description"],
        )
        tournament.save()
        self.view.show_message("Tournoi créé.")

    def choice_the_winner(self, match, choice):
        """Return the winning player for a choice ("1", "2", or "0" for a draw)."""
        if choice == "1":
            return match.match_result[0][0]
        if choice == "2":
            return match.match_result[1][0]
        if choice == "0":
            return None
        raise ValueError("Choix invalide.")


if __name__ == "__main__":
    controller = TournamentController()
    controller.create_tournament()
