class TournamentView:
    """Display the tournament menus and messages and read the information input."""

    def show_menu_tournament(self):
        """Display the different choices in tournament menu."""
        print("1 - Créer un nouveau tournoi")
        print("2 - Inscrire un joueur")
        print("3 - Lancer un tour")
        print("4 - Terminer un tour")
        print("5 - Retour")
        return input("Votre choix : ").strip()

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
            answer = input("Votre choix : ").strip()
            try:
                number = int(answer)
            except ValueError:
                print("Ce choix n'existe pas : tapez un nombre.")
                continue
            if 1 <= number <= len(items):
                return items[number - 1]
            print("Ce choix n'existe pas.")

    def ask_result(self, match):
        """Display a match and return the result chosen: "1", "2" or "3"."""
        print(match)
        print("1 - Joueur 1 vainqueur")
        print("2 - Joueur 2 vainqueur")
        print("3 - Match nul")
        while True:
            answer = input("Votre réponse : ").strip()
            if answer in ("1", "2", "3"):
                return answer
            print("Ce choix n'existe pas.")


if __name__ == "__main__":
    view = TournamentView()
    print(view.ask_choice(["Anna", "Ben", "Chloé"]))
    view = TournamentView()
    print(view.ask_result("Anna : 0, Ben : 0"))
