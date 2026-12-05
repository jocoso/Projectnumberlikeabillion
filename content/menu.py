class Menu:
    def __init__(self, main_ply):
        self.main_ply = main_ply
        self.lastcommand_str = ""

    def display(self):
        print("Displaying Menu")

    def handle_input(self, command):
        print(f"Menu received: {command}")
        self.lastcommand_str = command