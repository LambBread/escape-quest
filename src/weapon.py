import random
import global_var
# class for weapons
# handles attack code
class Weapon:
    # constructor
    def __init__(self, name:str="Sword", dmg:int=10):
        self.dmg = dmg
        self.name = name
        self.lvl = 1
    # get damage updated for level
    def _updated_dmg(self):
        #print(self.lvl)
        #DAMAGE_INCREASE = 2
        return self.dmg + (global_var.DAMAGE_INCREASE * (self.lvl - 1))
    
    def modify_lvl(self, entity_done):
        self.lvl = entity_done.lvl
    
    # get damage done
    def roll(self, entity_done, by_player:bool=True) -> int:
        # get name lower or title depending on if proper
        def proper_name():
            nonlocal entity_done
            nonlocal by_player
            if by_player:
                return entity_done.other.name.lower() if not entity_done.other.proper else entity_done.other.name
            return entity_done.name.lower() if not entity_done.proper else entity_done.name

        # get proper the
        def proper_the():
            nonlocal entity_done
            nonlocal by_player
            if by_player:
                return "the" if not entity_done.other.proper else "The"
            return "the" if not entity_done.proper else "The"
        
        global_var.log_info(f"calling weapon {self.name} roll()")

        miss_chance = global_var.MISS_CHANCE_NORMAL
        critical_chance = global_var.CRITICAL_CHANCE_NORMAL
        weak_chance = global_var.WEAK_CHANCE_NORMAL
        # higher chance of weak/miss attack on incorporeal monsters
        if entity_done.other.incorporeal:
            miss_chance = global_var.MISS_CHANCE_INCORP
            weak_chance = global_var.WEAK_CHANCE_INCORP
            critical_chance = global_var.CRITICAL_CHANCE_INCORP

        self.lvl = entity_done.lvl
        #print(f"self.lvl = {entity_done.lvl}")
        rand = random.randint(1, 100)
        
        # +2 attack for every level
        new_dmg = self._updated_dmg()

        if by_player:
            print(f"\nYou attack {proper_the()} {proper_name()} with your {self.name.lower()}.")
        else:
            print(f"\nThe {proper_name()} attacks you with its {self.name.lower()}.")
        
        # chance of miss
        if rand <= miss_chance:
            print("Miss!")
            res = 0
        
        # chance of critical hit
        elif rand > 100 - critical_chance:
            print("Critical hit!")
            res = new_dmg * global_var.CRITICAL_ATTACK_MULT
        
        else:
            res = random.uniform(new_dmg * global_var.NORMAL_ATTACK_MIN_MULT,
                                 new_dmg * global_var.NORMAL_ATTACK_MAX_MULT)
        
        # chance of weak attack
        if miss_chance < rand <= miss_chance + weak_chance:
            res *= global_var.WEAK_ATTACK_MULT
            print("Weak attack!")
        
        damage_done = round(res / entity_done.other.armour.value)
        
        if by_player:
            print(f"You did {damage_done} damage!\n")
        else:
            print(f"It did {damage_done} damage.\n")
        
        return damage_done

    # convert to string
    def __str__(self):
        return f"{self.name}: {self._updated_dmg()} ({self.dmg}) DMG"
