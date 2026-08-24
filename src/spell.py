import random
import weapon
import sys_info
import global_var

# spell class
class Spell(weapon.Weapon):
    def __init__(self, name:str="Freeze", dmg:int=12, xp_used:int=7, placeholder:bool=False, strange:bool=False):
        # run parent constructor
        super().__init__(name, dmg)

        self.placeholder = placeholder
        # set spell xp used
        self.xp_used = xp_used
        if strange:
            self.xp_used = round(self.xp_used * sys_info.the_formula() / 1.25)
        self.strange = strange

    #def __str__(self):
    #    ret = super().__str__()
    #    if self.strange:
    #        ret += " (strange...)"
    #    return ret

    # override original weapon roll function
    def roll(self, entity_done, is_player:bool = True) -> int:
        def proper_name():
            nonlocal entity_done
            nonlocal is_player
            if is_player:
                return entity_done.other.name.lower() if not entity_done.other.proper else entity_done.other.name
            return entity_done.name.lower() if not entity_done.proper else entity_done.name
        
        def proper_the():
            nonlocal entity_done
            nonlocal is_player
            if is_player:
                return "the" if not entity_done.other.proper else "The"
            return "the" if not entity_done.proper else "The"
        global_var.log_info(f"ran spell {self.name} roll() function")
        
        # update damage based on level if necessary
        self.lvl = entity_done.lvl
        new_dmg = self._updated_dmg()
        
        # if not enough spell xp
        if entity_done.spell_xp < self.xp_used:
            if is_player:
                global_var.log_info(f"can't use spell {self.name}")
                print(f"You don't have enough spell XP to use this spell. (currently {entity_done.spell_xp}, requires {self.xp_used})")
            return -1

        entity_done.spell_xp -= self.xp_used
        
        if is_player:
            print(f"\nYou {self.name.lower()} {proper_the()} {proper_name()}.")
        else:
            print(f"\nThe {proper_name()} {self.name.lower()}s you.")
        
        res = random.uniform(new_dmg * 0.8, new_dmg * 1.1)
        damage_done = round(res / entity_done.other.armour.value)
        
        if is_player:
            print(f"You did {damage_done} damage!")
        else:
            print(f"It did {damage_done} damage.")
        return damage_done
