from .pronouns import Pronouns

class Player:
    def __init__(self, name_str, pronouns, *details_li_blk):
        self.name_str = name_str
        self.pronouns = pronouns
        self.details_li_blk = details_li_blk

    def detail(self, *li_blk):
        self.details_li_blk.extend(li_blk)

    def details(self):
        return " ".join(
            details_blk.line() for details_blk in self.details_li_blk
        )