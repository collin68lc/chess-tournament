
from views.report import ReportView
from models.player import Player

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
                return
            else:
                self.view.show_message("Choix invalide.")