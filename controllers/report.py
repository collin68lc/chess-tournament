
from views.report import ReportView
from models.player import Player
from models.tournament import Tournament

class ReportController:
    """Handle the reports."""

    def __init__(self):
        self.view = ReportView()

    def run(self):
        while True:
            choice = self.view.show_menu_report()
            if choice == "1":
                self.view.show_list("Joueurs", Player.get_all_sorted())
            elif choice == "2":
                self.view.show_list("Tournois", Tournament.get_all())
            elif choice == "3":
                self.show_tournament_details()
            elif choice == "4":
                return
            else:
                self.view.show_message("Choix invalide.")

    def show_tournament_details(self):
        """Choose a tournament and display its name and dates."""
        tournaments = Tournament.get_all()
        if not tournaments:
            self.view.show_message("Aucun tournoi.")
            return
        tournament = self.view.ask_choice(tournaments)
        self.view.show_message(f"{tournament.name} : du {tournament.start_date} au {tournament.end_date}")