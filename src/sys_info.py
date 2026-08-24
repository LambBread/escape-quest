# TOTALLY REAL SYSTEM INFO
import os
import global_var
import math

# don't ask lol
def logistic_smooth(x:float) -> float:
    return 1.0 / (1.0 + math.exp((x - 16.0) / 4.0))

# magic formula lol
def the_formula() -> float:
    return (get_sys_info() / 3 + 1)
# get home directory
def get_home_dir() -> str:
    return os.path.expanduser("~")

# file location of TOTALLY REAL SYSTEM INFO
def get_sys_info_loc() -> str:
    return f"{get_home_dir()}/.escquest/important_sys_info422.txt"

# initialize TOTALLY REAL SYSTEM INFO
def init_sys_info():
    global_var.log_info("initializing TOTALLY REAL SYSTEM INFO")
    dir_path = f"{get_home_dir()}/.escquest"
    # make folder
    os.makedirs(dir_path, exist_ok=True)

    # make hidden
    if os.name == "nt":
        os.system(f"attrib +h {dir_path}")

    # get name of file
    filename = get_sys_info_loc()

    # write if not exist
    if not os.path.exists(filename):
        global_var.log_info("created new file")
        with open(filename, "w") as f:
            f.write("0\n0")


# get TOTALLY REAL SYSTEM INFO number
# get first line (strange equips) by default
# if None explicitly provided as arg, return all lines
def get_sys_info(line:int=0):

    init_sys_info()
    filename = get_sys_info_loc()
    # get the TOTALLY REAL system info
    with open(filename, "r") as f:
        try:
            if line is not None:
                content = f.readlines()[line]
            else:
                content = f.readlines()
                return content
            ret = int(content)
        except IndexError:
            print(f"Error getting index of get_sys_info")
        except Exception as e:
            # lol
            print(f"Error in getting {global_var.BOLD_FORMAT}very important and \033[4mTOTALLY REAL{global_var.RESET_FORMAT} system info")
            return 0
        else:
            return ret

# increment TOTALLY REAL SYSTEM INFO number by num
def incr_sys_info(num:int = 1, line:int = 0):
    filename = get_sys_info_loc()
    #count = get_sys_info()
    lines = get_sys_info(None)
    lines[line] = str(get_sys_info(line) + num) + "\n"
    # increment
    with open(filename, "w") as f:
        for line in lines:
            f.write(line)

