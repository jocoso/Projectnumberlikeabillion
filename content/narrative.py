class Narrative:
    def __init__(self, main_ply, chapter):
        self.main_ply = main_ply
        self.chapter = chapter

    def display(self):
        self.chapter.display()

    def handle_input(self, command):
        self.chapter.handle_input(command)