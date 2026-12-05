import random
from core.chapter import Chapter

# Handles option selection
class OptionSelection:
    def __init__(self, option_li, question_str, preface_str="", choices_i=3):
        if not isinstance(choices_i, int) or choices_i < 1:
            raise ValueError("choices_i must be a positive integer.")

        self.option_li = tuple(option_li)
        self.question_str = question_str
        self.preface_str = preface_str
        self.choices_i = choices_i

        self.selected_li = []

    def query(self, command):
        try:
            command = int(command)
        except ValueError:
            print("Please enter a valid number.")
            return None

        if 1 <= command <= len(self.selected_li):
            return self.selected_li[command - 1]
        

        print("Invalid selection.")
        return None

    def line(self, option):
        if self.preface_str:
            return f"{self.preface_str} {option.line()}"

        return option.line()


    def display(self):
        self.selected_li = random.sample(
            self.option_li,
            min(self.choices_i, len(self.option_li))
        )

        print(self.question_str)

        for i, option in enumerate(self.selected_li, start=1):
            print(f"{i} {option.line()}") 

    def build(self):
        return self.story.build()
