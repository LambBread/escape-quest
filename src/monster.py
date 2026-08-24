#import weapon
import item
import entity
import random
import global_var
import sys_info

# class for monster
class Monster(entity.Entity):
    # constructor
    # 3% run dif is a higher chance than at first glance
    # if 4 attempts to run, 0.97 ^ 4 or 0.885 chance not run
    # or 12.5% chance to not run away
    def __init__(self, other, name:str="Goblin", max_hp:int=50, \
    weapon_:item.Item=item.Items.Axe, run_dif:int=3,\
    armour:item.Item=item.Items.Chains, spell_:item.Item=item.Items.PlaceholderSpell,\
    xp_given:int=8, incorporeal:bool=False, lvl:int=1, flying:bool=False):
        # run parent constructor
        super().__init__(other, name, max_hp, weapon_, armour, spell_, xp_given, run_dif)
        self.incorporeal = incorporeal
        if flying or incorporeal:
            self.run_verb = "flew"
        self.spell_xp = 9999
        self.lvl = lvl
        self.modify_self()
        self.hp = self.max_hp
        # if constructed it is already in battle
        self.in_battle = True
        
        # proper nouns
        self.proper = False

        #CHANCE_HEALING_ITEM = 75
        #CHANCE_SECRET_FOOBAR = 2
        # 75% chance of having healing item in inventory
        rand = random.randint(0, 100)
        if rand < global_var.CHANCE_HEALING_ITEM:
            self.inventory.append(item.Items.Steak)
        if rand < global_var.CHANCE_SECRET_FOOBAR:
            self.inventory.append(item.Items.Empty)

        #print(str(self))

    def __del__(self):
        global_var.log_info("deleting monster")

    # convert to string
    def __str__(self):
        return f"{super().__str__()}Run difficulty: {self.run_dif}%\n"
    
    def _handle_next_level(self):
        # increasing level
        while self.other.next_xp <= 0:
            self.other.lvl += 1
            print("Your level increased.")
            # new equipment at level 6
            if self.other.lvl == 6:
                print("Some new equipment was added to your inventory.")
                self.other.inventory.append(item.Items.CoolerSword)
                self.other.inventory.append(item.Items.HeavyPlates)

            # new spell at level 10
            if self.other.lvl == 10:
                print(f"A new spell was added to your inventory. It gives you an {global_var.BOLD_FORMAT}uneasy feeling{global_var.RESET_FORMAT}...")
                self.other.inventory.append(item.Items.Evaporate)

            self.other.modify_self()

            # every 3 levels fill hp to max
            if self.other.lvl % 3 == 0:
                print(global_var.HP_FILLED_MESSAGE)
                self.other.hp = self.other.max_hp

            # 30 xp till next level
            self.other.next_xp += 30

            # newline
            print("")

            # print player stats
            print(str(self.other))

    # increase player hp when killed
    def _increase_hp(self):
        self.other.hp = round(self.other.hp * global_var.MONSTER_KILL_HP_MULTIPLIER)
        if self.other.hp >= self.other.max_hp:
            self.other.hp = self.other.max_hp
    
    #runs on death
    def on_dead(self, chance_steal_item:int=75, message="\nYou killed the "):
        # proper or improper "the" when a "proper noun" enemy e.g. final boss
        def proper_the():
            nonlocal self
            return "the" if not self.proper else "The"

        # capitalize if a "proper noun" enemy
        def proper_name():
            nonlocal self
            return self.name.lower() if not self.proper else self.name

        if not self.dead_handled:
            global_var.log_info(f"{self.name} died")
            self.dead_handled = True
            
            # no longer in battle
            self.in_battle = False
            self.other.in_battle = False

            print(f"{message}{proper_name()}!{global_var.RESET_FORMAT}")
            
            # chance of player stealing monster inventory
            rand = random.randint(0, 100)
            if rand < chance_steal_item:
                self.other.inventory += self.inventory
                if self.inventory:
                    print(f"You stole an item from {proper_the()} {proper_name()}'s inventory!")
            
            # multiplier if spell is strange
            xp_mult = sys_info.the_formula() if self.other.spell_.value.strange else 1
            if self.incorporeal:
                xp_mult += 0.5
            # gain exp
            self.other.next_xp -= round(xp_mult * self.xp_given)
            
            # random money and spell xp
            money_giving = round(random.uniform(self.xp_given, self.xp_given * 2.5))
            spell_xp_giving = round(random.uniform(self.xp_given, self.xp_given * 1.4))
            if self.incorporeal:
                spell_xp_giving *= 2
            
            self.other.money += money_giving
            self.other.spell_xp += spell_xp_giving

            self._increase_hp()
            
            print(f"You gained {round(self.xp_given * xp_mult)} XP and {spell_xp_giving} Spell XP.")
            self._handle_next_level()

    def battle_frame(self):
        if self.is_turn:
            global_var.log_info(f"monster {self.name} used turn")
            # print(str(self))
            # attack
            if not self.spell_.value.placeholder:
                self.cast()
            else:
                self.attack()
            # attempt to run
            self.run(False)
            # end turn
            self.is_turn = False
        
    def frame(self):
        #print(f"{self.in_battle} {self.is_turn}")
        # skip turn if dead
        if self.is_dead():
            self.on_dead()
            return
        
        if self.in_battle:
            self.battle_frame()
            self.other.is_turn = (not self.is_turn)
        
        self.other.in_battle = self.in_battle
