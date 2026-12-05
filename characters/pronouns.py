from enum import Enum


class Pronouns(Enum):
    FEMALE=("she", "her", "her")
    MALE=("he", "him", "his")
    NEUTRAL=("they", "them", "their")

    @property
    def subject(self):
        return self.value[0]

    @property
    def object(self):
        return self.value[1]

    @property
    def possessive(self):
        return self.value[2]
    
