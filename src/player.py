import entity
#import weapon
import monster
import item
import game_map
import random
import final_boss
import global_var
import sys_info

#CLEAR_STRING = "\033[H\033[2J"
#INVALID_INP = "Not a valid input. Try again..."
#INV_INP_EXCEPT = Exception(INVALID_INP)
#BATTLE_PROMPT = ("\nEnter an input..."
#                "\n1 - Attack with weapon"
#                "\n2 - Attack with magic"
#                "\n3 - Get stats"
#                "\n4 - Run away"
#                "\n5 - Use an item"
#                "\n6 - Clear the screen"
#                "\n7 - Force-quit"
#                "\n>>> ")
#NORMAL_PROMPT = ("\nChoose an input..."
#                 "\n1 - Turn left"
#                 "\n2 - Turn right"
#                 "\n3 - Go forward"
#                 "\n4 - Check map"
#                 "\n5 - Use item"
#                 "\n6 - Clear screen"
#                 "\n7 - Get stats"
#                 "\n8 - Force quit"
#                 "\n>>> ")

# player class, inherits entity
class Player(entity.Entity):
    # constructor
    def __init__(self, name:str="Bob", weapon_:item.Item=item.Items.Sword,\
            armour:item.Item=item.Items.Chainmail, spell_:item.Item=item.Items.Freeze):
        #PLAYER_RUN_DIF = 70
        # parent constructor
        super().__init__(None, name, 100, weapon_, armour, spell_, 0, global_var.PLAYER_RUN_DIF)
        global_var.log_info(f"created player {self.name}")
        # damage from fall for realistic-ness
        self.hp = round(self.hp * 0.75)
        
        # is turn by default
        self.is_turn = True
        self.in_battle = False
        
        self.battle_started = False
        self.won = False

        self.money = 0
        #self.other = monster.Monster(self)
        self.other = None

        # default items
        self.inventory.append(item.Items.Steak)
        self.inventory.append(item.Items.Steak)
        #self.inventory.append(item.Items.Axe)
        #self.inventory.append(item.Items.Evaporate)
        
        self.modify_self()

        self.map_ = game_map.Map()

    def __del__(self):
        global_var.log_info("deleting player object")
    
    # convert to string
    def __str__(self):
        return f"{super().__str__()}"\
                f"Spell XP: {self.spell_xp}\n"\
                f"{self.next_xp} XP until next level"
    
    def prompt_item(self) -> bool:
        running = True
        while running:
            try:
                # print inventory
                print(self._conv_inv_to_str())
                
                # choosing item index
                item_chosen = int(input("Enter an item index... (1-indexed, 0 to cancel, or negative index to throw an item)\n>>> "))
                
                if item_chosen == 0:
                    return False
                if item_chosen < 0:
                    item_chosen *= -1
                    print(f"You threw away the {self.inventory.pop(item_chosen - 1).name.lower()}.")
                    return True
                # out of range
                if item_chosen > len(self.inventory):
                    raise global_var.INV_INP_EXCEPT
                
                # is used?
                used = self.inventory[item_chosen - 1].use(self)
                if used:
                    # remove item from inventory
                    self.inventory.pop(item_chosen - 1)
                return used
            except ValueError:
                print(global_var.INVALID_INP)
            except Exception as e:
                print(f"{e}")
            else:
                running = False
        return True
    
    # add spaces to hp
    def pretty_hp(self) -> str:
        if not self.other or not self.in_battle:
            return f"HP: {self.graphical_hp()}\n"
        res = "\nHP:"
        for _ in range(len(self.other.name)):
            res += " "
        res += f"  {self.graphical_hp()}\n{self.other.name} HP: {self.other.graphical_hp()}"
        return res
    
    # create an enemy and start a battle
    def create_enemy(self):
        global_var.log_info("attempting to create an enemy")
        if self.map_.idx_out_of_bounds(self.map_.player_pos[0],\
                self.map_.player_pos[1]) and not self.won:
            chance_new_enemy = 100
        else:
            chance_new_enemy = 50
        rand = random.randint(1, 100)
        enemy_map = {
                    game_map.MapType.Jungle: monster.Monster(self, "Goblin", lvl=self.lvl),
                    #game_map.MapType.Jungle: final_boss.FinalBoss(self),
                    game_map.MapType.Fire: monster.Monster(self, "Dragon", spell_=item.Items.Burn, lvl=self.lvl, flying=True),
                    #game_map.MapType.Fire: final_boss.FinalBoss(self),
                    game_map.MapType.Mountain: monster.Monster(self, "Yeti", lvl=self.lvl),
                    game_map.MapType.Field: monster.Monster(self, "Troll", lvl=self.lvl),
                    game_map.MapType.Endgame: monster.Monster(self, "Ghost", spell_=item.Items.Haunt, incorporeal=True, lvl=self.lvl),
                    game_map.MapType.Empty: final_boss.FinalBoss(self)
                }

        if rand <= chance_new_enemy:
            if self.map_.player_biome() in enemy_map:
                self.other = enemy_map[self.map_.player_biome()]
                self.other.modify_self()
            self.is_turn = True
            self.in_battle = True


    def battle_frame(self):
        # is turn
        if self.is_turn:
            # running is true
            running = True
            
            # attack with weapon
            def weapon_attack():
                nonlocal self
                self.attack()
                self.is_turn = False

            # attack with magic
            def magic_attack():
                nonlocal self
                casted = self.cast()
                if casted:
                    self.is_turn = False

            # get stats
            def get_stats():
                nonlocal self
                print(f"\n{str(self)}\n{str(self.other)}")

            # run away
            def run_away():
                nonlocal self
                self.run(True)
                self.is_turn = False

            # clear screen
            def clear_screen():
                print(global_var.CLEAR_SCREEN_FORMAT)

            # force quit
            def force_quit():
                raise KeyboardInterrupt()

            # run until correct input
            while running:
                try:
                    # prompt for input
                    turn_inp = input(global_var.BATTLE_PROMPT).strip()
                    if not turn_inp:
                        raise global_var.INV_INP_EXCEPT
                    new_turninp = turn_inp[0]
                    action_dict = {
                            "1": weapon_attack,
                            "2": magic_attack,
                            "3": get_stats,
                            "4": run_away,
                            "6": clear_screen,
                            "7": force_quit
                        }
                    if new_turninp in action_dict:
                        action_dict[new_turninp]()
                    elif new_turninp == "5":
                        # use an item
                        if not self.prompt_item():
                            continue
                        self.is_turn = False
                    else:
                        raise global_var.INV_INP_EXCEPT

                except Exception as e:
                    # handle exception
                    print(f"{e}")
                else:
                    # no longer waiting for valid input
                    running = False

            # print hp
            print(self.pretty_hp())
        
    # when dead
    def on_dead(self):
        if not self.dead_handled:
            global_var.log_info(f"{self.name} died")
            print("You died!")
            sys_info.incr_sys_info(1, 1)
            self.dead_handled = True
        
    # at start of battle
    def battle_start(self):
        if not self.battle_started:
            global_var.log_info("starting battle")
            self.battle_started = True
            if not self.other.proper:
                print("\nWhile you walk across the "
                f"{game_map.map_type_to_str(self.map_.player_biome()).lower()}, "
                f"a wild {self.other.name.lower()} appears.")
            else:
                print(f"\nWhile you walk, you meet The {self.other.name}.")

    def non_battle_frame(self):
        # if out of bounds
        if self.map_.idx_out_of_bounds(self.map_.player_pos[0],\
                self.map_.player_pos[1]) and not self.won:
            # you won
            print("You escaped the strange land - you won!")
            self.won = True
            return
        running = True

        def turn(direction:int=-1):
            # turn direction units right
            nonlocal self
            self.map_.player_dir += direction
            self.map_.player_dir %= 4
        # turn left
        def turn_left():
            turn(-1)
        # turn right
        def turn_right():
            turn(1)
        # move player forwards
        def move_player():
            nonlocal self
            self.map_.move_player()
            self.create_enemy()
        # print map
        def check_map():
            nonlocal self
            print(str(self.map_))
        # clear screen
        def clear_screen():
            print(global_var.CLEAR_SCREEN_FORMAT, end="")
        # get stats
        def get_stats():
            nonlocal self
            print(str(self))
            print(self.pretty_hp())
        # force quit
        def force_quit():
            raise KeyboardInterrupt()

        while running:
            try:
                choice = input(global_var.NORMAL_PROMPT).strip()
                if not choice:
                    raise global_var.INV_INP_EXCEPT
                new_choice = choice[0]

                action_dict = {
                        "1": turn_left,
                        "2": turn_right,
                        "3": move_player,
                        "4": check_map,
                        "6": clear_screen,
                        "7": get_stats,
                        "8": force_quit
                        }
                if new_choice in action_dict:
                    action_dict[new_choice]()
                elif new_choice == "5":
                    if not self.prompt_item():
                        # if canceled
                        continue
                else:
                    raise global_var.INV_INP_EXCEPT
            except Exception as e:
                print(f"{e}")
            else:
                running = False
        self.battle_started = False

    # overrided function run every frame
    def frame(self):
        if self.is_dead():
            self.on_dead()
            return
        if self.won:
            return

        global_var.log_info(f"waiting for player input")
        if self.in_battle:
            self.battle_start()
            self.battle_frame()
            self.other.is_turn = (not self.is_turn)
        else: 
            self.non_battle_frame()
        # run monster's frame
        if self.in_battle:
            global_var.log_info(f"running monster {self.other.name} frame")
            self.other.frame()

