🥪 MAKE ME A SANDWICH
A Text-Based Python Adventure Game

By Mr.C

About

Welcome to my kitchen.

I'm hungry. I want a sandwich. But making one isn't as simple as it sounds.

MAKE ME A SANDWICH is a command-line adventure game written in Python where players must navigate a kitchen, search for ingredients, manage their inventory, and assemble the perfect sandwich.

Explore the kitchen, interact with objects, collect ingredients, and follow the recipe to create your masterpiece.

But remember: not every sandwich is created equal.

🎮 Features
Command-Based Gameplay – Interact with the game using text commands.
Inventory Management – Carry up to two items at a time.
Ingredient Selection – Choose from multiple breads, vegetables, meats, spreads, and decorations.
Kitchen Exploration – Navigate between the refrigerator and counter.
Recipe Tracking – Keep track of your sandwich-making progress.
Ingredient Preparation – Collect and assemble your ingredients.
Multiple Endings – Discover one of three possible sandwich outcomes.

- Requirements
Python 3.x
A terminal or command prompt

No external Python libraries are required.

- Installation
Clone the repository:
bash
git clone https://github.com/YOUR_USERNAME/MAKE-ME-A-SANDWICH.git

Navigate into the project directory:
bash
cd MAKE-ME-A-SANDWICH

Run the game:
bash
python sandwich.py

- Commands
Command	Description
HELP	Displays available commands.
LOOK AROUND	Examines your surroundings.
OBSERVE	Observes your current location and inventory.
GOTO [LOCATION]	Moves to a different location.
IN [LOCATION]	Checks your current location.
SEARCHFOR [ITEM]	Searches the refrigerator for ingredients.
SEARCH [ITEM]	Attempts to search for an ingredient.
GET [ITEM] SELECT [OPTION]	Picks up a specific ingredient.
PREPARE [ITEM]	Places held ingredients on the counter.
CHECKRECIPE	Displays your sandwich recipe progress.
EAT SANDWICH	Eats your completed sandwich.
QUIT	Exits the game.
- Available Ingredients

The refrigerator contains five ingredient categories.

Category	Available Options
Bread	Italian, Wheat, White
Vegetable	Lettuce, Tomatoes, Spinach
Meat	Chicken, Pork, Mystery
Spread	Butter, Mayonnaise, Mustard
Decoration	Olives, Pickles, Chips
- Gameplay

Your objective is to successfully prepare a sandwich.

To do so, you must:

Explore the kitchen.
Find the refrigerator.
Search for ingredients.
Select the ingredients you want.
Manage your limited inventory space.
Bring ingredients to the counter.
Prepare your sandwich.
Complete the recipe.
Eat your creation.

Remember: You can only carry two items at a time!

- Example Gameplay
text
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


- Customization

The game is designed to be relatively easy to modify.

Some important variables and functions include:

MAX_HANDS – Changes the maximum inventory capacity.
INGREDIENTS – Adds or removes available ingredients.
RECIPE – Modifies the required sandwich components.
search_for() – Controls ingredient searching.
get_item() – Controls item collection.
prepare() – Controls sandwich preparation.
eat() – Controls the game's endings.

Feel free to experiment, add new ingredients, create new locations, or introduce additional endings.

- Endings

There are currently three possible sandwich endings:

Ending 1: The Masterpiece

This is the best sandwich. But we can always make a better one.

Ending 2: The Hygiene Check

It is as good/disgusting as your general Hygene. Do with that information what you must.

Ending 3: Acceptable

You think this is acceptable. But I know you can do better.
- Project Structure
text
MAKE-ME-A-SANDWICH/
│
├── sandwich.py
└── README.md

- License

This project is open-source. Feel free to modify, experiment with, and build upon the code.

- Final Words

Welcome to my kitchen.

I'm hungry.

I want to make a sandwich.

Tell me what to do.
