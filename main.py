import random
from enum import Enum
import threading
import time

from core.block import Block
from core.chapter import Chapter
from characters.player import Player
from mechanics.option_selection import OptionSelection
from characters.pronouns import Pronouns
from content.narrative import Narrative
from content.menu import Menu

current_mode = "narrative"
def main():

    main_ply = Player(
        name_str = "Souel",
        pronouns = Pronouns.MALE
    )
    plyobj_str = main_ply.pronouns.object

    # Locations
    setting_blocks = [
        Block("in the middle of a clearing"),
        Block("at the top of a mountain"),
        Block("at the office"),
        Block("under a bus"),
        Block("in a parking lot"),
        Block("at church")
    ]

    # Times of day
    time_blocks = [
        Block("early morning"),
        Block("late morning"),
        Block("noon"),
        Block("afternoon"),
        Block("evening"),
        Block("night")
    ]

    # Character archetypes
    archetype_blocks = [
        Block("thinker"),
        Block("fighter"),
        Block("go-getter"),
        Block("explorer"),
        Block("dumbass"),
        Block("glutton"),
        # Block("lustful"),
        # Block("kind")
    ]

    # Events
    event_blocks = [
        Block(f"an old woman approaches {plyobj_str}"),
        Block(f"three men wearing trench coats stare at {plyobj_str}"),
        Block(f"an overweight woman complains at {plyobj_str}"),
        Block(f"a stranger behaves passive-aggressively towards {plyobj_str}"),
        Block(f"a hooded figure approaches {plyobj_str}"),
        Block(f"a familiar voice greets {plyobj_str}")
    ]

    # Feelings
    feeling_blocks = [
        Block("defeated"),
        Block("happy"),
        Block("sad"),
        Block("exciting"),
        Block("refreshing"),
        Block("dissatisfied"),
        Block("desperate")
    ]

    # Selection definitions
    time_select = OptionSelection(
        time_blocks,
        "what time of day is it?",
        "it is"
    )

    setting_select = OptionSelection(
        setting_blocks,
        "where is this character?",
        "is"
    )

    archetype_select = OptionSelection(
        archetype_blocks,
        "what kind of person are they?"
    )

    event_select = OptionSelection(
        event_blocks,
        "as they get to their feet..."
    )

    feeling_select = OptionSelection(
        feeling_blocks,
        "how do they feel?",
        "feels"
    )

    # Create chapter
    c1_ch = Chapter(
        main_ply,
        tod_select=time_select,
        place_select=setting_select,
        ev0_select=event_select,
        feel_select=feeling_select,
        player_select=archetype_select
    )

    narrat = Narrative(main_ply, c1_ch)
    menu = Menu(main_ply)
    
    t1 = threading.Thread(target=executeMenu, args=(menu,))
    t2 = threading.Thread(target=executeNarrative, args=(narrat,))

    t1.start()
    t2.start()

    try:

        console_listener(narrat, menu)

    except KeyboardInterrupt:
        print("\nInterrupt received. Shutting down...")

    finally:
        shutdown_event.set()
        narrative_active.set()
        menu_active.set()

        t1.join()
        t2.join()

        print("Bye!")

    # Display chapter

lock = threading.Lock()

def console_listener(narrative, menu):
    global current_mode

    while not shutdown_event.is_set():
        command = input("> ")

        if command.lower() == "q":
                #1 stop both threads
                shutdown_event.set()
                narrative_active.set()
                menu_active.set()
    
                break
                #2 quitting
        
        elif command.lower() == "m":
            if current_mode == "narrative":
                current_mode = "menu"

                narrative_active.clear()
                menu_active.set()
                
                print("\nYou are now in the menu")
            else:
                current_mode = "narrative"
                menu_active.clear()
                narrative_active.set()
                print("\nBack to the story...")
        
     
                
        elif current_mode == "narrative":
                # inject the input to the narrative or the menu
            narrative.handle_input(command)
        elif current_mode == "menu":
            menu.handle_input(command)

narrative_active = threading.Event()
menu_active = threading.Event()
shutdown_event = threading.Event()

narrative_active.set()
menu_active.clear()

def executeNarrative(narrative):
    while not shutdown_event.is_set():
        narrative_active.wait()
        
        if shutdown_event.is_set():
            break
        narrative_active.clear()
        narrative.display()
        

def executeMenu(menu):
    while not shutdown_event.is_set():

        menu_active.wait()

        if shutdown_event.is_set():
            break

        menu_active.clear()
        menu.display()


if __name__ == '__main__':
    main()