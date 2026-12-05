from .story import Story
from .block import Block

# Handles chapter construction
class Chapter:
    def __init__(
        self,
        main_ply,
        tod_select,
        place_select,
        ev0_select,
        feel_select,
        player_select
    ):

        self.main_ply = main_ply

        self.selections = [
            tod_select,
            place_select,
            ev0_select,
            feel_select,
            player_select
        ]

        self.current_selection = 0
        self.selected_blocks = []

        self.story = Story()

        self.mainname_str = main_ply.name_str
        self.main_prn = main_ply.pronouns

        self.selections[0].display()

    def handle_input(self, command):
        selection = self.selections[self.current_selection]
        result = selection.query(command)

        if result is None:
            return

        self.selected_blocks.append(result)

        self.current_selection += 1

        if self.current_selection < len(self.selections):
            self.selections[self.current_selection].display()

        else:
            self.construct_story()
            print("\nChapter completed!")

    def construct_story(self):
        tod, place, event, feeling, archetype = self.selected_blocks

        self.story.add(
            Block(f"{self.selections[0].line(tod)}"),
            Block(
                f"{self.mainname_str} "
                f"{self.selections[1].line(place)}."
            ),
            Block(
                f"however, as {self.selections[2].line(event)}, "
                f"{self.main_prn.subject} "
                f"{self.selections[3].line(feeling)}"
            ),
            Block(
                f"{self.main_prn.subject} is a {archetype.line()}."
            )
        )

    def display(self):
        self.story.display()

    def build(self):
        return self.story.build()