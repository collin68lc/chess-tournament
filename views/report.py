class ReportView:
    """Display the reports."""

    def show_menu_report(self):
        """Display the report options and return the user's choice."""
        print("1 - Liste des joueurs par ordre alphabétique")
        print("2 - Retour")
        return input("Votre choix : ").strip()

    def show_list(self, title, items):
        """Display a title and a numbered list."""
        print(f"\n=== {title} ===")
        if not items:
            print("Aucun élément.")
        for number, item in enumerate(items, start=1):
            print(f"{number}. {item}")