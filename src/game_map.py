import random
import global_var

# weird enum thing
class MapType:
    Empty, Field, Jungle, Mountain, Fire, Endgame = range(6)

# get color with ansi escape code
def tile_color(r:int=0, g:int=0, b:int=0) -> str:
    return f"\033[48;2;{r};{g};{b}m "
    #return f"{global_var.colored(r, g, b)} "

# convert map type to fancy ansi escape codes
def map_type_to_ansi(map_type):
    # empty also means tiles where you have won
    
    conv_dict = {
            MapType.Empty: tile_color(96, 0, 128),
            MapType.Field: tile_color(64, 196, 64),
            MapType.Jungle: tile_color(0, 96, 0),
            MapType.Mountain: tile_color(96, 96, 96),
            MapType.Fire: tile_color(255, 96, 0),
            MapType.Endgame: tile_color(128, 0, 255)
    }
    if map_type in conv_dict:
        return conv_dict[map_type]
    raise Exception("tried to convert unknown map type")

def map_type_to_str(map_type):
    conv_dict = {
            MapType.Empty: "Empty",
            MapType.Field: "Field",
            MapType.Jungle: "Jungle",
            MapType.Mountain: "Mountain",
            MapType.Fire: "Firescape",
            MapType.Endgame: "Mystical land"
    }
    if map_type in conv_dict:
        return conv_dict[map_type]
    raise Exception("tried to convert unknown map type")

class Map:
    # initialize variables
    def __init__(self, width_full:int=65, height_full:int=65, width_inner:int=45,\
            height_inner:int=45, rand_range:float=5.0, view_range:int=6):
        self.width_full = width_full
        self.height_full = height_full
        self.width_inner = width_inner
        self.height_inner = height_inner
        
        self.view_range = view_range
        
        random_x = random.uniform(width_full / 2 - rand_range, width_full / 2 + rand_range)
        random_y = random.uniform(height_full / 2 - rand_range, height_full / 2 + rand_range)
        self.player_pos = [round(random_x), round(random_y)]
        
        # 0 north, 1 east, 2 south, 3 west
        self.player_dir = random.randint(0, 3)
        
        self.map = []
        self.fill()

    # get current biome of player
    def player_biome(self):
        if self.idx_out_of_bounds(self.player_pos[0], self.player_pos[1]):
            return MapType.Empty
        return self.map[self.player_pos[1]][self.player_pos[0]]

    # move player one tile
    def move_player(self):
        # direction id increase / decrease x / y
        move_instruct = [
                    (0, -1),
                    (1, 0),
                    (0, 1),
                    (-1, 0)
                ]
        if self.player_dir < 0 or self.player_dir > 3:
            raise Exception("unknown player dir")
        move_chosen = move_instruct[self.player_dir]
        self.player_pos[0] += move_chosen[0]
        self.player_pos[1] += move_chosen[1]

    # check if indexes are out of bounds
    def idx_out_of_bounds(self, idx_x, idx_y) -> bool:
        if idx_x < 0 or idx_x >= self.width_full \
        or idx_y < 0 or idx_y >= self.height_full:
            return True
        return False

    # get fancy graphical representation
    def __str__(self):
        res = ""
        play_dir_map = ["^", ">", "v", "<"]
        for i in range(-self.view_range, self.view_range + 1):
            for j in range(-self.view_range, self.view_range + 1):
                if i != 0 or j != 0:
                    if not self.idx_out_of_bounds(self.player_pos[0] + j, self.player_pos[1] + i):
                        res += map_type_to_ansi(self.map[self.player_pos[1] + i][self.player_pos[0] + j])
                    else:
                        res += map_type_to_ansi(MapType.Empty)
                else:
                    if self.player_dir > 3 or self.player_dir < 0:
                        raise Exception("unknown player dir")
                    res += f"\033[48;2;255;255;255m{global_var.colored(0, 0, 0)}{play_dir_map[self.player_dir]}"
            res += f"{global_var.RESET_FORMAT}\n"
        return res

    # init cells of map
    def fill(self):
        global_var.log_info("filling map")
        # fill with empty
        for _ in range(self.height_full):
            to_add = []
            for _ in range(self.width_full):
                to_add.append(MapType.Empty)
            self.map.append(to_add)

        top_sect_height = (self.height_full - self.height_inner) // 2
        left_sect_width = (self.width_full - self.width_inner) // 2
        # fill top, left-to-right
        for i in range(top_sect_height):
            for j in range(self.width_full):
                self.map[i][j] = MapType.Endgame
        
        # fill left, top-to-bottom
        for i in range(left_sect_width):
            for j in range(self.height_full):
                self.map[j][i] = MapType.Endgame
        
        # fill right, top-to-bottom
        for i in range(self.width_full - left_sect_width, self.width_full):
            for j in range(self.height_full):
                self.map[j][i] = MapType.Endgame

        # fill bottom, left-to-right
        for i in range(self.height_full - top_sect_height, self.height_full):
            for j in range(self.width_full):
                self.map[i][j] = MapType.Endgame

        possible_list = [MapType.Mountain, MapType.Field, MapType.Jungle, MapType.Fire]
        random.shuffle(possible_list)
        # fill top two areas
        for i in range(top_sect_height, self.height_full // 2):
            for j in range(left_sect_width, self.width_full // 2):
                self.map[i][j] = possible_list[0]
            for k in range(self.width_full // 2, self.width_full - left_sect_width):
                self.map[i][k] = possible_list[1]

        # fill bottom two areas
        for i in range(self.height_full // 2, self.height_full - top_sect_height):
            for j in range(left_sect_width, self.width_full // 2):
                self.map[i][j] = possible_list[2]
            for k in range(self.width_full // 2, self.width_full - left_sect_width):
                self.map[i][k] = possible_list[3]

        
        #print(str(self))
