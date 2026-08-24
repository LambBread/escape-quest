import weapon
import spell
import global_var
import os
import sys_info

#BOLD_FORMAT = "\033[1m\033[38;2;255;255;255m"

# item type weird enum thing
class ItemType:
    Empty, Food, Armour, Weapon, Spell = range(5)

# convert item type to string
def itemtype_to_str(type_:int) -> str:
    to_str_dict = {
        ItemType.Empty: "Empty",
        ItemType.Food: "Food",
        ItemType.Armour: "Armour",
        ItemType.Weapon: "Weapon",
        ItemType.Spell: "Spell"
    }
    if type_ in to_str_dict:
        return to_str_dict[type_]
    raise Exception("cannot convert unknown item type to string")

# get ending of type
def get_title(type_:int) -> str:
    title_dict = {
        ItemType.Food: " HP",
        ItemType.Armour: " DEF"
    }
    if type_ in title_dict:
        return title_dict[type_]
    return ""

# item class
class Item:
    def __init__(self, name:str="Empty", type_:ItemType=ItemType.Empty, value=0):
        self.name = name
        self.type_ = type_
        self.value = value
        self.base_value = value

    def __str__(self):
        return f"({itemtype_to_str(self.type_)} {self.name}: {str(self.value)}{get_title(self.type_)})"


    
    # use/equip an item and return if used
    def use(self, other) -> bool:
        # key item / useless
        def use_empty_item():
            nonlocal self
            # lol
            print(f"You couldn't possibly think of a use for the {self.name.lower()}.")
            return False
        # eat food
        def use_food_item():
            nonlocal self
            nonlocal other
            print(f"You ate the {self.name.lower()}. ", end="")
            other.hp += self.value

            # if maxed out hp
            if other.hp >= other.max_hp:
                print("Your HP was maxed out!")
                other.hp = other.max_hp
            else:
                print(f"You recovered {self.value} HP!")
            return True
        # equip weapon
        def use_weapon_item():
            nonlocal self
            nonlocal other
            print(f"You equipped the {self.name.lower()}.")
            other.inventory.append(other.weapon_)
            other.weapon_ = self
            return True
        # equip armour
        def use_armour_item():
            nonlocal self
            nonlocal other
            print(f"You equipped the {self.name.lower()}.")
            other.inventory.append(other.armour)
            other.armour = self
            return True
        # equip spell
        def use_spell_item():
            nonlocal self
            nonlocal other
            if self.value.strange:
                should_equip = input(f"You feel uneasy, like this will have {global_var.BOLD_FORMAT}"
                                     f"permanent consequences.{global_var.RESET_FORMAT}"
                                     " Proceed? (y, n)\n>>> ")
                
                # did not respond
                if not should_equip:
                    print("You decided not to equip it.")
                    return False
                # responded not "y"
                if not should_equip.strip().lower()[0] == "y":
                    print("You decided not to equip it.")
                    return False

            # responded "y" or not strange
            print(f"You equipped spell {self.name}.", end="")
            other.inventory.append(other.spell_)
            other.spell_ = self
            if self.value.strange:
                sys_info.incr_sys_info(1)
                print(f" {global_var.BOLD_FORMAT}This has consequences.{global_var.RESET_FORMAT}")
                
                other.base_max_hp = round(other.og_max_hp / sys_info.the_formula())
                other.modify_hp()
                # cap to max hp
                if other.hp > other.max_hp:
                    other.hp = other.max_hp
            else:
                # newline
                print("")
            return True
        global_var.log_info(f"{other.name} used item {self.name}")
        use_dict = {
                ItemType.Empty: use_empty_item,
                ItemType.Food: use_food_item,
                ItemType.Weapon: use_weapon_item,
                ItemType.Armour: use_armour_item,
                ItemType.Spell: use_spell_item
        }
        if self.type_ in use_dict:
            return use_dict[self.type_]()
        # did not use
        return False

# collection of various items
class Items:
    Empty = Item("Foobar", ItemType.Empty, 0)
    Steak = Item("Steak", ItemType.Food, 40)
    Sword = Item("Sword", ItemType.Weapon, weapon.Weapon())
    Chainmail = Item("Chainmail", ItemType.Armour, 1.2)
    Freeze = Item("Freeze", ItemType.Spell, spell.Spell("Freeze", 12))
    CoolerSword = Item("Cooler Sword", ItemType.Weapon, weapon.Weapon("Cooler Sword", 13))
    HeavyPlates = Item("Heavy Plates", ItemType.Armour, 1.4)
    Evaporate = Item("Evaporate", ItemType.Spell, spell.Spell("Evaporate", 22, strange=True))

    # monster only
    PlaceholderSpell = Item("Placeholder", ItemType.Spell, spell.Spell("Placeholder", 0, placeholder=True))
    Axe = Item("Axe", ItemType.Weapon, weapon.Weapon("Axe", 10))
    Chains = Item("Chains", ItemType.Armour, 0.85)
    Burn = Item("Burn", ItemType.Spell, spell.Spell("Burn", 10))
    Haunt = Item("Haunt", ItemType.Spell, spell.Spell("Haunt", 12))
    Tear = Item("Tear", ItemType.Spell, spell.Spell("Tear", 14))
