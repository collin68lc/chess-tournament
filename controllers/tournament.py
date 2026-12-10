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
        """Return the winning player for a choice ("1", "2", or "3" for a draw)."""
        if choice == "1":
            return match.match_result[0][0]
        if choice == "2":
            return match.match_result[1][0]
        if choice == "3":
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
                self.start_round()
            elif choice == "4":
                self.finish_round()
            elif choice == "5":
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

    def start_round(self):
        """Choose a tournament and start a round if the conditions are met."""
        tournaments = Tournament.get_all()
        if not tournaments:
            self.view.show_message("Aucun tournoi.")
            return
        tournament = self.view.ask_choice(tournaments)
        if len(tournament.players) < 2 or len(tournament.players) % 2 != 0:
            self.view.show_message("Il faut un nombre pair de joueurs.")
            return
        if tournament.find_open_round() is not None:
            self.view.show_message("Terminez d'abord le tour en cours.")
            return
        if len(tournament.rounds) >= tournament.number_of_rounds:
            self.view.show_message("Tous les tours ont été joués.")
            return
        round_ = tournament.create_next_round()
        tournament.save()
        for match in round_.matches:
            self.view.show_message(str(match))
        self.view.show_message("Tour lancée.")

    def finish_round(self):
        """Enter the results of the open round and close it."""
        tournaments = Tournament.get_all()
        if not tournaments:
            self.view.show_message("Aucun tournoi.")
            return
        tournament = self.view.ask_choice(tournaments)
        round_ = tournament.find_open_round()
        if round_ is None:
            self.view.show_message("Aucun tour en cours.")
            return
        for match in round_.matches:
            choice = self.view.ask_result(match)
            winner = self.choice_the_winner(match, choice)
            match.set_winner(winner)
        round_.finish()
        tournament.save()
        self.view.show_message("Tour terminé.")

if __name__ == "__main__":
    controller = TournamentController()
    controller.run()
