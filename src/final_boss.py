import monster
import item
import global_var
import sys_info

# final boss intended to be rude and 4th wall breaking

class FinalBoss(monster.Monster):
    
    # create a list of dialogue based on stats of player

    def get_dialogue(self) -> list:
        global_var.log_info("getting final boss dialogue")
        ret = [
                f"{self.other.name}, you have been trying to escape this place.",
                "But I cannot let you.",
                "..."
              ]

        if self.other.lvl >= 6:
            ret += [
                    f"You have killed so many monsters, that you are at level {self.other.lvl}.",
                    "I must stop your rampage."
                   ]
        else:
            ret += [
                    f"You are such a weakling, you are only at level {self.other.lvl}.",
                    "You are too pathetic to leave."
                   ]


        ret += [
                "Why did you even choose to enter the hole in the first place?",
                "You have caused so many troubles down here.",
                "...has this happened before?",
                "..."
               ]

        if sys_info.get_sys_info(1) > 0:
            to_add = f"You have died {sys_info.get_sys_info(1)} time"
            if sys_info.get_sys_info(1) > 1:
                to_add += "s."
            else:
                to_add += "."
            ret.append(to_add)
            ret.append(f"How about I make it {sys_info.get_sys_info(1) + 1}?")
        else:
            ret += [
                    "You have never died before...",
                    "How about I make it the first?"
                   ]
            
        if sys_info.get_sys_info() > 1 and self.other.spell_.value.strange:
            ret += [
                    "For some reason, I feel like you have equipped that spell before.",
                    f"{sys_info.get_sys_info()} times, correct?",
                    "Why did you even equip it in the first place?",
                    "...and when will you stop?",
                    "I must defeat you to stop this cycle."
                   ]

        ret += [
                 "...",
                 f"...Why are you so persistent, {self.other.name}?"
               ]
        if self.other.have_foobar():
            ret.append(f"...and what is that mysterious object in your inventory?")

        return ret


    def __init__(self, other):
        # 120 max hp,
        # axe,
        # 0% chance of running away,
        # chainmail,
        # tear spell (pronounced tAIR),
        # 20 xp given,
        # not incorporeal,
        # player level + 2
        super().__init__(other, "Guardian", 120, item.Items.Axe, 0, item.Items.Chainmail, item.Items.Tear, 20, False, other.lvl + 2)
        self.other.run_dif = 0
        self.proper = True
        self.got_dialogue = False
        self.dialogue = []
        self.dialogue_idx = 0
    def __del__(self):
        global_var.log_info("deleting final boss object")
    # get dialogue item from current index
    def __get_dialogue_item(self):
        return self.dialogue[self.dialogue_idx] \
                if 0 <= self.dialogue_idx < len(self.dialogue) \
                else "..."

    # print message on death
    def on_dead(self):
        print(f"{self.name}: You were much stronger than I thought...")
        super().on_dead(0, f"\n{global_var.BOLD_FORMAT}You defeated The ")

    # run every frame
    def frame(self):
        #print(f"{self.in_battle} {self.is_turn}")
        # skip turn if dead
        if self.is_dead():
            self.on_dead()
            return
        
        if self.in_battle:
            if not self.got_dialogue:

                # on start battle

                # get dialogue
                self.dialogue = self.get_dialogue()

                # fill max hp
                self.other.hp = self.other.max_hp
                print(global_var.HP_FILLED_MESSAGE)

                # extra healing item
                if len(self.other.inventory) < 3:
                    global_var.log_info(f"adding extra healing items to {self.other.name} inventory")
                    self.other.inventory.append(item.Items.Steak)
                    self.other.inventory.append(item.Items.Steak)
                    #print(self.other.lvl)
                    self.other.modify_self()

                    # lol
                    print("You also mysteriously condensed steaks from thin air.")

                self.got_dialogue = True
            if self.is_turn:
                print(f"{self.name}: {self.__get_dialogue_item()}")
                self.dialogue_idx += 1
            self.battle_frame()
            self.other.is_turn = (not self.is_turn)
        
        self.other.in_battle = self.in_battle
