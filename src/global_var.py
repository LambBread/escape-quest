# many many constants and some utils
#import copy


# make text coloured
def colored(r:float, g:float, b:float) -> str:
    return f"\033[38;2;{round(r)};{round(g)};{round(b)}m"

# subtract colors
def color_subtract(col1, col2):
    r = col1[0] - col2[0]
    g = col1[1] - col2[1]
    b = col1[2] - col2[2]
    return (r, g, b)
# divide colors by int
def color_divide(col, x:int):
    r = col[0] / x
    g = col[1] / x
    b = col[2] / x
    return (r, g, b)
# add colors
def color_add(col1, col2):
    r = col1[0] + col2[0]
    g = col1[1] + col2[1]
    b = col1[2] + col2[2]
    return [r, g, b]

# make a gradient of text color between two colours
def gradient(col1, col2, n:int, total_n:int) -> str:
    subtracted = color_subtract(col2, col1)
    frag = color_divide(subtracted, total_n)
    ret = list(col1)
    for _ in range(n):
        ret = color_add(ret, frag)
    return colored(ret[0], ret[1], ret[2])

# specific gradient for ascii art
# red -> yellow, 7 shades
def __color_art(n:int) -> str:
    return gradient((255,0,0), (255,255,0), n, 7)
    

DEBUG_MODE = False

# hp added to food's healing per level 
FOOD_HP_INCREASE = 15

# hp per level
HP_PER_LEVEL = 25

# number of squares in hp bar
NUM_SQUARES = 30

# red-orange
HURT_SQUARE = "\033[48;2;255;32;0m"

# green-blue
HP_SQUARE = "\033[48;2;0;196;64m"

# clear formatting
RESET_FORMAT = "\033[0m"

# bold + italic, bright white
BOLD_FORMAT = "\033[1;3m\033[38;2;255;255;255m"

# chance for a monster to have a healing item
CHANCE_HEALING_ITEM = 85

# chance for monster to have a secret item
CHANCE_SECRET_FOOBAR = 2

# clear screen
CLEAR_SCREEN_FORMAT = "\033[H\033[2J"

# message on wrong input
INVALID_INP = "Not a valid input. Try again..."

# exception on wrong input
INV_INP_EXCEPT = Exception(INVALID_INP)

# prompt for input when in battle
BATTLE_PROMPT = ("\nEnter an input..."
                "\n1 - Attack with weapon"
                "\n2 - Attack with magic"
                "\n3 - Get stats"
                "\n4 - Run away"
                "\n5 - Use an item"
                "\n6 - Clear the screen"
                "\n7 - Force-quit"
                "\n>>> ")

# prompt for input outside battle
NORMAL_PROMPT = ("\nChoose an input..."
                 "\n1 - Turn left"
                 "\n2 - Turn right"
                 "\n3 - Go forward"
                 "\n4 - Check map"
                 "\n5 - Use item"
                 "\n6 - Clear screen"
                 "\n7 - Get stats"
                 "\n8 - Force quit"
                 "\n>>> ")

# chance for player to successfully run in battle
PLAYER_RUN_DIF = 70

# chance for an attack to miss
MISS_CHANCE_NORMAL = 7

# chance for an attack to be critical hit
CRITICAL_CHANCE_NORMAL = 7

# chance for an attack to be weak
WEAK_CHANCE_NORMAL = 15

# chance for an attack to miss when monster incorporeal
MISS_CHANCE_INCORP = 15

# chance for an attack to be weak when monster incorporeal
WEAK_CHANCE_INCORP = 60

# chance for an attack to be critical hit when monster incorporeal
CRITICAL_CHANCE_INCORP = 0

# weapon/spell damage increase per level
DAMAGE_INCREASE = 2

# message when hp filled out
HP_FILLED_MESSAGE = "You had a sudden feeling of power - your HP was maxed out!"

# multiplier of hp when kill monster
MONSTER_KILL_HP_MULTIPLIER = 1.3

# range of damage multiplier for normal attacks
NORMAL_ATTACK_MIN_MULT = 0.7
NORMAL_ATTACK_MAX_MULT = 1.15

# critical hit damage multiplier
CRITICAL_ATTACK_MULT = 1.7

# weak attack damage multiplier
WEAK_ATTACK_MULT = 0.5

# ascii art, complete with a gradient
ASCII_ART = f"""
{__color_art(0)} _______  _______  _______  _______  _______  _______    _______           _______  _______ _________
{__color_art(1)}(  ____ \\(  ____ \\(  ____ \\(  ___  )(  ____ )(  ____ \\  (  ___  )|\\     /|(  ____ \\(  ____ \\\\__   __/
{__color_art(2)}| (    \\/| (    \\/| (    \\/| (   ) || (    )|| (    \\/  | (   ) || )   ( || (    \\/| (    \\/   ) (   
{__color_art(3)}| (__    | (_____ | |      | (___) || (____)|| (__      | |   | || |   | || (__    | (_____    | |   
{__color_art(4)}|  __)   (_____  )| |      |  ___  ||  _____)|  __)     | |   | || |   | ||  __)   (_____  )   | |   
{__color_art(5)}| (            ) || |      | (   ) || (      | (        | | /\\| || |   | || (            ) |   | |   
{__color_art(6)}| (____/\\/\\____) || (____/\\| )   ( || )      | (____/\\  | (_\\ \\ || (___) || (____/\\/\\____) |   | |   
{__color_art(7)}(_______/\\_______)(_______/|/     \\||/       (_______/  (____\\/_)(_______)(_______/\\_______)   )_(   
{RESET_FORMAT}
"""

# description of the game when starting
DESCRIPTION = """
You have fallen in a mysterious, deep hole into a strange new land. Escape this strange land to win.
Explore the area you have fallen into and prepare for a great enemy trying to stop you from leaving.
"""

def log_info(text:str, fancy:bool=True):
    global DEBUG_MODE
    global RESET_FORMAT
    if DEBUG_MODE:
        if fancy:
            print("\033[33m", end="")
        print(f"Escape Quest: {text}")
        if fancy:
            print(RESET_FORMAT, end="")
