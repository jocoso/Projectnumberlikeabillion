# Handles story construction
class Story:
    def __init__(self):
        self.blk_li = []

    def add(self, *blocks):
        self.blk_li.extend(blocks)

    def build(self):
        return " ".join(
            block.line() for block in self.blk_li
        )

    def display(self):
        print(self.build())

