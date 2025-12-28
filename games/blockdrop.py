#!/usr/bin/env python3
"""
BLOCK DROP - A Terminal Tetris-Style Game
Part of the TermiFun Collection
"""

import os
import sys
import time
import random
import msvcrt
from typing import List, Tuple

# ===== CONSTANTS =====
GRID_WIDTH = 10
GRID_HEIGHT = 20
GAME_SPEED = 0.5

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

# Tetromino shapes (I, O, T, S, Z, J, L)
SHAPES = [
    [[1, 1, 1, 1]],  # I
    [[1, 1], [1, 1]],  # O
    [[0, 1, 0], [1, 1, 1]],  # T
    [[0, 1, 1], [1, 1, 0]],  # S
    [[1, 1, 0], [0, 1, 1]],  # Z
    [[1, 0, 0], [1, 1, 1]],  # J
    [[0, 0, 1], [1, 1, 1]]   # L
]

COLORS = [Color.CYAN, Color.YELLOW, Color.MAGENTA, Color.GREEN, Color.RED, Color.BLUE, Color.WHITE]

class GameState:
    def __init__(self):
        self.grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        self.current_piece = None
        self.current_color = 0
        self.piece_x = 0
        self.piece_y = 0
        self.score = 0
        self.lines_cleared = 0
        self.game_over = False
        self.speed = GAME_SPEED
        self.spawn_piece()
    
    def spawn_piece(self):
        """Spawn new piece"""
        piece_idx = random.randint(0, len(SHAPES) - 1)
        self.current_piece = SHAPES[piece_idx]
        self.current_color = piece_idx + 1
        self.piece_x = GRID_WIDTH // 2 - len(self.current_piece[0]) // 2
        self.piece_y = 0
        
        # Check if spawn position is valid
        if self.check_collision(self.current_piece, self.piece_x, self.piece_y):
            self.game_over = True
    
    def check_collision(self, piece, x, y):
        """Check if piece collides with grid or boundaries"""
        for row_idx, row in enumerate(piece):
            for col_idx, cell in enumerate(row):
                if cell:
                    new_x = x + col_idx
                    new_y = y + row_idx
                    
                    if new_x < 0 or new_x >= GRID_WIDTH or new_y >= GRID_HEIGHT:
                        return True
                    
                    if new_y >= 0 and self.grid[new_y][new_x]:
                        return True
        return False
    
    def rotate_piece(self):
        """Rotate piece clockwise"""
        rotated = [[self.current_piece[y][x] for y in range(len(self.current_piece) - 1, -1, -1)] 
                   for x in range(len(self.current_piece[0]))]
        
        if not self.check_collision(rotated, self.piece_x, self.piece_y):
            self.current_piece = rotated
            return True
        return False
    
    def lock_piece(self):
        """Lock piece to grid"""
        for row_idx, row in enumerate(self.current_piece):
            for col_idx, cell in enumerate(row):
                if cell:
                    y = self.piece_y + row_idx
                    x = self.piece_x + col_idx
                    if y >= 0:
                        self.grid[y][x] = self.current_color
        
        self.clear_lines()
        self.spawn_piece()
    
    def clear_lines(self):
        """Clear completed lines"""
        lines_to_clear = []
        for y in range(GRID_HEIGHT):
            if all(self.grid[y]):
                lines_to_clear.append(y)
        
        if lines_to_clear:
            for y in lines_to_clear:
                del self.grid[y]
                self.grid.insert(0, [0 for _ in range(GRID_WIDTH)])
            
            cleared = len(lines_to_clear)
            self.lines_cleared += cleared
            self.score += [0, 100, 300, 500, 800][min(cleared, 4)]
            self.speed = max(0.1, GAME_SPEED - (self.lines_cleared // 10) * 0.05)

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_key_non_blocking():
    """Get key without blocking"""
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

def render_game(state: GameState):
    """Render the game"""
    clear_screen()
    
    # Create display grid with current piece
    display = [row[:] for row in state.grid]
    
    # Add current piece to display
    if state.current_piece:
        for row_idx, row in enumerate(state.current_piece):
            for col_idx, cell in enumerate(row):
                if cell:
                    y = state.piece_y + row_idx
                    x = state.piece_x + col_idx
                    if 0 <= y < GRID_HEIGHT and 0 <= x < GRID_WIDTH:
                        display[y][x] = state.current_color
    
    print(f"{Color.BOLD}{Color.MAGENTA}╔{'═' * (GRID_WIDTH * 2 + 2)}╦{'═' * 20}╗{Color.RESET}")
    print(f"{Color.BOLD}{Color.MAGENTA}║{Color.YELLOW} BLOCK DROP {Color.MAGENTA}{'─' * (GRID_WIDTH * 2 - 10)}║{' ' * 20}║{Color.RESET}")
    print(f"{Color.BOLD}{Color.MAGENTA}╠{'═' * (GRID_WIDTH * 2 + 2)}╣{' ' * 20}║{Color.RESET}")
    
    color_map = {
        0: Color.GRAY + '··',
        1: Color.CYAN + '██',
        2: Color.YELLOW + '██',
        3: Color.MAGENTA + '██',
        4: Color.GREEN + '██',
        5: Color.RED + '██',
        6: Color.BLUE + '██',
        7: Color.WHITE + '██'
    }
    
    # Render grid
    for y in range(GRID_HEIGHT):
        print(f"{Color.MAGENTA}║{Color.RESET} ", end='')
        for x in range(GRID_WIDTH):
            print(color_map.get(display[y][x], Color.WHITE + '██') + Color.RESET, end='')
        
        # Side panel
        if y == 2:
            print(f" {Color.MAGENTA}║{Color.RESET} Score: {Color.YELLOW}{state.score:<12}{Color.MAGENTA}║{Color.RESET}")
        elif y == 4:
            print(f" {Color.MAGENTA}║{Color.RESET} Lines: {Color.CYAN}{state.lines_cleared:<12}{Color.MAGENTA}║{Color.RESET}")
        elif y == 6:
            print(f" {Color.MAGENTA}║{Color.RESET} Level: {Color.GREEN}{state.lines_cleared // 10 + 1:<12}{Color.MAGENTA}║{Color.RESET}")
        elif y == 10:
            print(f" {Color.MAGENTA}║{Color.RESET} {Color.BOLD}Controls:{Color.RESET}         {Color.MAGENTA}║{Color.RESET}")
        elif y == 11:
            print(f" {Color.MAGENTA}║{Color.RESET}  ← → Move       {Color.MAGENTA}║{Color.RESET}")
        elif y == 12:
            print(f" {Color.MAGENTA}║{Color.RESET}  ↓ Drop Fast    {Color.MAGENTA}║{Color.RESET}")
        elif y == 13:
            print(f" {Color.MAGENTA}║{Color.RESET}  ↑ Rotate       {Color.MAGENTA}║{Color.RESET}")
        elif y == 14:
            print(f" {Color.MAGENTA}║{Color.RESET}  Q Quit         {Color.MAGENTA}║{Color.RESET}")
        else:
            print(f" {Color.MAGENTA}║{' ' * 20}║{Color.RESET}")
    
    print(f"{Color.BOLD}{Color.MAGENTA}╚{'═' * (GRID_WIDTH * 2 + 2)}╩{'═' * 20}╝{Color.RESET}")

def game_loop():
    """Main game loop"""
    state = GameState()
    last_move_time = time.time()
    
    while not state.game_over:
        render_game(state)
        
        # Handle input
        key = get_key_non_blocking()
        if key == 'q':
            return state.score
        elif key == 'LEFT':
            if not state.check_collision(state.current_piece, state.piece_x - 1, state.piece_y):
                state.piece_x -= 1
        elif key == 'RIGHT':
            if not state.check_collision(state.current_piece, state.piece_x + 1, state.piece_y):
                state.piece_x += 1
        elif key == 'DOWN':
            if not state.check_collision(state.current_piece, state.piece_x, state.piece_y + 1):
                state.piece_y += 1
                state.score += 1
        elif key == 'UP':
            state.rotate_piece()
        
        # Auto-drop piece
        current_time = time.time()
        if current_time - last_move_time >= state.speed:
            last_move_time = current_time
            
            if not state.check_collision(state.current_piece, state.piece_x, state.piece_y + 1):
                state.piece_y += 1
            else:
                state.lock_piece()
        
        time.sleep(0.01)
    
    # Game over screen
    clear_screen()
    print(f"\n{Color.BOLD}{Color.RED}╔{'═' * 50}╗{Color.RESET}")
    print(f"{Color.BOLD}{Color.RED}║{'GAME OVER!':^50}║{Color.RESET}")
    print(f"{Color.BOLD}{Color.RED}╚{'═' * 50}╝{Color.RESET}\n")
    print(f"  Final Score: {Color.YELLOW}{state.score}{Color.RESET}")
    print(f"  Lines Cleared: {Color.CYAN}{state.lines_cleared}{Color.RESET}")
    print(f"  Level Reached: {Color.GREEN}{state.lines_cleared // 10 + 1}{Color.RESET}\n")
    print("  Press any key to return...")
    
    while get_key_non_blocking() is None:
        time.sleep(0.01)
    
    return state.score

def main():
    """Entry point"""
    if os.name == 'nt':
        os.system('color')
    
    try:
        clear_screen()
        print(f"{Color.MAGENTA}{Color.BOLD}")
        print("  ╔═══════════════════════════════════════╗")
        print("  ║         BLOCK DROP v1.0               ║")
        print("  ╚═══════════════════════════════════════╝")
        print(f"{Color.RESET}\n")
        print("  Stack the blocks and clear lines!")
        print("  Rotate with UP, Move with LEFT/RIGHT\n")
        print("  Press any key to start...")
        
        while get_key_non_blocking() is None:
            time.sleep(0.01)
        
        game_loop()
        
    except KeyboardInterrupt:
        print(f"\n{Color.YELLOW}Game interrupted.{Color.RESET}")
    except Exception as e:
        print(f"\n{Color.RED}Error: {e}{Color.RESET}")

if __name__ == "__main__":
    main()
