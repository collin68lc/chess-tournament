class ReportView:
    """Display the reports."""

    def show_menu_report(self):
        """Display the report options and return the user's choice."""
        print("1 - Liste des joueurs par ordre alphabétique")
        print("2 - Liste des tournois")
        print("3 - Nom et dates d'un tournoi")
        print("4 - Retour")
        return input("Votre choix : ").strip()

    def show_list(self, title, items):
        """Display a title and a numbered list."""
        print(f"\n=== {title} ===")
        if not items:
            print("Aucun élément.")
        for number, item in enumerate(items, start=1):
            print(f"{number}. {item}")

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

    def show_message(self, message):
        """Display a message to the user."""
        print(message)