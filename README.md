```
 _______  _______  _______  _______  _______  _______    _______           _______  _______ _________
(  ____ \(  ____ \(  ____ \(  ___  )(  ____ )(  ____ \  (  ___  )|\     /|(  ____ \(  ____ \\__   __/
| (    \/| (    \/| (    \/| (   ) || (    )|| (    \/  | (   ) || )   ( || (    \/| (    \/   ) (   
| (__    | (_____ | |      | (___) || (____)|| (__      | |   | || |   | || (__    | (_____    | |   
|  __)   (_____  )| |      |  ___  ||  _____)|  __)     | |   | || |   | ||  __)   (_____  )   | |   
| (            ) || |      | (   ) || (      | (        | | /\| || |   | || (            ) |   | |   
| (____/\/\____) || (____/\| )   ( || )      | (____/\  | (_\ \ || (___) || (____/\/\____) |   | |   
(_______/\_______)(_______/|/     \||/       (_______/  (____\/_)(_______)(_______/\_______)   )_(
```

Welcome to Escape Quest.

You have fallen in a mysterious, deep hole into a strange new land. Escape this strange land to win.
Explore the area you have fallen into and prepare for a great enemy trying to stop you from leaving.

## How to play

Start by naming your character. Traverse the map outside battle using the inputs the game gives you, such as `4` to view the map or `3` to move forward. Attack enemies in battle with the options given, such as `1` to attack. Escape the map to win. Beware of the great enemy attempting to stop you from leaving. Make sure to not let your HP get below 0, or else you lose!

## System requirements

- A system that supports modern versions of Python
- A Unix-like system, or Windows 10 1511 or newer recommended

## How to install

1. (Linux-only) Give yourself permission over `/opt/` if not done so already.

```bash
sudo chown -R yourusername:yourusername /opt
sudo chmod -R 755 /opt
```

2. Extract the compressed archive. Run `install.sh` or `install.bat` to install, or manually copy over to a directory for portable apps.

3. Run Python on `EscapeQuest/src/main.py` or run the application added to your application menu on Linux.

4. Add a Windows shortcut or copy a Linux `.desktop` file to your desktop if desired.

*Note for old versions of Windows*: In old versions of Windows, specifically older than Windows 10 1511, the default Windows console does not support ANSI escape codes, which this game uses extensively. On old versions of Windows, use a 3rd party terminal supporting them and run the game with:

```
python EscapeQuest/src/main.py T
```

### How to uninstall

Simply delete the folder Escape Quest is stored in, and any other data such as `.desktop` files and shortcuts.


