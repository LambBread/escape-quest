# generic monster/player
#import weapon
import item
import random
import global_var
import sys_info

class Entity:
    # constructor
    def __init__(self, other, name:str="Entity", max_hp:int=75,\
    weapon_:item.Item=item.Items.Sword, armour:item.Item=item.Items.Chainmail,\
    spell_:item.Item=item.Items.Freeze, xp_given:int=8, run_dif:int=75):
        self.name = name
        global_var.log_info(f"created entity {self.name}")     
        # verb for describing a monster running away

        # e.g. for dragons it is "flew away" instead of
        # "ran away"
        self.run_verb = "ran"

        # hp vars
        # max_hp -> current maximum hp
        # base_max_hp -> max_hp before changes from level
        # og_max_hp -> base_max_hp before changes from strange spell
        # hp -> current hp
        self.max_hp = max_hp
        self.base_max_hp = max_hp
        self.og_max_hp = max_hp
        self.hp = max_hp

        # equipped things
        self.weapon_ = weapon_
        self.armour = armour
        self.spell_ = spell_
        
        # inventory
        self.inventory = []
        
        # lvl + money
        self.lvl = 1
        self.money = 0
        
        # xp vars
        self.next_xp = 30
        self.xp_given = xp_given
        self.spell_xp = 20

        # flags
        self.is_turn = False
        self.in_battle = False
        self.dead_handled = False
        self.incorporeal = False

        # misc
        self.other = other
        self.run_dif = run_dif

    # get string representation of every element and join by comma

    # not using __repr__ since best practice for __repr__ is to be
    # instruction on how to construct
    def _conv_inv_to_str(self):
        return f"[{', '.join([str(item) for item in self.inventory])}]"

    def have_foobar(self) -> bool:
        for item_ in self.inventory:
            if item_.type_ == item.ItemType.Empty:
                return True
        return False
    
    # attack another entity
    def attack(self):
        # if is battle, is turn, and is not dead
        if self.is_turn and self.in_battle and not self.is_dead():
            global_var.log_info(f"{self.name} attacking {self.other.name}")
            # attack
            self.other.hp -= self.weapon_.value.roll(self, (self.__class__.__name__ == "Player"))
    
    # cast spell
    # returns if successful
    def cast(self) -> bool:
        # if is battle, is turn, and is not dead
        if self.is_turn and self.in_battle and not self.is_dead():
            global_var.log_info(f"{self.name} casting spell {self.spell_.name} on {self.other.name}")
            # damage done
            damage_done = self.spell_.value.roll(self, (self.__class__.__name__ == "Player"))
            # if succeeded
            if damage_done >= 0:
                self.other.hp -= damage_done
                # success
                return True
            else:
                # failure
                return False

    # modify hp, weapon, spell, and food based on level
    def modify_self(self):
        global_var.log_info(f"modified {self.name}")
        self.modify_hp()
        self.weapon_.value.modify_lvl(self)
        self.spell_.value.modify_lvl(self)
        for item_ in self.inventory:
            if item_.type_ == item.ItemType.Weapon or\
                item_.type_ == item.ItemType.Spell:
                    item_.value.modify_lvl(self)
            
            if item_.type_ == item.ItemType.Food:
                #print("increased food hp")
                #item_.value += FOOD_HP_INCREASE
                #print(item_.base_value)
                #print(self.lvl - 1)
                item_.value = item_.base_value + (global_var.FOOD_HP_INCREASE * (self.lvl - 1))
                #print(item_.value)
                #self.modified_food = True
 
    # check if dead
    def is_dead(self) -> bool:
        return self.hp <= 0
    # convert to string
    def __str__(self):
        return (f"\n{self.__class__.__name__} {self.name}\n"
                f"HP {self.get_hp()}, LVL {self.lvl}\n"
                f"Armour: {str(self.armour)}, Weapon: {str(self.weapon_)}\n"
                f"Spell: {str(self.spell_)}\n"
                f"Inventory: {self._conv_inv_to_str()}\n")
    # runs every frame
    # virtual function
    def frame(self):
        pass
    
    # runs if in battle
    # virtual
    def battle_frame(self):
        pass

    # runs when found dead
    # virtual
    def on_dead(self):
        pass

    # get hp out of max hp
    def get_hp(self) -> str:
        return f"{self.hp}/{self.max_hp}"

    # run away
    def run(self, is_player):
        # hp less than 2/5 max hp
        if self.hp < self.max_hp / 2.5:
            global_var.log_info(f"{self.name} attempted to run")
            # run dif % chance of succeeding
            rand = random.randint(0, 100)
            if rand < self.run_dif:
                if not is_player:
                    # message for monster
                    print(f"The {self.name.lower()} {self.run_verb} away.")
                else:
                    # message for player
                    print("You ran away.")

                # not in battle anymore
                self.in_battle = False
                self.other.in_battle = False
            elif is_player:
                # player failed running away
                print("You failed to run away!")
        elif is_player:
            # hp >= half max hp
            print("You aren't hurt enough to run away!")

    # add to max hp for every level
    def modify_hp(self):
        multiplier = 1 if not self.spell_.value.strange else sys_info.logistic_smooth(self.lvl)
        self.max_hp = round(multiplier * (self.base_max_hp + (global_var.HP_PER_LEVEL * (self.lvl - 1))))
        global_var.log_info(f"modified {self.name} max hp to {self.max_hp}")

    # get a graphical hp bar
    def graphical_hp(self) -> str:

        
        # number of hp per square
        square = self.max_hp / global_var.NUM_SQUARES
        
        # number of squares taken by current hp
        normalized_hp = round(self.hp / square)
        res = ""
        
        # dead
        if self.is_dead():
            # red-orange
            res += global_var.HURT_SQUARE
            for _ in range(global_var.NUM_SQUARES):
                res += " "
            res += global_var.RESET_FORMAT
            return res
        
        # slight bluish-green
        res = global_var.HP_SQUARE
        for _ in range(normalized_hp):
            res += " "

        # red-orange
        res += global_var.HURT_SQUARE
        for _ in range(global_var.NUM_SQUARES - normalized_hp):
            res += " "
        res += global_var.RESET_FORMAT

        return res
        
