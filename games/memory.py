#!/usr/bin/env python3
"""
MEMORY MATCH - A Terminal Memory Puzzle Game
Part of the TermiFun Collection
"""

import os
import sys
import time
import random
import msvcrt
from typing import List, Tuple, Optional

# ===== CONSTANTS =====
GRID_SIZE = 4  # 4x4 grid = 16 cards (8 pairs)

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

# Symbols for cards
SYMBOLS = ['♠', '♣', '♥', '♦', '★', '●', '■', '▲']
COLORS_LIST = [Color.RED, Color.GREEN, Color.YELLOW, Color.BLUE, 
               Color.MAGENTA, Color.CYAN, Color.WHITE, Color.RED]

class GameState:
    def __init__(self):
        # Create pairs
        cards = list(range(8)) * 2
        random.shuffle(cards)
        
        self.grid = [cards[i:i + GRID_SIZE] for i in range(0, GRID_SIZE * GRID_SIZE, GRID_SIZE)]
        self.revealed = [[False for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
        self.matched = [[False for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
        
        self.cursor_x = 0
        self.cursor_y = 0
        self.selected = None  # (x, y) of first selected card
        self.moves = 0
        self.matches = 0
        self.game_over = False

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_key():
    """Get single keypress"""
    if msvcrt.kbhit():
        key = msvcrt.getch()
        if key == b'\xe0' or key == b'\x00':
            key = msvcrt.getch()
            if key == b'H': return 'UP'
            elif key == b'P': return 'DOWN'
            elif key == b'K': return 'LEFT'
            elif key == b'M': return 'RIGHT'
        else:
            return key.decode('utf-8').lower()
    return None

def render_game(state: GameState, message: str = ""):
    """Render the game"""
    clear_screen()
    
    print(f"{Color.BOLD}{Color.CYAN}╔{'═' * 50}╗{Color.RESET}")
    print(f"{Color.BOLD}{Color.CYAN}║{Color.YELLOW} MEMORY MATCH {Color.CYAN}{'─' * 36}║{Color.RESET}")
    print(f"{Color.BOLD}{Color.CYAN}╠{'═' * 50}╣{Color.RESET}")
    print(f"{Color.CYAN}║{Color.RESET} Moves: {Color.YELLOW}{state.moves:3d}{Color.RESET}  Matches: {Color.GREEN}{state.matches}/8{Color.RESET}{' ' * 27}{Color.CYAN}║{Color.RESET}")
    print(f"{Color.BOLD}{Color.CYAN}╠{'═' * 50}╣{Color.RESET}")
    
    # Render grid
    for y in range(GRID_SIZE):
        print(f"{Color.CYAN}║{Color.RESET}  ", end='')
        for x in range(GRID_SIZE):
            card_value = state.grid[y][x]
            is_cursor = (x == state.cursor_x and y == state.cursor_y)
            is_matched = state.matched[y][x]
            is_revealed = state.revealed[y][x]
            
            # Border
            if is_cursor:
                print(f"{Color.YELLOW}{Color.BOLD}[{Color.RESET}", end='')
            else:
                print(" ", end='')
            
            # Card content
            if is_matched:
                symbol = SYMBOLS[card_value]
                color = COLORS_LIST[card_value]
                print(f"{color}{symbol}{Color.RESET}", end='')
            elif is_revealed:
                symbol = SYMBOLS[card_value]
                color = COLORS_LIST[card_value]
                print(f"{color}{symbol}{Color.RESET}", end='')
            else:
                print(f"{Color.BLUE}?{Color.RESET}", end='')
            
            # Border
            if is_cursor:
                print(f"{Color.YELLOW}{Color.BOLD}]{Color.RESET}", end='')
            else:
                print(" ", end='')
            
            print(" ", end='')
        
        print(f" {Color.CYAN}║{Color.RESET}")
    
    print(f"{Color.BOLD}{Color.CYAN}╠{'═' * 50}╣{Color.RESET}")
    
    if message:
        print(f"{Color.CYAN}║{Color.RESET} {message:<48}{Color.CYAN}║{Color.RESET}")
    else:
        print(f"{Color.CYAN}║{' ' * 50}║{Color.RESET}")
    
    print(f"{Color.BOLD}{Color.CYAN}╚{'═' * 50}╝{Color.RESET}")
    print(f"\n{Color.BOLD}[Arrow Keys]{Color.RESET} Move | {Color.BOLD}[Space]{Color.RESET} Select | {Color.BOLD}[Q]{Color.RESET} Quit")

def game_loop():
    """Main game loop"""
    state = GameState()
    message = "Select two cards to match!"
    
    while not state.game_over:
        render_game(state, message)
        message = ""
        
        key = get_key()
        
        if key == 'q':
            return state.moves
        elif key == 'UP':
            state.cursor_y = (state.cursor_y - 1) % GRID_SIZE
        elif key == 'DOWN':
            state.cursor_y = (state.cursor_y + 1) % GRID_SIZE
        elif key == 'LEFT':
            state.cursor_x = (state.cursor_x - 1) % GRID_SIZE
        elif key == 'RIGHT':
            state.cursor_x = (state.cursor_x + 1) % GRID_SIZE
        elif key == ' ':
            # Check if card already matched
            if state.matched[state.cursor_y][state.cursor_x]:
                message = f"{Color.YELLOW}Card already matched!{Color.RESET}"
                time.sleep(0.5)
                continue
            
            # Check if this is the same card as selected
            if state.selected and state.selected == (state.cursor_x, state.cursor_y):
                message = f"{Color.YELLOW}Select a different card!{Color.RESET}"
                time.sleep(0.5)
                continue
            
            if state.selected is None:
                # First card selection
                state.selected = (state.cursor_x, state.cursor_y)
                state.revealed[state.cursor_y][state.cursor_x] = True
                message = "Select second card..."
            else:
                # Second card selection
                state.revealed[state.cursor_y][state.cursor_x] = True
                state.moves += 1
                
                render_game(state, "Checking match...")
                time.sleep(1)
                
                # Check for match
                sel_x, sel_y = state.selected
                card1 = state.grid[sel_y][sel_x]
                card2 = state.grid[state.cursor_y][state.cursor_x]
                
                if card1 == card2:
                    # Match!
                    state.matched[sel_y][sel_x] = True
                    state.matched[state.cursor_y][state.cursor_x] = True
                    state.matches += 1
                    message = f"{Color.GREEN}Match found! +1{Color.RESET}"
                    
                    if state.matches == 8:
                        state.game_over = True
                else:
                    # No match
                    state.revealed[sel_y][sel_x] = False
                    state.revealed[state.cursor_y][state.cursor_x] = False
                    message = f"{Color.RED}No match. Try again!{Color.RESET}"
                
                state.selected = None
        
        time.sleep(0.05)
    
    # Victory screen
    clear_screen()
    print(f"\n{Color.BOLD}{Color.GREEN}╔{'═' * 50}╗{Color.RESET}")
    print(f"{Color.BOLD}{Color.GREEN}║{'PUZZLE SOLVED!':^50}║{Color.RESET}")
    print(f"{Color.BOLD}{Color.GREEN}╚{'═' * 50}╝{Color.RESET}\n")
    print(f"  Total Moves: {Color.YELLOW}{state.moves}{Color.RESET}")
    
    # Calculate rating
    if state.moves <= 12:
        rating = "Perfect!"
        rating_color = Color.GREEN
    elif state.moves <= 16:
        rating = "Excellent"
        rating_color = Color.CYAN
    elif state.moves <= 24:
        rating = "Good"
        rating_color = Color.YELLOW
    else:
        rating = "Complete"
        rating_color = Color.WHITE
    
    print(f"  Rating: {rating_color}{rating}{Color.RESET}\n")
    print("  Press any key to return...")
    
    while get_key() is None:
        time.sleep(0.01)
    
    return state.moves

def main():
    """Entry point"""
    if os.name == 'nt':
        os.system('color')
    
    try:
        clear_screen()
        print(f"{Color.CYAN}{Color.BOLD}")
        print("  ╔═══════════════════════════════════════╗")
        print("  ║       MEMORY MATCH v1.0               ║")
        print("  ╚═══════════════════════════════════════╝")
        print(f"{Color.RESET}\n")
        print("  Match all pairs of cards!")
        print("  Use arrow keys to move, Space to select\n")
        print("  Press any key to start...")
        
        while get_key() is None:
            time.sleep(0.01)
        
        game_loop()
        
    except KeyboardInterrupt:
        print(f"\n{Color.YELLOW}Game interrupted.{Color.RESET}")
    except Exception as e:
        print(f"\n{Color.RED}Error: {e}{Color.RESET}")

if __name__ == "__main__":
    main()
