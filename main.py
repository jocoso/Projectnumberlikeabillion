# ============================================================
#  ===================  //
#  MAKE ME A SANDWICH   //
#  By Mr.C              //
# ============================================================
#
#                                                            _
#                                                           //
#                                                          //
#                                          _______________//__
#                                        .(______________//___).
#                                        |              /      |
#                                        |. . . . . . . / . . .|
#                                        \ . . . . . ./. . . . /
#                                         |           / ___   |
#                     _.---._             |::......./../...\.:|
#                 _.-~       ~-._         |::::/::\::/:\::::::|
#             _.-~               ~-._     |::::\::/::::::X:/::|
#         _.-~                       ~---.;:::::::/::\::/:::::|
#     _.-~                                 ~\::::::n::::::::::|
#  .-~                                    _.;::/::::a::::::::/
#  :-._                               _.-~ ./::::::::d:::::::|
#  `-._~-._                   _..__.-~ _.-~|::/::::::::::::::|
#   /  ~-._~-._              / .__..--~----.YWWWWWWWWWWWWWWWP'
#  \_____(_;-._\.        _.-~_/       ~).. . \
#     /(_____  \`--...--~_.-~______..-+_______)
#   .(_________/`--...--~/    _/           /\
#  /-._     \_     (___./_..-~__.....__..-~./
#  `-._~-._   ~\--------~  .-~_..__.-~ _.-~
#      ~-._~-._ ~---------'  / .__..--~
#          ~-._\.        _.-~_/
#              \`--...--~_.-~
#               `--...--~
# A text-based sandwich-making adventure.
#
# Commands:
# CHECKRECIPE, SEARCHFOR, GET, GOTO, IN,
# OBSERVE, LOOK AROUND, PREPARE, SELECT, EAT
#
# ============================================================

import random

# ------------------------------------------------------------
# GAME SETTINGS - EDIT THESE VALUES TO MODIFY THE GAME
# ------------------------------------------------------------

MAX_HANDS = 2

# Available ingredients and their selections
INGREDIENTS = {
    "bread": ["Italian", "Wheat", "White"],
    "vegetable": ["lettuce", "tomatoes", "spinach"],
    "meat": ["Chicken", "Pork", "Mystery"],
    "spread": ["Butter", "Mayonnaise", "Mustard"],
    "decoration": ["Olives", "Pickles", "Chips"]
}

# Recipe requirements
RECIPE = {
    "bread": False,
    "vegetable": False,
    "meat": False,
    "spread": False,
    "extra_bread": False,
    "decoration": False
}

# ------------------------------------------------------------
# GAME VARIABLES
# ------------------------------------------------------------

location = "kitchen"
inventory = []
selected_items = {}
prepared = []
found_ingredients = []

# ------------------------------------------------------------
# INTRODUCTION
# ------------------------------------------------------------

def introduction():

    print("""
 //  ===================  //
 //  MAKE ME A SANDWICH   //
 //  By Mr.C              //

 
                                                           _
                                                          //
                                                         //
                                         _______________//__
                                       .(______________//___).
                                       |              /      |
                                       |. . . . . . . / . . .|
                                       \ . . . . . ./. . . . /
                                        |           / ___   |
                    _.---._             |::......./../...\.:|
                _.-~       ~-._         |::::/::\::/:\::::::|
            _.-~               ~-._     |::::\::/::::::X:/::|
        _.-~                       ~---.;:::::::/::\::/:::::|
    _.-~                                 ~\::::::n::::::::::|
 .-~                                    _.;::/::::a::::::::/
 :-._                               _.-~ ./::::::::d:::::::|
 `-._~-._                   _..__.-~ _.-~|::/::::::::::::::|
  /  ~-._~-._              / .__..--~----.YWWWWWWWWWWWWWWWP'
 \_____(_;-._\.        _.-~_/       ~).. . \
    /(_____  \`--...--~_.-~______..-+_______)
  .(_________/`--...--~/    _/           /\
 /-._     \_     (___./_..-~__.....__..-~./
 `-._~-._   ~\--------~  .-~_..__.-~ _.-~
     ~-._~-._ ~---------'  / .__..--~
         ~-._\.        _.-~_/
             \`--...--~_.-~
              `--...--~

Welcome to my kitchen.
I am hungry, I want a sandwich.
Tell me how to make a sandwich.

Commands: CHECKRECIPE, SEARCHFOR, GET, GOTO,
IN, OBSERVE, LOOK AROUND, PREPARE, SELECT, EAT

Type HELP to see available commands.
Type QUIT to exit.
""")

# ------------------------------------------------------------
# HELP COMMAND
# ------------------------------------------------------------

def help_command():

    print("""
AVAILABLE COMMANDS:

CHECKRECIPE
    Displays your sandwich recipe.

LOOK AROUND
    Shows your surroundings.

GOTO [LOCATION]
    Move to the refrigerator or counter.

SEARCHFOR [INGREDIENT]
    Search the refrigerator for ingredients.

GET [INGREDIENT] SELECT [OPTION]
    Pick up an ingredient.

PREPARE [INGREDIENT]
    Place ingredients on the counter.

OBSERVE
    Examine your current surroundings.

IN [LOCATION]
    Check whether you are inside a location.

EAT SANDWICH
    Eat your finished sandwich.

HELP
    Displays this command list.

QUIT
    Exit the game.
""")

# ------------------------------------------------------------
# LOOK AROUND
# ------------------------------------------------------------

def look_around():

    if location == "kitchen":
        print("You see a counter and a refrigerator.")

    elif location == "refrigerator":
        print("You are next to the refrigerator.")

    elif location == "counter":
        print("You are at the counter.")

# ------------------------------------------------------------
# GOTO COMMAND
# ------------------------------------------------------------

def goto(destination):

    global location

    destination = destination.lower().strip(" .")

    if destination in ["refrigerator", "fridge"]:

        location = "refrigerator"
        print("You are next to the refrigerator.")

    elif destination == "counter":

        location = "counter"
        print("You are at the counter.")

    else:
        print("You can't go there.")

# ------------------------------------------------------------
# CHECK RECIPE
# ------------------------------------------------------------

def check_recipe():

    print("\nSANDWICH RECIPE:")

    # Main ingredients
    print("[{}] Bread".format(
        "/" if RECIPE["bread"] else " "
    ))

    print("[{}] Vegetable".format(
        "/" if RECIPE["vegetable"] else " "
    ))

    print("[{}] Meat".format(
        "/" if RECIPE["meat"] else " "
    ))

    print("[{}] Decoration".format(
        "/" if RECIPE["decoration"] else " "
    ))

    print("[{}] Spread".format(
        "/" if RECIPE["spread"] else " "
    ))

    # Extra bread requirement
    if RECIPE["meat"]:
        print("[{}] Bread".format(
            "/" if RECIPE["extra_bread"] else " "
        ))

# ------------------------------------------------------------
# SEARCHFOR COMMAND
# ------------------------------------------------------------

def search_for(ingredient):

    ingredient = ingredient.lower().strip()

    if location != "refrigerator":
        print("You need to be next to the refrigerator.")
        return

    if ingredient not in INGREDIENTS:

        print("You couldn't find that ingredient.")
        return

    print(
        f"You opened the refrigerator and find the "
        f"{ingredient.capitalize()}s."
    )

    print()

    # Display available selections
    for item in INGREDIENTS[ingredient]:

        print(f"[ ] {item}")

    # Remember which ingredient category was searched
    if ingredient not in found_ingredients:
        found_ingredients.append(ingredient)

# ------------------------------------------------------------
# GET COMMAND
# ------------------------------------------------------------

def get_item(category, selection):

    category = category.lower().strip()
    selection = selection.strip()

    if category not in INGREDIENTS:
        print("What ingredient?")
        return

    # Check whether the ingredient was searched for
    if category not in found_ingredients:
        print("You need to SEARCHFOR that ingredient first.")
        return

    # Check hand capacity
    if len(inventory) >= MAX_HANDS:
        print("You can't hold anything else.")
        return

    # Match selected items regardless of capitalization
    available = INGREDIENTS[category]

    selected = None

    for item in available:

        if item.lower() == selection.lower():
            selected = item
            break

    if selected is None:
        print("You can't find that selection.")
        return

    # Prevent duplicate inventory items
    if selected in inventory:
        print("You already have that.")
        return

    inventory.append(selected)

    selected_items[selected] = category

    # Display output
    if category == "decoration":

        print(
            f"You have Decoration {selected}. "
            f"{len(inventory)}/{MAX_HANDS} hands occupied."
        )

    elif category == "bread":

        print(
            f"You have the {selected} bread. "
            f"{len(inventory)}/{MAX_HANDS} hands occupied."
        )

    else:

        print(
            f"You have the {selected}. "
            f"{len(inventory)}/{MAX_HANDS} hands occupied."
        )

# ------------------------------------------------------------
# PREPARE COMMAND
# ------------------------------------------------------------

def prepare(items):

    if location == "refrigerator":
        print("You can't prepare things in a refrigerator.")
        return

    if location != "counter":
        print("You need to be at the counter.")
        return

    if not inventory:
        print("You have nothing to prepare.")
        return

    # Process each item currently held
    placed = []

    for item in inventory:

        category = selected_items[item]

        # Add item to prepared ingredients
        if category == "bread":

            if not RECIPE["bread"]:
                RECIPE["bread"] = True
            else:
                RECIPE["extra_bread"] = True

        elif category == "vegetable":
            RECIPE["vegetable"] = True

        elif category == "meat":
            RECIPE["meat"] = True

        elif category == "spread":
            RECIPE["spread"] = True

        elif category == "decoration":
            RECIPE["decoration"] = True

        placed.append(item)

        prepared.append(item)

    # Display placed ingredients
    if placed:

        formatted = []

        for item in placed:
            formatted.append(item.capitalize())

        if len(formatted) == 1:
            output = formatted[0]

        elif len(formatted) == 2:
            output = formatted[0] + ", and " + formatted[1]

        else:
            output = ", ".join(formatted[:-1])
            output += ", and " + formatted[-1]

        print(f"You place the {output}.")

    # Empty hands after preparation
    inventory.clear()
    selected_items.clear()

    check_recipe()

# ------------------------------------------------------------
# OBSERVE COMMAND
# ------------------------------------------------------------

def observe():

    print("\nYou observe your surroundings.")

    print("Current location:", location.capitalize())

    print("Items held:", inventory)

    print("Items prepared:", prepared)

# ------------------------------------------------------------
# IN COMMAND
# ------------------------------------------------------------

def in_command(destination):

    destination = destination.lower().strip()

    if destination == location:
        print(f"You are in the {destination}.")

    else:
        print(f"You are not in the {destination}.")

# ------------------------------------------------------------
# EAT COMMAND
# ------------------------------------------------------------

def eat():

    required = [
        RECIPE["bread"],
        RECIPE["vegetable"],
        RECIPE["meat"],
        RECIPE["spread"],
        RECIPE["extra_bread"],
        RECIPE["decoration"]
    ]

    if not all(required):

        print("You haven't finished making your sandwich.")
        print("CHECKRECIPE to see what is missing.")
        return

    print("\nYou take a bite of your sandwich...\n")

    # Random sandwich ending
    ending = random.randint(1, 3)

    if ending == 1:

        print(
            "This is the best sandwich. "
            "But we can always make a better one."
        )

    elif ending == 2:

        print(
            "It is as good/disgusting as your general Hygene. "
            "Do with that information what you must."
        )

    else:

        print(
            "You think this is acceptable. "
            "But I know you can do better."
        )

    print("\nTHANK YOU FOR PLAYING!")

    exit()

# ------------------------------------------------------------
# COMMAND PROCESSOR
# ------------------------------------------------------------

def process_command(command):

    command = command.strip()

    if not command:
        return

    upper = command.upper()

    # QUIT
    if upper == "QUIT":
        print("Leaving the kitchen. Goodbye!")
        exit()

    # HELP
    elif upper == "HELP":
        help_command()

    # CHECKRECIPE
    elif upper == "CHECKRECIPE":
        check_recipe()

    # LOOK AROUND
    elif upper == "LOOK AROUND":
        look_around()

    # OBSERVE
    elif upper == "OBSERVE":
        observe()

    # GOTO
    elif upper.startswith("GOTO "):

        destination = command[5:]
        goto(destination)

    # SEARCHFOR
    elif upper.startswith("SEARCHFOR "):

        ingredient = command[10:]
        search_for(ingredient)

    # SEARCH (alternative command)
    elif upper.startswith("SEARCH "):

        ingredient = command[7:].lower()

        if ingredient in INGREDIENTS:
            print(f"what {ingredient}?")

        else:
            print("What are you searching for?")

    # GET
    elif upper.startswith("GET "):

        parts = command.split("SELECT", 1)

        if len(parts) < 2:

            print("What do you want to get?")
            return

        category = parts[0][4:].strip()
        selection = parts[1].strip()

        get_item(category, selection)

    # PREPARE
    elif upper.startswith("PREPARE "):

        prepare(command[8:].split(","))

    # IN
    elif upper.startswith("IN "):

        destination = command[3:]
        in_command(destination)

    # EAT
    elif upper.startswith("EAT"):

        eat()

    # Unknown command
    else:

        print("I don't understand that command.")

# ------------------------------------------------------------
# MAIN GAME LOOP
# ------------------------------------------------------------

def main():

    introduction()

    while True:

        try:

            command = input("\n>: ")

            process_command(command)

        except KeyboardInterrupt:

            print("\nGame interrupted. Goodbye!")
            break

        except Exception as error:

            print("Something went wrong:", error)


# ------------------------------------------------------------
# START GAME
# ------------------------------------------------------------

if __name__ == "__main__":

    main()

