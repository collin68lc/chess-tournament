class TournamentView:
    """Display the tournament menus and messages and read the informations input."""

    def show_message(self, message):
        """Display a message to the user."""
        print(message)

    def ask_new_tournament(self):
        """Ask the tournament's data and return them in a dictionary."""
        name_of_tournament = input("Nom du tournoi : ")
        location = input("Lieu : ")
        start_date = input("Date de début (JJ/MM/AAAA) : ")
        end_date = input("Date de fin (JJ/MM/AAAA) : ")
        description = input("Description : ")
        return {
            "name": name_of_tournament, "location": location,
            "start_date": start_date, "end_date": end_date,
            "description": description,
        }


if __name__ == "__main__":
    view = TournamentView()
    data = view.ask_new_tournament()
    print(data)
