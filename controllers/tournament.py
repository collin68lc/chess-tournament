from models.tournament import Tournament
from views.tournament import TournamentView
from models.player import Player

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

    def run(self):
        """Display the tournament menu until the user goes back."""
        while True:
            choice = self.view.show_menu_tournament()
            if choice == "1":
                self.create_tournament()
            elif choice == "2":
                self.register_player()
            elif choice == "3":
                return
            else:
                self.view.show_message("Choix invalide.")

    def register_player(self):
        """Choose a tournament, then choose a player, and register him."""
        tournaments = Tournament.get_all()
        if not tournaments:
            self.view.show_message("Aucun tournoi.")
            return
        tournament = self.view.ask_choice(tournaments)
        players = Player.get_all()
        if not players:
            self.view.show_message("Aucun joueur.")
            return
        player = self.view.ask_choice(players)
        if player.id in [p.id for p in tournament.players]:
            self.view.show_message("Déjà inscrit.")
            return
        tournament.add_player(player)
        tournament.save()
        self.view.show_message("Joueur inscrit.")


if __name__ == "__main__":
    controller = TournamentController()
    controller.run()
