class TournamentView:
    """Display the tournament menus and messages and read the information input."""

    def show_menu_tournament(self):
        """Display the different choices in tournament menu."""
        print("1 - Créer un nouveau tournoi")
        print("2 - Inscrire un joueur")
        print("3 - Retour")
        return input("Votre choix : ")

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

    def ask_choice(self, items):
        """Display a numbered list and return the item chosen."""
        for number, item in enumerate(items, start=1):
            print(f"{number} - {item}")
        while True:
            answer = input("Votre choix : ")
            try:
                number = int(answer)
            except ValueError:
                print("Ce choix n'existe pas : tapez un nombre.")
                continue
            if 1 <= number <= len(items):
                return items[number - 1]
            print("Ce choix n'existe pas.")


if __name__ == "__main__":
    view = TournamentView()
    print(view.ask_choice(["Anna", "Ben", "Chloé"]))
