# MAKE ME A SANDWICH
### A Text-Based Python Adventure Game

**Author:** Mr.C

```text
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
```

---

## About

Welcome to my kitchen.

I'm hungry. I want a sandwich. But helping me make one isn't as simple as it sounds.

**MAKE ME A SANDWICH** is a command-line adventure game written in Python. Players must navigate a kitchen, search for ingredients, manage their inventory, and assemble a sandwich by following a recipe.

Explore the kitchen, interact with objects, collect ingredients, and prepare your meal.

## Features

- Command-based gameplay.
- Inventory management with a two-item carrying limit.
- Ingredient searching and selection.
- Kitchen exploration and navigation.
- Recipe progression and tracking.
- Ingredient preparation and assembly.
- Three possible endings.

## Requirements

- Python 3.8 or newer.
- Terminal or command prompt.

No external dependencies are required.

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/MAKE-ME-A-SANDWICH.git
```

Navigate to the project directory:

```bash
cd MAKE-ME-A-SANDWICH
```

Run the game:

```bash
python sandwich.py
```

## Commands

| Command | Description |
|:---|:---|
| `HELP` | Displays available commands. |
| `LOOK AROUND` | Examines your surroundings. |
| `OBSERVE` | Displays your current location and inventory. |
| `GOTO [LOCATION]` | Moves to another location. |
| `IN [LOCATION]` | Checks your current location. |
| `SEARCHFOR [ITEM]` | Searches the refrigerator for ingredients. |
| `SEARCH [ITEM]` | Attempts to search for an ingredient. |
| `GET [ITEM] SELECT [OPTION]` | Collects a selected ingredient. |
| `PREPARE [ITEM]` | Places held ingredients on the counter. |
| `CHECKRECIPE` | Displays recipe progress. |
| `EAT SANDWICH` | Eats the completed sandwich. |
| `QUIT` | Exits the game. |

## Available Ingredients

The refrigerator contains five ingredient categories.

| Category | Available Options |
|:---|:---|
| Bread | Italian, Wheat, White |
| Vegetable | Lettuce, Tomatoes, Spinach |
| Meat | Chicken, Pork, Mystery |
| Spread | Butter, Mayonnaise, Mustard |
| Decoration | Olives, Pickles, Chips |

## Gameplay

The objective is simple: make a sandwich.

To complete the game, players must:

1. Explore the kitchen.
2. Locate the refrigerator.
3. Search for ingredients.
4. Select ingredients to collect.
5. Manage inventory space.
6. Transport ingredients to the counter.
7. Prepare the ingredients.
8. Complete the recipe.
9. Eat the sandwich.

> **Note:** Players can only carry two items at a time.

## Example Gameplay

```text
>: LOOK AROUND

You see a counter and a refrigerator.

>: GOTO refrigerator

You are next to the refrigerator.

>: SEARCHFOR bread

You opened the refrigerator and find the Breads.

[ ] Italian
[ ] Wheat
[ ] White

>: GET bread SELECT Italian

You have the Italian bread. 1/2 hands occupied.

>: GOTO counter

You are at the counter.

>: PREPARE bread

You place the Italian.
```

## Customization

The project is designed to be easy to modify and expand.

Important variables and functions:

| Name | Description |
|:---|:---|
| `MAX_HANDS` | Sets the maximum inventory capacity. |
| `INGREDIENTS` | Defines available ingredients. |
| `RECIPE` | Defines required sandwich components. |
| `search_for()` | Handles ingredient searching. |
| `get_item()` | Handles ingredient collection. |
| `prepare()` | Handles sandwich preparation. |
| `eat()` | Handles the game's endings. |

Players are encouraged to experiment with new ingredients, locations, commands, and endings.

## Endings

The game currently features three possible outcomes.

### Ending 1: The Masterpiece

> This is the best sandwich. But we can always make a better one.

### Ending 2: The Hygiene Check

> It is as good/disgusting as your general Hygene. Do with that information what you must.

### Ending 3: Acceptable

> You think this is acceptable. But I know you can do better.

## Project Structure

```text
MAKE-ME-A-SANDWICH/
│
├── sandwich.py
└── README.md
```

## License

This project is open-source. Feel free to modify, experiment with, and build upon the code.

---

## Final Words

Welcome to my kitchen.

I'm hungry.

I want a sandwich.

**Help me make one.**
