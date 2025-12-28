#!/usr/bin/env python3
"""
TERMIFUN - Terminal Games Collection Launcher
A collection of fun terminal-based games
"""

import os
import sys
import time
import msvcrt
import subprocess

# ===== COLOR CODES =====
class Color:
    RESET = '\033[0m'
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    GRAY = '\033[90m'
    BOLD = '\033[1m'

# ===== GAMES LIST =====
GAMES = [
    {
        'name': 'NETRUNNER',
        'file': 'games/netrunner.py',
        'description': 'Cyberpunk hacking roguelike - Breach networks and defeat ICE',
        'color': Color.GREEN,
        'difficulty': 'Hard',
        'playtime': '20-30 min'
    },
    {
        'name': 'CYBER SNAKE',
        'file': 'games/snake.py',
        'description': 'Classic snake game - Eat food and grow without hitting yourself',
        'color': Color.CYAN,
        'difficulty': 'Easy',
        'playtime': '5-10 min'
    },
    {
        'name': 'BLOCK DROP',
        'file': 'games/blockdrop.py',
        'description': 'Tetris-style puzzle - Stack blocks and clear lines',
        'color': Color.MAGENTA,
        'difficulty': 'Medium',
        'playtime': '10-20 min'
    },
    {
        'name': 'DUNGEON QUEST',
        'file': 'games/dungeon.py',
        'description': 'Roguelike dungeon crawler - Fight enemies and collect treasure',
        'color': Color.YELLOW,
        'difficulty': 'Medium',
        'playtime': '15-25 min'
    },
    {
        'name': 'MEMORY MATCH',
        'file': 'games/memory.py',
        'description': 'Memory puzzle game - Match pairs of cards',
        'color': Color.BLUE,
        'difficulty': 'Easy',
        'playtime': '5-10 min'
    }
]

def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def get_key():
    """Get single keypress"""
    if msvcrt.kbhit():
        key = msvcrt.getch()
        if key == b'\xe0' or key == b'\x00':
            key = msvcrt.getch()
            if key == b'H': return 'UP'
            elif key == b'P': return 'DOWN'
        else:
            return key.decode('utf-8').lower()
    return None

def draw_title():
    """Draw ASCII art title"""
    print(f"{Color.BOLD}{Color.CYAN}")
    print("  ████████╗███████╗██████╗ ███╗   ███╗██╗███████╗██╗   ██╗███╗   ██╗")
    print("  ╚══██╔══╝██╔════╝██╔══██╗████╗ ████║██║██╔════╝██║   ██║████╗  ██║")
    print("     ██║   █████╗  ██████╔╝██╔████╔██║██║█████╗  ██║   ██║██╔██╗ ██║")
    print("     ██║   ██╔══╝  ██╔══██╗██║╚██╔╝██║██║██╔══╝  ██║   ██║██║╚██╗██║")
    print("     ██║   ███████╗██║  ██║██║ ╚═╝ ██║██║██║     ╚██████╔╝██║ ╚████║")
    print("     ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝╚═╝      ╚═════╝ ╚═╝  ╚═══╝")
    print(f"{Color.RESET}")
    print(f"{Color.YELLOW}              Terminal Games Collection v1.0{Color.RESET}")
    print(f"{Color.GRAY}                  Choose Your Adventure{Color.RESET}\n")

def draw_game_box(game: dict, index: int, selected: bool):
    """Draw a game selection box"""
    box_width = 70
    border_color = game['color'] if selected else Color.GRAY
    content_color = Color.WHITE if selected else Color.GRAY
    
    # Top border
    if selected:
        print(f"{border_color}{Color.BOLD}╔{'═' * box_width}╗{Color.RESET}")
    else:
        print(f"{border_color}╔{'═' * box_width}╗{Color.RESET}")
    
    # Title line
    title = f" [{index}] {game['name']}"
    padding = box_width - len(title) - 1
    if selected:
        print(f"{border_color}{Color.BOLD}║{Color.RESET}{game['color']}{Color.BOLD}{title}{Color.RESET}{' ' * padding}{border_color}{Color.BOLD}║{Color.RESET}")
    else:
        print(f"{border_color}║{content_color}{title}{' ' * padding}{border_color}║{Color.RESET}")
    
    # Description
    desc = f" {game['description']}"
    padding = box_width - len(desc) - 1
    print(f"{border_color}║{content_color}{desc}{' ' * padding}{border_color}║{Color.RESET}")
    
    # Details line
    details = f" Difficulty: {game['difficulty']} | Playtime: {game['playtime']}"
    padding = box_width - len(details) - 1
    print(f"{border_color}║{Color.GRAY}{details}{' ' * padding}{border_color}║{Color.RESET}")
    
    # Bottom border
    if selected:
        print(f"{border_color}{Color.BOLD}╚{'═' * box_width}╝{Color.RESET}")
    else:
        print(f"{border_color}╚{'═' * box_width}╝{Color.RESET}")

def show_main_menu():
    """Show main menu with game selection"""
    selected = 0
    
    while True:
        clear_screen()
        draw_title()
        
        print(f"{Color.BOLD}{'═' * 75}{Color.RESET}\n")
        
        for i, game in enumerate(GAMES):
            draw_game_box(game, i + 1, i == selected)
            print()
        
        print(f"{Color.BOLD}{'═' * 75}{Color.RESET}\n")
        print(f"{Color.BOLD}[↑/↓]{Color.RESET} Navigate | {Color.BOLD}[Enter]{Color.RESET} Launch Game | {Color.BOLD}[1-5]{Color.RESET} Quick Select | {Color.BOLD}[Q]{Color.RESET} Quit\n")
        
        # Get input
        key = get_key()
        
        if key == 'UP':
            selected = (selected - 1) % len(GAMES)
        elif key == 'DOWN':
            selected = (selected + 1) % len(GAMES)
        elif key == '\r' or key == '\n':
            return selected
        elif key in ['1', '2', '3', '4', '5']:
            game_num = int(key) - 1
            if 0 <= game_num < len(GAMES):
                return game_num
        elif key == 'q':
            return None
        
        time.sleep(0.05)

def launch_game(game_index: int):
    """Launch selected game"""
    game = GAMES[game_index]
    
    clear_screen()
    print(f"\n{Color.BOLD}{game['color']}╔{'═' * 60}╗{Color.RESET}")
    print(f"{Color.BOLD}{game['color']}║{f' Launching {game[\"name\"]}...':^60}║{Color.RESET}")
    print(f"{Color.BOLD}{game['color']}╚{'═' * 60}╝{Color.RESET}\n")
    time.sleep(1)
    
    try:
        # Launch the game as subprocess
        result = subprocess.run([sys.executable, game['file']], 
                              cwd=os.path.dirname(os.path.abspath(__file__)))
        
        # Return to menu
        clear_screen()
        print(f"\n{Color.GREEN}Thanks for playing {game['name']}!{Color.RESET}\n")
        print("Press any key to return to menu...")
        while get_key() is None:
            time.sleep(0.01)
        
    except FileNotFoundError:
        clear_screen()
        print(f"\n{Color.RED}Error: Could not find {game['file']}{Color.RESET}")
        print(f"Make sure all game files are in the correct location.\n")
        print("Press any key to return to menu...")
        while get_key() is None:
            time.sleep(0.01)
    except Exception as e:
        clear_screen()
        print(f"\n{Color.RED}Error launching game: {e}{Color.RESET}\n")
        print("Press any key to return to menu...")
        while get_key() is None:
            time.sleep(0.01)

def show_about():
    """Show about screen"""
    clear_screen()
    draw_title()
    
    print(f"{Color.BOLD}{'═' * 75}{Color.RESET}\n")
    print(f"{Color.CYAN}Welcome to TermiFun!{Color.RESET}\n")
    print("A collection of fun, challenging, and addictive terminal games.")
    print("All games are local, offline, and completely self-contained.\n")
    
    print(f"{Color.YELLOW}Games Included:{Color.RESET}\n")
    
    for i, game in enumerate(GAMES, 1):
        print(f"  {game['color']}[{i}]{Color.RESET} {game['name']}")
        print(f"      {game['description']}")
        print(f"      {Color.GRAY}Difficulty: {game['difficulty']} | Playtime: {game['playtime']}{Color.RESET}\n")
    
    print(f"{Color.BOLD}{'═' * 75}{Color.RESET}\n")
    print(f"{Color.GRAY}All games use only Python standard library - no dependencies!")
    print(f"Created: December 28, 2025{Color.RESET}\n")
    print("Press any key to return...")
    
    while get_key() is None:
        time.sleep(0.01)

def main():
    """Main entry point"""
    # Enable ANSI colors on Windows
    if os.name == 'nt':
        os.system('color')
    
    try:
        # Check if games directory exists
        games_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'games')
        if not os.path.exists(games_dir):
            print(f"{Color.RED}Error: 'games' directory not found!{Color.RESET}")
            print(f"Expected location: {games_dir}")
            print("\nMake sure all game files are in the 'games' subdirectory.")
            input("\nPress Enter to exit...")
            return
        
        while True:
            game_index = show_main_menu()
            
            if game_index is None:
                # Quit
                clear_screen()
                print(f"\n{Color.CYAN}Thanks for playing TermiFun!{Color.RESET}")
                print(f"{Color.GRAY}Come back soon for more terminal adventures!{Color.RESET}\n")
                break
            else:
                # Launch game
                launch_game(game_index)
    
    except KeyboardInterrupt:
        clear_screen()
        print(f"\n{Color.YELLOW}TermiFun interrupted.{Color.RESET}\n")
    except Exception as e:
        clear_screen()
        print(f"\n{Color.RED}Critical Error: {e}{Color.RESET}")
        import traceback
        traceback.print_exc()
        input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()
