import player
#import entity
#import game_map
import os
import sys
import ctypes
import global_var
#import pdb

# important on windows only
# on other systems unimportant
# "is ansi escape code already enabled?"
w32_default_ansi_escape_code = False
def enable_ansi_escape_code():
    #print(w32_default_ansi_escape_code)

    global_var.log_info("running enable_ansi_escape_code()", False)
    # if windows and not stating ansi escape code on already
    if os.name == "nt" and not w32_default_ansi_escape_code:
        global_var.log_info("enabling ANSI escape codes", False)
        kernel32 = ctypes.WinDLL("kernel32")

        # get a handle to standard output
        STD_OUTPUT_HANDLE = -11
        h_console = kernel32.GetStdHandle(STD_OUTPUT_HANDLE)

        # get the current console mode
        mode = ctypes.c_ulong()
        kernel32.GetConsoleMode(h_console, ctypes.byref(mode))

        # enable virtual terminal processing
        ENABLE_VIRTUAL_TERMINAL_PROCESSING = 0x0004
        mode.value |= ENABLE_VIRTUAL_TERMINAL_PROCESSING
        kernel32.SetConsoleMode(h_console, mode)
        global_var.log_info("enabled ANSI escape code")
    else:
        global_var.log_info("ANSI escape code already supported")
        # unix like / supports ansi escape code by default
        # ansi escape code usually on by default

def main():

    # for explicitly stating ansi escape codes are supported by default
    # e.g. 3rd party terminal on windows < win 10 1511
    # so that future version win32 calls aren't called
    global w32_default_ansi_escape_code
    if len(sys.argv) > 1:
        arg = sys.argv[1].lower()[0]
        if arg == "y" or arg == "t":
            w32_default_ansi_escape_code = True
        elif arg == "n" or arg == "f":
            w32_default_ansi_escape_code = False
        else:
            print(f"warning: ignoring unknown argument {sys.argv[1]}")
            print("usage: python main.py [<y,t/N,F>]")
        if len(sys.argv) > 2:
            print(f"warning: ignoring unknown arguments {sys.argv[2:]}")
            
    enable_ansi_escape_code()
    #print(f"{global_var.gradient((255,0,0), (255,255,0), 0, 6)} ")
    #print(f"{global_var.gradient((255,0,0), (255,255,0), 1, 6)} ")
    #print(f"{global_var.gradient((255,0,0), (255,255,0), 2, 6)} ")
    #print(f"{global_var.gradient((255,0,0), (255,255,0), 3, 6)} ")
    
    print(global_var.ASCII_ART, end="")
    print(global_var.DESCRIPTION)
    #my_map = game_map.Map()
    #pdb.set_trace()
    running = True
    valid_inp_running = True
    try:
        # get name
        name = input("Name your character...\n>>> ")
        
        while running:
            bob = player.Player(name)
            print(bob)
            
            # repeat until player dead
            while not bob.is_dead() and not bob.won:
                bob.frame()
            
            # run final death frame
            bob.frame()
            
            while valid_inp_running:
                try:
                # ask to try again after dying
                    running_inp = input("Play again? (y, n)\n>>> ").strip()
                    if not running_inp:
                        raise global_var.INV_INP_EXCEPT
                    running = (running_inp[0] == "y")
                except Exception as e:
                    print(f"{e}")
                else:
                    valid_inp_running = False
                    bob = None

            valid_inp_running = True
    # ctrl+c signal
    except KeyboardInterrupt:
        global_var.log_info("handling SIGINT signal")
        print("Exiting...")
        running = False

if __name__ == "__main__":
    main()
